import boto3

config = {
    "endpoint_url": "http://127.0.0.1:4566",
    "aws_access_key_id": "test",
    "aws_secret_access_key": "test",
    "region_name": "ap-south-1"
}

s3 = boto3.client("s3", **config)
sqs = boto3.client("sqs", **config)

print("=== CloudOpsHub Cloud Connection Test ===")

print("\nS3 Buckets:")
for bucket in s3.list_buckets()["Buckets"]:
    print("-", bucket["Name"])

print("\nSQS Queues:")
response = sqs.list_queues()

for queue in response.get("QueueUrls", []):
    print("-", queue)

print("\nCloud connection test completed successfully!")
