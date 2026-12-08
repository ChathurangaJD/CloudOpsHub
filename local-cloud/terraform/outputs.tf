output "s3_bucket_name" {
  description = "CloudOpsHub monitoring bucket"
  value       = aws_s3_bucket.monitoring.id
}

output "sqs_queue_url" {
  description = "CloudOpsHub alerts queue URL"
  value       = aws_sqs_queue.alerts.url
}

output "sqs_queue_arn" {
  description = "CloudOpsHub alerts queue ARN"
  value       = aws_sqs_queue.alerts.arn
}
