#!/usr/bin/env python3
"""Pass B helper: add records from a JSON list file in groups of 5, committing each group.
Usage: python3 tools/batch_b.py passB/pages/batch.json"""
import json, sys, subprocess
recs = json.load(open(sys.argv[1], encoding="utf-8"))
for i in range(0, len(recs), 5):
    grp = recs[i:i+5]
    subprocess.run(["python3", "tools/add_record.py", "passB/text.json"], input=json.dumps(grp, ensure_ascii=False), text=True, check=True)
    pages = sorted({p for r in grp for p in r["scan_page"]})
    pr = f"{pages[0]}" if len(pages) == 1 else f"{pages[0]}-{pages[-1]}"
    subprocess.run(["git", "add", "passB", "tools"], check=True)
    subprocess.run(["git", "-c", "user.name=Cory Svensson", "-c", "user.email=cleanroom@example.invalid", "commit", "-qm",
                    f"Pass B: units {grp[0]['n']}-{grp[-1]['n']} (scan pp. {pr})"], check=True)
print("done")
