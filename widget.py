import json

def parse_and_validate(body):
    if body is None:
        raise ValueError("Request body is empty")
    if isinstance(body, dict):
        if "type" not in body or "requestId" not in body or "widgetId" not in body or "owner" not in body:
            raise ValueError("Missing required fields in request body")
        if body["type"] != "create" and body["type"] != "update" and body["type"] != "delete":
            raise ValueError("Invalid type field in request body")
        return body
    else:
        raise ValueError("Request body is not a valid dictionary")

def queue_widget_request(request_data, sqs_client, queue_url):
    try:
        response = sqs_client.send_message(
            QueueUrl=queue_url,
            MessageBody=json.dumps(request_data)
        )
        return response
    except Exception as e:
        raise ValueError(f"Failed to queue widget request: {str(e)}")