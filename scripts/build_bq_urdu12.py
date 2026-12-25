# -*- coding: utf-8 -*-
"""Build the Balochistan (BTBB) اردو (لازمی) 11 (Grade XI) bank and topics from scripts/drafts/bq_urdu12.py.
BBISE Quetta HSSC-II Urdu, 100 marks, task paper printed in Urdu; curriculum-based with UNSEEN texts.
Units: 1 نثر، 2 نظم و غزل، 3 قواعد و ادبی اصطلاحات، 4 تحریر."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from urdu_why import enrich_umcq
import bq_urdu12 as u

TOPIC = {"tazkeer": "تذکیر و تانیث", "wahid": "واحد جمع", "ism": "اسم اور اس کی اقسام", "harf": "حروف",
         "jumla": "جملہ اور اس کی اقسام", "mani": "مترادف، متضاد، محاورے", "asnaf": "اصنافِ سخن",
         "nasr": "اصنافِ نثر", "tashbih": "علمِ بیان", "imla": "املا"}
SECS = {1: [("upassage", "عبارت پر مبنی سوالات"), ("unasr", "نثری عبارت کی تشریح")],
        2: [("upoemq", "اشعار پر مبنی سوالات"), ("unazm", "نظمیہ اشعار کی تشریح"), ("ughazal", "غزلیہ اشعار کی تشریح")],
        3: [("umcq-" + k, v) for k, v in TOPIC.items()] + [("ugram", "قواعد اور ادبی اصطلاحات: مختصر سوالات")],
        4: [("aapbeeti", "آپ بیتی"), ("roodad", "روداد"), ("umazmoon", "مضمون"), ("email", "خط/درخواست")]}


def build():
    mcq, short = [], []
    def S(kind, ch, q, ans, **extra):
        short.append(dict(id=f"BQ12U-S{len(short)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft", q=q, ans=ans, **extra))
    for topic, q, opts, why in u.MCQ:
        assert len(opts) == 4 and len(set(opts)) == 4 and topic in TOPIC, q
        o = opts[:]; random.Random(f"BQU12-{q}").shuffle(o)
        mcq.append(dict(id=f"BQ12U-M{len(mcq)+1:03d}", kind="umcq", ch=3, sec="umcq-" + topic, page=0, diff="medium", status="draft",
                        q=q, o=o, a=o.index(opts[0]), why=enrich_umcq(q, opts[0], why)))
    for title, text, qs, ans in u.PASSAGES:
        assert len(qs) == 8 and 90 <= len(text.split()) <= 250, (title, len(text.split()))
        S("upassage", 1, text, ans, qs=qs, title=title)
    for text, ans in u.NASR: S("unasr", 1, text, ans)
    for title, poet, lines, qs, ans in u.POEMQ:
        assert len(qs) == 5
        S("upoemq", 2, lines, f"{title} ({poet}): {ans}", qs=qs, title=f"{title} ({poet})")
    for title, poet, lines, ans in u.NAZM: S("unazm", 2, lines, f"{title} ({poet}): {ans}", title=f"{title} ({poet})")
    for title, poet, lines, ans in u.GHAZAL: S("ughazal", 2, lines, f"{poet}: {ans}", title=f"{title} ({poet})")
    for q, ans in u.GRAM: S("ugram", 3, q, ans)
    note = "جوابات مختلف ہو سکتے ہیں؛ ترتیب، مواد اور زبان دیکھی جائے۔"
    for t in u.AAPBEETI: S("aapbeeti", 4, f"{t} تحریر کیجیے۔", note)
    for t in u.ROODAD: S("roodad", 4, t, note)
    for t in u.MAZMOON: S("umazmoon", 4, t, note)
    for t in u.EMAIL: S("email", 4, t, note)
    bank = dict(board="balochistan", **{"class": 12}, subject="urdu",
                textbook="اردو (لازمی) بارہویں، بلوچستان ٹیکسٹ بک بورڈ (BTBB)، کوئٹہ (قومی نصاب 2006 (موجودہ مقررہ ایڈیشن))؛ BBISE کوئٹہ پیپر پیٹرن (غیر درسی متون)",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/balochistan-12-urdu.json", "w"), indent=1, ensure_ascii=False)
    topics = {str(ch): [dict(sec=s, label=f"{ch}.{i+1}", name=n, page=0, removed=False) for i, (s, n) in enumerate(secs)] for ch, secs in SECS.items()}
    json.dump(dict(book="اردو (لازمی) بارہویں، بلوچستان ٹیکسٹ بک بورڈ (BTBB)", chapters=topics),
              open("src/data/topics-balochistan-12-urdu.json", "w"), indent=1, ensure_ascii=False)
    from collections import Counter
    print(len(mcq), "MCQs;", Counter(q["kind"] for q in short))


if __name__ == "__main__":
    build()
