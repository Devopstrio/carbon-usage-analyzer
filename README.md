<div align="center">

<img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" height="90" alt="Devopstrio Logo" />

# carbon-usage-analyzer

### Enterprise Multi-Cloud Scope 1/2/3 Carbon Emissions & Sustainability Telemetry Accelerator

[![Build Status](https://img.shields.io/badge/Build-Passing-10B981?style=flat-square)](https://devopstrio.co.uk)
[![Python Version](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg?style=flat-square)](https://python.org)
[![ESG Carbon Telemetry](https://img.shields.io/badge/ESG-Scope_1%2F2%2F3-10B981?style=flat-square)](https://devopstrio.co.uk)
[![Terraform](https://img.shields.io/badge/IaC-OpenTofu_1.8.5-FF5733?style=flat-square)](https://opentofu.org)

</div>

---

## Overview

The **Carbon Usage Analyzer** accelerator provides an enterprise Python SDK and cloud platform infrastructure for real-time multi-cloud carbon footprint calculations, Scope 1/2/3 CO2e emissions telemetry, and green region workload auto-routing.

## Executive Summary

As enterprise organizations commit to Net-Zero sustainability targets and ESG regulatory compliance across AWS, Azure, and GCP, tracking cloud infrastructure carbon intensity and Power Usage Effectiveness (PUE) becomes vital.

This repository delivers an end-to-end Python 3.9+ SDK (`src/carbon_analyzer`), OpenTofu IaC modules (`terraform/`), and Kubernetes deployment overlays (`deployment/kubernetes/`) engineered to enterprise standards comparable to reference architectures maintained by Microsoft Azure, AWS Samples, and HashiCorp.

## Architecture

![Architecture Diagram](images/architecture.png)

### High-Level Execution Sequence

```mermaid
graph TD
    Telemetry["Workload Telemetry Collector"] --> Router["API Gateway / Router"]
    Router --> Calculator["Carbon Footprint Calculator"]
    Calculator --> PUECollector["PUE & Grid Intensity Collector"]
    PUECollector --> PolicyEngine["Sustainability Policy Engine"]
    PolicyEngine --> Dashboard["FinOps Green Governance Dashboard"]
```

## Core Capabilities

- **Scope 1/2/3 Carbon Calculator**: Accurately measures direct generator (Scope 1), grid electricity (Scope 2), and server manufacturing embodied carbon (Scope 3) emissions.
- **Regional PUE & Grid Collector**: Ingests Power Usage Effectiveness (PUE) benchmarks and regional grid carbon intensity factors (gCO2eq/kWh).
- **Sustainability Policy Engine**: Enforces carbon cap policies and recommends automated workload routing to low-carbon grid regions (e.g. `us-west-2`).
- **Multi-Cloud IaC Automation**: OpenTofu and Terraform modules for VPC, IAM, ECS, and CloudWatch sustainability metric alarms.
- **Kubernetes Production Overlays**: Kustomize environment overlays (`dev`, `test`, `prod`) for declarative GitOps deployment.

## Repository Structure

```
carbon-usage-analyzer/
├── .github/              # CI/CD workflows, issue & PR templates, CODEOWNERS
├── architecture/         # Mermaid sequence flow diagrams
├── deployment/           # Kubernetes manifests & Kustomize environment overlays
├── docs/                 # Enterprise architectural, deployment, & operational guides
├── examples/             # Real-world request/response JSON payloads
├── images/               # High-resolution architecture & workflow diagrams
├── src/carbon_analyzer/  # Python SDK (core, metrics, governance)
├── terraform/            # Multi-cloud OpenTofu / Terraform IaC modules
├── tests/                # Unit, integration, and API test suites
├── Dockerfile            # Container build specification
├── docker-compose.yml    # Multi-container local orchestration
├── pyproject.toml        # PEP 621 package configuration
└── README.md             # Accelerator documentation manual
```

## Technology Stack

- **Core SDK**: Python 3.9+, Pydantic v2, FastAPI
- **Infrastructure as Code**: OpenTofu 1.8.5 / Terraform 1.6+
- **Container Orchestration**: Docker, Docker Compose, Kubernetes 1.28+
- **Testing & Quality**: Pytest, GitHub Actions CI

## Quick Start

```bash
# Clone repository
git clone https://github.com/Devopstrio/carbon-usage-analyzer.git
cd carbon-usage-analyzer

# Install package locally
pip install -e .[dev]

# Run automated test suite
pytest -v tests/
```

## Docker

```bash
# Build and run carbon analyzer container
docker build -t devopstrio/carbon-usage-analyzer:latest .
docker-compose up --build -d
```

## Terraform

```bash
cd terraform
tofu init
tofu plan
tofu apply -auto-approve
```

## Kubernetes

```bash
# Apply production overlay via Kustomize
kubectl apply -k deployment/kubernetes/overlays/prod/
```

## Documentation

- [`docs/Architecture.md`](docs/Architecture.md) &mdash; Detailed architectural design specifications
- [`docs/GettingStarted.md`](docs/GettingStarted.md) &mdash; Local setup and installation manual
- [`docs/ImplementationGuide.md`](docs/ImplementationGuide.md) &mdash; Custom Python SDK integration guide
- [`docs/DeploymentGuide.md`](docs/DeploymentGuide.md) &mdash; Multi-cloud Kubernetes & Terraform deployment
- [`docs/RepositoryGuide.md`](docs/RepositoryGuide.md) &mdash; Repository layout and module guide
- [`docs/Roadmap.md`](docs/Roadmap.md) &mdash; Future feature roadmap
- [`docs/FAQ.md`](docs/FAQ.md) &mdash; Frequently asked questions

## Examples

- [`examples/carbon-footprint-analysis/`](examples/carbon-footprint-analysis/) &mdash; Scope 1, 2, 3 carbon footprint payload
- [`examples/green-region-routing/`](examples/green-region-routing/) &mdash; Low-carbon grid region routing payload
- [`examples/carbon-cap-policy/`](examples/carbon-cap-policy/) &mdash; Sustainability policy compliance payload

## Testing

```bash
# Execute unit, integration, and API test suites
pytest -v tests/
```

## Security

Refer to [`SECURITY.md`](SECURITY.md) for reporting security vulnerabilities and vulnerability handling protocols.

## Observability

The platform exports structured CloudWatch log groups (`/aws/sustainability/carbon-usage-analyzer`) and metric alarms for real-time carbon emissions monitoring.

## Multi-Cloud Strategy

Infrastructure blueprints support AWS ECS/VPC deployment with modular extensions for Azure Sustainability Manager and Google Cloud Run environments.

## Roadmap

See [`docs/Roadmap.md`](docs/Roadmap.md) for upcoming milestones including live AWS Customer Carbon Footprint Tool adapters and real-time grid intensity API integrations.

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) for contribution guidelines and community standards.

<div align="center">

<sub>&copy; 2026 Devopstrio &mdash; Engineering Uninterrupted Global Workforce Productivity.</sub>

</div>
