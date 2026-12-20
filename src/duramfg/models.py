from __future__ import annotations
from typing import Any, Literal
from pydantic import BaseModel, Field

FastenerType = Literal["screws_standard", "clips_modular", "rivets", "welded", "adhesive_glued"]
Granularity = Literal["model", "batch", "item"]
ManufacturingDomain = Literal["discrete_manufacturing", "electronics", "textiles", "industrial_batch"]

class ProductIdentity(BaseModel):
    model_id: str = Field(min_length=1)
    batch_code: str = Field(min_length=1)
    serial_number: str | None = None
    granularity: Granularity = "batch"
    namespace_uri: str | None = None

class Component(BaseModel):
    sku: str
    name: str
    mass_kg: float = Field(gt=0)
    unit_cost_usd: float = Field(ge=0)
    expected_life_years: float = Field(gt=0)
    recycled_share: float = Field(ge=0, le=1)
    recyclable_eol: bool = True
    hazardous_substance_flag: bool = False
    fastener: FastenerType = "screws_standard"
    emission_kg_co2e_per_kg: float = Field(ge=0)
    qa_pass_rate: float = Field(ge=0, le=1, default=0.98)
    spare_parts_available: bool = True

class ProductBOM(BaseModel):
    product_id: str
    product_name: str
    category: str
    manufacturer: str
    batch_code: str
    domain: ManufacturingDomain = "discrete_manufacturing"
    identity: ProductIdentity | None = None
    category_extensions: dict[str, Any] = Field(default_factory=dict)
    components: list[Component]

    @property
    def total_mass_kg(self) -> float:
        return round(sum(c.mass_kg for c in self.components), 4)

    @property
    def upfront_cost_usd(self) -> float:
        return round(sum(c.unit_cost_usd for c in self.components), 2)

    @property
    def effective_lifespan_years(self) -> float:
        if not self.components:
            return 0.0
        base = min(c.expected_life_years for c in self.components)
        bonus = 0.15 * sum(1 for c in self.components if c.spare_parts_available) / len(self.components)
        return round(base * (1.0 + bonus), 2)

    @property
    def annualized_cost_usd(self) -> float:
        return round(self.upfront_cost_usd / max(0.5, self.effective_lifespan_years), 2)
