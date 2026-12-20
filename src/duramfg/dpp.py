from __future__ import annotations
from datetime import datetime, timezone
from .boundaries import enforce_domain_boundary
from .models import ProductBOM, ProductIdentity
from .scoring import score_bom

def build_digital_product_passport(bom: ProductBOM) -> dict:
    identity = bom.identity or ProductIdentity(model_id=bom.product_id, batch_code=bom.batch_code, granularity="batch")
    boundary = enforce_domain_boundary(bom.domain, identity.granularity, requires_telemetry=False)
    metrics = score_bom(bom)
    return {"passport_version": "0.3-bounded", "issued_at_utc": datetime.now(timezone.utc).isoformat(), "identity": identity.model_dump(), "domain_scope": boundary, "product": {"id": bom.product_id, "name": bom.product_name, "category": bom.category, "manufacturer": bom.manufacturer, "batch_code": bom.batch_code}, "scores": metrics, "lifecycle": {"red_flags": metrics["red_flags"]}, "components": [c.model_dump() for c in bom.components]}
