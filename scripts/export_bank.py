"""Export a Python question draft into the app's JSON bank format.
Usage: python3 scripts/export_bank.py <draft.py> <out.json>"""
import json, sys
src, out = sys.argv[1], sys.argv[2]
ns = {}; exec(open(src).read(), ns)
def ids(prefix, items):
    n = {}; res = []
    for q in items:
        n[q['ch']] = n.get(q['ch'], 0) + 1
        res.append(f"P9-C{q['ch']}-{prefix}{n[q['ch']]:02d}")
    return res
bank = {"board": "punjab", "class": 9, "subject": "physics", "textbook": "PCTB 2026-27, English medium",
        "mcq": [], "short": [], "long": []}
for i, q in zip(ids("M", ns["MCQ"]), ns["MCQ"]):
    bank["mcq"].append({"id": i, "ch": q["ch"], "sec": q["sec"], "page": q["page"], "diff": q["diff"], "q": q["q"], "o": q["o"], "a": q["a"], "why": q["why"], "status": "draft"})
for i, q in zip(ids("S", ns["SHORT"]), ns["SHORT"]):
    bank["short"].append({"id": i, "ch": q["ch"], "sec": q["sec"], "page": q["page"], "diff": q["diff"], "q": q["q"], "ans": q["ans"], "status": "draft"})
for part, key, marks, kind in (("a", "LONG_A", 4, "descriptive"), ("b", "LONG_B", 5, "numerical")):
    for i, q in zip(ids("L" + part.upper(), ns[key]), ns[key]):
        bank["long"].append({"id": i, "ch": q["ch"], "sec": q["sec"], "page": q["page"], "diff": q["diff"], "part": part, "marks": marks, "kind": kind, "q": q["q"], "ans": q["ans"], "status": "draft"})
json.dump(bank, open(out, "w"), ensure_ascii=False, indent=1)
print({k: len(v) for k, v in bank.items() if isinstance(v, list)})
