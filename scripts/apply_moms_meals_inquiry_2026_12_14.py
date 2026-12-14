"""Add Mom's Meals Medi-Cal Community Supports online inquiry form (inquiry.momsmeals.com, checked 2026-12-14).
Form is for Medi-Cal members, providers and caregivers; about 6 minutes; Mom's Meals then works with the Medi-Cal plan."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "resources.json"
d = json.loads(p.read_text())
r = next(x for x in d["state"] if x["id"] == "s35")
url = "https://inquiry.momsmeals.com/"
link = "Medi-Cal meals inquiry form (members, providers, caregivers): " + url
if not any(url in l for l in r["links"]):
    r["links"].insert(1, link)
r["how"] = r["how"].replace(
    "or use Mom's Meals' CA Community Supports inquiry form / 888-701-5279",
    "or submit Mom's Meals' online Community Supports inquiry form (inquiry.momsmeals.com; SW can submit for the patient, about 6 min) / call 888-701-5279")
r["summaryByMedi"]["yes"] = ("With Medi-Cal, your health plan may pay for meals made for heart conditions. "
    "Ask your Medi-Cal plan about medically tailored meals, or call Mom's Meals' Medi-Cal team at 888-701-5279. "
    "Your care team can also fill out Mom's Meals' online form for you." 
    " Mom's Meals delivers ready-to-heat meals to your home, including heart-friendly and lower-salt choices.")
r["source"] += "; inquiry.momsmeals.com (Medi-Cal Community Supports inquiry form)"
r["verified"] = r["updated"] = "2026-12-14"
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(r["how"][:600]); print(r["links"])
