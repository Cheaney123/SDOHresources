"""CalFresh (s17): mark as a universal food resource. Many patients qualify, so it shows first under Food in every
county (not only in the statewide list)."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "resources.json"
d = json.loads(p.read_text())
r = next(x for x in d["state"] if x["id"] == "s17")
r["universal"] = True
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(r["name"], "universal")
