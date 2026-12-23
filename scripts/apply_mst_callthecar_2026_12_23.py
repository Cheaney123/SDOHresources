"""Catherine confirmed (2026-12-23): Call the Car 833-244-1678 is current for Central California Alliance;
MST RIDES line is 1-888-MST-BUS1 (1-888-678-2871), Mon-Fri 8-5, TDD 831-393-8111."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "resources.json"
d = json.loads(p.read_text())
R = {r["id"]: r for r in d["county"]}
T = "2026-12-23"
m = R["c239"]
m["phone"] = "1-888-MST-BUS1 (1-888-678-2871), Mon\u2013Fri 8\u20135"
m["notes"] = m["notes"].replace("TTY 831-393-8111", "TDD 831-393-8111")
m["flag"] = None
m["summary"] = m["summary"].replace("Call MST at 888-678-2871 to ask", "Call MST at 1-888-MST-BUS1 (1-888-678-2871), Monday to Friday, 8 to 5, to ask")
m["refHow"] = m["refHow"].replace("Call MST Mobility at 888-678-2871 or email", "Call MST at 1-888-MST-BUS1 (1-888-678-2871), Mon\u2013Fri 8\u20135, or email")
m["source"] += "; confirmed by Catherine Heaney 2026-12-23"
m["verified"] = m["updated"] = T
c = R["c244"]
c["flag"] = None
c["source"] += "; Call the Car number confirmed by Catherine Heaney 2026-12-23"
c["verified"] = c["updated"] = T
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(m["phone"], "|", m["summary"][:110], "|", m["refHow"][:90])
