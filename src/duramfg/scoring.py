from __future__ import annotations
import json
from pathlib import Path
from .models import ProductBOM

CONFIG_PATH = Path(__file__).resolve().parents[2] / "config" / "scoring_config.json"

def score_bom(bom: ProductBOM) -> dict:
    if not bom.components:
        raise ValueError("BOM must contain at least one component.")
    cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    w, t, f = cfg["weights"], cfg["thresholds"], cfg["fastener_repair_scores"]
    comps, n = bom.components, len(bom.components)
    repair = [0.7 * f.get(c.fastener, 0.2) + 0.3 * (1.0 if c.spare_parts_available else 0.0) for c in comps]
    dur = round(100.0 * (w["durability_qa"] * (sum(c.qa_pass_rate for c in comps) / n) + w["durability_repair"] * (sum(repair) / n) + w["durability_lifespan"] * min(1.0, bom.effective_lifespan_years / t["reference_lifespan_years"])), 2)
    co2e = sum(c.mass_kg * c.emission_kg_co2e_per_kg for c in comps)
    sus = round(max(0.0, min(100.0, 100.0 * (w["sustainability_recycled"] * (sum(c.recycled_share for c in comps) / n) + w["sustainability_eol"] * (sum(1.0 for c in comps if c.recyclable_eol) / n) + w["sustainability_carbon"] * max(0.0, 1.0 - co2e / max(1e-6, bom.total_mass_kg * t["reference_co2e_per_kg"])) - sum(w["hazardous_penalty_per_item"] for c in comps if c.hazardous_substance_flag)))), 2)
    flags = [f"{c.sku}: {msg}" for c in comps for msg in ([f"non-reversible {c.fastener}"] if c.fastener in ("adhesive_glued", "welded") else []) + (["hazmat"] if c.hazardous_substance_flag else []) + ([f"qa<{t['min_qa_pass_rate']}"] if c.qa_pass_rate < t["min_qa_pass_rate"] else [])]
    return {"product_id": bom.product_id, "overall_score": round(w["overall_durability"] * dur + w["overall_sustainability"] * sus, 2), "durability_index": dur, "sustainability_index": sus, "annualized_cost_usd": bom.annualized_cost_usd, "red_flags": flags}
