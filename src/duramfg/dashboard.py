from pathlib import Path
import streamlit as st
from duramfg.dpp import build_digital_product_passport
from duramfg.models import ProductBOM
from duramfg.scoring import score_bom
from duramfg.telemetry import analyze_qa_telemetry

st.set_page_config(page_title="DuraMfg Studio", layout="wide")
st.title("DuraMfg Studio")
root = Path(__file__).resolve().parents[2]
choice = st.selectbox("Select BOM", ["Modular Durable Sample", "Legacy Baseline Sample"])
path = root / ("data/sample_bom_durable.json" if choice.startswith("Modular") else "data/sample_bom_legacy.json")
bom = ProductBOM.model_validate_json(path.read_text())
m = score_bom(bom)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Overall", m["overall_score"]); c2.metric("Durability", m["durability_index"]); c3.metric("Sustainability", m["sustainability_index"]); c4.metric("$/yr", m["annualized_cost_usd"])
st.json(build_digital_product_passport(bom))
st.json(analyze_qa_telemetry(str(root / "data/qa_telemetry.csv")))
