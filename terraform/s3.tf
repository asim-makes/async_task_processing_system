resource "aws_s3_bucket" "async-s3" {
    bucket = "results-bucket-8111"
    force_destroy = true
    tags = {
        Name = "async-project"
        Environment = "dev"
    }
}
