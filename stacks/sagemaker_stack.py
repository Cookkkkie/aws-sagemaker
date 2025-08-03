from aws_cdk import (
    Stack,
    aws_sagemaker as sagemaker,
)
from constructs import Construct

class SageMakerStack(Stack):

    def __init__(self, scope: Construct, id: str, sagemaker_execution_role, vpc_id, subnet_ids, **kwargs):
        super().__init__(scope, id, **kwargs)

        self.domain = sagemaker.CfnDomain(
            self, "SageMakerDomain",
            auth_mode="IAM",
            default_user_settings=sagemaker.CfnDomain.UserSettingsProperty(
                execution_role=sagemaker_execution_role.role_arn
            ),
            domain_name="ai-studio-demo",
            vpc_id=vpc_id,
            subnet_ids=subnet_ids,
            app_network_access_type="PublicInternetOnly"
        )

        self.user_profile = sagemaker.CfnUserProfile(
            self, "SageMakerUserProfile",
            domain_id=self.domain.attr_domain_id,
            user_profile_name="studio-user",
            user_settings=sagemaker.CfnUserProfile.UserSettingsProperty(
                execution_role=sagemaker_execution_role.role_arn
            )
        )

        self.user_profile.add_dependency(self.domain)
