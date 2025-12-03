from aws_cdk import (
    Stack,
    aws_lambda as lambda_,
    aws_apigateway as apigw,
    aws_dynamodb as dynamodb,
    Duration,
    aws_sns as sns,
    aws_sns_subscriptions as sns_subscriptions,
)
from constructs import Construct

class MiApiCdkStack(Stack):

    def __init__(self, scope: Construct, construct_id: str, **kwargs):
        super().__init__(scope, construct_id, **kwargs)

        # DynamoDB Table
        table = dynamodb.Table(
            self, "UsuariosTable",
            partition_key=dynamodb.Attribute(
                name="id",
                type=dynamodb.AttributeType.STRING
            ),
            billing_mode=dynamodb.BillingMode.PAY_PER_REQUEST  # GRATIS en Free Tier
        )

        # Lambda
        lambda_fn = lambda_.Function(
            self, "MiLambda",
            runtime=lambda_.Runtime.PYTHON_3_10,
            handler="handler.lambda_handler",
            code=lambda_.Code.from_asset("lambda"),
            environment={
                "TABLE_NAME": table.table_name
            },
            timeout=Duration.seconds(10)
        )

        lambda_cliente = lambda_.Function(
            self, "lambdaCliente",
            runtime=lambda_.Runtime.PYTHON_3_10,
            handler="cliente.lambda_handler",
            code=lambda_.Code.from_asset("lambda"),
            environment={
                "TABLE_NAME": table.table_name,
                "TOPIC_ARN": "arn:aws:sns:us-east-1:533267152275:UsuariosTopic"
            },
            timeout=Duration.seconds(10)
        )

        # Permisos: Lambda puede leer/escribir en DynamoDB
        table.grant_read_write_data(lambda_fn)

        # API Gateway
        api = apigw.LambdaRestApi(
            self, "UsuariosApi",
            handler=lambda_fn,
            proxy=False
        )

        topic = sns.Topic(
            self, "UsuariosTopic",
            display_name="Topic para notificaciones de usuarios",
            topic_name="UsuariosTopic"
        )
        topic.grant_publish(grantee=lambda_fn)

        topic.add_subscription(
            sns_subscriptions.LambdaSubscription(lambda_cliente)
        )
        
        items = api.root.add_resource("usuarios")

        items.add_method("GET")      # GET /usuarios
        items.add_method("POST")     # POST /usuarios
        items_id = items.add_resource("{id}")
        items_id.add_method("GET")   # GET /usuarios/{id}
        items_id.add_method("PUT")   # PUT /usuarios/{id}
        items_id.add_method("DELETE")# DELETE /usuarios/{id}
