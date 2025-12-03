import boto3
import os

def lambda_handler(event, context):
    sns = boto3.client("sns")
    TOPIC_ARN = os.environ["TOPIC_ARN"]

    for record in event.get("Records", []):
        sns_message = record.get("Sns", {}).get("Message", "")
        sns_mesg_attr = record.get("Sns", {}).get("MessageAttributes", {})
        print(f"Received SNS message: {sns_message}")
        print(f"Message Atribute: {sns_mesg_attr}")