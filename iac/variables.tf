variable "aws_region" {
  description = "AWS region where infrastructure will be deployed"
  type        = string
  default     = "us-east-1"
}

variable "instance_type" {
  description = "EC2 instance type for the dashboard"
  type        = string
  default     = "t3.micro"
}

variable "project_name" {
  description = "Name used to identify project resources"
  type        = string
  default     = "cloud-security-dashboard"
}

variable "vpc_cidr" {
  description = "IP address range for the project VPC"
  type        = string
  default     = "10.0.0.0/16"
}

variable "public_subnet_cidr" {
  description = "IP address range for the public subnet"
  type        = string
  default     = "10.0.1.0/24"
}

variable "dockerhub_username" {
  description = "Docker Hub username containing the dashboard image"
  type        = string
}
