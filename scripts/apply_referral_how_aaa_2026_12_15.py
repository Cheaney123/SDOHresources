"""Referral steps (refHow/refForm) for Area Agency on Aging and county aging lines (checked 2026-12-15, agency and
county pages via search)."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "resources.json"
d = json.loads(p.read_text())
R = {r["id"]: r for r in d["county"] + d["state"]}
AAA4 = ("Call the Aging & Disability Resource Connection at 800-211-4545 (AAA4 office: 916-486-1876), or 3-way the patient in. No online referral form found.", [])
SJ = ("Fill out the online Adult Services Referral Form (SJ 30A), then print and fax it to 209-932-2663, or call Information & Assistance at 209-468-1104.",
      ["SJ 30A referral form (online, print and fax): https://sjchsa.prod.simpligov.com/prod/portal/ShowWorkFlow/AnonymousEmbed/e44b2ae4-3f41-4eb6-8907-78bfbba9bb87"])
U = {
 "c2": ("Call Senior Information & Assistance at 510-577-3530 (or 800-510-2020), M–F 8:30–4:30, or 3-way the patient in. I&A staff make direct referrals. No online referral form.", []),
 "c20": ("Call Information & Assistance at 925-229-8434 (800-510-2020 from a Contra Costa landline). An I&A social worker refers and follows up. No online referral form.", []),
 "c56": ("Call 415-473-INFO (4636), M–F 9–4, or submit the online email form. Home-delivered meals screening also starts on this line.", ["Online email form (One Door Marin): https://onedoormarin.org/get-started"]),
 "c128": ("Call the Aging and Disability Services Hotline, 800-675-8437 or 844-868-0938 (24/7), to refer or consult. IHSS referrals can be submitted online.", ["IHSS online referral: https://www.smchealth.org/home-supportive-services"]),
 "c136": ("Call the Aging and Disability Services Hotline, 800-675-8437 or 844-868-0938 (24/7), and ask for home-delivered meals.", []),
 "c175": ("Call 707-565-INFO (4636), M–F 8–5, email 565INFO@schsd.org, or chat at socoadrh.org. For care management, submit the online Linkages or MSSP application.",
          ["Linkages care management application: https://sonomacounty.gov/health-and-human-services/human-services/older-adults-people-with-disabilities/care-management-for-seniors/linkages-care-management",
           "MSSP application: https://sonomacounty.ca.gov/Human-Services/Adult-and-Aging/Care-Management/Multipurpose-Senior-Services-Program"]),
 "c159": ("Call the Seniors Council at 831-688-0400 or email info@seniorscouncil.org. No online referral form found.", []),
 "c147": ("Call Sourcewise at 408-350-3200, or start online from the Get Started page.", ["Sourcewise get started: https://mysourcewise.com/get-started/"]),
 "c65": ("Call the Area Agency on Aging at 209-385-7550. Referrals accepted from hospitals, family or other services. No online form.", []),
 "c119": SJ,
}
for k in ["c73", "c81", "c89", "c192", "c200", "c208"]: U[k] = AAA4
for k, (how, forms) in U.items():
    r = R[k]; r["refHow"] = how; r["refForm"] = forms
    links = r.get("links") or []
    for f in forms:
        if f.split(": ", 1)[1] not in " ".join(links): links.append(f)
    r["links"] = links; r["updated"] = "2026-12-15"
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(len(U), "updated")
