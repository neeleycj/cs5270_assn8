import pytest
from moto import mock_aws
import handler
import boto3
import os

def test_lambda_handler_returns_400():
    # Test with invalid event body (missing required fields)
    invalid_event = {
        "body": '{"type": "create", "requestId": "123", "widgetId": "123"}'  # Missing 'owner'
    }
    response = handler.lambda_handler(invalid_event, context=None)
    assert response['statusCode'] == 400
    assert 'Bad request' in response['body']

@mock_aws
def test_lambda_handler_success():
    
    sqs = boto3.client('sqs', region_name='us-east-1')
    queue_url = sqs.create_queue(QueueName='test-queue')['QueueUrl']
    os.environ["QUEUE_URL"] = queue_url
    valid_event = {
        "body": '{"type": "create", "requestId": "123", "widgetId": "123", "owner": "owner"}'
    }
    response = handler.lambda_handler(valid_event, context=None)
    assert response['statusCode'] == 200
    assert 'message' in response['body']