from __future__ import annotations
from dataclasses import dataclass
from .boundaries import load_domain_policies

@dataclass(frozen=True)
class DomainCapabilities:
    domain: str
    allowed_granularities: tuple[str, ...]
    telemetry_profile: str
    requires_repairability_metrics: bool

    @property
    def supports_telemetry(self) -> bool:
        return self.telemetry_profile != "none"

def get_capabilities(domain: str) -> DomainCapabilities:
    policies = load_domain_policies()
    domains = policies.get("domains", {})
    if domain not in domains:
        raise ValueError(f"Unsupported manufacturing domain '{domain}'.")
    rule = domains[domain]
    return DomainCapabilities(
        domain=domain,
        allowed_granularities=tuple(rule["allowed_granularities"]),
        telemetry_profile=rule["telemetry_profile"],
        requires_repairability_metrics=bool(rule["requires_repairability_metrics"]),
    )
