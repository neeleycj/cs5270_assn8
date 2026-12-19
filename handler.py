import boto3
import os
import json
import logging

from widget import parse_and_validate, queue_widget_request

sqs_client = boto3.client('sqs')
logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event, context):
    if not os.environ.get("QUEUE_URL"):
        logger.error("QUEUE_URL environment variable is not set")
        return {
            'statusCode': 500,
            'body': json.dumps('Internal server error: QUEUE_URL not set')
        }
    queue_url = os.environ["QUEUE_URL"]
    event_body = event.get("body")

    try:
        request = parse_and_validate(json.loads(event_body))
    except ValueError as e:
        logger.error(f"Validation error: {str(e)}")
        return {
            'statusCode': 400,
            'body': json.dumps(f'Bad request: {str(e)}')
        }
    
    try:
        response = queue_widget_request(request, sqs_client, queue_url)
        logger.info(f"Successfully queued widget request: {response['MessageId']}")
        return {
            'statusCode': 200,
            'headers': {
                'Content-Type': 'application/json'
            },
            'body': json.dumps({
                'message': 'Widget request queued',
                'requestId': request["requestId"],
                'messageId': response['MessageId']
            })
        }
    except Exception as e:
        logger.error(f"Error queuing widget request: {str(e)}")
        return {
            'statusCode': 500,
            'body': json.dumps('Internal server error: Failed to queue widget request')
        }