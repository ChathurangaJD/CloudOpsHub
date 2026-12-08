# CloudOpsHub v3.0

### Containerized Cloud Monitoring & Event-Driven Alert Processing Platform

![Application CI](https://github.com/ChathurangaJD/CloudOpsHub/actions/workflows/ci.yml/badge.svg)
![Terraform CI](https://github.com/ChathurangaJD/CloudOpsHub/actions/workflows/terraform.yml/badge.svg)
![Python](https://img.shields.io/badge/Python-3.14-blue)
![Docker](https://img.shields.io/badge/Docker-Enabled-blue)
![Terraform](https://img.shields.io/badge/IaC-Terraform-purple)
![Tests](https://img.shields.io/badge/Tests-11%20Passed-brightgreen)
![Version](https://img.shields.io/badge/Version-3.0-blue)

## Project Overview

CloudOpsHub is a cloud engineering and DevOps portfolio project demonstrating containerized application deployment, infrastructure automation, system monitoring, cloud storage integration, asynchronous messaging, automated testing and security best practices.

The project uses LocalStack to emulate AWS S3 and SQS services locally, enabling hands-on cloud engineering experience without provisioning paid AWS infrastructure.

## Dashboard

![CloudOpsHub Monitoring Dashboard](docs/images/dashboard.png)

The dashboard displays CPU utilization, memory usage, disk usage, system uptime and system information.

## Key Features

- System monitoring dashboard
- REST API with application health checks
- Production-oriented Gunicorn application server
- Non-root Docker containers
- Multi-container deployment using Docker Compose
- Automated monitoring reports at approximately 60-second intervals
- JSON report storage using Amazon S3 emulation
- CPU and memory threshold-based alert generation
- Asynchronous message processing using Amazon SQS emulation
- Independent alert consumer with long polling
- Infrastructure provisioning using Terraform
- Automated application testing using Pytest
- GitHub Actions continuous integration
- Automated Docker image publishing to GHCR
- Infrastructure security scanning using Checkov

## System Architecture

```mermaid
flowchart TD
    User[User / Browser] --> App[Flask + Gunicorn]
    Scheduler[Monitoring Scheduler] -->|POST /api/report| App
    App --> Metrics[System Metrics Collection]
    App -->|JSON Reports| S3[LocalStack S3]
    App -->|Threshold Alerts| SQS[LocalStack SQS]
    SQS --> Consumer[Alert Consumer]
    Consumer --> Logs[Alert Logs]
    Consumer --> Delete[Delete Processed Message]
    Terraform[Terraform IaC] -.-> S3
    Terraform -.-> SQS
```

## Docker Deployment Architecture

```mermaid
flowchart TD
    Browser[Browser - localhost:5000]

    subgraph Application_Network
        App[CloudOpsHub v3.0]
        Scheduler[Scheduler]
        Scheduler --> App
    end

    subgraph Shared_Cloud_Network
        LocalStack[LocalStack]
        Consumer[Alert Consumer]
        LocalStack --> Consumer
    end

    Browser --> App
    App --> LocalStack
```

The application container connects to both Docker networks. The scheduler communicates with the application through internal Docker DNS, while the application and alert consumer communicate with LocalStack through the shared cloud network.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Backend | Flask, Gunicorn |
| Frontend | HTML, CSS, JavaScript |
| Monitoring | Psutil |
| Containerization | Docker, Docker Compose |
| Infrastructure as Code | Terraform |
| Cloud Simulation | LocalStack |
| Cloud Services | AWS S3, SQS, STS emulation |
| AWS SDK | Boto3 |
| CI Automation | GitHub Actions |
| Container Registry | GitHub Container Registry |
| Testing | Pytest, Terraform Test |
| Security | Checkov, IAM design, non-root containers |
| Development Environment | Linux, WSL2 |

## Repository Structure

```text
CloudOpsHub/
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── terraform.yml
├── docs/
│   ├── images/
│   │   └── dashboard.png
│   ├── ARCHITECTURE.md
│   └── LOCAL_CLOUD_SETUP.md
├── local-cloud/
│   ├── .env.example
│   ├── compose.yaml
│   └── terraform/
│       ├── providers.tf
│       ├── main.tf
│       └── outputs.tf
├── static/
├── templates/
├── terraform/
├── tests/
│   ├── test_app.py
│   └── test_cloud.py
├── app.py
├── cloud_service.py
├── scheduler.py
├── alert_consumer.py
├── verify_cloud_connection.py
├── verify_cloud_service.py
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── requirements-dev.txt
├── SECURITY.md
└── README.md
```

## Getting Started

### Prerequisites

- Git
- Docker and Docker Compose
- Terraform
- AWS CLI
- LocalStack authentication token

### Clone the Repository

```bash
git clone https://github.com/ChathurangaJD/CloudOpsHub.git
cd CloudOpsHub
```

### Local Cloud Deployment

Follow the complete [Local Cloud Setup Guide](docs/LOCAL_CLOUD_SETUP.md) to configure LocalStack, provision infrastructure and deploy the application.

### Access the Application

```text
http://localhost:5000
```

### Verify Application Health

```bash
curl http://localhost:5000/health
```

Expected response:

```json
{
  "service": "CloudOpsHub",
  "status": "healthy"
}
```

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Monitoring dashboard |
| GET | `/health` | Application health status |
| GET | `/api/system` | System information |
| GET | `/api/metrics` | System resource metrics |
| POST | `/api/report` | Generate and upload a monitoring report |

## Automated Monitoring

The scheduler requests monitoring reports at approximately 60-second intervals.

Each report contains:

- Service name
- UTC timestamp
- Environment
- CPU utilization
- Memory utilization
- Disk utilization
- System uptime

Reports are stored as JSON objects in the locally provisioned S3 bucket.

```text
cloudopshub-monitoring-iac
└── reports/
    └── YYYY/MM/DD/
        └── unique-report-id.json
```

## Event-Driven Alert Processing

The application generates alerts when configured resource utilization thresholds are reached.

| Metric | Alert threshold |
|---|---:|
| CPU utilization | 80% |
| Memory utilization | 80% |

Alert messages are published to the `cloudopshub-alerts-iac` SQS queue.

The independent alert consumer receives messages using long polling, logs the alert details and deletes messages after successful processing.

## Infrastructure as Code

The local Terraform configuration provisions:

- S3 monitoring bucket
- S3 public access block
- S3 bucket versioning
- SQS alert queue with server-side encryption configuration

A separate AWS Terraform configuration demonstrates the design of VPC networking, subnets, EC2 infrastructure, security groups, IAM roles and encrypted EBS storage.

The AWS infrastructure configuration has been validated and tested using Terraform mock providers. It has not been deployed to a live AWS account.

## Continuous Integration

```mermaid
flowchart LR
    Push[Git Push] --> Tests[Automated Tests]
    Tests --> Build[Docker Build]
    Build --> Health[Container Health Check]
    Health --> Registry[Publish to GHCR]
```

The GitHub Actions application workflow automates testing, Docker image building, container health verification and image publishing.

A separate Terraform workflow performs formatting checks, configuration validation, infrastructure tests and Checkov security scanning.

Image publishing is automated; deployment to a live cloud environment is not implemented.

## Testing and Validation

Run the application tests:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

### Verified Local Results

| Validation | Result |
|---|---|
| Automated application tests | 11 passed |
| Terraform AWS mock tests | 3 passed |
| Docker dependency check | Passed |
| Multi-container deployment | 4 running containers |
| CPU alert delivery | Passed |
| Memory alert delivery | Passed |
| Automated S3 report uploads | Passed |
| Local Terraform configuration drift | No changes |

### Resource Consumption Snapshot

| Container | CPU | Memory |
|---|---:|---:|
| CloudOpsHub | 0.03% | 130.7 MiB |
| Scheduler | 0.00% | 19.57 MiB |
| Alert Consumer | 0.00% | 46.4 MiB |
| LocalStack | 1.11% | 426.5 MiB |
| Total | 1.14% | 623.17 MiB |

These measurements represent a single light-load local environment snapshot, not a production performance benchmark.

## Security

Implemented security controls include:

- Non-root application containers
- Localhost-only published ports
- Separate Docker networks
- Git and Docker build secret exclusions
- Terraform state and plan file protection
- S3 public access blocking
- SQS server-side encryption configuration
- Encrypted EBS configuration
- IMDSv2 enforcement in the AWS infrastructure design
- Infrastructure security scanning using Checkov

The initial AWS infrastructure security remediation reduced failed Checkov checks from seven to three. Remaining findings are documented in [SECURITY.md](SECURITY.md).

## Known Limitations

- AWS services are simulated using LocalStack.
- LocalStack persistence is disabled.
- System metrics reflect the resources visible to the application runtime.
- Alert notifications are currently log-based.
- Duplicate-message handling and dead-letter queues are not implemented.
- Worker-specific container health checks are not implemented.
- Fresh-install deployment verification remains pending.
- Production authentication, TLS and high availability are not implemented.

## Future Improvements

- Live AWS deployment
- Private subnet architecture
- Application Load Balancer and Auto Scaling
- Amazon CloudWatch integration
- Dead-letter queue and idempotent alert processing
- Persistent local cloud storage
- Prometheus and Grafana integration
- Automated deployment and rollback
- Production authentication and HTTPS

## Documentation

- [Local Cloud Setup Guide](docs/LOCAL_CLOUD_SETUP.md)
- [Architecture Documentation](docs/ARCHITECTURE.md)
- [Security Documentation](SECURITY.md)

## Learning Outcomes

This project demonstrates practical experience in:

- Cloud infrastructure design
- Infrastructure as Code
- Containerization and Docker networking
- Continuous integration
- Event-driven architecture
- Cloud SDK integration
- Infrastructure security
- Automated testing
- System monitoring and troubleshooting

## Author

**Dhanushka Chathuranga Jayasinghe**

Information Technology Student | Aspiring Cloud Engineer

GitHub: https://github.com/ChathurangaJD

---

CloudOpsHub is an educational cloud engineering and DevOps portfolio project.
