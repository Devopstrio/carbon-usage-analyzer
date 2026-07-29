# Carbon Usage Analyzer Architecture

This document specifies the technical architecture and component design of the Carbon Usage Analyzer SDK.

![Architecture Diagram](../images/architecture.png)

## Core Architectural Layers

```mermaid
graph TD
    Telemetry[Workload Telemetry Collector] --> Router[API Gateway / Router]
    Router --> Calculator[Carbon Footprint Calculator]
    Calculator --> PUECollector[PUE & Grid Intensity Collector]
    PUECollector --> PolicyEngine[Sustainability Policy Engine]
    PolicyEngine --> Dashboard[FinOps Green Governance Dashboard]
```

### 1. Workload Energy Ingestion
`ResourceEnergyMetrics` ingests average power draw in Watts, operating duration hours, and datacenter region definitions across AWS, Azure, and GCP workloads.

### 2. Scope 1/2/3 Footprint Calculator
`CarbonFootprintCalculator` computes total energy consumption (kWh) with regional Power Usage Effectiveness (PUE) adjustments and computes:
- **Scope 1 (Direct)**: On-site backup power generator emissions (~2%).
- **Scope 2 (Indirect)**: Regional grid electricity consumption emissions (~88%).
- **Scope 3 (Embodied)**: Server manufacturing and supply chain carbon lifecycle (~10%).

### 3. Sustainability Policy Engine
`SustainabilityPolicyEngine` evaluates workload emissions against carbon cap policies and automatically recommends green cloud region routing (e.g. `us-west-2` with 92% renewable grid power).
