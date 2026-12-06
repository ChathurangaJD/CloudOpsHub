
resource "aws_security_group" "app" {
  name        = "cloudopshub-app-sg"
  description = "CloudOpsHub application access"
  vpc_id      = aws_vpc.main.id

  ingress {
    description = "Application access"
    from_port   = 5000
    to_port     = 5000
    protocol    = "tcp"
    cidr_blocks = [var.allowed_cidr]
  }


  egress {
    description = "HTTPS for updates and container registry"
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }



  tags = {
    Name        = "${var.project_name}-app-sg"
    Environment = var.environment
  }
}
