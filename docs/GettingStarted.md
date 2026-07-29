# Getting Started Guide: Carbon Usage Analyzer

Welcome to **Carbon Usage Analyzer**. This guide provides step-by-step instructions for installation, Python setup, and running tests.

## Prerequisites

- Python `>= 3.9.0`
- OpenTofu `>= 1.6.0` or Terraform `>= 1.6.0`
- Kubernetes `kubectl` CLI

## Local Installation

```bash
# Clone the repository
git clone https://github.com/Devopstrio/carbon-usage-analyzer.git
cd carbon-usage-analyzer

# Install package in editable mode
pip install -e .[dev]

# Run automated test suite
pytest -v tests/
```
