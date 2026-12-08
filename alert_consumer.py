import os
import json
import time
import logging
import boto3

from botocore.config import Config
from botocore.exceptions import BotoCoreError, ClientError

ENDPOINT_URL = os.getenv(
    "LOCAL_CLOUD_ENDPOINT",
    "http://127.0.0.1:4566"
)

QUEUE_NAME = "cloudopshub-alerts-iac"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

sqs = boto3.client(
    "sqs",
    endpoint_url=ENDPOINT_URL,
    aws_access_key_id="test",
    aws_secret_access_key="test",
    region_name="ap-south-1",
    config=Config(
        connect_timeout=5,
        read_timeout=25,
        retries={"max_attempts": 2}
    )
)


def process_alert(message):
    alert = json.loads(message["Body"])

    logging.warning(
        "ALERT | Type: %s | Value: %s%% | Severity: %s",
        alert["alert"],
        alert["value"],
        alert["severity"]
    )

    logging.info(
        "Message processed: %s",
        message["MessageId"]
    )


def run_consumer():
    logging.info("CloudOpsHub Alert Consumer started")

    try:
        while True:
            try:
                queue_url = sqs.get_queue_url(
                    QueueName=QUEUE_NAME
                )["QueueUrl"]

                response = sqs.receive_message(
                    QueueUrl=queue_url,
                    MaxNumberOfMessages=5,
                    WaitTimeSeconds=10,
                    VisibilityTimeout=30
                )

                for message in response.get("Messages", []):
                    try:
                        process_alert(message)

                        sqs.delete_message(
                            QueueUrl=queue_url,
                            ReceiptHandle=message["ReceiptHandle"]
                        )

                        logging.info(
                            "Message deleted successfully"
                        )

                    except Exception:
                        logging.exception(
                            "Message processing failed"
                        )

            except (BotoCoreError, ClientError) as error:
                logging.error("SQS error: %s", error)
                time.sleep(5)

    except KeyboardInterrupt:
        logging.info("Alert Consumer stopped")


if __name__ == "__main__":
    run_consumer()
