resource "aws_sqs_queue" "async-sqs"  {
    name = "async-task-queue"
    delay_seconds = 0
    message_retention_seconds = 86400
    receive_wait_time_seconds = 20
    tags = {
        Name = "async-project"
        Environment = "dev"
    }
}
