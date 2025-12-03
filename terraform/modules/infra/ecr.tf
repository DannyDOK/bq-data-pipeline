resource "aws_ecr_repository" "bq-pipeline-image" {
  name                 = "bq-extract-pipeline-${var.environment}"
  image_tag_mutability = "MUTABLE"

  image_scanning_configuration {
    scan_on_push = false
  }
  tags = var.tags
  encryption_configuration {
    encryption_type = "KMS"
  }
}