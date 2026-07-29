from src.carbon_analyzer.core.footprint_calculator import CarbonFootprintReport
from src.carbon_analyzer.governance.sustainability_policy import SustainabilityPolicyEngine

def test_policy_compliance_passed():
    engine = SustainabilityPolicyEngine(default_max_carbon_kg=50.0)
    report = CarbonFootprintReport(
        resource_id="container-green-01",
        energy_kwh=50.0,
        scope1_co2_kg=0.2,
        scope2_co2_kg=8.8,
        scope3_co2_kg=1.0,
        total_co2_kg=10.0
    )

    eval_result = engine.evaluate_compliance(report)
    assert eval_result.is_policy_compliant is True
    assert eval_result.recommended_green_region is None

def test_policy_compliance_exceeded():
    engine = SustainabilityPolicyEngine(default_max_carbon_kg=5.0)
    report = CarbonFootprintReport(
        resource_id="heavy-gpu-node-99",
        energy_kwh=500.0,
        scope1_co2_kg=2.0,
        scope2_co2_kg=88.0,
        scope3_co2_kg=10.0,
        total_co2_kg=100.0
    )

    eval_result = engine.evaluate_compliance(report)
    assert eval_result.is_policy_compliant is False
    assert eval_result.recommended_green_region == "us-west-2"
    assert "exceeded carbon threshold" in eval_result.warning_message
