import boto3
from botocore.config import Config
from flask import current_app
import os

_dynamodb_clients = {}

def get_dynamodb_table(table_name: str, region: str = 'us-east-1'):
    endpoint_url = current_app.config.get('DYNAMODB_ENDPOINT_URL')
    aws_access_key_id = current_app.config.get('AWS_ACCESS_KEY_ID')
    aws_secret_access_key = current_app.config.get('AWS_SECRET_ACCESS_KEY')

    key = f"{table_name}:{region}:{endpoint_url}"
    if key in _dynamodb_clients:
        return _dynamodb_clients[key]

    session = boto3.session.Session(
        aws_access_key_id=aws_access_key_id,
        aws_secret_access_key=aws_secret_access_key,
        region_name=region
    )

    dynamodb = session.resource(
        'dynamodb',
        endpoint_url=endpoint_url,
        config=Config(region_name=region)
    )

    table = dynamodb.Table(table_name)
    _dynamodb_clients[key] = table
    return table
