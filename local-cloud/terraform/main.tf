resource "aws_s3_bucket" "monitoring" {
  bucket = "cloudopshub-monitoring-iac"

  tags = {
    Project     = "CloudOpsHub"
    Environment = "local"
    ManagedBy   = "Terraform"
  }
}

resource "aws_s3_bucket_public_access_block" "monitoring" {
  bucket = aws_s3_bucket.monitoring.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_versioning" "monitoring" {
  bucket = aws_s3_bucket.monitoring.id

  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_sqs_queue" "alerts" {
  name                       = "cloudopshub-alerts-iac"
  visibility_timeout_seconds = 30
  message_retention_seconds  = 345600
  receive_wait_time_seconds  = 10
  sqs_managed_sse_enabled    = true

  tags = {
    Project     = "CloudOpsHub"
    Environment = "local"
    ManagedBy   = "Terraform"
  }
}
