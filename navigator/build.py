"""Build the Call Navigator (a separate site from the Resource Referral Prototype).

Reads data/resources.json (the single source of truth, checked every 3 weeks), works out how a
referral is placed for each resource, embeds the data in navigator/template.html, and writes
navigator/dist/call-navigator.html (published as its own artifact page).

Referral paths (shown as badges in the tool):
  sw        You Can Refer: SW calls or submits for the patient (with consent)
  provider  Provider Referral: plan Community Supports referral sent by a provider
  warm      Warm 3-Way Call: SW connects the patient on the line
  form      Patient Applies: patient applies; a licensed provider completes a form
  self      Patient Calls: patient or caregiver calls themselves
"""
import json, re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
D = json.loads((ROOT / "data/resources.json").read_text(encoding="utf-8"))

OVERRIDE = {
    "c99": "sw",    # ACC Rides: Rider Information Form can be faxed/emailed for the patient
    "c227": "sw",   # San Joaquin MOW: form SJ30A by fax
    "c64": "sw",    # Ceres: clinician sends medical referral form
    "s35": "sw",    # Mom's Meals: online Medi-Cal inquiry form (members, providers, caregivers)
    "s11": "sw",    # Pharmacy technician: internal referral
    "c117": "sw",   # SF Project Open Hand Wellness: licensed provider incl. LCSW signs the application
    "c11": "provider", "c29": "provider", "c158": "provider",  # Community Supports meals referrals
}

def ref(r):
    if r["id"] in OVERRIDE:
        return OVERRIDE[r["id"]]
    h = r.get("how") or ""
    if re.search(r"SOC 873|health care certification", h): return "form"
    if re.search(r"provider (sends|submits)|Community Supports", h, re.I): return "provider"
    if re.search(r"SW 3-way|SW on 3-way|warm call", h, re.I): return "warm"
    if re.search(r"SW can refer|\bSW calls|or SW\b|family or SW|caregiver or SW|clinician sends|licensed provider \(MD, NP, PA, RN, LCSW", h): return "sw"
    return "self"

KEEP = ["id", "county", "need", "name", "label", "phone", "medi", "who", "how", "notes", "links", "flag", "summary", "summaryByMedi", "refHow", "refForm"]
def slim(r):
    o = {k: r[k] for k in KEEP if r.get(k) not in (None, "", [])}
    o["ref"] = ref(r)
    return o

data = {"updated": D.get("updated"), "county": [slim(r) for r in D["county"]], "state": [slim(r) for r in D["state"]],
        "opening": D.get("opening"), "closing": D.get("closing")}
html = (ROOT / "navigator/template.html").read_text(encoding="utf-8")
html = html.replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
out = ROOT / "navigator/dist/call-navigator.html"
out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding="utf-8")
from collections import Counter
print("Built", out, Counter(r["ref"] for r in data["county"] + data["state"]))
