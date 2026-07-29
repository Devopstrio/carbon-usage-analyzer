from pydantic import BaseModel, Field
from typing import Literal

class ResourceEnergyMetrics(BaseModel):
    resource_id: str = Field(..., description="Cloud compute instance or container ID")
    provider: Literal["AWS", "Azure", "GCP"] = Field(..., description="Cloud provider identifier")
    region: str = Field(..., description="Cloud datacenter region name")
    avg_power_watts: float = Field(..., description="Average power draw in Watts")
    operating_hours: float = Field(..., description="Duration of workload run in hours")

class CarbonFootprintReport(BaseModel):
    resource_id: str
    energy_kwh: float
    scope1_co2_kg: float
    scope2_co2_kg: float
    scope3_co2_kg: float
    total_co2_kg: float

class CarbonFootprintCalculator:
    def __init__(self, default_pue: float = 1.15):
        self.default_pue = default_pue

    def calculate_emissions(
        self,
        metrics: ResourceEnergyMetrics,
        grid_carbon_intensity_g_kwh: float = 385.0
    ) -> CarbonFootprintReport:
        """
        Calculates Scope 1, 2, and 3 carbon emissions (kg CO2e) for a cloud workload.
        """
        if metrics.avg_power_watts <= 0 or metrics.operating_hours <= 0:
            raise ValueError("Power draw and operating hours must be greater than zero.")

        raw_kwh = (metrics.avg_power_watts * metrics.operating_hours) / 1000.0
        total_energy_kwh = raw_kwh * self.default_pue

        # Scope 1 (Direct backup generator emissions): ~2% factor
        scope1_kg = (total_energy_kwh * 0.02 * grid_carbon_intensity_g_kwh) / 1000.0
        # Scope 2 (Indirect grid electricity emissions): ~88% factor
        scope2_kg = (total_energy_kwh * 0.88 * grid_carbon_intensity_g_kwh) / 1000.0
        # Scope 3 (Supply chain & server manufacturing embodied carbon): ~10% factor
        scope3_kg = (total_energy_kwh * 0.10 * grid_carbon_intensity_g_kwh) / 1000.0

        total_kg = scope1_kg + scope2_kg + scope3_kg

        return CarbonFootprintReport(
            resource_id=metrics.resource_id,
            energy_kwh=round(total_energy_kwh, 4),
            scope1_co2_kg=round(scope1_kg, 4),
            scope2_co2_kg=round(scope2_kg, 4),
            scope3_co2_kg=round(scope3_kg, 4),
            total_co2_kg=round(total_kg, 4)
        )
