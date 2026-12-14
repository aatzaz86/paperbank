# -*- coding: utf-8 -*-
"""Build the PCTB Urdu 6 bank and topics from scripts/drafts/mid_urdu7.py (task engine, prints in Urdu).
Middle-school term paper (no board exam at this level). Skill-based: everything lives in unit 0
(قواعد، تفہیم اور انشا). Outputs src/data/banks/pctb-7-urdu.json and topics-pctb-7-urdu.json (urdu map empty)."""
import json, os, random, sys
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import mid_urdu7 as u

KEY, PRE = "pctb-7-urdu", "P7U"


def build():
    mcq, short = [], []
    def M(kind, q, opts, why):
        assert len(opts) == 4 and len(set(opts)) == 4, q
        o = opts[:]; random.Random(f"{PRE}-{q}").shuffle(o)
        mcq.append(dict(id=f"{PRE}-M{len(mcq)+1:03d}", kind=kind, ch=0, sec=kind, page=0, diff="easy", status="draft",
                        q=q, o=o, a=o.index(opts[0]), why=why))
    def S(kind, q, ans, **extra):
        short.append(dict(id=f"{PRE}-S{len(short)+1:03d}", kind=kind, ch=0, sec=kind, page=0, diff="medium", status="draft",
                          q=q, ans=ans, **extra))
    for lst, kind in [(u.GMCQ, "mcq_g"), (u.SYN, "synonym"), (u.ANT, "antonym"), (u.GENDER, "gender"), (u.NUMBER, "number"), (u.IDIOM, "idiom")]:
        for q, o, why in lst: M(kind, q, o, why)
    for q, a in u.SQ: S("sq", q, a)
    for text, qs, a in u.TAFHEEM:
        assert len(qs) == 5; S("tafheem", text, a, qs=qs)
    for wrong, right in u.DURUSTI: S("durusti", wrong, right)
    for start, full in u.MISAL: S("misal", start, full)
    note = "جواب مختلف ہو سکتا ہے؛ ساخت، مواد، ترتیب اور زبان کی درستی دیکھی جائے۔"
    for t in u.KHAT: S("khat", t, note)
    for t in u.KAHANI: S("kahani", t, note)
    for t in u.MAZMOON: S("mazmoon", t, note)
    assert len({x["q"] for x in mcq + short}) == len(mcq + short), "duplicate"
    json.dump(dict(board="pctb", **{"class": 7}, subject="urdu",
                   textbook="PCTB اردو برائے جماعت ہفتم (قومی نصاب)؛ مڈل اسکول ٹرم پیپر، اس سطح پر کوئی بورڈ امتحان نہیں",
                   mcq=mcq, short=short, long=[]), open(f"src/data/banks/{KEY}.json", "w"), indent=1, ensure_ascii=False)
    names = {"mcq_g": "قواعد کے معروضی سوالات", "synonym": "مترادف الفاظ", "antonym": "متضاد الفاظ", "gender": "مذکر/مؤنث",
             "number": "واحد/جمع", "idiom": "محاورات", "sq": "مختصر سوالات", "tafheem": "تفہیمِ عبارت",
             "durusti": "جملوں کی درستی", "misal": "ضرب الامثال", "khat": "خط", "kahani": "کہانی", "mazmoon": "مضمون"}
    secs = sorted({x["sec"] for x in mcq + short}, key=list(names).index)
    chapters = {"0": [dict(sec=s, label=f"0.{i+1}", name=names[s], page=0, removed=False) for i, s in enumerate(secs)]}
    json.dump(dict(book="اردو برائے جماعت ہفتم (PCTB، قومی نصاب)", chapters=chapters),
              open(f"src/data/topics-{KEY}.json", "w"), indent=1, ensure_ascii=False)
    json.dump({}, open(f"src/data/urdu/{KEY}.json", "w"))
    print(len(mcq), "MCQs;", dict(Counter(q["kind"] for q in short)))


if __name__ == "__main__":
    build()
