"""Mom's Meals (s35): always recommend for Medi-Cal patients (Catherine, 2026-12-21). Shown second under Food,
after CalFresh, in every county when Medi-Cal = Yes."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "resources.json"
d = json.loads(p.read_text())
r = next(x for x in d["state"] if x["id"] == "s35")
r["universalIfMc"] = True
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(r["name"], "universalIfMc")
