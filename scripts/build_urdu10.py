"""Build the Class 10 Urdu bank and topics from scripts/drafts/urdu10.py (no old papers: new book).
Unit 0 = اُردو قواعد و انشا; lessons 5, 10, 11, 12, 16 and 20 are removed for 2027 (ALP)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import urdu10 as u
from lang_topics import SEC, topics_json

REMOVED = (5, 10, 11, 12, 16, 20)

def build():
    mcq, short = [], []
    for i, q in enumerate(u.MCQ, 1):
        assert len(q["o"]) == 4 and 0 <= q["a"] < 4 and len(set(q["o"])) == 4, q
        mcq.append(dict(id=f"U10-M{i:03d}", diff="easy", status="draft", **q))
    for i, q in enumerate(u.SHORT, 1):
        short.append(dict(id=f"U10-S{i:03d}", diff="medium", status="draft", **q))
    for q in mcq + short:
        assert q["ch"] not in REMOVED, q
        q["sec"] = SEC["urdu"](q)
    bank = dict(board="punjab", **{"class": 10}, subject="urdu", textbook="PECTAA Urdu 10 (2026-27) + اردو قواعد و انشا", mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/punjab-10-urdu.json", "w"), indent=1, ensure_ascii=False)
    names = {0: "اردو قواعد و انشا", 1: "حمد", 2: "نعت", 3: "اخلاقِ نبوی ﷺ", 4: "سرسیّد کا بچپن", 5: "حسنِ محلہ", 6: "کفّارہ",
             7: "سویرے جو کل آنکھ میری کھلی", 8: "دوستی کا پھل", 9: "میرا گاؤں", 10: "بابل کے کھنڈر", 11: "اولڈ راج ہوم",
             12: "کچھ ذریعۂ تعلیم کے باب میں", 13: "آدمی نامہ", 14: "نمودِ صبح", 15: "خطاب بہ جوانانِ اسلام", 16: "وغیرہ",
             17: "غزل (غالب)", 18: "غزل (مومن)", 19: "غزل (حسرت موہانی)", 20: "غزل (زہرا نگاہ)"}
    pages = {0: 1, 1: 2, 2: 7, 3: 12, 4: 19, 5: 28, 6: 35, 7: 48, 8: 57, 9: 66, 10: 74, 11: 83, 12: 101, 13: 108, 14: 114,
             15: 120, 16: 126, 17: 131, 18: 136, 19: 141, 20: 146}
    topics = topics_json("urdu", names, pages, mcq + short, REMOVED, cls=10)
    json.dump(dict(book="اردو 10 (PECTAA 2026-27) and اردو قواعد و انشا", chapters=topics), open("src/data/topics-punjab-10-urdu.json", "w"), indent=1, ensure_ascii=False)
    kinds = {}
    for q in mcq + short: kinds[q["kind"]] = kinds.get(q["kind"], 0) + 1
    print(len(mcq), "MCQs,", len(short), "other items:", kinds)

if __name__ == "__main__":
    build()
