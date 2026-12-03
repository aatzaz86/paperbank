"""Topics of the Class 12 Chemistry book (PECTAA 2026, English medium), chapters 17-33, with ALP 2026-27 (Notification 1258)
removals marked. Built from scripts/drafts/chem12_sec.py (provisional sections and pages, see the note there)."""
import json
ns = {}
exec(open("scripts/drafts/chem12_sec.py").read(), ns)
SECMAP, REMOVED = ns["SECMAP"], ns["REMOVED"]
def label(sec):
    return sec.rstrip("ACE") if sec[-1].isalpha() else sec
chapters = {}
for ch in range(17, 34):
    live = [{"sec": s, "label": label(s), "name": n, "page": p, "removed": False} for s, p, n in SECMAP[ch].values()]
    gone = [{"sec": s, "label": s, "name": n, "page": p, "removed": True} for s, p, n in REMOVED.get(ch, [])]
    seen, rows = set(), []
    for t in sorted(live + gone, key=lambda t: (t["page"], t["sec"])):
        if t["sec"] in seen: continue
        seen.add(t["sec"]); rows.append(t)
    chapters[str(ch)] = rows
out = {"book": "Chemistry 12 (PECTAA 2026, English medium)",
       "note": "Topics marked removed are excluded by the ALP 2026-27 notification (1258); listed quick checks and exercise questions in live topics are excluded too. Section numbers and pages of live topics are provisional.",
       "chapters": chapters}
json.dump(out, open("src/data/topics-punjab-12-chemistry.json", "w"), indent=1, ensure_ascii=False)
print(sum(len(v) for v in chapters.values()), "topics", sum(1 for v in chapters.values() for t in v if t["removed"]), "removed")
