"""Build the Class 9 English bank, topics and (empty) old papers from scripts/drafts/eng9_*.py.
Unit 0 = English Grammar and Composition 9-10; units 5, 8 and 10 are removed for 2027 (ALP)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import eng9_grammar as g, eng9_units as u
from lang_topics import SEC, topics_json

def build():
    mcq, short = [], []
    n = {"m": 0, "s": 0}
    for q in g.MCQ + u.MCQ:
        n["m"] += 1
        assert len(q["o"]) == 4 and 0 <= q["a"] < 4, q
        mcq.append(dict(id=f"E9-M{n['m']:03d}", diff="easy", status="draft", **q))
    for q in g.SHORT + u.SHORT:
        n["s"] += 1
        short.append(dict(id=f"E9-S{n['s']:03d}", diff="medium", status="draft", **q))
    for q in mcq + short:
        assert q["ch"] not in (5, 8, 10), q
    for q in mcq + short:
        q["sec"] = SEC["english"](q)
    bank = dict(board="punjab", **{"class": 9}, subject="english", textbook="PCTB English 9 (2025-26) + English Grammar and Composition 9-10", mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/punjab-9-english.json", "w"), indent=1, ensure_ascii=False)
    names = {0: "Grammar and Composition 9-10", 1: "The Saviour of Mankind", 2: "Patriotism", 3: "Daffodils (poem)", 4: "Hazrat Asma (R.A.)",
             5: "Women Empowerment through Entrepreneurship", 6: "The Value of Time", 7: "If (poem)", 8: "The Impact of Globalisation on Culture and Economy",
             9: "Quality Education: A Key to Success", 10: "The Silent Predator and the Majestic Prey", 11: "The Dear Departed (one-act play)"}
    pages = {0: 1, 1: 1, 2: 16, 3: 31, 4: 49, 5: 58, 6: 72, 7: 86, 8: 93, 9: 106, 10: 120, 11: 132}
    topics = topics_json("english", names, pages, mcq + short, (5, 8, 10))
    json.dump(dict(book="English 9 (PCTB 2025-26) and English Grammar and Composition 9-10", chapters=topics), open("src/data/topics-punjab-9-english.json", "w"), indent=1)
    json.dump(dict(papers=[]), open("src/data/oldpapers-punjab-9-english.json", "w"))
    kinds = {}
    for q in mcq + short: kinds[q["kind"]] = kinds.get(q["kind"], 0) + 1
    print(len(mcq), "MCQs,", len(short), "other items:", kinds)

if __name__ == "__main__":
    build()
