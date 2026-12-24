# duramfg

## Problem

Cross-operational manufacturing workflows (v0.3.0) need repeatable BOM scoring, JSON Schema-validated Digital Product Passports (DPPs), and Statistical Process Control (SPC) checks before release while explicitly rejecting out-of-scope sectors.

## Architecture

- `src/duramfg/` - Models, boundaries, adapters, validation, scoring, DPP generation, SPC telemetry (`telemetry.py`), CLI, FastAPI service (`422` error handling), and Streamlit dashboard.
- `schemas/`, `config/`, and `data/` - JSON Schema contracts, scoring weights, and sample manufacturing fixtures.
- `tests/` - `pytest` suites covering schema validation, boundaries, and SPC gates.
- `.github/workflows/ci.yml`, `Makefile`, `docker-compose.yml` - CI pipeline, packaging, and container orchestration.

## Verified Run Command

```bash
pytest -v
# Sample input: fixtures under schemas/ and data/ (verify exact sample file in repo)
# Expected output: exit 0 with schema, boundary, and SPC telemetry checks passing
```

## Known Limitations

- Scoring weights are illustrative engineering heuristics, not an ISO 14040/14044 certified LCA or regulatory ruling.
- Out-of-scope sectors (`pharmaceuticals`, `perishables_food`, `semiconductors`, `software`, `bulk_chemicals`) are explicitly rejected; live MES/ERP connectors are not wired.
- CI status: confirm `.github/workflows/ci.yml` passes on `main`.
