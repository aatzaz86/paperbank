"""Build the Class 9 Urdu bank, topics and (empty) old papers from scripts/drafts/urdu9.py.
Unit 0 = اُردو قواعد و انشا; lessons 9, 11, 15 and 17 are removed for 2027 (ALP)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import urdu9 as u
from lang_topics import SEC, topics_json

REMOVED = (9, 11, 15, 17)

def build():
    mcq, short = [], []
    for i, q in enumerate(u.MCQ, 1):
        assert len(q["o"]) == 4 and 0 <= q["a"] < 4 and len(set(q["o"])) == 4, q
        mcq.append(dict(id=f"U9-M{i:03d}", diff="easy", status="draft", **q))
    for i, q in enumerate(u.SHORT, 1):
        short.append(dict(id=f"U9-S{i:03d}", diff="medium", status="draft", **q))
    for q in mcq + short:
        assert q["ch"] not in REMOVED, q
    for q in mcq + short:
        q["sec"] = SEC["urdu"](q)
    bank = dict(board="punjab", **{"class": 9}, subject="urdu", textbook="PCTB Urdu 9 (2025-26) + اردو قواعد و انشا", mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/punjab-9-urdu.json", "w"), indent=1, ensure_ascii=False)
    names = {0: "اردو قواعد و انشا", 1: "حمد", 2: "نعت", 3: "اخلاقِ حسنہ", 4: "اپنی مدد آپ", 5: "کلیم اور مرزا ظاہر دار بیگ", 6: "نام دیو۔ مالی",
             7: "آرام و سکون", 8: "کتبہ", 9: "ابتدائی حساب", 10: "لڑی میں پروئے ہوئے منظر", 11: "بھیڑیا", 12: "محنت کی برکات",
             13: "جاوید کے نام", 14: "پیامِ لطیف", 15: "کرکٹ اور مشاعرہ", 16: "غزل (میر)", 17: "غزل (آتش)", 18: "غزل (ناصر کاظمی)", 19: "غزل (پروین فنا سیّد)"}
    pages = {0: 1, 1: 1, 2: 7, 3: 12, 4: 20, 5: 28, 6: 38, 7: 46, 8: 58, 9: 69, 10: 76, 11: 86, 12: 95, 13: 103, 14: 107, 15: 111, 16: 119, 17: 122, 18: 128, 19: 132}
    topics = topics_json("urdu", names, pages, mcq + short, REMOVED)
    json.dump(dict(book="اردو 9 (PCTB 2025-26) and اردو قواعد و انشا", chapters=topics), open("src/data/topics-punjab-9-urdu.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(papers=[]), open("src/data/oldpapers-punjab-9-urdu.json", "w"))
    kinds = {}
    for q in mcq + short: kinds[q["kind"]] = kinds.get(q["kind"], 0) + 1
    print(len(mcq), "MCQs,", len(short), "other items:", kinds)

if __name__ == "__main__":
    build()
