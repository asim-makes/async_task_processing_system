import os
import json
import logging
import boto3
from botocore.exceptions import ClientError
from dotenv import load_dotenv

load_dotenv()

QUEUE_URL = os.environ["SQS_QUEUE_URL"]
sqs = boto3.client("sqs", region_name=os.environ["AWS_REGION"])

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
