from __future__ import annotations
import json
from pathlib import Path

POLICY_PATH = Path(__file__).resolve().parents[2] / "config" / "domain_policies.json"

def enforce_domain_boundary(domain: str, granularity: str, requires_telemetry: bool = False) -> dict:
    cfg = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
    out_of_scope = set(cfg.get("out_of_scope_industries", []))
    domains = cfg.get("domains", {})
    if domain in out_of_scope:
        raise ValueError(f"Domain '{domain}' is explicitly out of scope for DuraMfg.")
    if domain not in domains:
        raise ValueError(f"Unsupported manufacturing domain '{domain}'.")
    rule = domains[domain]
    if granularity not in rule["allowed_granularities"]:
        raise ValueError(f"Granularity '{granularity}' is not allowed for domain '{domain}'.")
    if requires_telemetry and rule["telemetry_profile"] == "none":
        raise ValueError(f"Discrete QA telemetry is not gated for domain '{domain}'.")
    return {
        "domain": domain,
        "granularity": granularity,
        "telemetry_profile": rule["telemetry_profile"],
        "requires_repairability_metrics": rule["requires_repairability_metrics"],
        "out_of_scope_industries": sorted(out_of_scope),
    }
