"""Build the Federal Board (FBISE) Urdu 9 bank and topics from scripts/drafts/fb_urdu9.py.
FBISE Urdu SSC-I (NCP 2022-23) is SLO-based, not tied to textbook lessons: the passage, verses and extracts are unseen.
Units: 1 نثر (prose), 2 نظم و غزل (poetry), 3 قواعد و ادبی اصطلاحات (grammar and literary terms), 4 تحریر (writing)."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from urdu_why import enrich_umcq
import fb_urdu9 as u

TOPIC = {"tazkeer": "تذکیر و تانیث", "wahid": "واحد جمع", "ism": "اسم اور اس کی اقسام", "harf": "حروف", "jumla": "جملہ اور اس کی اقسام",
         "murakkab": "مرکبات", "fel": "فعل اور زمانے", "imla": "املا", "mani": "مترادف، متضاد، محاورے", "tashbih": "تشبیہ",
         "bayan": "علمِ بیان", "badi": "صنائع بدائع", "asnaf": "اصنافِ سخن", "nasr": "اصنافِ نثر"}
SECS = {1: [("upassage", "عبارت پر مبنی سوالات"), ("unasr", "نثری عبارت کی تشریح")],
        2: [("upoemq", "اشعار پر مبنی سوالات"), ("unazm", "نظمیہ اشعار کی تشریح"), ("ughazal", "غزلیہ اشعار کی تشریح")],
        3: [("umcq-" + k, v) for k, v in TOPIC.items()] + [("ugram", "قواعد اور ادبی اصطلاحات: مختصر سوالات")],
        4: [("aapbeeti", "آپ بیتی"), ("roodad", "روداد"), ("umazmoon", "مضمون"), ("email", "ای میل")]}


def build():
    mcq, short = [], []
    def S(kind, ch, q, ans, **extra):
        short.append(dict(id=f"F9U-S{len(short)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft", q=q, ans=ans, **extra))
    for topic, q, opts, why in u.MCQ:
        assert len(opts) == 4 and len(set(opts)) == 4 and topic in TOPIC, q
        o = opts[:]; random.Random(f"U9-{q}").shuffle(o)
        mcq.append(dict(id=f"F9U-M{len(mcq)+1:03d}", kind="umcq", ch=3, sec="umcq-" + topic, page=0, diff="medium", status="draft",
                        q=q, o=o, a=o.index(opts[0]), why=enrich_umcq(q, opts[0], why)))
    for title, text, qs, ans in u.PASSAGES:
        assert len(qs) == 8 and 110 <= len(text.split()) <= 200, (title, len(text.split()))
        S("upassage", 1, text, ans, qs=qs, title=title)
    for text, ans in u.NASR:
        S("unasr", 1, text, ans)
    for title, poet, lines, qs, ans in u.POEMQ:
        assert len(qs) == 5
        S("upoemq", 2, lines, f"{title} ({poet}): {ans}", qs=qs, title=f"{title} ({poet})")
    for title, poet, lines, ans in u.NAZM:
        S("unazm", 2, lines, f"{title} ({poet}): {ans}", title=f"{title} ({poet})")
    for title, poet, lines, ans in u.GHAZAL:
        S("ughazal", 2, lines, f"{poet}: {ans}", title=f"{title} ({poet})")
    for q, ans in u.GRAM:
        S("ugram", 3, q, ans)
    note = "جوابات مختلف ہو سکتے ہیں؛ ترتیب، مواد اور زبان دیکھی جائے۔"
    for t in u.AAPBEETI: S("aapbeeti", 4, f"{t} تحریر کیجیے۔", note)
    for t in u.ROODAD: S("roodad", 4, f"{t} لکھیے۔", note)
    for t in u.MAZMOON: S("umazmoon", 4, f"\"{t}\" کے موضوع پر مضمون تحریر کریں۔", note)
    for t in u.EMAIL: S("email", 4, t, note)
    bank = dict(board="federal", **{"class": 9}, subject="urdu",
                textbook="FBISE Assessment Framework and Model Question Paper, Urdu (Compulsory) SSC-I, NCP 2022-23 (SLO-based, unseen texts)",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/federal-9-urdu.json", "w"), indent=1, ensure_ascii=False)
    topics = {str(ch): [dict(sec=s, label=f"{ch}.{i+1}", name=n, page=0, removed=False) for i, (s, n) in enumerate(secs)] for ch, secs in SECS.items()}
    json.dump(dict(book="اردو (لازمی) نہم، وفاقی بورڈ (SLO پر مبنی)", chapters=topics), open("src/data/topics-federal-9-urdu.json", "w"), indent=1, ensure_ascii=False)
    from collections import Counter
    print(len(mcq), "MCQs;", Counter(q["kind"] for q in short))

if __name__ == "__main__":
    build()
