
mock_provider "aws" {}

variables {
  allowed_cidr = "203.0.113.10/32"
}

run "validate_network" {
  command = plan

  assert {
    condition     = aws_vpc.main.cidr_block == "10.0.0.0/16"
    error_message = "Incorrect VPC CIDR block."
  }

  assert {
    condition     = aws_subnet.public_a.cidr_block == "10.0.1.0/24"
    error_message = "Incorrect public subnet A CIDR."
  }

  assert {
    condition     = aws_subnet.public_b.cidr_block == "10.0.2.0/24"
    error_message = "Incorrect public subnet B CIDR."
  }

  assert {
    condition     = aws_subnet.public_a.availability_zone != aws_subnet.public_b.availability_zone
    error_message = "Subnets must use different availability zones."
  }
}

run "validate_ec2_security" {
  command = plan

  assert {
    condition     = aws_instance.app.instance_type == "t3.micro"
    error_message = "Incorrect EC2 instance type."
  }

  assert {
    condition     = aws_instance.app.root_block_device[0].encrypted == true
    error_message = "EC2 root volume must be encrypted."
  }

  assert {
    condition     = aws_instance.app.metadata_options[0].http_tokens == "required"
    error_message = "IMDSv2 must be enforced."
  }

  assert {
    condition     = aws_instance.app.root_block_device[0].delete_on_termination == true
    error_message = "Root volume must be deleted on termination."
  }
}

run "validate_security_group" {
  command = plan

  assert {
    condition = alltrue([
      for rule in aws_security_group.app.ingress :
      rule.from_port == 5000 &&
      rule.to_port == 5000 &&
      rule.protocol == "tcp" &&
      toset(rule.cidr_blocks) == toset([var.allowed_cidr])
    ]) && length(aws_security_group.app.ingress) == 1

    error_message = "Only restricted application access is allowed."
  }
}
