from __future__ import annotations
from io import StringIO
import pandas as pd
from .boundaries import enforce_domain_boundary

REQUIRED = {"batch_code", "defect_rate", "dimensional_drift_mm", "temp_c"}

def analyze_qa_telemetry_csv(csv_text: str, domain: str = "discrete_manufacturing", window: int = 3, z_threshold: float = 2.5) -> dict:
    boundary = enforce_domain_boundary(domain, "batch", requires_telemetry=True)
    if not csv_text.strip() or "\x00" in csv_text:
        raise ValueError("Malformed or empty telemetry CSV.")
    df = pd.read_csv(StringIO(csv_text))
    if REQUIRED - set(df.columns) or df.empty:
        raise ValueError("Invalid or empty telemetry CSV columns.")
    for col in ("defect_rate", "dimensional_drift_mm", "temp_c"):
        df[col] = pd.to_numeric(df[col], errors="raise")
    roll_mean = df["dimensional_drift_mm"].rolling(window, min_periods=1).mean()
    roll_std = df["dimensional_drift_mm"].rolling(window, min_periods=1).std().fillna(0.0)
    z = ((df["dimensional_drift_mm"] - roll_mean) / roll_std.replace(0.0, 1.0)).abs().where(roll_std > 0.0, 0.0)
    flagged = df[(df["defect_rate"] > 0.03) | (df["dimensional_drift_mm"].abs() > 0.25) | (df["temp_c"] > 85.0) | (z > z_threshold)]
    return {"domain": boundary["domain"], "batches_evaluated": int(len(df)), "flagged_batches": flagged["batch_code"].tolist(), "risk_level": "HIGH" if len(flagged) else "LOW"}

def analyze_qa_telemetry(csv_path: str, domain: str = "discrete_manufacturing") -> dict:
    with open(csv_path, encoding="utf-8") as f:
        return analyze_qa_telemetry_csv(f.read(), domain=domain)
