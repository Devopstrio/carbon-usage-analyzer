resource "aws_cloudwatch_log_group" "carbon_log_group" {
  name              = "/aws/sustainability/carbon-usage-analyzer"
  retention_in_days = 30
}
