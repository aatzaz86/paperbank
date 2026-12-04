"""Build the Class 12 English bank and topics from scripts/drafts/eng12_*.py.
Unit 0 = English Grammar and Composition 11-12; units 2, 3, 6, 8 and 12 are removed for 2027 (ALP 1258)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import eng12_grammar as g, eng12_units as u
from lang_topics import SEC, topics_json

def build():
    mcq, short = [], []
    for i, q in enumerate(g.MCQ + u.MCQ, 1):
        assert len(q["o"]) == 4 and 0 <= q["a"] < 4 and len(set(q["o"])) == 4, q
        mcq.append(dict(id=f"E12-M{i:03d}", diff="easy", status="draft", **q))
    for i, q in enumerate(g.SHORT + u.SHORT, 1):
        short.append(dict(id=f"E12-S{i:03d}", diff="medium", status="draft", **q))
    for q in mcq + short:
        assert q["ch"] not in (2, 3, 6, 8, 12), q
        q["sec"] = SEC["english"](q)
    bank = dict(board="punjab", **{"class": 12}, subject="english", textbook="PECTAA English 12 (2026-27) + English Grammar and Composition 11-12", mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/punjab-12-english.json", "w"), indent=1, ensure_ascii=False)
    names = {0: "Grammar and Composition 11-12", 1: "Journey to Taif", 2: "The Last Lesson", 3: "On His Blindness (poem)",
             4: "The Power of Digital Learning", 5: "The Giving Tree", 6: "The Fun They Had", 7: "Because I Could Not Stop for Death (poem)",
             8: "The Devoted Friend", 9: "The Doll's House", 10: "All the World's a Stage (poem)", 11: "A Letter to God",
             12: "A Visit to the Swat Valley", 13: "The Pearl (novel)"}
    pages = {0: 1, 1: 1, 2: 8, 3: 17, 4: 23, 5: 33, 6: 39, 7: 45, 8: 50, 9: 62, 10: 73, 11: 81, 12: 88, 13: 97}
    topics = topics_json("english", names, pages, mcq + short, (2, 3, 6, 8, 12), en_poems=(3, 7, 10))
    json.dump(dict(book="English 12 (PECTAA 2026-27) and English Grammar and Composition 11-12", chapters=topics), open("src/data/topics-punjab-12-english.json", "w"), indent=1)
    kinds = {}
    for q in mcq + short: kinds[q["kind"]] = kinds.get(q["kind"], 0) + 1
    print(len(mcq), "MCQs,", len(short), "other items:", kinds)

if __name__ == "__main__":
    build()
