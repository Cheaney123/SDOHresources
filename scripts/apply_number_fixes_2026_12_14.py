"""Phone fixes (checked 2026-12-14).
c177 Sonoma paratransit: sctransit.com/paratransit lists 707-565-7433 (RIDE) for applications and questions;
     reservations 707-573-3377 (SCP Rider's Guide, 7/2026). 707-585-7516 is the old number.
c178 Sonoma LIHEAP: North Coast Energy Services pre-screening line 800-233-4480 (MCE LIHEAP page);
     NCES is the CSD LIHEAP provider for Sonoma.
c22  Contra Costa paratransit: 925-680-2134 is a booking line only. Use the countywide Way to Go Contra Costa
     Transportation & Referrals Helpline 855-234-7433 (MTC County Mobility Managers page)."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "resources.json"
d = json.loads(p.read_text())
T = "2026-12-14"
R = {r["id"]: r for r in d["county"]}

r = R["c177"]
r["phone"] = "707-565-7433"
r["notes"] = "Ride reservations after approval: 707-573-3377 (8-5 weekdays, 9-5 weekends). Santa Rosa Paratransit 707-546-1999; Petaluma Paratransit 707-778-4460."
r["summary"] = r["summary"].replace("707-585-7516", "707-565-7433")
r["source"] = "sctransit.com/paratransit; SCP Rider's Guide (7/2026)"

r = R["c178"]
r["phone"] = "800-233-4480"
r["summary"] = r["summary"].replace("707-495-4417", "800-233-4480")
r["source"] = "CA Dept of Community Services & Development provider directory; MCE LIHEAP page (NCES pre-screening line)"

r = R["c22"]
r["label"] = "Paratransit / dial-a-ride – Way to Go Contra Costa helpline (countywide)"
r["name"] = "Way to Go Contra Costa Transportation Helpline"
r["phone"] = "855-234-7433"
r["web"] = "waytogocc.com"
r["links"] = ["https://www.waytogocc.com", "https://countyconnection.com/paratransit"]
r["notes"] = ("Helpline matches the patient to the right paratransit program by city. Central county: County Connection LINK "
              "(applications 925-680-2066, reservations 925-938-7433). East county: Tri Delta Transit. West county: WestCAT / "
              "East Bay Paratransit (510-287-5000).")
r["source"] = "MTC County Mobility Managers page; County Connection paratransit"
r["summary"] = ("Call 855-234-7433. They will help you find the shared-ride van service for your city and apply. "
                "This is for people who have trouble using the regular bus because of a health condition or disability. "
                "The agency has up to 21 days to decide, so apply early. If you have an appointment before then, call the "
                "number on your health plan card to ask about rides.")

for k in ("c177", "c178", "c22"):
    R[k]["verified"] = T; R[k]["updated"] = T
    sbm = R[k].get("summaryByMedi")
    if sbm:
        for m in sbm:
            sbm[m] = sbm[m].replace("707-585-7516", "707-565-7433").replace("707-495-4417", "800-233-4480")
            if k == "c22": sbm[m] = R[k]["summary"]
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print("ok")
