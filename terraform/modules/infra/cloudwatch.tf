resource "aws_cloudwatch_log_group" "bq-pipeline-log" {
  name = "/ecs/${var.task_name}-${var.environment}"
  tags = var.tags
}

