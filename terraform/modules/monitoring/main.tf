resource "aws_cloudwatch_metric_alarm" "carbon_cap_alarm" {
  alarm_name          = "cloud-carbon-footprint-high"
  comparison_operator = "GreaterThanOrEqualToThreshold"
  evaluation_periods  = 1
  metric_name         = "TotalCO2kg"
  namespace           = "Devopstrio/Sustainability"
  period              = 300
  statistic           = "Maximum"
  threshold           = 100
  alarm_description   = "Alarm when workload carbon emissions exceed 100 kg CO2e"
}
