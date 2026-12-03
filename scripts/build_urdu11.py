"""Build the Class 11 Urdu bank and topics from scripts/drafts/urdu10.py .
Unit 0 = اُردو قواعد و انشا; lessons 7, 12, 17 and 18 are removed for 2027 (ALP 1239)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import urdu11 as u
from lang_topics import SEC, topics_json

REMOVED = (7, 12, 17, 18)

def build():
    mcq, short = [], []
    for i, q in enumerate(u.MCQ, 1):
        assert len(q["o"]) == 4 and 0 <= q["a"] < 4 and len(set(q["o"])) == 4, q
        mcq.append(dict(id=f"U11-M{i:03d}", diff="easy", status="draft", **q))
    for i, q in enumerate(u.SHORT, 1):
        short.append(dict(id=f"U11-S{i:03d}", diff="medium", status="draft", **q))
    for q in mcq + short:
        assert q["ch"] not in REMOVED, q
        q["sec"] = SEC["urdu"](q)
    bank = dict(board="punjab", **{"class": 11}, subject="urdu", textbook="PECTAA اُردو 11 + اُردو قواعد و انشا 11-12", mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/punjab-11-urdu.json", "w"), indent=1, ensure_ascii=False)
    names = {0: "اُردو قواعد و انشا", 1: "حمد", 2: "نعت", 3: "اخلاقِ نبوی ﷺ", 4: "فاقہ میں روزہ", 5: "مکاتیبِ غالب", 6: "ایک اُستاد عدالت کے کٹہرے میں",
             7: "چارپائی", 8: "اور پاکستان بن گیا", 9: "نیا قانون", 10: "دہلیز", 11: "تاریخ کا کفن", 12: "پاکستانی زبانیں اور ان کا باہمی رشتہ",
             13: "اے وادیِ لولاب!", 14: "او دیس سے آنے والے بتا!", 15: "آزادی", 16: "اخلاص", 17: "کھڑا ڈنر", 18: "غزل (میر تقی میر)",
             19: "غزل (فراق گورکھپوری)", 20: "غزل (منیر نیازی)", 21: "غزل (احمد فراز)", 22: "غزل (پروین شاکر)"}
    pages = {0: 1, 1: 2, 2: 6, 3: 12, 4: 21, 5: 30, 6: 37, 7: 45, 8: 51, 9: 60, 10: 71, 11: 81, 12: 91, 13: 99, 14: 103, 15: 108, 16: 113, 17: 117,
             18: 122, 19: 127, 20: 132, 21: 137, 22: 141}
    topics = topics_json("urdu", names, pages, mcq + short, REMOVED, cls=11)
    json.dump(dict(book="اُردو 11 (PECTAA) and اُردو قواعد و انشا 11-12", chapters=topics), open("src/data/topics-punjab-11-urdu.json", "w"), indent=1, ensure_ascii=False)
    kinds = {}
    for q in mcq + short: kinds[q["kind"]] = kinds.get(q["kind"], 0) + 1
    print(len(mcq), "MCQs,", len(short), "other items:", kinds)

if __name__ == "__main__":
    build()
