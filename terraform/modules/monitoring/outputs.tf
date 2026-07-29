output "alarm_arn" {
  value       = aws_cloudwatch_metric_alarm.carbon_cap_alarm.arn
  description = "CloudWatch Alarm ARN"
}
