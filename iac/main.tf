terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }

  required_version = ">= 1.5.0"

  backend "s3" {
    bucket       = "cloud-security-dashboard-tfstate-20261204-4827"
    key          = "cloud-security-dashboard/terraform.tfstate"
    region       = "us-east-1"
    encrypt      = true
  }
}

provider "aws" {
  region = var.aws_region
}

# --------------------------------------------------
# VPC
# --------------------------------------------------

resource "aws_vpc" "dashboard_vpc" {
  cidr_block           = var.vpc_cidr
  enable_dns_support   = true
  enable_dns_hostnames = true

  tags = {
    Name    = "${var.project_name}-vpc"
    Project = var.project_name
  }
}

# --------------------------------------------------
# Public Subnet
# --------------------------------------------------

resource "aws_subnet" "dashboard_public_subnet" {
  vpc_id                  = aws_vpc.dashboard_vpc.id
  cidr_block              = var.public_subnet_cidr
  availability_zone       = "us-east-1a"
  map_public_ip_on_launch = true

  tags = {
    Name    = "${var.project_name}-public-subnet"
    Project = var.project_name
  }
}

# --------------------------------------------------
# Internet Gateway
# --------------------------------------------------

resource "aws_internet_gateway" "dashboard_igw" {
  vpc_id = aws_vpc.dashboard_vpc.id

  tags = {
    Name    = "${var.project_name}-igw"
    Project = var.project_name
  }
}

# --------------------------------------------------
# Route Table
# --------------------------------------------------

resource "aws_route_table" "dashboard_route_table" {
  vpc_id = aws_vpc.dashboard_vpc.id

  route {
    cidr_block = "0.0.0.0/0"
    gateway_id = aws_internet_gateway.dashboard_igw.id
  }

  tags = {
    Name    = "${var.project_name}-route-table"
    Project = var.project_name
  }
}

resource "aws_route_table_association" "dashboard_route_association" {
  subnet_id      = aws_subnet.dashboard_public_subnet.id
  route_table_id = aws_route_table.dashboard_route_table.id
}

# --------------------------------------------------
# Security Group
# --------------------------------------------------

resource "aws_security_group" "dashboard_sg" {
  name        = "${var.project_name}-sg"
  description = "Allow web traffic to the dashboard"
  vpc_id      = aws_vpc.dashboard_vpc.id

  ingress {
    description = "Allow HTTP traffic"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name    = "${var.project_name}-security-group"
    Project = var.project_name
  }
}

# --------------------------------------------------
# Amazon Linux 2023 AMI
# --------------------------------------------------

data "aws_ami" "amazon_linux" {
  most_recent = true
  owners      = ["amazon"]

  filter {
    name   = "name"
    values = ["al2023-ami-2023.*-x86_64"]
  }

  filter {
    name   = "architecture"
    values = ["x86_64"]
  }

  filter {
    name   = "virtualization-type"
    values = ["hvm"]
  }
}

# --------------------------------------------------
# EC2 Instance
# --------------------------------------------------

resource "aws_instance" "dashboard_server" {
  ami                    = data.aws_ami.amazon_linux.id
  instance_type          = var.instance_type
  subnet_id              = aws_subnet.dashboard_public_subnet.id
  vpc_security_group_ids = [aws_security_group.dashboard_sg.id]

  # Use the existing AWS Academy instance profile
  iam_instance_profile = "LabInstanceProfile"

  associate_public_ip_address = true

  # Install Docker and deploy the dashboard
  user_data = <<-EOF
    #!/bin/bash

    dnf update -y
    dnf install -y docker

    systemctl enable docker
    systemctl start docker

    docker pull ${var.dockerhub_username}/cloud-security-dashboard:latest

    docker run -d \
      --name cloud-security-dashboard \
      --restart unless-stopped \
      -v dashboard_data:/data \
      -p 80:8000 \
      ${var.dockerhub_username}/cloud-security-dashboard:latest
  EOF

  # Require IMDSv2 for instance metadata security
  metadata_options {
    http_endpoint = "enabled"
    http_tokens   = "required"
  }

  # Encrypted root storage
  root_block_device {
    encrypted   = true
    volume_type = "gp3"
    volume_size = 8
  }

  tags = {
    Name    = "${var.project_name}-ec2"
    Project = var.project_name
  }
}