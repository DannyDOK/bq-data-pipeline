resource "aws_ecs_cluster" "bq-pipeline-cluster" {
  name = "${var.environment}-bq-extract-pipeline-cluster"
  tags=var.tags
  configuration {
    execute_command_configuration {
      kms_key_id = var.kms_key_id
      logging    = "OVERRIDE"

      log_configuration {
        cloud_watch_encryption_enabled = true
        cloud_watch_log_group_name     = aws_cloudwatch_log_group.bq-pipeline-log.name
      }
    }
  }
}