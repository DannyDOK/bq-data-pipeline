resource "aws_security_group" "bq_pipeline_sg" {
  name = "${var.environment}-${var.task_name}"
  description = "All 80 inbound and all outbound to run fargate task"
  vpc_id = data.aws_subnet.task_subset.vpc_id
  tags=var.tags
}

resource "aws_security_group_rule" "bq_task_sg_ingress" {
  type              = "ingress"
  from_port         = 80
  to_port           = 80
  protocol          = "tcp"
  cidr_blocks       = ["0.0.0.0/0"]
  security_group_id = aws_security_group.bq_pipeline_sg.id
}

resource "aws_security_group_rule" "bq_task_sg_egress" {
  type              = "egress"
  from_port         = 0
  to_port           = 0
  protocol          = "-1"
  cidr_blocks       = ["0.0.0.0/0"]
  security_group_id = aws_security_group.bq_pipeline_sg.id
}