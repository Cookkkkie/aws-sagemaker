#!/usr/bin/env python3

import aws_cdk as cdk
from stacks.iam_stack import IAMStack
from stacks.model_deploy_stack import ModelDeployStack
from stacks.sagemaker_stack import SageMakerStack
from stacks.network_stack import NetworkStack

app = cdk.App()

network_stack = NetworkStack(app, "NetworkStack")
iam_stack = IAMStack(app, "IAMStack")
ModelDeployStack(app, "ModelDeployStack", execution_role=iam_stack.sagemaker_execution_role)

sagemaker_stack = SageMakerStack(
    app, "SageMakerStack",
    sagemaker_execution_role=iam_stack.sagemaker_execution_role,
    vpc_id=network_stack.vpc.vpc_id,
    subnet_ids=network_stack.subnet_ids
)

app.synth()
