output "ec2_instance_id" {
  description = "ID of the Cloud Security Dashboard EC2 instance"
  value       = aws_instance.dashboard_server.id
}

output "ec2_public_ip" {
  description = "Public IP address of the dashboard"
  value       = aws_instance.dashboard_server.public_ip
}

output "ec2_public_dns" {
  description = "Public DNS name of the dashboard"
  value       = aws_instance.dashboard_server.public_dns
}

output "dashboard_url" {
  description = "URL for accessing the Cloud Security Dashboard"
  value       = "http://${aws_instance.dashboard_server.public_ip}"
}
