"""Add Colusa County to the staff app (Catherine, 2026-12-29), so the staff app,
CommunityRx and the Call Navigator carry the same resources. Patient wording matches CommunityRx.
Tulare records were researched 2026-12-22; Tuolumne 2026-12-29 (sources in each record)."""
import json, pathlib, re, sys, copy
root = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "scripts"))
from _tuolumne_records_2026_12_29 import TUO, MEDI_RIDES
from _colusa_records_2026_12_29 import COL
p = root / "data" / "resources.json"
d = json.loads(p.read_text())
TUL = [r for r in d["county"] if r["county"] == "Tulare"]  # already added on 2026-12-29; kept as-is
R = {r["id"]: r for r in d["county"]}
d["county"] = [r for r in d["county"] if r["county"] != "Colusa"]
n = max(int(r["id"][1:]) for r in d["county"])
STAFF = ("who", "how", "zcodes")
def tpl(src, **kw):
    t = {k: R[src].get(k) for k in STAFF}; t.update(kw); return t
def web(links):
    for l in links:
        m = re.search(r"https?://([^\s)]+)", l)
        if m and "benefitscal" not in m.group(1) and "cdss.ca.gov" not in m.group(1): return m.group(1).rstrip("/")
    return None
def staff(r):
    nm, need = r["name"], r["need"]
    if need.startswith("Aging"): return tpl("c12", label=f"Senior information & assistance – {nm}")
    if "Meals on Wheels" in nm or "Home-Delivered" in nm or "Homebound" in nm:
        return tpl("c218", label=f"Home-delivered meals – {nm}", how="Patient or caregiver calls to register; an assessment is usually required before meals start.")
    if need == "Food": return tpl("c13", label=f"Food bank / pantry – {nm}")
    if "Medi-Cal Rides" in nm:
        t = {k: R["c199" if "Partnership" in r["phone"] else "c19"].get(k) for k in ("label","who","how","web","notes","source","flag","zcodes")}; return t
    if need == "Transportation":
        return tpl("c14", label=f"Dial-a-ride / paratransit – {nm}", who="Older adults and people with disabilities (see eligibility in the patient text); any insurance",
                   how="Check MA plan transportation benefit first. Patient (or SW on 3-way) calls to book; book at least a day ahead.")
    if "Caregiver Resource" in nm: return tpl("c16", label=f"Caregiver support & respite – {nm}")
    if "IHSS" in nm: return tpl("c18", label=f"In-home help for Medi-Cal members (IHSS) – {nm}")
    if need == "Utilities":
        if "CARE" in nm and "Energy" not in nm:
            return {"label": f"Utility bill discount – {nm}", "who": "Income-based; SCE customers", "how": "Patient applies online or by phone. Also screen for LIHEAP (county agency) and Medical Baseline.", "zcodes": R["c15"]["zcodes"]}
        return tpl("c15", label=f"Energy bill help (LIHEAP) – {nm}")
    if need == "Behavioral health":
        t = {k: R["c17"].get(k) for k in ("medi","who","how","zcodes")}; t["label"] = f"Mental health access & crisis line – {nm}"
        ph = re.search(r"\d{3}-\d{3}-\d{4}", r["phone"]).group(0)
        t["summaryByMedi"] = {"yes": f"If you have Medi-Cal, call {ph} to get connected to county mental health care, like counseling.",
            "no": R["c17"]["summaryByMedi"]["no"],
            "unsure": f"If you have Medi-Cal, call {ph} to get connected to county mental health care. If you have Medicare or other insurance, ask your doctor for a referral or call the number on your plan card."}
        return t
    if "211" in nm: return tpl("c98", label=f"2-1-1 (housing, utility and food help) – {nm}")
    if "Legal" in nm:
        return {"label": f"Free legal help – {nm}", "who": "Low-income residents; ask about senior and health-coverage help", "how": "Patient calls for housing/eviction, public benefits and health coverage problems.", "zcodes": R["c216"]["zcodes"]}
    raise SystemExit("no template for " + nm)
added = []
for county, recs in (("Colusa", COL),):
    for r in recs:
        n += 1
        rec = {"id": f"c{n}", "county": county}
        rec.update({k: v for k, v in r.items() if k not in ("id", "county", "verified")})
        st = staff(r)
        if "Medi-Cal Rides" in r["name"] and county != "Colusa": rec["summary"] = MEDI_RIDES  # same wording as other counties; numbers in the text
        for k, v in st.items():
            if k == "medi" and r.get("medi") and r["need"] != "Behavioral health": continue
            rec.setdefault(k, v) if k in ("source", "flag") else rec.__setitem__(k, v)
        rec.setdefault("web", web(r["links"])); rec.setdefault("notes", None); rec.setdefault("flag", None)
        rec["verified"] = r.get("verified", "2026-12-29"); rec["updated"] = "2026-12-29"
        d["county"].append(rec); added.append((rec["id"], county, rec["name"]))
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
for a in added: print(*a)
