import os
import json
import boto3
from datetime import datetime, timezone
from uuid import uuid4
from botocore.config import Config

ENDPOINT_URL = os.getenv(
    "LOCAL_CLOUD_ENDPOINT",
    "http://127.0.0.1:4566"
)

REGION = "ap-south-1"

BUCKET_NAME = "cloudopshub-monitoring-iac"
QUEUE_NAME = "cloudopshub-alerts-iac"

config = {
    "endpoint_url": ENDPOINT_URL,
    "aws_access_key_id": "test",
    "aws_secret_access_key": "test",
    "region_name": REGION,
    "config": Config(
        connect_timeout=5,
        read_timeout=10,
        retries={"max_attempts": 2},
        s3={"addressing_style": "path"}
    )
}

s3 = boto3.client("s3", **config)
sqs = boto3.client("sqs", **config)


def upload_report(metrics):
    timestamp = datetime.now(timezone.utc)

    report = {
        "service": "CloudOpsHub",
        "timestamp": timestamp.isoformat(),
        "environment": "local",
        "metrics": metrics
    }

    key = (
        f"reports/{timestamp:%Y/%m/%d}/"
        f"{uuid4().hex}.json"
    )

    s3.put_object(
        Bucket=BUCKET_NAME,
        Key=key,
        Body=json.dumps(report).encode("utf-8"),
        ContentType="application/json"
    )

    return key


def send_alert(alert_type, value, severity="warning"):
    queue_url = sqs.get_queue_url(
        QueueName=QUEUE_NAME
    )["QueueUrl"]

    alert = {
        "service": "CloudOpsHub",
        "alert": alert_type,
        "value": value,
        "severity": severity,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    response = sqs.send_message(
        QueueUrl=queue_url,
        MessageBody=json.dumps(alert)
    )

    return response["MessageId"]
