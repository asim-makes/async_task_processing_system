docker exec localstack_sqs awslocal sqs create-queue --queue-name JobQueue

docker exec localstack awslocal dynamodb create-table \
    --table-name JobsTable \
    --key-schema AttributeName=jobId,KeyType=HASH \
    --attribute-definitions AttributeName=jobId,AttributeType=S \
    --provisioned-throughput ReadCapacityUnits=5,WriteCapacityUnits=5

docker exec localstack awslocal s3 mb s3://results-bucket-8111

docker compose restart worker
