import pytest
from moto import mock_aws
import widget
import boto3


def test_parse_and_validate_valid():
    valid_body = {
        "type": "create",
        "requestId": "123",
        "widgetId": "123",
        "owner": "owner"
    }
    result = widget.parse_and_validate(valid_body)
    assert result == valid_body

def test_parse_and_validate_missing_fields():
    invalid_body = {
        "type": "create",
        "requestId": "123",
        "widgetId": "123"
    }
    with pytest.raises(ValueError) as info:
        widget.parse_and_validate(invalid_body)
    assert "Missing required fields" in str(info.value)

def test_parse_and_validate_invalid_type():
    invalid_body = {
        "type": "invalid",
        "requestId": "123",
        "widgetId": "123",
        "owner": "owner"
    }
    with pytest.raises(ValueError) as info:
        widget.parse_and_validate(invalid_body)
    assert "Invalid type field" in str(info.value)

@mock_aws
def test_queue_widget_request_success():
    sqs_client = boto3.client('sqs', region_name='us-east-1')
    queue_url = sqs_client.create_queue(QueueName='test-queue')['QueueUrl']
    request_data = {
        "type": "create",
        "requestId": "123",
        "widgetId": "123",
        "owner": "owner"
    }
    response = widget.queue_widget_request(request_data, sqs_client, queue_url)
    assert 'MessageId' in response