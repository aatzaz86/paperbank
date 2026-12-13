"""Build the Federal Board (FBISE) Urdu (Compulsory) HSSC-I and HSSC-II banks and topics from scripts/drafts/fb_urdu_hssc.py.
Run: python3 scripts/build_fb_urdu_hssc.py 11   (or 12). The papers are SLO-based: passages, verses and extracts are unseen.
Units: 1 نثر, 2 نظم و غزل, 3 قواعد و ادبی اصطلاحات, 4 تحریر."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from urdu_why import enrich_umcq
import fb_urdu_hssc as u
from build_fb_urdu9 import TOPIC

WRITE = {11: [("darkhwast", "درخواست"), ("urapat", "رپورٹ")],
         12: [("khat", "خط / ای میل / دعوت نامہ / تہنیت نامہ"), ("umazmoon", "مضمون")]}


def build(cls):
    P = f"F{cls}U"
    secs = {1: [("upassage", "عبارت پر مبنی سوالات"), ("unasr", "نثری عبارت کی تشریح")],
            2: [("upoemq", "نظمیہ اشعار پر مبنی سوالات"), ("ughazq", "غزلیہ اشعار پر مبنی سوالات"), ("unazm", "نظمیہ اشعار کی تشریح"), ("ughazal", "غزلیہ اشعار کی تشریح")],
            3: [("umcq-" + k, v) for k, v in TOPIC.items()] + [("ugram", "قواعد اور ادبی اصطلاحات: مختصر سوالات")],
            4: WRITE[cls]}
    mcq, short = [], []
    def S(kind, ch, q, ans, **extra):
        short.append(dict(id=f"{P}-S{len(short)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft", q=q, ans=ans, **extra))
    seen = set()
    for topic, q, opts, why in u.MCQ:
        assert len(opts) == 4 and len(set(opts)) == 4 and topic in TOPIC, q
        assert (q, tuple(opts)) not in seen, q; seen.add((q, tuple(opts)))
        o = opts[:]; random.Random(f"U{cls}-{q}").shuffle(o)
        mcq.append(dict(id=f"{P}-M{len(mcq)+1:03d}", kind="umcq", ch=3, sec="umcq-" + topic, page=0, diff="medium", status="draft",
                        q=q, o=o, a=o.index(opts[0]), why=enrich_umcq(q, opts[0], why)))
    for title, text, qs, ans in (u.PASSAGES11 if cls == 11 else u.PASSAGES12):
        n = len(text.split())
        assert len(qs) == 6 and 140 <= n <= 230, (title, n)
        S("upassage", 1, text, ans, qs=qs, title=title)
    for text, ans in u.NASR:
        S("unasr", 1, text, ans)
    for title, poet, lines, qs, ans in u.POEMQ:
        assert len(qs) == 3
        S("upoemq", 2, lines, f"{title} ({poet}): {ans}", qs=qs, title=f"{title} ({poet})")
    for poet, lines, qs, ans in u.GHAZALQ:
        assert len(qs) == 2
        S("ughazq", 2, lines, f"{poet}: {ans}", qs=qs, title=f"{lines.splitlines()[0]} ({poet})")
    for title, poet, lines, ans in u.NAZM:
        S("unazm", 2, lines, f"{title} ({poet}): {ans}", title=f"{title} ({poet})")
    for poet, lines, ans in u.GHAZAL:
        assert len(lines.splitlines()) == 6
        S("ughazal", 2, lines, f"{poet}: {ans}", title=f"{lines.splitlines()[0]} ({poet})")
    for q, ans in u.GRAM:
        S("ugram", 3, q, ans)
    note = "جوابات مختلف ہو سکتے ہیں؛ ترتیب، مواد، زبان اور تحریر کا درست خاکہ (فارمیٹ) دیکھا جائے۔"
    if cls == 11:
        for t in u.APPLICATION: S("darkhwast", 4, t, note)
        for t in u.REPORT: S("urapat", 4, t, note)
    else:
        for t in u.LETTER: S("khat", 4, t, note)
        for t in u.MAZMOON: S("umazmoon", 4, f"\"{t}\" کے موضوع پر مضمون تحریر کریں۔", note)
    yr = {11: "HSSC-I", 12: "HSSC-II"}[cls]
    bank = dict(board="federal", **{"class": cls}, subject="urdu",
                textbook=f"FBISE Model Question Paper, Urdu (Compulsory) {yr} (SLO-based, unseen texts)", mcq=mcq, short=short, long=[])
    json.dump(bank, open(f"src/data/banks/federal-{cls}-urdu.json", "w"), indent=1, ensure_ascii=False)
    topics = {str(ch): [dict(sec=s, label=f"{ch}.{i+1}", name=n, page=0, removed=False) for i, (s, n) in enumerate(ss)] for ch, ss in secs.items()}
    name = {11: "گیارہویں", 12: "بارہویں"}[cls]
    json.dump(dict(book=f"اردو (لازمی) {name}، وفاقی بورڈ (SLO پر مبنی)", chapters=topics), open(f"src/data/topics-federal-{cls}-urdu.json", "w"), indent=1, ensure_ascii=False)
    from collections import Counter
    print(cls, len(mcq), "MCQs;", Counter(q["kind"] for q in short))

if __name__ == "__main__":
    for c in sys.argv[1:] or ["11", "12"]:
        build(int(c))
