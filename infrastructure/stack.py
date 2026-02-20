from pathlib import Path

from aws_cdk import (
    CfnOutput,
    Duration,
    Stack,
    aws_lambda as _lambda,
    aws_apigateway as apigw,
)
from constructs import Construct

PROJECT_ROOT = Path(__file__).resolve().parent.parent


class StreamingApiStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # ---------- Lambda function (container image) ----------
        handler = _lambda.DockerImageFunction(
            self,
            "StreamingHandler",
            code=_lambda.DockerImageCode.from_image_asset(str(PROJECT_ROOT)),
            memory_size=512,
            timeout=Duration.seconds(120),
            architecture=_lambda.Architecture.ARM_64,
            description="FastAPI streaming handler via Lambda Web Adapter",
        )

        # ---------- API Gateway REST API ----------
        integration = apigw.LambdaIntegration(
            handler,
            proxy=True,
            response_transfer_mode=apigw.ResponseTransferMode.STREAM,
        )

        api = apigw.RestApi(
            self,
            "StreamingRestApi",
            rest_api_name="streaming-fastapi",
            description="REST API fronting the FastAPI streaming Lambda",
        )

        api.root.add_method("ANY", integration)
        api.root.add_proxy(
            default_integration=integration,
            any_method=True,
        )

        # ---------- Outputs ----------
        CfnOutput(self, "RestApiUrl", value=api.url)
