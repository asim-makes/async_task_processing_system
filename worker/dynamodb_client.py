# dynamodb_client.py
import os
import boto3
import logging
from botocore.exceptions import ClientError
from dotenv import load_dotenv

load_dotenv()

TABLE = os.environ["DYNAMODB_TABLE"]
db = boto3.resource("dynamodb", region_name=os.environ["AWS_REGION"])
table = db.Table(TABLE)

def update_status(job_id, status):
    try:
        table.update_item(
            Key={"jobId": job_id},
            UpdateExpression="SET #s = :val",
            ExpressionAttributeNames={"#s": "status"},
            ExpressionAttributeValues={":val": status}
        )
        logging.info(f"Updated job {job_id} status → {status}")
    except ClientError as e:
        logging.error(f"Error updating DynamoDB: {e}")
