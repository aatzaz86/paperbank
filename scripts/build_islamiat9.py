"""Build the Class 9 Islamiat (Lazmi) bank, topics and (empty) old papers from scripts/drafts/isl9_*.py.
Chapter 7 is removed for 2027 (ALP), and so are some lessons of chapters 1, 4, 5 and 6 (they are simply not in the bank)."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import isl9_ch1 as c1, isl9_ch2 as c2, isl9_ch3 as c3, isl9_ch4 as c4, isl9_ch5 as c5, isl9_ch6 as c6

NAMES = {1: "قرآن مجید و حدیثِ نبوی ﷺ", 2: "ایمانیات و عبادات", 3: "سیرتِ نبوی ﷺ", 4: "اخلاق و آداب",
         5: "حسنِ معاملات و معاشرت", 6: "ہدایت کے سرچشمے اور مشاہیرِ اسلام", 7: "اسلامی تعلیمات اور عصرِ حاضر کے تقاضے"}
PAGES = {1: 1, 2: 12, 3: 41, 4: 79, 5: 94, 6: 112, 7: 152}
REMOVED = {
 1: "احادیث نمبر 3، 6، 7، 12 اور 14", 4: "اخلاص و تقویٰ، پردہ پوشی، جھوٹ، غیبت و بہتان، جادو، فال اور توہم پرستی",
 5: "قسم کے احکام و مسائل، اسلامی ریاست",
 6: "حضرت عمرو بن اُمیہؓ، حضرت عبداللہ بن عمرو بن العاصؓ، حضرت جابر بن عبداللہؓ؛ حضرت شفاؓ، حضرت اُمِّ سلیمؓ، حضرت اُمِّ عطیہؓ؛ امام قشیریؒ، شیخ فرید الدین عطارؒ، مولانا جامیؒ؛ امام شاطبیؒ، امام سیوطیؒ، ابن رشدؒ",
}

def build():
    mcq, short = [], []
    for i, q in enumerate(c1.MCQ + c2.MCQ + c3.MCQ + c4.MCQ + c5.MCQ + c6.MCQ, 1):
        assert len(q["o"]) == 4 and 0 <= q["a"] < 4 and len(set(q["o"])) == 4, q
        mcq.append(dict(id=f"I9-M{i:03d}", diff="easy", status="draft", **q))
    items = (c1.SHORT + c1.HADITH_S + c1.HUSNA_S +
             c2.SHORT + c2.LONGS + c3.SHORT + c3.LONGS + c4.SHORT + c4.LONGS + c5.SHORT + c5.LONGS + c6.SHORT + c6.NOTES_S)
    items += [dict(q) for q in c1.LONG]
    for i, q in enumerate(items, 1):
        short.append(dict(id=f"I9-S{i:03d}", diff="medium", status="draft", **q))
    for q in mcq + short:
        assert q["ch"] != 7, q
    bank = dict(board="punjab", **{"class": 9}, subject="islamiat", textbook="PCTB Islamiat (Lazmi) 9 (2025-26)", mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/punjab-9-islamiat.json", "w"), indent=1, ensure_ascii=False)
    topics = {str(c): [dict(sec=str(c), name=nm, page=PAGES[c], removed=c == 7)] + ([dict(sec=f"{c}r", name=f"حذف: {REMOVED[c]}", page=PAGES[c], removed=True)] if c in REMOVED else [])
              for c, nm in NAMES.items()}
    json.dump(dict(book="اسلامیات (لازمی) 9، PCTB 2025-26", chapters=topics), open("src/data/topics-punjab-9-islamiat.json", "w"), indent=1, ensure_ascii=False)
    json.dump(dict(papers=[]), open("src/data/oldpapers-punjab-9-islamiat.json", "w"))
    kinds = {}
    for q in mcq + short: kinds[q["kind"]] = kinds.get(q["kind"], 0) + 1
    by = {}
    for q in mcq + short: by[(q["kind"], q["ch"])] = by.get((q["kind"], q["ch"]), 0) + 1
    print(len(mcq), "MCQs,", len(short), "other items:", kinds)
    print(sorted(by.items()))

if __name__ == "__main__":
    build()
