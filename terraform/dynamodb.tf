resource "aws_dynamodb_table" "async-dynamodb" {
    name = "AsyncTable"
    billing_mode = "PAY_PER_REQUEST"
    hash_key = "jobId"

    attribute {
        name = "jobId"
        type = "S"
    }

    tags = {
        Name = "async-project"
        Environment = "dev"
    }
}
