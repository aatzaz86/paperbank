# -*- coding: utf-8 -*-
"""Shared builder for Balochistan (BBISE Quetta) Urdu 9 and 11 after the Dec 2026 rebuild to BBISE's official model
papers (SSC-I and HSSC-I). Units: 1 نثر (اسباق اور مصنفین)، 2 نظم و غزل، 3 قواعد و ادبی اصطلاحات، 4 تحریر.
The new BTBB books' lessons could not be checked, so lesson questions cover only well-known texts; prose passages
and extracts are original and verses are classical."""
import json, random
from collections import Counter
from urdu_why import enrich_umcq

TOPIC = {"tazkeer": "تذکیر و تانیث", "wahid": "واحد جمع", "ism": "اسم اور اس کی اقسام", "harf": "حروف",
         "jumla": "جملہ اور اس کی اقسام", "mani": "مترادف، متضاد، محاورے", "asnaf": "اصنافِ سخن",
         "nasr": "اصنافِ نثر", "tashbih": "علمِ بیان و بدیع", "imla": "املا"}
NOTE = "جوابات مختلف ہو سکتے ہیں؛ ترتیب، مواد اور زبان دیکھی جائے۔"
SEC_NAMES = {"unasr": "نثری عبارت کی تشریح", "ukhulasa": "عبارت کا خلاصہ", "unazm": "نظمیہ اشعار کی تشریح",
             "ughazal": "غزلیہ اشعار کی تشریح", "ugram": "قواعد اور ادبی اصطلاحات: مختصر سوالات", "uistilah": "ادبی اصطلاحات: تفصیلی سوالات",
             "app": "درخواستیں", "khat": "خطوط", "khaka": "خاکہ نگاری", "mukalma": "مکالمہ", "roodad": "روداد", "umazmoon": "مضمون"}


def build(u, cls, pre, writing, textbook):
    mcq, short = [], []
    def S(kind, ch, sec, q, ans, **x):
        short.append(dict(id=f"{pre}-S{len(short)+1:03d}", kind=kind, ch=ch, sec=sec, page=0, diff="medium", status="draft", q=q, ans=ans, **x))
    def M(kind, ch, sec, q, opts, why, seed):
        assert len(opts) == 4 and len(set(opts)) == 4, q
        o = opts[:]; random.Random(f"{seed}-{q}-{opts[0]}").shuffle(o)
        mcq.append(dict(id=f"{pre}-M{len(mcq)+1:03d}", kind=kind, ch=ch, sec=sec, page=0, diff="medium", status="draft",
                        q=q, o=o, a=o.index(opts[0]), why=enrich_umcq(q, opts[0], why)))
    order = []
    for row in u.LMCQ + u.LSQ:
        if (row[0], row[1]) not in order:
            order.append((row[0], row[1]))
    ls = {t: (ch, f"{ch}.L{i + 1}") for i, (ch, t) in enumerate(order)}
    for topic, q, opts, why in u.MCQ:
        assert topic in TOPIC, q
        M("umcq", 3, "umcq-" + topic, q, opts, why, f"BQU{cls}")
    for ch, t, q, opts, why in u.LMCQ:
        M("ulmcq", ch, ls[t][1], q, opts, why, f"BQU{cls}L")
    for ch, t, q, ans in u.LSQ:
        S("ulsq", ch, ls[t][1], q, ans)
    for q, ans in u.GRAM: S("ugram", 3, "ugram", q, ans)
    for text, ans in u.NASR: S("unasr", 1, "unasr", text, ans)
    for title, text, ans in u.KHULASA: S("ukhulasa", 1, "ukhulasa", text, ans, title=title)
    for title, poet, lines, ans in u.NAZM: S("unazm", 2, "unazm", lines, f"{title} ({poet}): {ans}", title=f"{title} ({poet})")
    for title, poet, lines, ans in u.GHAZAL: S("ughazal", 2, "ughazal", lines, f"{poet}: {ans}", title=f"{title} ({poet})")
    for q, ans in getattr(u, "ISTILAH", []): S("uistilah", 3, "uistilah", q, ans)
    for kind, rows in writing:
        for t in rows: S(kind, 4, kind, t, NOTE)
    assert len({x["q"] + "|".join(x.get("o", [])) for x in mcq + short}) == len(mcq + short), "duplicate question"
    bank = dict(board="balochistan", **{"class": cls}, subject="urdu", textbook=textbook, mcq=mcq, short=short, long=[])
    json.dump(bank, open(f"src/data/banks/balochistan-{cls}-urdu.json", "w"), indent=1, ensure_ascii=False)
    topics = {"1": [], "2": [], "3": [], "4": []}
    def add(ch, sec, name):
        topics[str(ch)].append(dict(sec=sec, label=f"{ch}.{len(topics[str(ch)]) + 1}", name=name, page=0, removed=False))
    for t, (ch, sec) in ls.items(): add(ch, sec, t)
    for s in ("unasr", "ukhulasa"): add(1, s, SEC_NAMES[s])
    for s in ("unazm", "ughazal"): add(2, s, SEC_NAMES[s])
    for k, v in TOPIC.items(): add(3, "umcq-" + k, v)
    for s in ("ugram", "uistilah"): add(3, s, SEC_NAMES[s])
    for kind, _ in writing: add(4, kind, SEC_NAMES[kind])
    used = {x["sec"] for x in mcq + short}
    topics = {k: [t for t in v if t["sec"] in used] for k, v in topics.items()}
    json.dump(dict(book=f"اردو (لازمی) جماعت {cls}، بلوچستان ٹیکسٹ بک بورڈ (BTBB)؛ BBISE ماڈل پیپر کے مطابق", chapters=topics),
              open(f"src/data/topics-balochistan-{cls}-urdu.json", "w"), indent=1, ensure_ascii=False)
    print(len(mcq), "MCQs", Counter(q["kind"] for q in mcq), Counter(q["kind"] for q in short))
