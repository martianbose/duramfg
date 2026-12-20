from __future__ import annotations
import argparse, json
from pathlib import Path
from .dpp import build_digital_product_passport
from .models import ProductBOM
from .scoring import score_bom
from .telemetry import analyze_qa_telemetry

def main() -> None:
    parser = argparse.ArgumentParser(prog="duramfg")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("score").add_argument("bom_json")
    p_dpp = sub.add_parser("dpp"); p_dpp.add_argument("bom_json"); p_dpp.add_argument("--out", default=None)
    p_qa = sub.add_parser("telemetry"); p_qa.add_argument("csv_path"); p_qa.add_argument("--domain", default="discrete_manufacturing")
    args = parser.parse_args()
    if args.cmd == "score":
        print(json.dumps(score_bom(ProductBOM.model_validate_json(Path(args.bom_json).read_text())), indent=2))
    elif args.cmd == "dpp":
        out = json.dumps(build_digital_product_passport(ProductBOM.model_validate_json(Path(args.bom_json).read_text())), indent=2)
        if args.out: Path(args.out).write_text(out)
        print(out)
    elif args.cmd == "telemetry":
        print(json.dumps(analyze_qa_telemetry(args.csv_path, domain=args.domain), indent=2))
