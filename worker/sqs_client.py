import os
import json
import logging
import boto3
from botocore.exceptions import ClientError
from dotenv import load_dotenv

# load_dotenv()

sqs_endpoint = os.environ.get("SQS_ENDPOINT_URL")
aws_access_key = os.environ.get("AWS_ACCESS_KEY_ID")
aws_secret_key = os.environ.get("AWS_SECRET_ACCESS_KEY")
aws_region = os.environ.get("AWS_REGION")

sqs = boto3.client(
    "sqs",
    region_name=aws_region,
    endpoint_url=sqs_endpoint,
    aws_access_key_id=aws_access_key,
    aws_secret_access_key=aws_secret_key
)

QUEUE_URL = os.environ["SQS_QUEUE_URL"]

def get_message():
    response = sqs.receive_message(
        QueueUrl=QUEUE_URL,
        MaxNumberOfMessages=1,
        WaitTimeSeconds=20,
        VisibilityTimeout=60
    )
    messages = response.get("Messages", [])
    return messages[0] if messages else None

def delete_message(receipt_handle):
    try:
        sqs.delete_message(QueueUrl=QUEUE_URL, ReceiptHandle=receipt_handle)
        logging.info("Deleted message from SQS.")
    except ClientError as e:
        logging.error(f"Error deleting SQS message: {e}")
