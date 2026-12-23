# DuraMfg

DuraMfg (`v0.3.0`) is a cross-operational manufacturing toolkit for BOM scoring, JSON Schema-validated Digital Product Passports (DPPs), Statistical Process Control (SPC) QA telemetry, a CLI, a FastAPI service, and a Streamlit dashboard.

## Overview & Contents

- **Core & Boundaries (`src/duramfg/models.py`, `boundaries.py`, `adapters.py`, `validation.py`)**: Composite IDs, capability metadata, Draft 2020-12 schema validation, and domain/granularity/telemetry guards.
- **Scoring & DPPs (`src/duramfg/scoring.py`, `dpp.py`, `config/`)**: Config-driven durability, repairability, and sustainability scoring plus DPP generation.
- **Telemetry & SPC (`src/duramfg/telemetry.py`)**: Domain-gated CSV ingestion with static limits and rolling z-score drift checks.
- **Interfaces (`src/duramfg/cli.py`, `api.py`, `dashboard.py`)**: CLI commands, FastAPI endpoints with `422` error handling, and a Streamlit review UI.
- **Fixtures & Tests (`schemas/`, `data/`, `tests/`)**: BOM/DPP schemas, sample fixtures, and `pytest` suites.
- **Operations & License (`pyproject.toml`, `Makefile`, `Dockerfile`, `docker-compose.yml`, `.github/workflows/ci.yml`, `LICENSE`)**: Packaging, CI, container orchestration, and MIT licensing.

## Scope & Methodology Caveat

Scoring weights and thresholds are illustrative engineering heuristics, not an ISO 14040/14044 certified LCA or regulatory compliance ruling. Out-of-scope sectors (`pharmaceuticals`, `perishables_food`, `semiconductors`, `software`, `bulk_chemicals`) are explicitly rejected.

## Quick Start

1. Install in editable mode: `pip install -e ".[dev]"`
2. Run tests: `pytest -v`
3. Build Desktop bundle: `make bundle`

## License

Released under the MIT License (LICENSE).

## Architecture Flowchart

```mermaid
flowchart TD
    subgraph Sources["Data & Shop-Floor Sources"]
        ERP["ERP / Work Orders"]
        PLC["Sensors / Telemetry"]
        QA["Inspection & Test Logs"]
    end
    subgraph Ingest["Ingestion & Validation"]
        NORM["Schema Normalizer"]
        RULES["Constraint & Tolerance Checks"]
    end
    subgraph Core["DuraMfg Core Engine"]
        SCHED["Scheduling & Routing"]
        MONITOR["Anomaly & Drift Detection"]
        AUDIT["Traceability & Audit Log"]
    end
    subgraph Consumers["Outputs & Actions"]
        UI["Ops Dashboard / Alerts"]
        API["REST / Webhook Integrations"]
        CI["pytest & Evaluations"]
    end
    ERP --> NORM
    PLC --> NORM
    QA --> NORM
    NORM --> RULES
    RULES --> SCHED
    RULES --> MONITOR
    SCHED --> AUDIT
    MONITOR --> AUDIT
    AUDIT --> UI
    AUDIT --> API
    AUDIT --> CI
```
