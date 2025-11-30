import boto3
from botocore.config import Config
import os

_dynamodb_clients = {}

def get_dynamodb_table(table_name: str, region: str = 'us-east-1'):
    key = f"{table_name}:{region}"
    if key in _dynamodb_clients:
        return _dynamodb_clients[key]

    session = boto3.session.Session()
    cfg = Config(region_name=region)
    dynamodb = session.resource('dynamodb', config=cfg)
    table = dynamodb.Table(table_name)

    # --- TEMPORARY DEBUG LINE ---
    # try:
    #     table.load() # Forces a DescribeTable call
    #     print(f"DynamoDB Table '{table_name}' loaded successfully. Status: {table.table_status}")
    # except Exception as e:
    #     print(f"FATAL BOTO3 ERROR: Failed to load table metadata: {e}")
    #     raise # Re-raise the exception to see the raw Boto3 error
    # -----------------------------


    _dynamodb_clients[key] = table
    return table
