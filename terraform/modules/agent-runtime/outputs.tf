output "cluster_id" {
  value       = aws_ecs_cluster.carbon_cluster.id
  description = "ECS Cluster ID"
}
