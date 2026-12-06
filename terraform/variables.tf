
variable "aws_region" {
  description = "AWS deployment region"
  type        = string
  default     = "ap-south-1"
}

variable "project_name" {
  description = "Project name"
  type        = string
  default     = "CloudOpsHub"
}

variable "vpc_cidr" {
  description = "VPC CIDR block"
  type        = string
  default     = "10.0.0.0/16"
}

variable "environment" {
  description = "Deployment environment"
  type        = string
  default     = "dev"
}

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t3.micro"
}

variable "allowed_cidr" {
  description = "Trusted client IPv4 CIDR"
  type        = string

  validation {
    condition = (
      can(cidrnetmask(var.allowed_cidr)) &&
      var.allowed_cidr != "0.0.0.0/0"
    )
    error_message = "Provide a restricted IPv4 CIDR."
  }
}

variable "docker_image" {
  description = "CloudOpsHub container image"
  type        = string
  default     = "ghcr.io/chathurangajd/cloudopshub:latest"
}
