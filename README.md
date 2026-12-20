# DuraMfg

An all-in-one, cross-operational toolkit for evaluating durable, high-quality, and sustainable manufacturing through BOM scoring, JSON Schema-validated Digital Product Passports (DPPs), Statistical Process Control (SPC) QA telemetry, a CLI, a FastAPI service, and a Streamlit dashboard.

## Scope & Methodology Caveat

Scoring weights and thresholds are illustrative engineering heuristics, not an ISO 14040/14044 certified LCA or regulatory compliance determination. Three hard boundaries are enforced: domain policies, granularity checks, and telemetry gating.

## Quick Start

1. Install in editable mode: `pip install -e ".[dev]"`
2. Run tests: `pytest -v`
3. Score BOM: `duramfg score data/sample_bom_durable.json`
4. Generate DPP: `duramfg dpp data/sample_bom_durable.json --out dpp.json`
5. Run telemetry: `duramfg telemetry data/qa_telemetry.csv`
6. Start API: `uvicorn duramfg.api:app --reload`

## License

Released under the MIT License (LICENSE).
