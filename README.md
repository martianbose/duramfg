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
    subgraph Inputs["Inputs & Config"]
        CFG["config/domain_policies.json & scoring_config.json"]
        SCH["schemas/bom.schema.json & dpp.schema.json"]
        BOM["data/sample_bom_durable.json & sample_bom_legacy.json"]
        QA["data/qa_telemetry.csv"]
    end

    subgraph Foundation["Foundation & Validation"]
        BOUND["boundaries.py"]
        MODELS["models.py"]
        VAL["validation.py"]
    end

    subgraph Domain["Domain Logic"]
        ADAPT["adapters.py"]
        TELEM["telemetry.py"]
        SCORE["scoring.py"]
        DPP["dpp.py"]
    end

    subgraph Surfaces["Entrypoints & Runtime"]
        CLI["cli.py"]
        API["api.py"]
        DASH["dashboard.py"]
        COMPOSE["docker-compose.yml & Makefile"]
    end

    TESTS["tests/test_all.py"]

    SCH --> VAL
    CFG --> SCORE
    BOM --> ADAPT
    QA --> TELEM

    BOUND --> ADAPT
    BOUND --> TELEM
    BOUND --> DPP
    MODELS --> SCORE
    MODELS --> DPP
    SCORE --> DPP

    MODELS --> CLI
    SCORE --> CLI
    TELEM --> CLI
    DPP --> CLI

    MODELS --> API
    VAL --> API
    SCORE --> API
    TELEM --> API
    DPP --> API

    MODELS --> DASH
    SCORE --> DASH
    TELEM --> DASH
    DPP --> DASH

    COMPOSE --> API
    COMPOSE --> DASH

    BOUND --> TESTS
    MODELS --> TESTS
    VAL --> TESTS
    ADAPT --> TESTS
    TELEM --> TESTS
    SCORE --> TESTS
    DPP --> TESTS
    API --> TESTS
```
