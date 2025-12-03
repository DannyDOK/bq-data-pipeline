data "aws_region" "current" {}

data "aws_caller_identity" "current" {}

data "aws_iam_policy" "ECS_Task_Execution_role_policy" {
  arn = "arn:aws:iam::aws:policy/ReadOnlyAccess"
}

data "aws_iam_policy" "Secret_Manager_Read_write" {
  arn = "arn:aws:iam::aws:policy/SecretsManagerReadWrite"
}

data "aws_iam_policy" "ECS_full_access" {
  arn = "arn:aws:iam::aws:policy/AmazonECS_FullAccess"
}

data "aws_ecr_repository" "bq-pipeline" {
  name = "bq-extract-pipeline-${var.environment}"
}

data "aws_iam_policy" "Amazon_Event_Bridge_Full_Access" {
  arn = "arn:aws:iam::aws:policy/AmazonEventBridgeFullAccess"
}

data "aws_iam_policy" "Cloud_Watch_Logs_FullAccess" {
  arn = "arn:aws:iam::aws:policy/CloudWatchLogsFullAccess"
}

data "aws_subnet" "task_subset" {
  id = element(var.task_subnet_ids,1)
}

data "aws_iam_role" "ecs_task_role" {
  name="${var.environment}-${var.ecs_task_role}"
}

data "aws_iam_role" "cloudwatch_invoke_role" {
  name="${var.environment}-${var.task_name}-invoke-role"
}

data "aws_ecs_cluster" "bq-pipeline-cluster" {
  cluster_name = "${var.environment}-bq-extract-pipeline-cluster"
}
