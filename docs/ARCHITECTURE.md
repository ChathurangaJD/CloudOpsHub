
# CloudOpsHub Architecture

## 1. Architecture Overview

CloudOpsHub demonstrates Cloud Engineering, DevOps,
Infrastructure as Code, and DevSecOps practices.

The architecture consists of two stages:

- Implemented local and CI infrastructure
- Planned AWS development infrastructure

## 2. Current Implemented Architecture

```mermaid
flowchart TD
    A[Developer - Kali Linux WSL] --> B[GitHub Repository]
    B --> C[Application CI]
    B --> D[Infrastructure CI]

    C --> E[Pytest]
    E --> F[Docker Build]
    F --> G[Health Check]
    G --> H[GitHub Container Registry]

    D --> I[Terraform Validation]
    I --> J[Mock Infrastructure Tests]
    J --> K[Checkov Security Scan]

    H --> L[Local Docker Runtime]
    L --> M[CloudOpsHub Dashboard]
```

## 3. Planned AWS Architecture

```mermaid
flowchart TD
    U[Trusted Client] -->|HTTP Port 5000| IGW

    GHCR[GitHub Container Registry]

    subgraph AWS["AWS Region - ap-south-1"]
        IGW[Internet Gateway]

        subgraph VPC["VPC - 10.0.0.0/16"]
            RT[Public Route Table]

            subgraph AZ1["Availability Zone A"]
                subgraph S1["Public Subnet - 10.0.1.0/24"]
                    SG[Application Security Group]
                    EC2[EC2 - t3.micro]
                    Docker[Docker Container]
                    APP[Flask and Gunicorn]
                    EBS[Encrypted EBS Volume]

                    SG --> EC2
                    EC2 --> Docker
                    Docker --> APP
                    EC2 --- EBS
                end
            end

            subgraph AZ2["Availability Zone B"]
                S2[Public Subnet - 10.0.2.0/24]
            end

            RT --> SG
            RT --- S2
        end

        IAM[IAM Instance Profile] --- EC2
        IGW --- RT
    end

    EC2 -->|HTTPS Image Pull| GHCR
```

This AWS architecture is defined using Terraform.
It has not yet been deployed or tested on AWS.

## 4. Infrastructure Components

| Component | Configuration |
|---|---|
| AWS Region | ap-south-1 |
| VPC | 10.0.0.0/16 |
| Public Subnet A | 10.0.1.0/24 |
| Public Subnet B | 10.0.2.0/24 |
| EC2 Instance | t3.micro |
| Operating System | Amazon Linux 2023 |
| Root Storage | 8 GB encrypted gp3 |
| Application Port | TCP 5000 |
| Outbound Access | HTTPS TCP 443 |
| Container Registry | GHCR |
| Infrastructure Management | Terraform |

## 5. Application Architecture

```mermaid
flowchart LR
    A[Web Browser] --> B[Gunicorn]
    B --> C[Flask Application]
    C --> D[REST API]
    D --> E[psutil]
    E --> F[Runtime System Metrics]
    C --> G[HTML CSS JavaScript]
```

## 6. Security Architecture

- Restricted inbound IPv4 access
- HTTPS-only outbound security group rules
- No inbound SSH or RDP rules
- Encrypted EBS root volume
- IMDSv2 enforcement
- Restricted default VPC security group
- IAM instance profile without additional permissions
- Non-root container execution
- Automated Checkov scanning

See SECURITY.md for remaining security limitations.

## 7. Availability and Scalability

The current Terraform configuration defines two public
subnets across separate availability zones.

Only one EC2 instance is configured.

The architecture does not currently provide automatic
failover, load balancing, or high availability.

## 8. Future Production Architecture

Planned improvements include:

- Application Load Balancer
- Private application subnets
- Auto Scaling Group
- HTTPS and TLS certificates
- Application authentication
- CloudWatch monitoring
- VPC Flow Logs
- Immutable container image references
- Automated deployment pipeline

These improvements require additional implementation,
security review, and AWS budget approval.

## 9. Architecture Design Decisions

| Decision | Reason |
|---|---|
| Docker | Portable application runtime |
| Gunicorn | Production-oriented WSGI server |
| Terraform | Repeatable infrastructure configuration |
| GitHub Actions | Automated CI validation |
| GHCR | Centralized container image distribution |
| Checkov | Infrastructure security analysis |
| Mock providers | Testing without AWS provisioning |
| Single EC2 instance | Budget-conscious development |

## 10. Deployment Status

Local application: Implemented and tested.

CI pipelines: Implemented and tested.

AWS infrastructure: Configured and validated.

AWS deployment: Pending budget approval.

Production readiness: Not yet achieved.
