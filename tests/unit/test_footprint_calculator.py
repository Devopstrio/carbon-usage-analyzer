import pytest
from src.carbon_analyzer.core.footprint_calculator import (
    CarbonFootprintCalculator,
    ResourceEnergyMetrics,
)

def test_calculate_emissions_success():
    calc = CarbonFootprintCalculator(default_pue=1.15)
    metrics = ResourceEnergyMetrics(
        resource_id="srv-us-east-1a",
        provider="AWS",
        region="us-east-1",
        avg_power_watts=450.0,
        operating_hours=720.0
    )

    report = calc.calculate_emissions(metrics, grid_carbon_intensity_g_kwh=370.0)

    assert report.resource_id == "srv-us-east-1a"
    assert report.energy_kwh > 0
    assert report.total_co2_kg > 0
    assert report.scope1_co2_kg + report.scope2_co2_kg + report.scope3_co2_kg == pytest.approx(report.total_co2_kg, abs=0.01)

def test_calculate_emissions_invalid_input():
    calc = CarbonFootprintCalculator()
    metrics = ResourceEnergyMetrics(
        resource_id="srv-invalid",
        provider="AWS",
        region="us-east-1",
        avg_power_watts=0.0,
        operating_hours=10.0
    )

    with pytest.raises(ValueError, match="Power draw and operating hours must be greater than zero"):
        calc.calculate_emissions(metrics)
