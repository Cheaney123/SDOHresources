# Call Navigator

A separate site from the Resource Referral Prototype, for use **during a phone call**. No PHI: nothing typed is saved, and the
progress note keeps Epic tokens (@ADDRESSFULL1@, @HOMEPHONE@) and unanswered SmartLists ({...}) for Epic to fill.

- Live page: https://claude.ai/artifact/JmxrsToEo3k5cTW958wJ8b (artifact slug 8ff28208-7dc2-414c-9319-6d6aa2ea29fc)
- Data: built from `data/resources.json`, the same file behind the main site and the spreadsheet.
- Build: `python3 navigator/build.py` → `navigator/dist/call-navigator.html` (not committed)
- Test: `CHROME_PATH=/usr/bin/google-chrome python3 navigator/test_navigator.py`
- Publish: republish `navigator/dist/call-navigator.html` as `index.html` to the artifact slug above.

Referral paths (badges) are worked out in `build.py` from each resource's "how" text, with overrides listed there.
