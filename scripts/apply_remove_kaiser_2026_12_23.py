"""Remove Kaiser from every resource (Catherine, 2026-12-23): Sutter Sync has no Kaiser patients and won't.
Also drops the Kaiser line from the shared Medi-Cal rides flag and notes."""
import json, pathlib, re
p = pathlib.Path(__file__).resolve().parents[1] / "data" / "resources.json"
d = json.loads(p.read_text())
T = "2026-12-23"
K = r"Kaiser(?: \(from Jan 2027\))? 855-839-7613"
changed = []
for r in d["county"] + d["state"]:
    before = json.dumps(r, ensure_ascii=False)
    for f in ("phone", "summary"):
        s = r.get(f)
        if not s:
            continue
        s = re.sub(r"; " + K, "", s)
        s = re.sub(K + r"; ", "", s)
        s = re.sub(r"(ask for a ride): " + K + r"\.", r"\1.", s)
        r[f] = s
    if r.get("flag"):
        r["flag"] = r["flag"].replace("Other plans show their member services line; the Kaiser ride line is not confirmed.",
                                      "Other plans show their member services line.")
        r["flag"] = r["flag"].replace(" The Kaiser ride line is not confirmed.", "")
    if r.get("notes"):
        r["notes"] = r["notes"].replace(" Kaiser Medi-Cal members: ask Kaiser (855-839-7613) about its MTM provider.", "")
        r["notes"] = r["notes"].replace(" DHCS says Kaiser Permanente starts serving Monterey Medi-Cal members in January 2027.", "")
    if json.dumps(r, ensure_ascii=False) != before:
        r["updated"] = T
        changed.append(r["id"])
left = [r["id"] for r in d["county"] + d["state"] if "Kaiser" in json.dumps(r)]
if left:
    raise SystemExit(f"Kaiser still in {left}")
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print("changed", len(changed), changed)
