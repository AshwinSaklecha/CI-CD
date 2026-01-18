# DevOps CI/CD Demo Application

[![CI Pipeline](https://github.com/AshwinSaklecha/CI-CD/actions/workflows/ci.yml/badge.svg)](https://github.com/AshwinSaklecha/CI-CD/actions/workflows/ci.yml)
[![CD Pipeline](https://github.com/AshwinSaklecha/CI-CD/actions/workflows/cd.yml/badge.svg)](https://github.com/AshwinSaklecha/CI-CD/actions/workflows/cd.yml)

A production-grade CI/CD pipeline using GitHub Actions with security scanning, quality gates, containerization, and Kubernetes deployment.

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [CI/CD Pipeline Stages](#cicd-pipeline-stages)
- [Quick Start](#quick-start)
- [Secrets Configuration](#secrets-configuration)
- [Why Each Stage Exists](#why-each-stage-exists)

## Overview

This project implements:

- **Continuous Integration (CI)**: Automated builds, tests, and security scans
- **Continuous Deployment (CD)**: Kubernetes deployment with DAST
- **DevSecOps**: Shift-left security with SAST, SCA, and container scanning
- **Containerization**: Docker with multi-stage builds

### Application Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /` | Welcome message |
| `GET /health` | Health check for container orchestration |
| `GET /info` | Application information |
| `GET /api/greet/<name>` | Personalized greeting |
| `GET /api/calculate/add/<a>/<b>` | Add two numbers |
| `GET /api/calculate/multiply/<a>/<b>` | Multiply two numbers |

## Architecture

```
CI Pipeline:
Checkout -> Lint -> SAST -> SCA -> Tests -> Docker Build -> Trivy Scan -> Runtime Test -> Push

CD Pipeline:
Pre-Deploy Check -> K8s Deploy -> DAST -> Post-Deploy Validation
```

## CI/CD Pipeline Stages

### CI Pipeline

| Stage | Tool | Purpose |
|-------|------|---------|
| Linting | flake8, pylint | Enforce coding standards |
| SAST | Bandit | Find security vulnerabilities in source code |
| SCA | Safety, pip-audit | Identify vulnerable dependencies |
| Unit Tests | pytest | Validate business logic |
| Docker Build | Buildx | Package application into container |
| Image Scan | Trivy | Detect container vulnerabilities |
| Runtime Test | curl | Validate container starts and responds |
| Registry Push | DockerHub | Publish verified image |

### CD Pipeline

| Stage | Purpose |
|-------|---------|
| Pre-Deploy Check | Validate CI pipeline passed |
| K8s Deploy | Apply Kubernetes manifests |
| DAST | Dynamic security testing on running app |
| Post-Deploy | Final validation |

## Quick Start

### Run Locally

```bash
git clone https://github.com/AshwinSaklecha/CI-CD.git
cd CI-CD
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

### Run with Docker

```bash
docker build -t devops-cicd-demo:latest .
docker run -p 5000:5000 devops-cicd-demo:latest
curl http://localhost:5000/health
```

### Run Tests

```bash
pytest test_app.py -v --cov=app
flake8 app.py
bandit -r .
```

## Secrets Configuration

Configure these in GitHub: `Repository -> Settings -> Secrets and variables -> Actions`

| Secret Name | Purpose |
|-------------|---------|
| `DOCKERHUB_USERNAME` | Docker registry username |
| `DOCKERHUB_TOKEN` | Docker registry access token |

## Why Each Stage Exists

### Linting
- Enforces consistent coding standards
- Catches syntax errors early
- Prevents technical debt

### SAST (Bandit)
- Finds security vulnerabilities in source code
- Detects hardcoded secrets, SQL injection patterns
- Shift-left security: cheaper to fix early

### SCA (Safety, pip-audit)
- Identifies vulnerabilities in third-party dependencies
- Prevents supply chain attacks (e.g., Log4Shell)
- Required for compliance (SOC2, PCI-DSS)

### Unit Tests
- Validates business logic
- Prevents regressions
- Provides confidence for deployments

### Container Scan (Trivy)
- Scans Docker image for OS-level vulnerabilities
- Detects outdated packages in base image
- Prevents vulnerable containers from reaching production

### Runtime Test
- Validates container actually starts
- Ensures health endpoint responds
- Smoke test before deployment

### Registry Push
- Publishes verified, scanned image
- Only pushes after all checks pass
- Image tagged with git SHA for traceability

### DAST
- Tests running application for vulnerabilities
- Complements SAST by testing runtime behavior
- Detects missing security headers, injection vulnerabilities

## Project Structure

```
CI-CD/
├── .github/workflows/
│   ├── ci.yml
│   └── cd.yml
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
├── app.py
├── test_app.py
├── requirements.txt
├── requirements-prod.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

## DevSecOps Principles

1. **Shift-Left Security**: Security checks run early in the pipeline
2. **Automation**: No manual intervention for standard flows
3. **Fail-Fast**: Pipeline stops at first critical failure
4. **Immutable Artifacts**: Docker images never modified after build
5. **Traceability**: Images tagged with git commit SHA
6. **Defense in Depth**: Multiple security layers (SAST, SCA, Container Scan, DAST)

## License

Educational project for DevOps assessment.
