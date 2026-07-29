from pydantic import BaseModel
from typing import Dict

class RegionEmissionsFactor(BaseModel):
    region: str
    pue: float
    grid_carbon_intensity_g_kwh: float
    renewable_percentage: float

class PUEGridCollector:
    def __init__(self):
        # Default regional grid emission factors (g CO2e / kWh) & PUE benchmarks
        self._regional_benchmarks: Dict[str, RegionEmissionsFactor] = {
            "us-east-1": RegionEmissionsFactor(region="us-east-1", pue=1.18, grid_carbon_intensity_g_kwh=370.0, renewable_percentage=42.0),
            "eu-west-1": RegionEmissionsFactor(region="eu-west-1", pue=1.12, grid_carbon_intensity_g_kwh=210.0, renewable_percentage=85.0),
            "us-west-2": RegionEmissionsFactor(region="us-west-2", pue=1.10, grid_carbon_intensity_g_kwh=120.0, renewable_percentage=92.0),
            "ap-south-1": RegionEmissionsFactor(region="ap-south-1", pue=1.25, grid_carbon_intensity_g_kwh=680.0, renewable_percentage=22.0),
        }

    def get_region_benchmarks(self, region_name: str) -> RegionEmissionsFactor:
        return self._regional_benchmarks.get(
            region_name,
            RegionEmissionsFactor(
                region=region_name,
                pue=1.15,
                grid_carbon_intensity_g_kwh=385.0,
                renewable_percentage=50.0
            )
        )
