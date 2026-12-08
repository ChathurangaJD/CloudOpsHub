from cloud_service import upload_report, send_alert

print("=== CloudOpsHub Cloud Service Test ===")

sample_metrics = {
    "cpu": 85.0,
    "memory": 65.0,
    "disk": 30.0,
    "uptime": 3600
}

report_key = upload_report(sample_metrics)
print("S3 Report Uploaded:", report_key)

message_id = send_alert(
    "High CPU Usage",
    85.0
)

print("SQS Alert Sent:", message_id)

print("Cloud service test completed successfully!")
