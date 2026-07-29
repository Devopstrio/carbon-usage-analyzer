# Python SDK Implementation Guide

This guide details how to integrate and use the `carbon-usage-analyzer` Python SDK.

## Calculating Carbon Footprint

```python
from carbon_analyzer import (
    CarbonFootprintCalculator,
    ResourceEnergyMetrics,
    PUEGridCollector,
    SustainabilityPolicyEngine
)

# 1. Initialize PUE and Footprint Calculator
pue_collector = PUEGridCollector()
calc = CarbonFootprintCalculator(default_pue=1.15)

# 2. Define Workload Energy Metrics
metrics = ResourceEnergyMetrics(
    resource_id="gpu-node-us-east-1a",
    provider="AWS",
    region="us-east-1",
    avg_power_watts=450.0,
    operating_hours=720.0
)

# 3. Fetch regional grid carbon intensity
benchmarks = pue_collector.get_region_benchmarks("us-east-1")
report = calc.calculate_emissions(metrics, grid_carbon_intensity_g_kwh=benchmarks.grid_carbon_intensity_g_kwh)

print(f"Total CO2e: {report.total_co2_kg} kg")
print(f"Scope 1: {report.scope1_co2_kg} kg | Scope 2: {report.scope2_co2_kg} kg | Scope 3: {report.scope3_co2_kg} kg")

# 4. Policy Compliance Check
policy_engine = SustainabilityPolicyEngine(default_max_carbon_kg=50.0)
compliance = policy_engine.evaluate_compliance(report)

if not compliance.is_policy_compliant:
    print(f"Warning: {compliance.warning_message}")
    print(f"Recommended Green Region: {compliance.recommended_green_region}")
```
