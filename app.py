#!/usr/bin/env python3
import aws_cdk as cdk
from mi_api_cdk.mi_api_cdk_stack import MiApiCdkStack

app = cdk.App()
MiApiCdkStack(app, "MiApiCdkStack")

app.synth()
