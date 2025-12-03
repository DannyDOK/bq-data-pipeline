# Run the following command to deploy changes
#  % ENV=prod|uat|test make deploy
# Pass image id if needs feature build
#  % image_tag_id default is latest
# Enable verbose logs
#  % TF_LOG=info|debug|trace|warn|error ENV=test make deploy

ENV ?= test
image_tag_id ?= latest
TF_VAR_image_tag_id=${image_tag_id}
init:
	(cd $(ENV) && terraform init)

plan:
	(cd $(ENV) && terraform plan)

apply:
	(cd $(ENV) && terraform apply)

show:
	(cd $(ENV) && terraform show)

lint:
	terraform fmt

whoami:
	aws sts get-caller-identity

docker-deploy-infra:
	docker run --rm -v `pwd`:/work -w /work/terraform/$(ENV)/infra \
	  -e AWS_SESSION_TOKEN=${AWS_SESSION_TOKEN} -e AWS_ACCESS_KEY_ID=${AWS_ACCESS_KEY_ID} -e AWS_SECRET_ACCESS_KEY=${AWS_SECRET_ACCESS_KEY} \
	  --entrypoint=/bin/sh hashicorp/terraform:latest -c " \
	    terraform init && terraform plan && terraform apply --auto-approve \
	"

docker-deploy-task:
	docker run --rm -v `pwd`:/work -w /work/terraform/$(ENV)/task \
	  -e AWS_SESSION_TOKEN=${AWS_SESSION_TOKEN} -e AWS_ACCESS_KEY_ID=${AWS_ACCESS_KEY_ID} -e AWS_SECRET_ACCESS_KEY=${AWS_SECRET_ACCESS_KEY}  \
	  --entrypoint=/bin/sh hashicorp/terraform:latest -c " \
	   echo ${TF_VAR_image_tag_id} && terraform init && terraform plan -var image_tag_id=${TF_VAR_image_tag_id} && terraform apply -var image_tag_id=${TF_VAR_image_tag_id} --auto-approve \
	"

