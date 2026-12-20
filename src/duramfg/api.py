from __future__ import annotations
from fastapi import FastAPI, File, HTTPException, UploadFile
from .dpp import build_digital_product_passport
from .models import ProductBOM
from .scoring import score_bom
from .telemetry import analyze_qa_telemetry_csv
from .validation import validate_against_schema

app = FastAPI(title="DuraMfg API", version="0.3.0")

@app.get("/health")
def health() -> dict:
    return {"status": "ok"}

@app.post("/score")
def score(bom: ProductBOM) -> dict:
    if not bom.components:
        raise HTTPException(status_code=422, detail="BOM must contain at least one component.")
    validate_against_schema(bom.model_dump(), "bom.schema.json")
    return score_bom(bom)

@app.post("/dpp")
def dpp(bom: ProductBOM) -> dict:
    if not bom.components:
        raise HTTPException(status_code=422, detail="BOM must contain at least one component.")
    validate_against_schema(bom.model_dump(), "bom.schema.json")
    passport = build_digital_product_passport(bom)
    validate_against_schema(passport, "dpp.schema.json")
    return passport

@app.post("/telemetry")
async def telemetry(file: UploadFile = File(...), domain: str = "discrete_manufacturing") -> dict:
    try:
        return analyze_qa_telemetry_csv((await file.read()).decode("utf-8"), domain=domain)
    except (UnicodeDecodeError, ValueError) as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
