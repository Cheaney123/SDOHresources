"""Eldercare Locator (s29): clearer patient wording (requested by Catherine, 2026-12-29).
It is a national line that works in every state, including California. Number re-confirmed on
eldercare.acl.gov (1-800-677-1116, call or text) on 2026-12-29."""
import json, pathlib
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "resources.json"
d = json.loads(p.read_text())
r = next(x for x in d["state"] if x["id"] == "s29")
r["summary"] = ("Call 800-677-1116 to find senior services anywhere in the U.S. "
                "This is especially helpful if a parent or family member lives in another state.")
r["who"] = "Older adults and families anywhere in the US; especially helpful when a family member lives in another state, and for long-distance caregivers"
r.pop("flag", None)
r["source"] = (r.get("source", "") + "; " if r.get("source") else "") + "eldercare.acl.gov (1-800-677-1116, call or text), checked 2026-12-29"
r["verified"] = r["updated"] = "2026-12-29"
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(json.dumps(r, indent=1))
