
# CloudOpsHub

## Cloud Infrastructure Monitoring & DevSecOps Platform

![Application CI](https://github.com/ChathurangaJD/CloudOpsHub/actions/workflows/ci.yml/badge.svg)
![Terraform CI](https://github.com/ChathurangaJD/CloudOpsHub/actions/workflows/terraform.yml/badge.svg)

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Docker](https://img.shields.io/badge/Docker-Containerized-blue)
![Terraform](https://img.shields.io/badge/Terraform-IaC-purple)
![AWS](https://img.shields.io/badge/AWS-Infrastructure-orange)
![Checkov](https://img.shields.io/badge/Checkov-DevSecOps-green)

## Project Overview

CloudOpsHub is a containerized infrastructure monitoring
application designed to demonstrate practical Cloud Engineering,
DevOps, Infrastructure as Code, and DevSecOps skills.

The platform provides system resource monitoring, automated
application testing, container image publishing, AWS infrastructure
configuration, and automated infrastructure security scanning.

## Application Screenshot

![CloudOpsHub Dashboard](docs/images/dashboard.png)

The CloudOpsHub dashboard displays real-time CPU,
memory, disk usage, uptime, and system information
from the local containerized runtime environment.

## Key Features

- CPU, memory, disk, and uptime monitoring
- System information dashboard
- REST API endpoints
- Docker containerization
- Gunicorn WSGI server
- Docker Compose orchestration
- Automated application health checks
- GitHub Actions CI pipelines
- GitHub Container Registry integration
- AWS infrastructure configuration using Terraform
- Automated infrastructure testing using mock providers
- Checkov infrastructure security scanning

## Technology Stack

| Category | Technologies |
|---|---|
| Operating Environment | Kali Linux, WSL 2 |
| Backend | Python, Flask, psutil |
| Frontend | HTML, CSS, JavaScript |
| Application Server | Gunicorn |
| Containerization | Docker, Docker Compose |
| Version Control | Git, GitHub |
| CI Automation | GitHub Actions |
| Container Registry | GHCR |
| Infrastructure as Code | Terraform |
| Cloud Platform | AWS (planned deployment) |
| Application Testing | Pytest |
| Infrastructure Testing | Terraform Test |
| Security Scanning | Checkov |

## Architecture

```mermaid
flowchart TD
    A[Developer - Linux WSL] --> B[GitHub Repository]

    B --> C[Application CI]
    B --> D[Infrastructure CI]

    C --> E[Pytest]
    E --> F[Docker Build]
    F --> G[Health Check]
    G --> H[GitHub Container Registry]

    D --> I[Terraform Validation]
    I --> J[Mock Infrastructure Tests]
    J --> K[Checkov Security Scan]

    H -. Planned Deployment .-> L[AWS EC2]
    K -. Validated Configuration .-> L

    L --> M[Docker Container]
    M --> N[CloudOpsHub Dashboard]
```

For detailed infrastructure diagrams and design decisions,
see the [Architecture Documentation](docs/ARCHITECTURE.md).

## Project Structure

```text
CloudOpsHub/
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── terraform.yml
├── static/
│   ├── css/
│   └── js/
├── templates/
│   └── index.html
├── tests/
│   └── test_app.py
├── terraform/
│   ├── tests/
│   │   └── infrastructure.tftest.hcl
│   ├── providers.tf
│   ├── variables.tf
│   ├── main.tf
│   ├── security.tf
│   ├── ec2.tf
│   ├── iam.tf
│   ├── outputs.tf
│   ├── user_data.sh
│   └── .terraform.lock.hcl
├── app.py
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── requirements-dev.txt
├── .dockerignore
├── .gitignore
├── SECURITY.md
└── README.md
```

## Getting Started

### Prerequisites

- Git
- Docker
- Docker Compose

### Clone the Repository

```bash
git clone https://github.com/ChathurangaJD/CloudOpsHub.git
cd CloudOpsHub
```

### Run with Docker Compose

```bash
docker compose up -d --build
```

Open the application:

http://localhost:5000

### Run from GitHub Container Registry

```bash
docker pull ghcr.io/chathurangajd/cloudopshub:latest

docker run -d \
  --name cloudopshub-registry \
  -p 127.0.0.1:5001:5000 \
  ghcr.io/chathurangajd/cloudopshub:latest
```

Open the application:

http://localhost:5001

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Monitoring dashboard |
| GET | /health | Application health status |
| GET | /api/system | System information |
| GET | /api/metrics | Resource utilization metrics |

Metrics reflect the runtime environment visible to psutil
and are not necessarily isolated container-level metrics.

## Automated Testing

### Application Tests

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest -v
```

Verified result: 5 tests passed.

### Infrastructure Tests

```bash
cd terraform
terraform init
terraform validate
terraform test
```

Verified result: 3 tests passed.

Infrastructure tests use mock providers and do not
provision real AWS resources.

## AWS Infrastructure

Terraform configurations include:

- Virtual Private Cloud (VPC)
- Two public subnets across availability zones
- Internet Gateway
- Route Table
- Restricted Security Groups
- EC2 instance
- IAM Role and Instance Profile
- Encrypted EBS storage
- Automated Docker deployment using EC2 user data

AWS infrastructure is configured and validated,
but has not yet been deployed.

## CI and DevSecOps Pipelines

### Application Pipeline

1. Checkout source code
2. Install Python dependencies
3. Run automated application tests
4. Build Docker image
5. Verify application health
6. Publish image to GHCR

### Infrastructure Pipeline

1. Check Terraform formatting
2. Initialize Terraform providers
3. Validate infrastructure configuration
4. Check bootstrap script syntax
5. Execute mock infrastructure tests
6. Run Checkov security scanning

## Security Improvements

The initial Checkov scan identified seven failed checks.

| Metric | Result |
|---|---|
| Initial failed checks | 7 |
| Current failed checks | 3 |
| Resolved findings | 4 |
| Reduction in failed checks | 57.1% |

Implemented security controls include:

- Non-root container execution
- EBS encryption
- IMDSv2 enforcement
- Restricted inbound traffic
- HTTPS-only outbound security group rules
- Restricted default VPC security group
- Least-privilege IAM configuration
- Automated security scanning

See [SECURITY.md](SECURITY.md) for known limitations
and future remediation plans.

Checkov currently operates in reporting mode.
A successful workflow does not imply that every
security check has passed.

## Project Status

- [x] Application development
- [x] Docker containerization
- [x] Docker Compose configuration
- [x] Automated application testing
- [x] GitHub Actions CI
- [x] GHCR image publishing
- [x] Terraform AWS configuration
- [x] Infrastructure validation
- [x] Automated infrastructure testing
- [x] DevSecOps security scanning
- [x] Initial security remediation
- [ ] AWS deployment
- [ ] Private application infrastructure
- [ ] Application Load Balancer
- [ ] HTTPS and authentication
- [ ] CloudWatch detailed monitoring
- [ ] VPC Flow Logs
- [ ] High availability

## Cost Management

The project follows a budget-conscious development approach.

All current application testing and infrastructure validation
have been performed without provisioning AWS resources.

AWS deployment is pending cost and budget approval.

## Learning Outcomes

- Linux system administration
- Git-based development workflows
- Containerized application deployment
- Continuous integration automation
- Container registry management
- AWS networking fundamentals
- Infrastructure as Code
- Automated infrastructure testing
- Cloud security and DevSecOps
- Infrastructure cost awareness

## Author

Dhanushka Chathuranga

Aspiring Cloud Engineer | IT Undergraduate

GitHub: https://github.com/ChathurangaJD
