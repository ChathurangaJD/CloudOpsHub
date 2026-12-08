# CloudOpsHub v3.0 — Local Cloud Setup

## Overview

CloudOpsHub is a containerized cloud monitoring and event-driven alert processing platform using LocalStack to emulate AWS services locally.

## Technology Stack

- Python, Flask and Gunicorn
- Docker and Docker Compose
- Terraform
- LocalStack
- Amazon S3 and SQS emulation
- Boto3
- GitHub Actions and GitHub Container Registry
- Pytest and Checkov

## Prerequisites

- Docker with Docker Compose
- Terraform
- AWS CLI
- Git
- LocalStack authentication token

## 1. Clone the Repository

```bash
git clone https://github.com/ChathurangaJD/CloudOpsHub.git
cd CloudOpsHub
```

## 2. Create the Shared Docker Network

```bash
docker network create cloudopshub-shared
```

## 3. Configure LocalStack

```bash
cp local-cloud/.env.example local-cloud/.env
chmod 600 local-cloud/.env
```

Replace the placeholder in `.env` with your own LocalStack authentication token. Never commit this file.

## 4. Start LocalStack

```bash
cd local-cloud
docker compose up -d
docker compose ps
```

Wait until LocalStack becomes healthy.

## 5. Provision Local Infrastructure

```bash
cd terraform
terraform init
terraform validate
terraform plan -out=local.tfplan
terraform apply local.tfplan
```

The local Terraform configuration uses dummy AWS credentials and LocalStack endpoints.

Provisioned resources:

- S3 monitoring bucket
- S3 public access block
- S3 bucket versioning
- SQS alert queue

## 6. Deploy the Application

From the repository root:

```bash
docker compose build cloudopshub
docker compose up -d --no-build
docker ps
```

## 7. Access the Dashboard

http://localhost:5000

## 8. Verify Application Health

```bash
curl http://localhost:5000/health
```

## 9. Generate a Monitoring Report

```bash
curl -X POST http://localhost:5000/api/report
```

The scheduler also generates monitoring reports automatically at approximately 60-second intervals.

## 10. Test Alert Processing

```bash
docker exec cloudopshub python -c \
"from cloud_service import send_alert; print(send_alert('High CPU Usage', 95.0))"
```

```bash
docker compose logs --tail=30 alert-consumer
```

The consumer receives, logs and deletes successfully processed messages.

## 11. Stop the Application

```bash
docker compose down
```

To stop LocalStack separately:

```bash
cd local-cloud
docker compose stop
```

## Security Controls

- Non-root application containers
- Localhost-only published ports
- Separate Docker networks
- Authentication token excluded from Git and application images
- Terraform state and plan files excluded from Git
- S3 public access blocking
- S3 versioning
- SQS server-side encryption configuration

## Validation Results

- 11 automated application tests passed
- Four running containers verified
- CPU and memory alert delivery verified
- Automated S3 report uploads verified
- Terraform plan reported no configuration changes
- Docker dependency validation passed

## Known Limitations

- AWS services are emulated locally rather than deployed to a live AWS account.
- LocalStack persistence is disabled; cloud resources and reports may be lost after restarting or recreating LocalStack.
- Terraform may need to be reapplied after resource loss.
- Alert processing currently provides logging rather than external notifications.
- Dead-letter queues and duplicate-message handling are not implemented.
- Worker-specific Docker health checks are not implemented.
- The updated fresh-install network configuration requires a clean deployment verification.
- This project is an educational portfolio implementation, not a production-ready system.
