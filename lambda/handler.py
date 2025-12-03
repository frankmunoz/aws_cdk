import json
import boto3
import os
from boto3.dynamodb.conditions import Key
from domain.user import get_user


TABLE_NAME = os.environ["TABLE_NAME"]
dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(TABLE_NAME)

def lambda_handler(event, context):

    method = event.get("httpMethod")
    path_params = event.get("pathParameters") or {}
    item_id = path_params.get("id")

    sns = boto3.client("sns")
    TOPIC_ARN = "arn:aws:sns:us-east-1:533267152275:UsuariosTopic"

    if method == "GET" and not item_id:
        # GET /usuarios
        result = table.scan()
        return response(200, result["Items"])

    if method == "GET" and item_id:
        try:
            result = get_user(user_id=item_id, table=table)
            print("Resultado:", result)
            return response(200, result.get("Item"))
        except Exception as e:
            print(e)
            return response(400, {"message": "El ID del usuario no es válido"})

    if method == "POST":
        body = json.loads(event["body"])
        table.put_item(Item=body)
        sns.publish(
                TopicArn=TOPIC_ARN,
                Message="Se ha creado un nuevo usuario",
                Subject="Notificación de creación de usuario",
                MessageAttributes={
                    "event": {
                        "DataType": "String",
                        "StringValue": f"usuario creado {body.get('nombre', '')}",
                    }
                }
                
            )
        print('TOPIC_ARN:', TOPIC_ARN)
        return response(200, {"message": "Usuario creado"})

    if method == "PUT":
        body = json.loads(event["body"])
        body["id"] = item_id
        table.put_item(Item=body)
        return response(200, {"message": "Usuario actualizado"})

    if method == "DELETE":
        table.delete_item(Key={"id": item_id})
        return response(200, {"message": "Usuario eliminado"})

    return response(400, {"message": "Bad Request"})


def response(status, body):
    return {
        "statusCode": status,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(body)
    }
