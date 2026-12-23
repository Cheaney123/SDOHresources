"""Add Monterey County (Catherine, 2026-12-23).

Sources checked 2026-12-23:
- County of Monterey AAA / Aging & Adult Services pages (IRA helpline 831-755-4466; King City 831-385-7400)
- CA Dept of Aging Find Services in My County (Monterey); OPA Monterey resources page (HICAP 800-434-0222)
- County of Monterey AAA resources page (Meals on Wheels Peninsula 831-375-4454, Salinas Valley 831-758-6325)
- County of Monterey food security page (Food Bank for Monterey County 831-758-1523)
- MST Mobility documents (RIDES 888-678-2871; eligibility questions 831-241-9028)
- CSD LIHEAP provider allocations (Central Coast Energy Services serves Monterey; 888-728-3637)
- caregiver.org CRC list (Del Mar CRC serves Monterey; 831-459-6639 / 800-624-8304)
- County of Monterey Behavioral Health contact page (ACCESS 888-258-6029; crisis line 866-615-1060)
- Alliance Living Healthy (Call the Car 833-244-1678; Alliance 800-700-3874); DHCS ACWDL 23-32E (Kaiser in Monterey Jan 2027)

Also adds the Alliance ride scheduling line (Call the Car) to the Santa Cruz and Merced Medi-Cal rides rows.
"""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "resources.json"
d = json.loads(p.read_text())
if any(r["county"] == "Monterey" for r in d["county"]):
    raise SystemExit("Monterey already present")

T = "2026-12-23"
AAA_HOW = "Patient/caregiver calls, or SW 3-way warm call. Ask about home-delivered meals, family caregiver support, transportation programs, HICAP."
FOOD_Z = "Z59.41 Food insecurity; Z59.48 Other specified lack of adequate food"
CARE_Z = "Z63.6 Dependent relative needing care at home; Z74.2 Need for assistance at home and no other household member able to render care"

recs = [
 {"id": "c236", "need": "Aging & caregiver info (AAA)",
  "label": "Monterey County Area Agency on Aging (Information, Referral & Assistance)",
  "name": "Monterey County Area Agency on Aging",
  "phone": "831-755-4466 (King City office 831-385-7400)",
  "medi": "No", "who": "Adults 60+, adults with disabilities and family caregivers; any insurance",
  "how": AAA_HOW,
  "web": "countyofmonterey.gov/aaa/resources",
  "notes": "Same line as County Aging & Adult Services (also takes APS reports 24/7). HICAP (Alliance on Aging): 800-434-0222.",
  "source": "County of Monterey Area Agency on Aging and Aging & Adult Services pages; CA Dept of Aging (Monterey); OPA Monterey resources",
  "flag": None,
  "links": ["Monterey County AAA resources: https://www.countyofmonterey.gov/government/departments-i-z/social-services/area-agency-on-aging/resources",
            "Find local services for older adults: https://aging.ca.gov/Find_Services_in_My_County"],
  "summary": "Call 831-755-4466 and tell them what would be most helpful to you. Social workers there can help you find local services like meals delivered to your home, rides, help at home, Medicare counseling, and support for family caregivers.",
  "zcodes": "Z74.2 Need for assistance at home and no other household member able to render care; Z60.2 Problems related to living alone",
  "refHow": "Call the Information, Referral & Assistance helpline at 831-755-4466 (King City 831-385-7400). No online referral form found.",
  "refForm": []},
 {"id": "c237", "need": "Food",
  "label": "Food bank / pantry – Food Bank for Monterey County",
  "name": "Food Bank for Monterey County", "phone": "831-758-1523",
  "medi": "No", "who": "Open to all; senior food box (CSFP) is 60+ and income-based",
  "how": "Give number; patient calls for nearest distribution, senior box or delivery options. Pair with CalFresh screen (see Statewide) and Nutritionist.",
  "web": "foodbankformontereycounty.org", "notes": None,
  "source": "County of Monterey food security resources page; Feeding America food bank locator",
  "flag": None,
  "links": ["Apply for CalFresh online (BenefitsCal): https://benefitscal.com", "https://www.foodbankformontereycounty.org"],
  "summary": "Call 831-758-1523 to find a free food distribution near your home. They can also help you apply for CalFresh, which gives you money each month for groceries.",
  "zcodes": FOOD_Z},
 {"id": "c238", "need": "Food",
  "label": "Home-delivered meals – Meals on Wheels (Monterey Peninsula / Salinas Valley)",
  "name": "Monterey County Meals on Wheels",
  "phone": "Monterey Peninsula: 831-375-4454; Salinas and Salinas Valley: 831-758-6325",
  "medi": "No", "who": "Homebound adults 60+ who can't shop or cook for themselves (spouse may also qualify)",
  "how": "Patient, family or SW calls the program for their area to request intake; the program does a phone or home assessment. Suggested donation; no one turned away.",
  "web": "mowmp.org; mowsalinas.org",
  "notes": "Peninsula: Monterey, Pacific Grove, Carmel, Seaside, Marina and nearby. Salinas Valley: Salinas, Castroville, Prunedale, Gonzales, Soledad, Greenfield, King City and nearby.",
  "source": "County of Monterey Area Agency on Aging resources page (Home Delivered Meals)",
  "flag": None,
  "links": ["[Meals on Wheels of the Monterey Peninsula](https://www.mowmp.org)",
            "[Meals on Wheels of the Salinas Valley](https://www.mowsalinas.org)"],
  "summary": "Call Meals on Wheels to sign up for healthy meals delivered to your home if shopping or cooking is hard for you. Monterey Peninsula: 831-375-4454. Salinas and Salinas Valley: 831-758-6325.",
  "zcodes": FOOD_Z,
  "refHow": "Call the program for the patient's area (Peninsula 831-375-4454; Salinas Valley 831-758-6325) to start intake. No online referral form found.",
  "refForm": []},
 {"id": "c239", "need": "Transportation",
  "label": "Paratransit / dial-a-ride – MST RIDES",
  "name": "MST RIDES (Monterey-Salinas Transit)",
  "phone": "888-678-2871 (MST Mobility; eligibility questions 831-241-9028)",
  "medi": "No", "who": "Disability or health condition that prevents using the fixed-route bus; any insurance",
  "how": "Check MA plan transportation benefit first. Patient (or SW on 3-way) calls MST Mobility to request the RIDES application; a medical provider completes a form and the patient has an interview with MST's eligibility specialist. MST has up to 21 days after a complete application, so start before cardiac rehab begins.",
  "web": "mst.org",
  "notes": "MST Mobility also runs travel training, taxi vouchers and the TRIP mileage reimbursement program. TTY 831-393-8111. Email mobility@mst.org.",
  "source": "MST Mobility RIDES application and Mobility Advisory Committee documents (mst.org); CSUMB accessibility page",
  "flag": "The eligibility line (831-241-9028) comes from an MST application packet without a date. If it doesn't connect, use 888-678-2871.",
  "links": ["https://mst.org"],
  "summary": "Call MST at 888-678-2871 to ask for a RIDES application. RIDES is a shared-ride van for people who have trouble using the regular bus because of a health condition or disability. Your doctor fills out part of the form, and MST has up to 21 days to decide, so apply early. If you have an appointment before then, call the number on your health plan card to ask about rides.",
  "zcodes": "Z59.82 Transportation insecurity",
  "refHow": "Call MST Mobility at 888-678-2871 or email mobility@mst.org to request the RIDES application; the patient's medical provider completes the professional verification and MST schedules an eligibility interview.",
  "refForm": []},
 {"id": "c240", "need": "Utilities",
  "label": "Energy bill help (LIHEAP) – Central Coast Energy Services",
  "name": "Central Coast Energy Services", "phone": "888-728-3637",
  "medi": "No", "who": "Income-based (federal LIHEAP guidelines); any insurance",
  "how": "Patient calls to apply; have recent utility bill, income proof and ID ready. Also screen for PG&E CARE/FERA and Medical Baseline (Statewide).",
  "web": "energyservices.org", "notes": None,
  "source": "CA Dept of Community Services & Development – LIHEAP provider allocations (Monterey: Central Coast Energy Services)",
  "flag": None,
  "links": ["Energy bill help: https://www.csd.ca.gov/Pages/Assistance-PayingMyEnergyBills.aspx",
            "PG&E CARE/FERA application (PDF): https://www.pge.com/assets/pge/localized/en/docs/account/billing-and-assistance/care-fera-application.pdf",
            "PG&E Medical Baseline: https://www.pge.com/medicalbaseline"],
  "summary": "Call 888-728-3637 to apply for help paying your gas or electric bill if your income is limited. Have a recent utility bill, proof of income and a photo ID ready.",
  "zcodes": "Z59.861 Financial insecurity, difficulty paying for utilities; Z59.12 Inadequate housing utilities"},
 {"id": "c241", "need": "Caregiver (strain, lack of support)",
  "label": "Caregiver support & respite – Del Mar Caregiver Resource Center",
  "name": "Del Mar Caregiver Resource Center", "phone": "831-459-6639",
  "medi": "No", "who": "Unpaid family caregivers of adults with chronic or disabling conditions (e.g., dementia, stroke)",
  "how": "Caregiver self-refers by phone; free consultation, respite, support groups, training.",
  "web": "delmarcaregiver.org", "notes": "Serves Monterey, San Benito and Santa Cruz counties. Toll-free 800-624-8304.",
  "source": "Family Caregiver Alliance – CA Caregiver Resource Centers list (caregiver.org)",
  "flag": None,
  "links": ["California Caregiver Resource Centers: https://www.caregivercalifornia.org",
            "[Family Caregiver Alliance](https://www.caregiver.org)"],
  "summary": "Your caregiver can call 831-459-6639 (toll-free 800-624-8304) to set up a free consultation. They offer free support for family members who help care for you, including counseling, support groups, training and short breaks (respite).",
  "zcodes": CARE_Z},
 {"id": "c242", "need": "Behavioral health",
  "label": "Mental health access & crisis line – Monterey County Behavioral Health",
  "name": "Monterey County Behavioral Health ACCESS Line", "phone": "888-258-6029",
  "medi": "Ongoing specialty MH: Yes. Crisis: No",
  "who": "County specialty mental health is a Medi-Cal benefit; crisis response is open to all",
  "how": "Medicare/commercial patients: use for crisis only and route ongoing care via MD/plan BH benefit. Imminent risk: 988 or 911. Routine positive mood screens go to AI-CBT, not here.",
  "web": "countyofmonterey.gov (Behavioral Health)",
  "notes": "County lists ACCESS as its access and after-hours line. Community Crisis Line of Monterey County (24/7, English and Spanish): 866-615-1060.",
  "source": "County of Monterey Behavioral Health – Contact Us and crisis services pages",
  "flag": None,
  "links": ["Medicare mental health benefits (PDF): https://www.medicare.gov/publications/11358-medicare-and-your-mental-health-benefits-getting-started.pdf",
            "988 Lifeline: https://988lifeline.org"],
  "summary": "Call 888-258-6029 to talk with someone who can connect you to counseling or mental health care. If you have Medicare, your doctor can also refer you to a counselor.",
  "summaryByMedi": {
   "yes": "If you have Medi-Cal, call 888-258-6029 to get connected to county mental health care, like counseling.",
   "no": "For ongoing counseling, ask your doctor for a referral or call the number on your health plan card. If you are ever in crisis, you can call or text 988 anytime.",
   "unsure": "If you have Medi-Cal, call 888-258-6029 to get connected to county mental health care. If you have Medicare or other insurance, ask your doctor for a referral or call the number on your plan card."},
  "zcodes": "N/A: not an SDOH Z-code (clinical diagnosis applies)"},
 {"id": "c243", "need": "Caregiver (strain, lack of support)",
  "label": "In-home help for Medi-Cal members (IHSS) – Monterey County IHSS",
  "name": "Monterey County In-Home Supportive Services (IHSS)",
  "phone": "831-755-4466 (King City 831-385-7400)",
  "medi": "Yes", "who": "Medi-Cal enrollees who need help to stay safely at home",
  "how": "Patient applies with county IHSS (phone or SOC 295). Requires health care certification (SOC 873) from a licensed provider. Not Medi-Cal? Refer to AAA instead.",
  "web": "countyofmonterey.gov (Aging & Adult Services)",
  "notes": "IHSS is run by County Aging & Adult Services, which shares the 831-755-4466 line with the AAA helpline.",
  "source": "County of Monterey Aging & Adult Services and DSS office locations pages",
  "flag": None,
  "links": ["IHSS application (SOC 295): https://www.cdss.ca.gov/cdssweb/entres/forms/English/SOC295.pdf",
            "Doctor's form (SOC 873): https://www.cdss.ca.gov/cdssweb/entres/forms/English/SOC873.pdf",
            "About IHSS: https://www.cdss.ca.gov/inforesources/ihss"],
  "summary": "Call 831-755-4466 (King City 831-385-7400) to apply. In-Home Supportive Services (IHSS) can pay for a caregiver to help you at home with bathing, meals, housekeeping and errands. The county will check your Medi-Cal eligibility and what help you need to live safely at home. A family member can become your paid caregiver after you're approved and they enroll as a provider. Your doctor will need to fill out a health form.",
  "zcodes": CARE_Z,
  "refHow": "Call Aging & Adult Services at 831-755-4466 to start an IHSS application, or send a completed SOC 295. The provider completes the SOC 873 health certification.",
  "refForm": ["IHSS application (SOC 295): https://www.cdss.ca.gov/cdssweb/entres/forms/English/SOC295.pdf"]},
 {"id": "c244", "need": "Transportation",
  "label": "Medi-Cal rides to medical appointments (NEMT/NMT) – patient's Medi-Cal plan",
  "name": "Medi-Cal Rides to Medical Appointments",
  "phone": "Ride scheduling: Central California Alliance (Call the Car) 833-244-1678. Member services: Alliance 800-700-3874; Kaiser (from Jan 2027) 855-839-7613",
  "medi": "Yes",
  "who": "Medi-Cal members going to Medi-Cal-covered appointments. Ask the plan to confirm the visit (e.g., cardiac rehab) and the ride are covered.",
  "how": "Alliance members: schedule with Call the Car at least 7 business days ahead. Wheelchair or litter van (NEMT): call the Alliance at 800-700-3874; needs a provider-signed PCS form. Medicare-only patients: check MA plan transportation benefit instead.",
  "web": "thealliance.health/for-members/get-care/transportation-services",
  "notes": "Central California Alliance for Health is Monterey's Medi-Cal plan. DHCS says Kaiser Permanente starts serving Monterey Medi-Cal members in January 2027.",
  "source": "Central California Alliance for Health – Living Healthy (transportation); DHCS ACWDL 23-32E; DHCS Transportation Services",
  "flag": "The Call the Car number is from an Alliance member newsletter (June 2024). The Kaiser ride line is not confirmed.",
  "links": ["Alliance transportation: https://thealliance.health/for-members/get-care/transportation-services",
            "Medi-Cal rides: https://www.dhcs.ca.gov/services/medi-cal-resources/transportation-services/"],
  "summary": "If you have Medi-Cal, your health plan gives free rides to covered medical appointments, including picking up prescriptions. Central California Alliance members can schedule a ride by calling 833-244-1678 at least 7 business days before the appointment. For other plans, call the member services number on your plan card and ask for a ride.",
  "zcodes": "Z59.82 Transportation insecurity"},
]
for r in recs:
    r = {"county": "Monterey", **r, "verified": T, "updated": T}
    d["county"].append(r)

# Same Alliance ride-scheduling line for the other Alliance counties
for cid in ("c166", "c72"):
    r = next(x for x in d["county"] if x["id"] == cid)
    if "833-244-1678" not in r["phone"]:
        r["phone"] = "Ride scheduling: Central California Alliance (Call the Car) 833-244-1678. " + r["phone"]
        r["summary"] = r["summary"].replace("For other plans,", "Central California Alliance members can schedule a ride by calling 833-244-1678. For other plans,")
        r["updated"] = T

p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print("added", len(recs), "Monterey records")
