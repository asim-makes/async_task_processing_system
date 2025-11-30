# processor.py
import json
import logging
from dynamodb_client import update_status
from s3_client import upload_result

def process_job(job_id, payload):
    logging.info(f"Processing job: {job_id}")

    items = payload.get("items", [])
    summary = {
        "job_id": job_id,
        "total_items": len(items),
        "processed_items": items,
    }

    upload_key = upload_result(job_id, summary)

    update_status(job_id, "COMPLETED")

    return upload_key
