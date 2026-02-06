import dotenv
import os
import logging
import json
from aws_lambda_typing import context as context_, events
from typing import Any, Dict, Optional


dotenv.load_dotenv()
logger = logging.getLogger()
logger.setLevel(logging.INFO)

class Response:
    def __init__(self, status_code: int, data: Optional[Any] = None, message: Optional[str] = None) -> None:
        """
        Initializes an HTTP response object for an AWS Lambda function.
        
        :param status_code: HTTP status code (e.g., 200, 400, 500).
        :param data: Optional data payload to return in the response body.
        :param message: Optional message string to include in the response body.
        """
        self.status_code = status_code
        self.data = data
        self.message = message

    def to_lambda_response(self) -> Dict[str, Any]:
        """
        Converts the Response object into a dictionary formatted for AWS Lambda HTTP API responses.

        :return: A dictionary with 'statusCode', 'headers', and 'body'.
        """
        return {
            "statusCode": self.status_code,
            "body": json.dumps({
                "message": self.message,
                "data": self.data
            })
        }
    
def aws_lambda_handler(event: events.APIGatewayProxyEventV2,  context: context_.Context):
    try:
        logger.info("Event received: %s", event)
        http_method = event['requestContext']['http']['method']
        if http_method == 'OPTIONS':
            return Response(
                status_code=200,
                message="Preflight request successful"
            ).to_lambda_response()
        
        event_body = json.loads(event['body'])
        if event_body.get("keep_warm"):
            return Response(200, message="Warm Lambda").to_lambda_response()
        
        if not event_body:
            return Response(
                status_code=400,
                message="No data provided"
            ).to_lambda_response()
        
      ### here you do what ever you want

    except Exception as e:
        return Response(
            status_code=500,
            message="An error occurred"
        ).to_lambda_response()
    