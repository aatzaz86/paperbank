"""Build the app's data files from the question drafts.
Usage: python3 scripts/export_bank.py
- src/data/banks/punjab-9-physics.json   (textbook-based questions, chapters 1-9)
- src/data/oldpapers-punjab-9-physics.json (board papers 2022-2025 with repeat counts)
MCQ options are shuffled with a fixed seed so correct answers are spread over a-d."""
import json, random, collections

def load(path):
    ns = {}
    exec(open(path).read(), ns)
    return ns

drafts = [load("scripts/drafts/physics9_ch1_3.py"), load("scripts/drafts/physics9_ch4_9.py")]
bank = {"board": "punjab", "class": 9, "subject": "physics", "textbook": "PCTB 2026-27, English medium",
        "mcq": [], "short": [], "long": []}
count = collections.Counter()

def nid(ch, prefix):
    count[(ch, prefix)] += 1
    return f"P9-C{ch}-{prefix}{count[(ch, prefix)]:02d}"

rng = random.Random(20261128)
for d in drafts:
    for q in d["MCQ"]:
        order = list(range(4))
        rng.shuffle(order)
        opts = [q["o"][i] for i in order]
        bank["mcq"].append({"id": nid(q["ch"], "M"), "ch": q["ch"], "sec": q["sec"], "page": q["page"], "diff": q["diff"],
                            "q": q["q"], "o": opts, "a": order.index(q["a"]), "why": q["why"], "status": "draft"})
    for q in d["SHORT"]:
        bank["short"].append({"id": nid(q["ch"], "S"), "ch": q["ch"], "sec": q["sec"], "page": q["page"], "diff": q["diff"],
                              "q": q["q"], "ans": q["ans"], "status": "draft"})
    for part, key, marks in (("a", "LONG_A", 4), ("b", "LONG_B", 5)):
        for q in d[key]:
            kind = q.get("kind", "descriptive" if part == "a" else "numerical")
            bank["long"].append({"id": nid(q["ch"], "L" + part.upper()), "ch": q["ch"], "sec": q["sec"], "page": q["page"],
                                 "diff": q["diff"], "part": part, "marks": marks, "kind": kind, "q": q["q"], "ans": q["ans"], "status": "draft"})
json.dump(bank, open("src/data/banks/punjab-9-physics.json", "w"), ensure_ascii=False, indent=1)
print("bank:", {k: len(v) for k, v in bank.items() if isinstance(v, list)}, "answers:", collections.Counter(q["a"] for q in bank["mcq"]))

# ---- old papers
op = load("scripts/drafts/oldpapers_p9.py")["PAPERS"]
seen = collections.defaultdict(set)
for p in op:
    for it in p["items"]:
        seen[(it["type"], it["key"])].add(p["id"])
papers = []
for p in sorted(op, key=lambda p: (-p["year"], p["group"])):
    items = []
    for it in p["items"]:
        pids = sorted(seen[(it["type"], it["key"])], reverse=True)
        row = {"id": f"OP-{p['id']}-{it['no']}", "type": it["type"], "no": it["no"], "q": it["q"], "ch": it["ch"], "sec": it["sec"],
               "st": it["st"], "key": it["key"], "asked": len(pids), "papers": pids}
        if it["type"] == "mcq": row.update(o=it["o"], a=it["a"])
        if it["type"] == "long": row.update(marks=it["marks"], part=it["no"][-1])
        items.append(row)
    papers.append({"id": p["id"], "year": p["year"], "group": p["group"], "board": p["board"], "note": p.get("note", ""), "items": items})
out = {"subject": "physics", "class": 9, "board": "punjab",
       "about": "Annual board papers 2022-2025 (old textbook), typed from scans. st: cur = topic in the 2026-27 syllabus, rem = topic removed by ALP 2026-27, old = not in the new book.",
       "papers": papers}
json.dump(out, open("src/data/oldpapers-punjab-9-physics.json", "w"), ensure_ascii=False, indent=1)
print("old papers:", len(papers), "questions:", sum(len(p["items"]) for p in papers))
