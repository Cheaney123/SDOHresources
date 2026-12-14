"""Catherine (2026-12-14): SW referral through the SF DAS Hub doesn't work in practice. SF DAS Meals (c109) and the
DAS Benefits & Resources Hub (c101) are patient/family calls, not SW referrals. Removes the DAS GetCare online route."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "resources.json"
d = json.loads(p.read_text())
R = {r["id"]: r for r in d["county"]}
r = R["c109"]
r["how"] = "Patient or family calls DAS (415-355-6700) to apply for home-delivered meals. DAS screens eligibility and assigns a meal provider."
r["links"] = ["Home-delivered meals (DAS): https://sfhsa.org/node/6371"]
r["source"] = "sfhsa.org Disability + Aging Services Groceries + Meals page"
r = R["c101"]
print("c101 before:", r["how"])
r["how"] = r["how"].replace("Patient, caregiver or SW calls", "Patient or caregiver calls")
for k in ("c109", "c101"):
    R[k]["updated"] = "2026-12-14"
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print("c101 after:", r["how"])
