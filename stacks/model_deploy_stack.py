from aws_cdk import (
    Stack,
    aws_sagemaker as sagemaker,
    aws_s3 as s3,
)
from constructs import Construct

class ModelDeployStack(Stack):

    def __init__(self, scope: Construct, id: str, execution_role, **kwargs):
        super().__init__(scope, id, **kwargs)


        model = sagemaker.CfnModel(
            self, "SklearnModel",
            execution_role_arn=execution_role.role_arn,
            primary_container=sagemaker.CfnModel.ContainerDefinitionProperty(
                image="492215442770.dkr.ecr.eu-central-1.amazonaws.com/sagemaker-scikit-learn:1.0-1-cpu-py3",
                model_data_url=f"s3://modeldeploystack-modelartifactbucketf271bf2c-cqjbnhokkqfa/model.tar.gz"
            )
        )

        endpoint_config = sagemaker.CfnEndpointConfig(
            self, "EndpointConfig",
            production_variants=[sagemaker.CfnEndpointConfig.ProductionVariantProperty(
                initial_instance_count=1,
                initial_variant_weight=1,
                instance_type="ml.t2.medium",
                model_name=model.attr_model_name,
                variant_name="AllTraffic"
            )]
        )

        sagemaker.CfnEndpoint(
            self, "ModelEndpoint",
            endpoint_config_name=endpoint_config.attr_endpoint_config_name
        )