# s3_client.py
import os
import boto3
import logging
import json
from datetime import datetime
from dotenv import load_dotenv

# load_dotenv()

s3_endpoint = os.environ.get("S3_ENDPOINT_URL")

s3 = boto3.client(
        "s3",
        region_name=os.environ["AWS_REGION"],
        endpoint_url=s3_endpoint
    )

BUCKET = os.environ["S3_BUCKET"]

def upload_result(job_id, result_dict):
    key = f"results/{job_id}.json"
    s3.put_object(
        Bucket=BUCKET,
        Key=key,
        Body=json.dumps(result_dict),
        ContentType="application/json"
    )
    logging.info(f"Uploaded result → s3://{BUCKET}/{key}")
    return key
