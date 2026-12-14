"""SF DAS home-delivered meals (c109): clarify how SW refers (checked 2026-12-14).
sfhsa.org Groceries + Meals page: to apply for home-delivered meals, call DAS at 415-355-6700.
sfhsa.org DAS Hub page: community providers and hospital discharge planners submit online referrals for
Home-Delivered Meals (and IHSS, Case Management, Community Living Fund) through DAS GetCare; helpline 415-355-6700 / 800-814-0009."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "resources.json"
d = json.loads(p.read_text())
r = next(x for x in d["county"] if x["id"] == "c109")
r["how"] = ("SW can refer two ways: call the DAS Benefits & Resources Hub (415-355-6700) and ask for home-delivered meals, "
            "or submit a provider referral online through DAS GetCare (linked from the DAS Hub page; for community providers "
            "and discharge planners). Patient or family can also call to apply. DAS screens eligibility and assigns a meal provider.")
r["who"] = "SF residents age 60+, or adults with disabilities, who are homebound and can't shop for or cook their own meals"
r["notes"] = "Helpline also 800-814-0009 (TTY 711). Adults with disabilities under 60: DAS routes to the AWD Home-Delivered Meals program (Project Open Hand). Dining sites and home-delivered groceries: same number."
r["links"] = ["Home-delivered meals (DAS): https://sfhsa.org/node/6371", "DAS Hub and online provider referrals (DAS GetCare): https://sfhsa.org/node/9256"]
r["source"] = "sfhsa.org Disability + Aging Services Groceries + Meals page; sfhsa.org DAS Hub page"
r["verified"] = r["updated"] = "2026-12-14"
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print("ok")
