locals {
  environment             = "uat"
  kotahi_uuid             = ""
  region                  = "us-west-2"
  aws_acccount_id         = ""
  task_subnet_ids         = [""]
  snowflake_env           = ""
}

terraform {
  backend "s3" {
    bucket         = ""
    key            = ""
    region         = "us-west-2"
    encrypt        = true
  }
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~>3.0"
    }
  }
  required_version = ">= 0.13"
}

provider "aws" {
  region = local.region

  ignore_tags {
    key_prefixes = ["created_by", "managed:"]
  }
}

variable "image_tag_id" {}

module "BQ_TASK" {
  source               = "../../modules/task"
  environment          = local.environment
  account_id           = local.aws_acccount_id
  task_subnet_ids      = local.task_subnet_ids
  image_tag_id         = var.image_tag_id
  aws_region           = local.region
  snowflake_environment= local.snowflake_env
}