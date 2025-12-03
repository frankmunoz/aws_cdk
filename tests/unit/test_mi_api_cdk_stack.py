import aws_cdk as core
import aws_cdk.assertions as assertions

from mi_api_cdk.mi_api_cdk_stack import MiApiCdkStack

# example tests. To run these tests, uncomment this file along with the example
# resource in mi_api_cdk/mi_api_cdk_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = MiApiCdkStack(app, "mi-api-cdk")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })
