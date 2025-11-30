import boto3
from botocore.config import Config

_sqs_clients = {}

def get_sqs_client(region='us-east-1'):
    if region in _sqs_clients:
        return _sqs_clients[region]
    session = boto3.session.Session()
    cfg = Config(region_name=region)
    client = session.client('sqs', config=cfg)
    _sqs_clients[region] = client
    return client

def send_message_to_sqs(queue_url: str, message_body: str, region: str = 'us-east-1', delay_seconds: int = 0):
    client = get_sqs_client(region)
    resp = client.send_message(
        QueueUrl=queue_url,
        MessageBody=message_body,
        DelaySeconds=delay_seconds
    )
    return resp
