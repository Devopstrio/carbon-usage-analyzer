# Frequently Asked Questions (FAQ)

### Q1: What is the difference between Scope 1, Scope 2, and Scope 3 carbon emissions?
- **Scope 1**: Direct emissions from on-site fuel combustion (e.g. backup diesel generators).
- **Scope 2**: Indirect emissions from purchased grid electricity powering datacenters.
- **Scope 3**: Indirect value chain emissions from server hardware manufacturing and infrastructure lifecycles.

### Q2: How does green region recommendation work?
When a workload exceeds configured CO2e limits, the policy engine recommends routing workloads to low-carbon grid regions such as `us-west-2` (92% renewable power grid).

### Q3: How do I run the Pytest suite?
Run `pytest -v tests/` in the root directory to execute all unit, integration, and API tests.
