from pydantic import BaseModel
from typing import Optional
from ..core.footprint_calculator import CarbonFootprintReport

class CarbonPolicyEvaluation(BaseModel):
    resource_id: str
    is_policy_compliant: bool
    policy_limit_co2_kg: float
    actual_co2_kg: float
    recommended_green_region: Optional[str] = None
    warning_message: Optional[str] = None

class SustainabilityPolicyEngine:
    def __init__(self, default_max_carbon_kg: float = 100.0):
        self.default_max_carbon_kg = default_max_carbon_kg

    def evaluate_compliance(
        self,
        report: CarbonFootprintReport,
        max_allowed_kg: Optional[float] = None
    ) -> CarbonPolicyEvaluation:
        limit = max_allowed_kg if max_allowed_kg is not None else self.default_max_carbon_kg
        is_compliant = report.total_co2_kg <= limit

        green_region = None
        warning = None

        if not is_compliant:
            green_region = "us-west-2"  # Low carbon grid region
            warning = f"Workload {report.resource_id} exceeded carbon threshold ({report.total_co2_kg} kg > {limit} kg limit)."

        return CarbonPolicyEvaluation(
            resource_id=report.resource_id,
            is_policy_compliant=is_compliant,
            policy_limit_co2_kg=limit,
            actual_co2_kg=report.total_co2_kg,
            recommended_green_region=green_region,
            warning_message=warning
        )
