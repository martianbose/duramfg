from pathlib import Path
import pytest
from fastapi.testclient import TestClient
from duramfg.api import app
from duramfg.boundaries import enforce_domain_boundary
from duramfg.dpp import build_digital_product_passport
from duramfg.models import ProductBOM
from duramfg.scoring import score_bom
from duramfg.telemetry import analyze_qa_telemetry_csv
from duramfg.validation import validate_against_schema

ROOT = Path(__file__).resolve().parents[1]

def test_scoring_and_dpp():
    leg = ProductBOM.model_validate_json((ROOT / "data/sample_bom_legacy.json").read_text())
    dur = ProductBOM.model_validate_json((ROOT / "data/sample_bom_durable.json").read_text())
    validate_against_schema(leg.model_dump(), "bom.schema.json")
    assert score_bom(dur)["overall_score"] > score_bom(leg)["overall_score"]
    validate_against_schema(build_digital_product_passport(dur), "dpp.schema.json")

def test_boundaries_and_telemetry():
    with pytest.raises(ValueError):
        enforce_domain_boundary("pharmaceuticals", "batch")
    with pytest.raises(ValueError):
        analyze_qa_telemetry_csv("batch_code,defect_rate,dimensional_drift_mm,temp_c\nB1,0.01,0.01,70\n", domain="textiles")
    assert analyze_qa_telemetry_csv("batch_code,defect_rate,dimensional_drift_mm,temp_c\nB1,0.01,0.01,70\nB2,0.05,0.4,92\n")["risk_level"] == "HIGH"

def test_api_422():
    client = TestClient(app)
    r = client.post("/score", json={"product_id": "X", "product_name": "X", "category": "X", "manufacturer": "X", "batch_code": "X", "components": []})
    assert r.status_code == 422
