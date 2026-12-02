"""Build the Class 11 Islamiat (Lazmi) bank and topics from scripts/drafts/isl11.py (PECTAA 2025 book, ALP 2026-27)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import isl11 as d

def build():
    mcq, short = [], []
    for i, q in enumerate(d.MCQ, 1):
        assert len(q["o"]) == 4 and 0 <= q["a"] < 4 and len(set(q["o"])) == 4, q
        mcq.append(dict(id=f"I11-M{i:03d}", diff="easy", status="draft", **q))
    for i, q in enumerate(d.SHORT + d.HADITH_S + d.LONG, 1):
        short.append(dict(id=f"I11-S{i:03d}", diff="medium", status="draft", **q))
    live = {(c, s) for c, ls in d.LESSONS.items() for s, _n, _p, r in ls if not r}
    for q in mcq + short:
        assert (q["ch"], q["sec"]) in live, q
    bank = dict(board="punjab", **{"class": 11}, subject="islamiat", textbook="PECTAA Islamiat (Lazmi) 11 (2025)", mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/punjab-11-islamiat.json", "w"), indent=1, ensure_ascii=False)
    chapters = {str(c): [dict(sec=s, label=f"{c}.{i}", name=n, page=p, removed=r) for i, (s, n, p, r) in enumerate(ls, 1)]
                for c, ls in d.LESSONS.items()}
    json.dump(dict(book="اسلامیات (لازمی) 11، PECTAA 2025", chapters=chapters), open("src/data/topics-punjab-11-islamiat.json", "w"), indent=1, ensure_ascii=False)
    by = {}
    for q in mcq + short: by[(q["kind"], q["ch"])] = by.get((q["kind"], q["ch"]), 0) + 1
    print(len(mcq), "MCQs,", len(short), "other items"); print(sorted(by.items()))

if __name__ == "__main__":
    build()
