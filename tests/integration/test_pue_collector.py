from src.carbon_analyzer.metrics.pue_collector import PUEGridCollector

def test_pue_collector_known_region():
    collector = PUEGridCollector()
    bench = collector.get_region_benchmarks("us-west-2")

    assert bench.region == "us-west-2"
    assert bench.pue == 1.10
    assert bench.grid_carbon_intensity_g_kwh == 120.0
    assert bench.renewable_percentage == 92.0

def test_pue_collector_fallback_region():
    collector = PUEGridCollector()
    bench = collector.get_region_benchmarks("unknown-region-99")

    assert bench.region == "unknown-region-99"
    assert bench.pue == 1.15
