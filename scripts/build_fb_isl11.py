"""Build the Federal Board (FBISE) Islamiyat (Compulsory) 11 bank and topics from scripts/drafts/fb_isl11.py.
FBISE HSSC-I Islamiyat (Inclusive Scheme of Studies 2024): 50 marks, SLO-based, 7 units of the Assessment Framework."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from urdu_why import enrich_ur
import fb_isl11 as d

UNITS = {1: "قرآن مجید", 2: "ایمانیات و عبادات", 3: "سیرتِ طیبہ", 4: "اخلاق و آداب", 5: "حسنِ معاملات و معاشرت",
         6: "اسلام کے رسوم و شعائر", 7: "اسلام اور عصرِ حاضر کے تقاضے"}


def build():
    mcq, short = [], []
    def S(kind, ch, q, ans, **extra):
        short.append(dict(id=f"F11I-S{len(short)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft", q=q, ans=ans, **extra))
    for u, q, opts, why in d.MCQ:
        assert len(opts) == 4 and len(set(opts)) == 4, q
        o = opts[:]; random.Random(f"I11-{q}").shuffle(o)
        mcq.append(dict(id=f"F11I-M{len(mcq)+1:03d}", kind="imcq", ch=u, sec="imcq", page=0, diff="medium", status="draft", q=q, o=o, a=o.index(opts[0]), why=enrich_ur(opts[0], why)))
    for u, q, a in d.SRQ: S("isrq", u, q, a)
    for u, q, a in d.ERQ: S("ierq", u, q, a)
    for ar, ref, tr, pts in d.QURAN:
        S("iquran", 1, f"{ar}\n({ref})", f"ترجمہ: {tr} تشریح: {pts}", qs=d.QURAN_QS)
    bank = dict(board="federal", **{"class": 11}, subject="islamiat",
                textbook="FBISE Assessment Framework and Model Question Paper, Islamiyat (Compulsory) HSSC-I, NCP 2022-23, Inclusive Scheme of Studies 2024",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/federal-11-islamiat.json", "w"), indent=1, ensure_ascii=False)
    names = {"imcq": "معروضی سوالات", "isrq": "مختصر جوابی سوالات", "ierq": "تفصیلی سوالات", "iquran": "آیات و حدیث: ترجمہ اور تشریح"}
    topics = {}
    for u in UNITS:
        kinds = [k for k in names if any(q["ch"] == u and q["kind"] == k for q in mcq + short)]
        topics[str(u)] = [dict(sec=k, label=f"{u}.{i+1}", name=names[k], page=0, removed=False) for i, k in enumerate(kinds)]
    json.dump(dict(book="اسلامیات (لازمی) گیارہویں، وفاقی بورڈ (SLO پر مبنی)", chapters=topics), open("src/data/topics-federal-11-islamiat.json", "w"), indent=1, ensure_ascii=False)
    from collections import Counter
    print(len(mcq), "MCQs;", Counter(q["kind"] for q in short), Counter(q["ch"] for q in mcq))

if __name__ == "__main__":
    build()
