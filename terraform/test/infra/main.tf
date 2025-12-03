locals {
  environment          = ""
  kotahi_uuid          = ""
  region               = "ap-southeast-2"
  aws_acccount_id      = ""
  kms_key_arn          = ""
  task_subnet_ids      = [""]
}

terraform {
  backend "s3" {
    bucket  = ""
    key     = ""
    region  = "ap-southeast-2"
    encrypt = true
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

module "BQ_INFRA" {
  source               = "../../modules/infra"
  environment          = local.environment
  account_id           = local.aws_acccount_id
  task_subnet_ids      = local.task_subnet_ids
  aws_region           = local.region
  kms_key_id           = local.kms_key_arn
}