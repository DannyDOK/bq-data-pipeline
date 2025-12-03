resource "aws_iam_role" "ecs_task_role" {
  name        = "${var.environment}-${var.ecs_task_role}"
  description = "iam role that container task will assume"
  assume_role_policy = jsonencode({
    "Version": "2008-10-17",
    "Statement": [
        {
            "Sid": "",
            "Effect": "Allow",
            "Principal": {
                "Service": "ecs-tasks.amazonaws.com"
            },
            "Action": "sts:AssumeRole"
        }
    ]
})
  tags=var.tags
}

resource "aws_iam_role_policy_attachment" "ecs-task-role-policy-attachment" {
  for_each = toset([
    data.aws_iam_policy.ECS_Task_Execution_role_policy.arn,
    data.aws_iam_policy.Secret_Manager_Read_write.arn,
    data.aws_iam_policy.Cloud_Watch_Logs_FullAccess.arn,
    data.aws_iam_policy.kmsbot.arn
  ])
  role       = aws_iam_role.ecs_task_role.name
  policy_arn = each.value
}

resource "aws_iam_role" "cloudwatch_invoke_role" {
  name        = "${var.environment}-${var.task_name}-invoke-role"
  description = "iam role that triggers scheduled tasks"
  assume_role_policy = jsonencode({
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "Service": "events.amazonaws.com"
            },
            "Action": "sts:AssumeRole"
        }
    ]
})
  tags=var.tags
}

resource "aws_iam_role_policy_attachment" "cloudwatch_invoke_role-policy-attachment" {
  for_each = toset([
    data.aws_iam_policy.ECS_full_access.arn,
    data.aws_iam_policy.Amazon_Event_Bridge_Full_Access.arn
  ])
  role       = aws_iam_role.cloudwatch_invoke_role.name
  policy_arn = each.value
}
