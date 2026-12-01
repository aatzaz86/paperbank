"""Build the Class 9 Tarjuma-tul-Quran bank, topics and (empty) old papers from scripts/drafts/tq9.py."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import tq9 as t
from lang_topics import SEC, topics_json

def build():
    mcq, short = [], []
    for i, q in enumerate(t.MCQ, 1):
        assert len(q["o"]) == 4 and 0 <= q["a"] < 4 and len(set(q["o"])) == 4, q
        mcq.append(dict(id=f"T9-M{i:03d}", diff="easy", status="draft", **q))
    for i, q in enumerate(t.SHORT, 1):
        short.append(dict(id=f"T9-S{i:03d}", diff="medium", status="draft", **q))
    for q in mcq + short:
        q["sec"] = SEC["tarjuma"](q)
    bank = dict(board="punjab", **{"class": 9}, subject="tarjuma", textbook="PCTB Tarjuma-tul-Quran-il-Majeed 9 (2022)", mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/punjab-9-tarjuma.json", "w"), indent=1, ensure_ascii=False)
    topics = topics_json("tarjuma", {c: f"سورۃ {v[0]}" for c, v in t.SURAH.items()}, {c: v[3] for c, v in t.SURAH.items()}, mcq + short)
    json.dump(dict(book="ترجمۃ القرآن المجید 9، PCTB 2022", chapters=topics), open("src/data/topics-punjab-9-tarjuma.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(papers=[]), open("src/data/oldpapers-punjab-9-tarjuma.json", "w"))
    kinds = {}
    for q in mcq + short: kinds[q["kind"]] = kinds.get(q["kind"], 0) + 1
    print(len(mcq), "MCQs,", len(short), "other items:", kinds)

if __name__ == "__main__":
    build()
