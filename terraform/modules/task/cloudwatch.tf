resource "aws_cloudwatch_event_target" "ecs_scheduled_task" {
  rule      = aws_cloudwatch_event_rule.event_rule.name
  target_id = var.task_name
  arn       = data.aws_ecs_cluster.bq-pipeline-cluster.arn
  role_arn  = data.aws_iam_role.cloudwatch_invoke_role.arn

  ecs_target {
    launch_type         = "FARGATE"
    platform_version    = "LATEST"
    task_count          = 1
    task_definition_arn = aws_ecs_task_definition.bq_pipeline-task.arn
    network_configuration {
      subnets = var.task_subnet_ids
      #security_groups = "${var.task_security_groups}"
      assign_public_ip = false
    }
  }
}

// Cloudwatch trigger
// ------------------
resource "aws_cloudwatch_event_rule" "event_rule" {
  name                = "${var.task_name}-${var.image_tag_id}"
  schedule_expression = var.cloudwatch_schedule_expression
  tags = var.tags
}
