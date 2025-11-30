from flask import Blueprint, request, jsonify, current_app, url_for
from ..utils.idgen import generate_job_id
from ..aws.dynamodb import get_dynamodb_table
from ..aws.sqs import send_message_to_sqs
import datetime
import json

jobs_bp = Blueprint('jobs', __name__, url_prefix='/jobs')

def validate_job_payload(data):
    errors = []
    if not isinstance(data, dict):
        return False, ["body must be a JSON object"]
    task = data.get('task')
    if not task or not isinstance(task, str):
        errors.append("task is required and must be a non-empty string")
    payload = data.get('payload', {})
    if payload is not None and not isinstance(payload, (dict, list, str, int, float, bool)):
        errors.append("payload must be a JSON value (object/array/string/number/bool) or omitted")
    return (len(errors) == 0), errors

@jobs_bp.route('', methods=['POST'])
def create_job():
    data = request.get_json(silent=True)
    ok, errors = validate_job_payload(data)
    if not ok:
        return jsonify({"error": "invalid request", "details": errors}), 400

    job_id = generate_job_id()
    created_at = datetime.datetime.utcnow().isoformat() + 'Z'

    item = {
        'jobId': job_id,
        'status': 'PENDING',
        'task': data.get('task'),
        'payload': data.get('payload', {}),
        'created_at': created_at,
        'attempts': 0
    }

    table = get_dynamodb_table(current_app.config['DYNAMODB_TABLE'], current_app.config['AWS_REGION'])
    try:
        table.put_item(Item=item)
    except Exception as e:
        return jsonify({"error": "failed to write job", "details": str(e)}), 500

    sqs_url = current_app.config['SQS_QUEUE_URL']
    try:
        send_message_to_sqs(
            queue_url=sqs_url,
            message_body=json.dumps({
                "job_id": job_id,
                "task": item['task'],
                "payload": item['payload']
            }),
            region=current_app.config['AWS_REGION']
        )
    except Exception as e:
        return jsonify({"error": "failed to enqueue job", "details": str(e)}), 500

    location = url_for('jobs.get_job', id=job_id, _external=True)
    response = jsonify({"job_id": job_id, "status": "PENDING"})
    response.status_code = 202
    response.headers['Location'] = location
    return response

@jobs_bp.route('/<id>', methods=['GET'])
def get_job(id):
    table = get_dynamodb_table(current_app.config['DYNAMODB_TABLE'], current_app.config['AWS_REGION'])
    try:
        resp = table.get_item(Key={'job_id': id})
    except Exception as e:
        return jsonify({"error": "failed to read job", "details": str(e)}), 500

    item = resp.get('Item')
    if not item:
        return jsonify({"error": "not_found", "message": f"Job {id} not found"}), 404

    return jsonify(item), 200
