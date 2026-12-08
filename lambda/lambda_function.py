
import json
import boto3
import os

# Get SageMaker endpoint name from environment variables
ENDPOINT_NAME = os.environ["SAGEMAKER_ENDPOINT_NAME"]

# Create SageMaker Runtime client
runtime = boto3.client("sagemaker-runtime")

def lambda_handler(event, context):

    try:
        # Read incoming request body
        body = event.get("body")

        # Handle direct Lambda test events
        if body is None:
            body = event

        # Convert JSON string to Python dictionary
        if isinstance(body, str):
            body = json.loads(body)

        # Extract ticket information
        ticket_id = body.get("ticket_id")
        message = body.get("message")

        # Validate required fields
        if not ticket_id or not message:
            return {
                "statusCode": 400,
                "headers": {
                    "Content-Type": "application/json"
                },
                "body": json.dumps({
                    "error": "ticket_id and message are required"
                })
            }

        # Invoke SageMaker endpoint
        response = runtime.invoke_endpoint(
            EndpointName=ENDPOINT_NAME,
            ContentType="text/plain",
            Accept="application/json",
            Body=message.encode("utf-8")
        )

        # Read model prediction
        result = json.loads(
            response["Body"].read().decode("utf-8")
        )

        # Prepare API response
        output = {
            "ticket_id": ticket_id,
            "predicted_category": result["predicted_category"],
            "confidence": result["confidence"],
            "status": "Successfully classified"
        }

        return {
            "statusCode": 200,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps(output)
        }

    except Exception as e:
        print("Error:", str(e))

        return {
            "statusCode": 500,
            "headers": {
                "Content-Type": "application/json"
            },
            "body": json.dumps({
                "error": "Ticket classification failed"
            })
        }
