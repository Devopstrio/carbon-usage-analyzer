output "vpc_id" {
  value       = aws_vpc.carbon_vpc.id
  description = "Provisioned VPC ID"
}
