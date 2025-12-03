resource "aws_ecs_task_definition" "bq_pipeline-task" {
  network_mode             = "awsvpc"
  family                   = "${var.task_name}-${var.environment}"
  requires_compatibilities = ["FARGATE"]
  cpu                      = 4096
  memory                   = 16384
  execution_role_arn       = data.aws_iam_role.ecs_task_role.arn
  task_role_arn            = data.aws_iam_role.ecs_task_role.arn
  runtime_platform {
    operating_system_family = "LINUX"
  }

  container_definitions    = jsonencode(
[
 {
      logConfiguration: {
        logDriver: "awslogs",
        options: {
          awslogs-group: "/ecs/${var.task_name}-${var.environment}",
          awslogs-region: var.aws_region,
          awslogs-stream-prefix: "ecs"
        }
      },
      cpu: 4096,
      memory: 16384
      environment: [
        {
          name: "ENV",
          value: var.environment
        },
        {
          name: "SNOWFLAKE_ENV",
          value: var.snowflake_environment
        },
        {
          name: "AWS_REGION",
          value: var.aws_region
        }
      ],
      image: "${data.aws_ecr_repository.bq-pipeline.repository_url}:${var.image_tag_id}",
      essential: true,
      dockerLabels: var.tags,
      name: "bq-pipeline-${var.environment}-container-def"
    }
]
)
tags = var.tags
}
