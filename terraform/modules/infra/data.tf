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

data "aws_iam_policy" "Amazon_Event_Bridge_Full_Access" {
  arn = "arn:aws:iam::aws:policy/AmazonEventBridgeFullAccess"
}

data "aws_iam_policy" "Cloud_Watch_Logs_FullAccess" {
  arn = "arn:aws:iam::aws:policy/CloudWatchLogsFullAccess"
}

data "aws_subnet" "task_subset" {
  id = element(var.task_subnet_ids,1)
}

data "aws_iam_policy" "S3_Full_Access"{
    name="AmazonS3FullAccess"
}

data "aws_iam_policy" "kmsbot"{
    name="SSEKMSBotBatchPolicy"
}
