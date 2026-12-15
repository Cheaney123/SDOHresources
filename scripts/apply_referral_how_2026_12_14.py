"""Add SW-facing referral steps (refHow) and online referral/application forms (refForm) for resources the SW can
refer to, from each program's own website (checked 2026-12-14). refForm entries are also added to links."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "resources.json"
d = json.loads(p.read_text())
R = {r["id"]: r for r in d["county"] + d["state"]}
U = {
 "c97": ("Call 916-444-9533 (M–F 8–3:30) for the phone screening; a case manager then schedules a home visit. Waitlist likely. No online form.", []),
 "c155": ("Submit the online Meals on Wheels Interest Form, or call 408-350-3200 option 1. A nutrition coordinator does a phone intake, usually within 24–48 hours.", ["Meals on Wheels interest form: https://mysourcewise.com/meals-on-wheels-form/"]),
 "c219": ("Submit the online application (choose 'No – someone else' and add your organization), or call the nutrition team at 925-937-8607. Age 60+, Contra Costa only.", ["Online meals application: https://www.mowdiabloregion.org/apply-meals"]),
 "c234": ("Call 530-662-7035 or email welcome@mowyolo.org to request an intake with the Programs Department. No online form.", []),
 "c226": ("Call Seniors First at 530-889-9500 to enroll (age 60+, homebound, Placer County). No online form.", []),
 "c230": ("Submit the online Request Meals form and choose 'Referring', or call 707-425-0638.", ["Online request meals form: https://www.mealsonwheelssolano.org/request-meals/"]),
 "c229": ("Submit the online client application (fill in the Referral Name/Agency section), or call 831-464-3180 ext. 100.", ["Online client application: https://communitybridges.org/meals-on-wheels-client-application/"]),
 "c231": ("Council on Aging (most of Sonoma County, not Petaluma/Penngrove): call 707-525-0143 ext. 135 for Meals on Wheels intake. No online form.", []),
 "c225": ("Western Nevada County: call Gold Country Meals on Wheels at 530-446-6853; after a short screening a case manager visits or assesses by phone. No online form.", []),
 "c228": ("Santa Barbara/Goleta: use the Sign Up page or call 805-683-1565 (M–F 9–11:30). Santa Maria Valley: use the contact form ('I am interested in receiving meals') or call 805-938-1200.", ["Santa Barbara sign-up: https://www.mealsonwheelssb.org/get-meals.html", "Santa Maria Valley contact form: https://mealsonwheelssmv.org/contact/"]),
 "c224": ("Call the Area Agency on Aging at 209-385-7550. Referrals accepted from hospitals, family or other services; staff complete an eligibility assessment. No online form.", []),
 "c227": ("Fill out the online Adult Services Referral Form (SJ 30A), then print and fax it to 209-932-2663, or call Information & Assistance at 209-468-1104.", ["SJ 30A referral form (online, print and fax): https://sjchsa.prod.simpligov.com/prod/portal/ShowWorkFlow/AnonymousEmbed/e44b2ae4-3f41-4eb6-8907-78bfbba9bb87"]),
 "c99": ("Complete the Rider Information Form (Non-Assisted, or Assisted/Private) and fax it to 916-393-9128 or email rides@accsv.org. Questions: 916-393-7433.", ["Rider form, non-assisted (PDF): https://www.accsv.org/wp-content/uploads/2024/11/Rider-Intake-Form-Non-Assisted-Riders-10.24.pdf", "Rider form, assisted or private ride (PDF): https://www.accsv.org/wp-content/uploads/2024/11/Rider-Intake-Form-Private-Rides-or-Assisted-Riders-10.24.pdf"]),
 "c113": ("Call IOA Connect at 415-750-4111 (8–5). IOA's online professional referral form is listed as coming soon. Main office fax: 415-750-5338.", []),
 "c117": ("Wellness Program is not taking new referrals except after recent major surgery (within 30 days of discharge). A licensed provider (LCSW included) completes the SF Wellness application; verbal patient consent is acceptable. Send by secure email or fax (on the form) with the discharge summary.", ["SF Wellness application (PDF): https://www.openhand.org/sites/openhand.org/files/NEW%20CLIENT%20-%20Wellness%20Program%20Application%20-%20SF.pdf"]),
 "c11": ("Alameda Alliance members: a licensed medical provider completes the Alameda Alliance Community Supports referral form and sends it by secure email to the plan, with documentation from the last 6 months. Confirm the plan accepts an LCSW referral.", ["Alameda Alliance referral form (PDF): https://www.openhand.org/sites/openhand.org/files/AAH-CS_POH_Referral%20%281%29_0.pdf"]),
 "c158": ("SCFHP members: complete the SCFHP Community Supports Meals referral form and send by secure email to CS@scfhp.com or fax 408-874-1985. Review takes up to 5 business days.", []),
 "c64": ("Complete the Ceres Medical Referral Form and email clientcareteam@ceresproject.org or fax (HIPAA) 707-324-3828. The care team calls within 48 hours; meals start within 2 weeks if eligible (qualifying diagnoses include heart disease).", []),
 "c183": ("Complete the Ceres Medical Referral Form and email clientcareteam@ceresproject.org or fax (HIPAA) 707-324-3828. The care team calls within 48 hours; meals start within 2 weeks if eligible (qualifying diagnoses include heart disease).", []),
 "s35": ("Medi-Cal: submit the online Community Supports inquiry form (about 6 minutes) or call 888-701-5279. Medicare Advantage or commercial: patient calls plan member services to ask about a meal benefit.", []),
 "c4": ("Send the ADA Eligibility Application (PDF), or email Certification.EastBayPT@transdev.com for a DocuSign version. Call 510-287-5000, option 5, to schedule the required in-person interview.", ["ADA eligibility application (PDF): https://eastbayparatransit.org/wp-content/uploads/2026/06/ADAEligibilityApplicationLongFormENGJUN2026.pdf", "Eligibility steps: https://eastbayparatransit.org/eligibility/"]),
 "c149": ("Complete the Eligibility Data Card (online form or PDF on the ACCESS page) and fax to 408-238-1015 or mail it. A 30-minute phone interview follows; decision within 21 days. Eligibility line: 408-321-2381.", ["ACCESS eligibility data card: https://vta.org/access"]),
 "c91": ("Have the patient's physician or other professional complete the Professional Verification Form, then submit the online application with it uploaded. Help: Accessible Services 916-557-4685.", ["Online ADA application: https://www.sacrt.com/application-for-ada-paratransit-eligibility/", "Professional Verification Form and steps: https://www.sacrt.com/accessible-services/"]),
 "c130": ("Send the Paratransit Application, or call 650-366-4856 to apply.", ["Redi-Wheels application: https://www.samtrans.com/media/34041"]),
 "c103": ("Send the ADA paratransit application; eligibility questions go to the Mobility Management Center, 415-351-7053 (M–F 9–4:45).", ["ADA paratransit application: https://www.sfmta.com/reports/applications-ada-paratransit-service"]),
 "c58": ("Start with the online Marin Access Intake Form (linked on the Marin Access page). Travel Navigators: 415-454-0902 or travelnavigator@marinaccess.org.", ["Marin Access intake: https://marintransit.gov/marin-access"]),
 "c22": ("Call the Way to Go helpline (855-234-7433 or 925-284-6109) to match the patient to the right paratransit program for their city, or use the online contact form.", ["Way to Go contact form: https://waytogocc.com/contact"]),
 "c161": ("Apply online at ADAride with a health care verification form; ADAride 877-232-7433 (M–F 8–4). The 21-day decision starts when both are received.", ["ADAride online application: https://www.adaride.com"]),
 "c67": ("Apply online at ADAride with a health care verification form; ADAride 877-232-7433 (M–F 8–4).", ["ADAride online application: https://www.adaride.com"]),
 "c169": ("Call the Mobility Call Center at 800-535-6883 (M–F 8–5) for the ADA eligibility process; program details online.", ["ADA eligibility program: https://solanomobility.org/people-with-disabilities/ada-eligibility-program/"]),
 "c202": ("Send the Yolobus Special application (PDF). Help with the form or booking: 530-666-2877.", ["Yolobus Special application (PDF): https://yolobus.com/wp-content/uploads/2022/03/YolobusSpecial-Application-2013-EN.pdf"]),
 "c194": ("Seniors 65+ ride with a photo ID. Riders with a disability send the Disabled Certification Application; for ADA priority service send the ADA Paratransit Eligibility Application. Reservations: 530-742-2877.", ["Disabled certification application (PDF): https://www.yubasuttertransit.com/files/4600dffa3/Disability+Cert+Form+6-1-17_new+branding+01-26.pdf", "ADA eligibility application (PDF): https://www.yubasuttertransit.com/files/8d3f6adc9/ADA+Paratransit+Eligibility+Application+JUN+2015+_updated.pdf"]),
 "c141": ("Submit the New Passenger Application online, or call 805-681-1181.", ["New passenger application: https://www.easylift.org/dial-a-ride/new-passenger-application/"]),
 "c14": ("Send the ADA Paratransit Certification Application, or apply by phone (Amador Transit faxes the form to the patient's provider). Return it with the professional verification. 209-267-9395.", ["Certification application (PDF): https://amadortransit.com/wp-content/uploads/2023/08/DAR-Application-NEW2023.pdf"]),
 "c75": ("Send the ADA application (fillable PDF). Questions: Nevada County Transit 530-477-0103; reservations Nevada County Now 530-271-7433.", ["ADA application, fillable (PDF): https://www.nevadacountyconnects.com/DocumentCenter/View/54840"]),
 "c83": ("Submit the online ADA application (Spare Eligibility). Questions: 530-745-7570. Dial-A-Ride reservations: 916-745-7560, at least a day ahead.", ["Online ADA application: https://my.sparelabs.com/pra"]),
 "c122": ("Call 209-242-9965 to schedule the required in-person interview; RTD gives a free ride to the interview if needed. No online application.", []),
 "c177": ("Send the Paratransit Application (PDF) by email to sct-paratransit@sonomacounty.gov, mail or in person. Questions: 707-565-7433. Decision within 21 days.", ["Paratransit application (PDF): https://sctransit.com/wp-content/uploads/2026/06/County-wide-Paratransit-Application-English-6-1-2026.pdf"]),
 "c41": ("Call El Dorado Transit at 530-642-5383 to register (age 60+ or disability). No online form found.", []),
 "c50": ("Reservations: 707-263-3334. ADA certification details are on the ADA Services page.", ["ADA services: https://laketransit.org/ada-services/"]),
 "c32": ("Call 707-308-7433 at least one day ahead to reserve.", []),
}
for k, (how, forms) in U.items():
    r = R[k]; r["refHow"] = how; r["refForm"] = forms
    links = r.get("links") or []
    for f in forms:
        if f.split(": ", 1)[1] not in " ".join(links): links.append(f)
    r["links"] = links
    r["updated"] = "2026-12-14"
# Project Open Hand SF Wellness: referral limits
R["c117"]["notes"] = ((R["c117"].get("notes") or "") + " As of Dec 2026 the SF Wellness Program takes new referrals only after recent major surgery (within 30 days of discharge).").strip()
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(len(U), "updated")

# Forms already in links: show them as referral form buttons too
d = json.loads(p.read_text()); R = {r["id"]: r for r in d["county"] + d["state"]}
for k, key in {"s35": "inquiry.momsmeals.com", "c158": "community-supports_meals-referral-form", "c64": "Ceres-Medical-Referral-Form", "c183": "Ceres-Medical-Referral-Form", "c29": "cchealth.org"}.items():
    R[k]["refForm"] = [l for l in R[k].get("links", []) if key in l]
R["c29"]["refHow"] = "CCHP members: provider submits the CCHP Community Supports medically tailored meals referral (CCHPCalAIMReferrals@cchealth.org or the CCHP provider portal)."
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print({k: len(R[k]["refForm"]) for k in ["s35", "c158", "c64", "c183", "c29"]})
