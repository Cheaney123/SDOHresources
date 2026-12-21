"""Loaves & Fishes (c158): medically tailored meals are for SCFHP Medi-Cal and DualConnect members only, so mark it
Medi-Cal-only. It no longer shows when the patient has no Medi-Cal (Sourcewise covers Meals on Wheels for others)."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "resources.json"
d = json.loads(p.read_text())
r = next(x for x in d["county"] if x["id"] == "c158")
r["medi"] = "Yes – SCFHP Medi-Cal and DualConnect members only (no Medi-Cal: use Sourcewise Meals on Wheels)"
r["updated"] = "2026-12-21"
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(r["medi"])
