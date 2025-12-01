import boto3
from botocore.config import Config
from flask import current_app

_sqs_clients = {}

def get_sqs_client(region='us-east-1'):
    endpoint_url = current_app.config.get('SQS_ENDPOINT_URL')
    aws_access_key_id = current_app.config.get('AWS_ACCESS_KEY_ID')
    aws_secret_access_key = current_app.config.get('AWS_SECRET_ACCESS_KEY')

    key = f"{region}:{endpoint_url}"
    if key in _sqs_clients:
        return _sqs_clients[key]

    session = boto3.session.Session(
        aws_access_key_id=aws_access_key_id,
        aws_secret_access_key=aws_secret_access_key,
        region_name=region
    )

    client = session.client(
        'sqs',
        endpoint_url=endpoint_url,
        config=Config(region_name=region)
    )

    _sqs_clients[key] = client
    return client

def send_message_to_sqs(queue_url: str, message_body: str, region: str = 'us-east-1', delay_seconds: int = 0):
    client = get_sqs_client(region)
    resp = client.send_message(
        QueueUrl=queue_url,
        MessageBody=message_body,
        DelaySeconds=delay_seconds
    )
    return resp
