variable "tags" {
  type        = map
  default = {
    "uuid" = ""
    "owner" = ""
    "kotahi_uuid" = ""
  }
  description = "tags on resource to ensure it's retained"
}

variable "environment" {
  type        = string
  description = "Current environment resources are provisioned in."
}

variable "kms_key_id" {
  description = "kms key to encrypt at rest"
  type = string
  default = ""
}

variable "artefacts_kms_key_id" {
  description = "kms key to encrypt at rest"
  type = string
  default = ""
}

variable "account_id" {
  type = string
  description = "AWS account number"
}

variable "aws_region" {
  type = string
  description = "the aws region that is hosting the resources"
  default = "ap-southeast-2"
}

variable "ecs_task_execution_role" {
  description = "iam role to execute ecs task"
  type = string
  default = ""
}

variable "ecs_task_role" {
  description = "iam role for ecs task to assume"
  type = string
  default = ""
}

variable "image_tag_id" {
  description = "a placeholder to accept image tag id"
  type = string
  default = "latest"
}

variable "task_subnet_ids" {
  description = "default subnet id that can be used for security groups"
  type = list(string)
  default = [""]
}

variable "task_name" {
  description = "default subnet id that can be used for security groups"
  type = string
  default = ""
}

variable "cloudwatch_schedule_expression" {
  description = "default cron expression for scheduled task"
  type = string
  default = "cron(0 14 * * ? *)"
}

variable "snowflake_environment" {
  description = "snowflake database name suffix"
  type = string
  default = ""
}