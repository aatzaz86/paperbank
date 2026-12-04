"""Build the Class 12 Urdu bank and topics from scripts/drafts/urdu12.py .
Unit 0 = اُردو قواعد و انشا; lessons 7, 9, 10, 11, 16 and 22 are removed for 2027 (ALP 1258)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import urdu12 as u
from lang_topics import SEC, topics_json

REMOVED = (7, 9, 10, 11, 16, 22)

def build():
    mcq, short = [], []
    for i, q in enumerate(u.MCQ, 1):
        assert len(q["o"]) == 4 and 0 <= q["a"] < 4 and len(set(q["o"])) == 4, q
        mcq.append(dict(id=f"U12-M{i:03d}", diff="easy", status="draft", **q))
    for i, q in enumerate(u.SHORT, 1):
        short.append(dict(id=f"U12-S{i:03d}", diff="medium", status="draft", **q))
    for q in mcq + short:
        assert q["ch"] not in REMOVED, q
        q["sec"] = SEC["urdu"](q)
    bank = dict(board="punjab", **{"class": 12}, subject="urdu", textbook="PECTAA اُردو 12 + اُردو قواعد و انشا 11-12", mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/punjab-12-urdu.json", "w"), indent=1, ensure_ascii=False)
    names = {0: "اُردو قواعد و انشا", 1: "حمد", 2: "نعت", 3: "ہجرتِ حبشہ", 4: "ماں جی", 5: "کافی", 6: "رستم و سہراب", 7: "محشر",
             8: "مینار", 9: "سیر دوسرے درویش کی", 10: "بہادر خان کی سرگزشت", 11: "حکیم احسن اللہ خان", 12: "نظریۂ پاکستان",
             13: "انسانِ کامل کی برکات", 14: "داستان تیاری میں باغ کی", 15: "نثار میں تیری گلیوں کے۔۔۔", 16: "نئی نسل کا نوحہ",
             17: "میں روزے سے ہوں", 18: "غزل (خواجہ میر دردؔ)", 19: "غزل (مرزا غالبؔ)", 20: "غزل (علامہ اقبالؒ)", 21: "غزل (ادا جعفری)",
             22: "غزل (محسن احسان)"}
    pages = {0: 1, 1: 3, 2: 8, 3: 13, 4: 21, 5: 29, 6: 38, 7: 48, 8: 57, 9: 64, 10: 71, 11: 79, 12: 88, 13: 96, 14: 102, 15: 106, 16: 111,
             17: 115, 18: 120, 19: 124, 20: 128, 21: 133, 22: 137}
    topics = topics_json("urdu", names, pages, mcq + short, REMOVED, cls=12)
    json.dump(dict(book="اُردو 12 (PECTAA) and اُردو قواعد و انشا 11-12", chapters=topics), open("src/data/topics-punjab-12-urdu.json", "w"), indent=1, ensure_ascii=False)
    kinds = {}
    for q in mcq + short: kinds[q["kind"]] = kinds.get(q["kind"], 0) + 1
    print(len(mcq), "MCQs,", len(short), "other items:", kinds)

if __name__ == "__main__":
    build()
