"""Add Mom's Meals (statewide) as s35.
Sources (checked 2026-12-07): momsmeals.com contact page (877-508-6667, M-F 7 AM-6 PM CT),
momsmeals.com/communitysupports (CA Community Supports team 888-701-5279; eligibility and meal counts set by the
Medi-Cal plan; self-pay $9.59 or less per meal), momsmeals.com heart-friendly page (under 800 mg sodium per meal),
momsmeals.com nutrition page (lower sodium under 600 mg), momsmeals.com audience page (Mom's Meals can't determine
eligibility; members ask their plan)."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "resources.json"
d = json.loads(p.read_text())
if any(r["id"] == "s35" for r in d["state"]):
    raise SystemExit("s35 already exists")
T = "2026-12-07"
q = " Questions? Call Mom's Meals at 877-508-6667 (weekdays, 5 AM to 4 PM Pacific)."
base = " Mom's Meals delivers ready-to-heat meals to your home, including heart-friendly and lower-salt choices."
r = {
    "id": "s35",
    "need": "Food",
    "label": "Home-delivered heart-friendly meals – Mom's Meals",
    "name": "Mom's Meals",
    "phone": "877-508-6667",
    "medi": "No",
    "who": "Anyone in California. Free when a health plan covers it: some Medicare Advantage plans (often after a hospital or nursing facility stay, or for chronic conditions) and Medi-Cal plans that offer Community Supports medically tailored meals. Otherwise self-pay. Original Medicare does not cover meals.",
    "how": "Medicare Advantage, SutterSelect, Sutter Health Plan: patient calls member services to ask about a home-delivered meal benefit; the plan authorizes meals and Mom's Meals then calls the patient. Mom's Meals cannot determine eligibility. Medi-Cal: request Community Supports medically tailored meals through the managed care plan, or use Mom's Meals' CA Community Supports inquiry form / 888-701-5279 (qualifying conditions include heart disease; criteria and number of meals set by the plan). Self-pay: order online or by phone. Menus: heart-friendly (under 800 mg sodium per meal) and lower sodium (under 600 mg).",
    "flag": "Benefits vary by plan/year",
    "ql": "Food",
    "links": [
        "Order or learn more (Mom's Meals): https://www.momsmeals.com",
        "Heart-friendly menu: https://www.momsmeals.com/our-food/nutrition/heart-friendly/",
        "Medi-Cal Community Supports meals: https://www.momsmeals.com/communitysupports",
    ],
    "notes": "Main line 877-508-6667, M-F 7 AM-6 PM CT (5 AM-4 PM PT). Medi-Cal Community Supports team 888-701-5279. Self-pay $9.59 or less per meal (Dec 2026), autoship discounts; meals keep 14 days refrigerated.",
    "source": "momsmeals.com: Contact Us, Community Supports, Heart-Friendly and Nutrition pages",
    "verified": T,
    "updated": T,
    "zcodes": "Z59.41 Food insecurity; Z59.48 Other specified lack of adequate food",
}
r["summaryByMedi"] = {
    "no": "Some health plans pay for home-delivered meals, especially after a hospital stay. Call the number on your member card and ask if you have a meal benefit." + base + " You can also buy meals yourself." + q,
    "yes": "With Medi-Cal, your health plan may pay for meals made for heart conditions. Ask your Medi-Cal plan about medically tailored meals, or call Mom's Meals' Medi-Cal team at 888-701-5279." + base,
    "unsure": "Your health plan may pay for home-delivered meals. Call the number on your member card and ask if you have a meal benefit." + base + " You can also buy meals yourself." + q,
}
r["summary"] = r["summaryByMedi"]["unsure"]
d["state"].append(r)
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print("added s35")
