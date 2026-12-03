"""Build the Class 11 English bank and topics from scripts/drafts/eng11_*.py.
Unit 0 = English Grammar and Composition 11-12; units 4, 7, 9 and 12 are removed for 2027 (ALP 1239)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import eng11_grammar as g, eng11_units as u
from lang_topics import SEC, topics_json

def build():
    mcq, short = [], []
    for i, q in enumerate(g.MCQ + u.MCQ, 1):
        assert len(q["o"]) == 4 and 0 <= q["a"] < 4 and len(set(q["o"])) == 4, q
        mcq.append(dict(id=f"E11-M{i:03d}", diff="easy", status="draft", **q))
    for i, q in enumerate(g.SHORT + u.SHORT, 1):
        short.append(dict(id=f"E11-S{i:03d}", diff="medium", status="draft", **q))
    for q in mcq + short:
        assert q["ch"] not in (4, 7, 9, 12), q
        q["sec"] = SEC["english"](q)
    bank = dict(board="punjab", **{"class": 11}, subject="english", textbook="PECTAA English 11 (2025) + English Grammar and Composition 11-12", mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/punjab-11-english.json", "w"), indent=1, ensure_ascii=False)
    names = {0: "Grammar and Composition 11-12", 1: "Khatam-un-Nabiyeen Hazrat Muhammad (PBUH)", 2: "Responsibility of the Youth in Nation-Building",
             3: "A Bird Came Down the Walk (poem)", 4: "Team Moon", 5: "Impact of Global Warming on Pakistan", 6: "The Echoing Green (poem)",
             7: "What You Do is What You Are", 8: "Clean Water", 9: "Freedom (poem)", 10: "The Punishment of Shahpesh, the Persian, on Khipil, the Builder",
             11: "Those Winter Sundays (poem)", 12: "The Impact of AI on Society, Human Relationships, and Ethics", 13: "Ruba'iyat (poem)",
             14: "The End of the Beginning (play)"}
    pages = {0: 1, 1: 1, 2: 13, 3: 25, 4: 42, 5: 56, 6: 75, 7: 82, 8: 95, 9: 105, 10: 114, 11: 124, 12: 131, 13: 139, 14: 144}
    topics = topics_json("english", names, pages, mcq + short, (4, 7, 9, 12), en_poems=(3, 6, 9, 11, 13))
    json.dump(dict(book="English 11 (PECTAA 2025) and English Grammar and Composition 11-12", chapters=topics), open("src/data/topics-punjab-11-english.json", "w"), indent=1)
    kinds = {}
    for q in mcq + short: kinds[q["kind"]] = kinds.get(q["kind"], 0) + 1
    print(len(mcq), "MCQs,", len(short), "other items:", kinds)

if __name__ == "__main__":
    build()
