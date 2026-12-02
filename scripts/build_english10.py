"""Build the Class 10 English bank, topics and (empty) old papers from scripts/drafts/eng10_*.py.
Unit 0 = English Grammar and Composition 9-10; units 4, 7 and 10 are removed for 2027 (ALP)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import eng10_grammar as g, eng10_units as u
from lang_topics import SEC, topics_json

def build():
    mcq, short = [], []
    n = {"m": 0, "s": 0}
    for q in g.MCQ + u.MCQ:
        n["m"] += 1
        assert len(q["o"]) == 4 and 0 <= q["a"] < 4, q
        mcq.append(dict(id=f"E10-M{n['m']:03d}", diff="easy", status="draft", **q))
    for q in g.SHORT + u.SHORT:
        n["s"] += 1
        short.append(dict(id=f"E10-S{n['s']:03d}", diff="medium", status="draft", **q))
    for q in mcq + short:
        assert q["ch"] not in (4, 7, 10), q
    for q in mcq + short:
        q["sec"] = SEC["english"](q)
    bank = dict(board="punjab", **{"class": 10}, subject="english", textbook="PECTAA English 10 (2026-27) + English Grammar and Composition 9-10", mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/punjab-10-english.json", "w"), indent=1, ensure_ascii=False)
    names = {0: "Grammar and Composition 9-10", 1: "Hazrat Muhammad's (PBUH) Social Reforms for the Rights of Women, Orphans and Slaves", 2: "My Beloved Pakistan (poem)",
             3: "Digital Globalisation Transforming the English Language", 4: "The Earth: Act Now for Tomorrow", 5: "The Happy Prince", 6: "Drug Abuse",
             7: "Time (poem)", 8: "Pollution-Free Pakistan with Greenery All Around", 9: "The Road Not Taken (poem)", 10: "The Three Questions"}
    pages = {0: 1, 1: 1, 2: 16, 3: 26, 4: 38, 5: 48, 6: 63, 7: 72, 8: 80, 9: 91, 10: 103}
    topics = topics_json("english", names, pages, mcq + short, (4, 7, 10), en_poems=(2, 7, 9))
    json.dump(dict(book="English 10 (PECTAA 2026-27) and English Grammar and Composition 9-10", chapters=topics), open("src/data/topics-punjab-10-english.json", "w"), indent=1)
    pass  # old papers: scripts/build_oldpapers_lang9.py
    kinds = {}
    for q in mcq + short: kinds[q["kind"]] = kinds.get(q["kind"], 0) + 1
    print(len(mcq), "MCQs,", len(short), "other items:", kinds)

if __name__ == "__main__":
    build()
