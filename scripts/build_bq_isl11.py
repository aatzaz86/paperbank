# -*- coding: utf-8 -*-
"""Build the Balochistan (BTBB) اسلامیات (لازمی) 11 (Grade XI) bank and topics from scripts/drafts/bq_isl11.py.
BBISE Quetta HSSC-I Islamiat (Lazmi), 50 marks, task paper printed in Urdu; content in our own words from the
BTBB Islamiat Grade 11 book (National Curriculum 2022-23)."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from urdu_why import enrich_ur
import bq_isl11 as d

UNITS = {1: "القرآن و الحدیث", 2: "ایمانیات و عبادات", 3: "سیرتِ طیبہ", 4: "اخلاق و آداب",
         5: "حسنِ معاملات و معاشرت", 6: "مشاہیرِ اسلام", 7: "اسلامی تعلیمات اور عصرِ حاضر"}


def build():
    mcq, short = [], []
    def S(kind, ch, q, ans, **extra):
        short.append(dict(id=f"BQ11I-S{len(short)+1:03d}", kind=kind, ch=ch, sec=f"{kind}", page=0, diff="medium", status="draft", q=q, ans=ans, **extra))
    for u, q, opts, why in d.MCQ:
        assert len(opts) == 4 and len(set(opts)) == 4, q
        o = opts[:]; random.Random(f"BQI11-{q}").shuffle(o)
        mcq.append(dict(id=f"BQ11I-M{len(mcq)+1:03d}", kind="imcq", ch=u, sec="imcq", page=0, diff="medium", status="draft", q=q, o=o, a=o.index(opts[0]), why=enrich_ur(opts[0], why)))
    for u, q, a in d.SRQ: S("isrq", u, q, a)
    for u, q, a in d.ERQ: S("ierq", u, q, a)
    bank = dict(board="balochistan", **{"class": 11}, subject="islamiat",
                textbook="اسلامیات (لازمی) گیارہویں، بلوچستان ٹیکسٹ بک بورڈ (BTBB)، کوئٹہ (قومی نصاب 2022-23)؛ BBISE کوئٹہ پیپر پیٹرن",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/balochistan-11-islamiat.json", "w"), indent=1, ensure_ascii=False)
    names = {"imcq": "معروضی سوالات", "isrq": "مختصر جوابی سوالات", "ierq": "تفصیلی سوالات"}
    topics = {}
    for u in UNITS:
        kinds = [k for k in ("imcq", "isrq", "ierq") if any(q["ch"] == u and q["kind"] == k for q in mcq + short)]
        topics[str(u)] = [dict(sec=k, label=f"{u}.{i+1}", name=names[k], page=0, removed=False) for i, k in enumerate(kinds)]
    json.dump(dict(book="اسلامیات (لازمی) گیارہویں، بلوچستان ٹیکسٹ بک بورڈ (BTBB)", chapters=topics),
              open("src/data/topics-balochistan-11-islamiat.json", "w"), indent=1, ensure_ascii=False)
    from collections import Counter
    print(len(mcq), "MCQs;", Counter(q["kind"] for q in short), "ierq/unit", dict(Counter(q["ch"] for q in short if q["kind"] == "ierq")))


if __name__ == "__main__":
    build()
