# -*- coding: utf-8 -*-
"""Build the Balochistan (BTBB) اسلامیات (لازمی) 9 bank and topics from scripts/drafts/bq_isl9.py.
BBISE Quetta SSC-I Islamiat (Lazmi), 100 marks, task paper printed in Urdu; content in our own words from the
BTBB Islamiat 9 book (National Curriculum 2022-23)."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from urdu_why import enrich_ur
import bq_isl9 as d

UNITS = {1: "قرآن مجید", 2: "الحدیث", 3: "ایمانیات و عبادات", 4: "سیرتِ طیبہ", 5: "اخلاق و آداب", 6: "مشاہیرِ اسلام"}


def build():
    mcq, short = [], []
    def S(kind, ch, q, ans, **extra):
        short.append(dict(id=f"BQ9I-S{len(short)+1:03d}", kind=kind, ch=ch, sec=f"{kind}", page=0, diff="medium", status="draft", q=q, ans=ans, **extra))
    for u, q, opts, why in d.MCQ:
        assert len(opts) == 4 and len(set(opts)) == 4, q
        o = opts[:]; random.Random(f"BQI9-{q}").shuffle(o)
        mcq.append(dict(id=f"BQ9I-M{len(mcq)+1:03d}", kind="imcq", ch=u, sec="imcq", page=0, diff="medium", status="draft", q=q, o=o, a=o.index(opts[0]), why=enrich_ur(opts[0], why)))
    for u, q, a in d.SRQ: S("isrq", u, q, a)
    for u, q, a in d.ERQ: S("ierq", u, q, a)
    for ar, src, tr in d.HADITH:
        S("ihadith", 2, f"{ar}\n({src})", f"ترجمہ: {tr} تشریح اور عملی پہلو طالب علم کے اپنے الفاظ میں۔", qs=d.HADITH_QS)
    bank = dict(board="balochistan", **{"class": 9}, subject="islamiat",
                textbook="اسلامیات (لازمی) نہم، بلوچستان ٹیکسٹ بک بورڈ (BTBB)، کوئٹہ (قومی نصاب 2022-23)؛ BBISE کوئٹہ پیپر پیٹرن",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/balochistan-9-islamiat.json", "w"), indent=1, ensure_ascii=False)
    names = {"imcq": "معروضی سوالات", "isrq": "مختصر جوابی سوالات", "ierq": "تفصیلی سوالات", "ihadith": "احادیثِ مبارکہ: ترجمہ، تشریح، عملی پہلو"}
    topics = {}
    for u in UNITS:
        kinds = [k for k in ("imcq", "isrq", "ierq", "ihadith") if any(q["ch"] == u and q["kind"] == k for q in mcq + short)]
        topics[str(u)] = [dict(sec=k, label=f"{u}.{i+1}", name=names[k], page=0, removed=False) for i, k in enumerate(kinds)]
    json.dump(dict(book="اسلامیات (لازمی) نہم، بلوچستان ٹیکسٹ بک بورڈ (BTBB)", chapters=topics),
              open("src/data/topics-balochistan-9-islamiat.json", "w"), indent=1, ensure_ascii=False)
    from collections import Counter
    print(len(mcq), "MCQs;", Counter(q["kind"] for q in short), "| srq/unit", dict(Counter(q["ch"] for q in short if q["kind"] == "isrq")), "| erq/unit", dict(Counter(q["ch"] for q in short if q["kind"] == "ierq")))


if __name__ == "__main__":
    build()
