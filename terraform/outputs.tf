
output "vpc_id" {
  description = "CloudOpsHub VPC ID"
  value       = aws_vpc.main.id
}

output "public_subnet_a_id" {
  description = "Public subnet A ID"
  value       = aws_subnet.public_a.id
}

output "public_subnet_b_id" {
  description = "Public subnet B ID"
  value       = aws_subnet.public_b.id
}

output "ec2_instance_id" {
  description = "CloudOpsHub EC2 instance ID"
  value       = aws_instance.app.id
}

output "ec2_public_ip" {
  description = "EC2 public IP address"
  value       = aws_instance.app.public_ip
}

output "application_url" {
  description = "CloudOpsHub dashboard URL"
  value       = "http://${aws_instance.app.public_ip}:5000"
}
