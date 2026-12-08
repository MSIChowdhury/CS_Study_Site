"""Copy the two cheat sheet PDFs into the site and record when they were last updated.

Run after rebuilding a cheat sheet (see cheatsheets/), then push the site:
    python3 tools/publish_cheatsheets.py
The PDFs keep the same file names, so the download links never change.
"""

import datetime
import json
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "cheatsheets")
APP = os.path.join(HERE, "..", "site")
SHEETS = [
    {
        "file": "cs1342-cheatsheet-1sheet.pdf",
        "title": "Exam cheat sheet: 1 sheet (2 sides)",
        "use": "For the final, if only one sheet is allowed",
        "about": "Only what needs memorizing: exact results, return values, error causes, f-string and date formats, regex symbols, and a one-line recipe for each analytical question type.",
    },
    {
        "file": "cs1342-cheatsheet-10.pdf",
        "title": "Full cheat sheet: 5 sheets (10 sides)",
        "use": "Study guide: read it before the exam",
        "about": "Every topic from L01–L10 in the same layout (What it is, How to use it, examples with results, traps), plus the exam plan, the analytical recipes, contents and an index.",
    },
]

os.makedirs(os.path.join(APP, "downloads"), exist_ok=True)
old = {}
data_path = os.path.join(APP, "js", "content", "downloads.js")
if os.path.exists(data_path):
    text = open(data_path, encoding="utf-8").read()
    old = {d["file"]: d for d in json.loads(text[text.index("[") : text.rindex("]") + 1])}
for sheet in SHEETS:
    src = os.path.join(SRC, sheet["file"])
    dst = os.path.join(APP, "downloads", sheet["file"])
    changed = not os.path.exists(dst) or open(src, "rb").read() != open(dst, "rb").read()
    if changed:
        shutil.copyfile(src, dst)
    prev = old.get(sheet["file"], {})
    sheet["updated"] = datetime.date.today().isoformat() if changed or "updated" not in prev else prev["updated"]
    sheet["kb"] = round(os.path.getsize(dst) / 1024)
    print(f"{sheet['file']}: {'updated' if changed else 'unchanged'} ({sheet['updated']}, {sheet['kb']} KB)")
with open(data_path, "w", encoding="utf-8") as f:
    f.write("/* The cheat sheet downloads. Written by tools/publish_cheatsheets.py; do not edit by hand. */\n")
    f.write("CS.downloads = " + json.dumps(SHEETS, indent=1, ensure_ascii=False) + ";\n")
