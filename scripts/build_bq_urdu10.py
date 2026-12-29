# -*- coding: utf-8 -*-
"""Build the Balochistan اردو (لازمی) 10 bank and topics from scripts/drafts/bq_urdu10.py (task engine, prints in Urdu).
BBISE SSC-II Urdu, 75 marks. The BTBB book was not found online, so the units are the lessons that the BBISE
2022-2024 annual papers ask about (unit 0 = قواعد و انشا, unit 17 = the couplets printed in those papers)."""
import json, os, random, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from urdu_why import why_for
import bq_urdu10 as u

KEY, PRE = "balochistan-10-urdu", "BQ10U"
NAMES = {"mcq_n": "معروضی سوالات (اسباق)", "sarf": "قواعد", "gender": "تذکیر و تانیث", "number": "واحد جمع", "antonym": "متضاد",
         "idiom": "محاورات و ضرب الامثال", "sq": "مختصر سوالات", "khulasa": "خلاصہ", "khulasa_nazm": "نظم کا خلاصہ",
         "sher": "اشعار کی تشریح", "unasr": "نثر پارے کی تشریح (مشق)", "mazmoon": "مضمون"}
WHY_KIND = {"mcq_n": "umcq", "sarf": "mcq_g"}


def build():
    mcq, short = [], []
    def M(kind, ch, q, opts):
        assert len(opts) == 4 and len(set(opts)) == 4 and ch in u.UNITS, q
        o = opts[:]; random.Random(f"{PRE}-{q}").shuffle(o)
        mcq.append(dict(id=f"{PRE}-M{len(mcq)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft",
                        q=q, o=o, a=o.index(opts[0]), why=why_for(WHY_KIND.get(kind, kind), opts[0])))
    def S(kind, ch, q, ans, **extra):
        assert ch in u.UNITS, q
        short.append(dict(id=f"{PRE}-S{len(short)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft", q=q, ans=ans, **extra))
    for kind, ch, q, o in u.MCQ: M(kind, ch, q, o)
    for ch, q, a in u.SQ: S("sq", ch, q, a)
    for ch, kind, a in u.KHULASA:
        name = u.UNITS[ch].split(" (")[0]
        q = f"نظم \"{name}\" کا خلاصہ تحریر کیجیے۔" if kind == "khulasa_nazm" else f"سبق \"{name}\" کا خلاصہ تحریر کیجیے۔"
        S(kind, ch, q, a, title=name)
    for ch, lines, a in u.SHER: S("sher", ch, lines, a)
    for text, a in u.NASR: S("unasr", 0, text, a)
    note = "مضمون: تمہید، نفسِ مضمون (نکات وار) اور اختتام؛ جوابات مختلف ہو سکتے ہیں۔"
    for t in u.MAZMOON: S("mazmoon", 0, t, note)
    assert len({x["q"] for x in mcq + short}) == len(mcq + short), "duplicate"
    json.dump(dict(board="balochistan", **{"class": 10}, subject="urdu",
                   textbook="اردو (لازمی) دہم، بلوچستان (موجودہ نصاب)؛ اسباق BBISE کے 2022-2024 کے سالانہ پرچوں سے لیے گئے ہیں کیونکہ BTBB کی کتاب آن لائن دستیاب نہیں",
                   mcq=mcq, short=short, long=[]),
              open(f"src/data/banks/{KEY}.json", "w"), indent=1, ensure_ascii=False)
    chapters = {}
    for ch in u.UNITS:
        secs = sorted({x["sec"] for x in mcq + short if x["ch"] == ch}, key=list(NAMES).index)
        chapters[str(ch)] = [dict(sec=s, label=f"{ch}.{i+1}", name=NAMES[s], page=0, removed=False) for i, s in enumerate(secs)]
    json.dump(dict(book="اردو (لازمی) دہم، بلوچستان (اسباق BBISE پرچوں سے)", chapters=chapters),
              open(f"src/data/topics-{KEY}.json", "w"), indent=1, ensure_ascii=False)
    print(len(mcq), "MCQs", Counter(q["kind"] for q in mcq), Counter(q["kind"] for q in short))


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build()
