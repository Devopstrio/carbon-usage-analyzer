output "role_arn" {
  value       = aws_iam_role.carbon_role.arn
  description = "IAM Role ARN"
}
