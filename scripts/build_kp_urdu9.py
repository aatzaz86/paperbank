# -*- coding: utf-8 -*-
"""Build the KP (KPTBB Peshawar) Urdu 9 bank and topics from scripts/drafts/kp_urdu9.py.
Task-engine language subject, prints in Urdu (pattern print_lang = "ur"). Content written by PaperBank
in our own words from the KPTBB Urdu 9 book; the couplets of the poems/ghazals are quoted from the book.
Units: 0 = قواعد و انشا; 1-11 نثر; 12-15 نظم; 16-19 غزل.
Outputs banks/kpk-9-urdu.json, topics-kpk-9-urdu.json, urdu/kpk-9-urdu.json (empty: the bank text is already Urdu)."""
import json, os, random, sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_urdu9 as u

KEY, PRE = "kpk-9-urdu", "KP9U"
MCQ_KINDS = {"mcq_n", "mcq_p", "mcq_g", "synonym", "antonym", "idiom"}

KIND_LABEL = {
    "mcq_n": "نثر کے معروضی سوالات", "mcq_p": "نظم کے معروضی سوالات", "mcq_g": "غزل کے معروضی سوالات",
    "synonym": "مترادف", "antonym": "متضاد", "idiom": "محاورات",
    "sq": "مختصر سوالات", "khulasa": "خلاصہ", "markazi": "مرکزی خیال", "word": "الفاظ کا استعمال",
    "tafheem": "فہمِ عبارت", "sher": "اشعار کی تشریح (نظم)", "sher_g": "اشعار کی تشریح (غزل)",
    "roodad": "روداد", "aapbeeti": "آپ بیتی", "mukalma": "مکالمہ", "khat": "خط",
}


def build():
    mcq, short = [], []
    for it in u.MCQ:
        assert it["kind"] in MCQ_KINDS, it
        opts = it["o"]
        correct = opts[it["a"]]
        o = opts[:]
        random.Random(f"{PRE}-{it['q']}-{correct}").shuffle(o)
        assert len(o) == 4 and len(set(o)) == 4, it["q"]
        mcq.append(dict(id=f"{PRE}-M{len(mcq)+1:03d}", kind=it["kind"], ch=it["ch"], sec=it["kind"],
                        page=0, diff="easy", status="draft", q=it["q"], o=o, a=o.index(correct), why=it.get("why", "")))
    for it in u.SHORT:
        assert it["kind"] not in MCQ_KINDS, it
        d = dict(id=f"{PRE}-S{len(short)+1:03d}", kind=it["kind"], ch=it["ch"], sec=it["kind"],
                 page=0, diff="medium", status="draft", q=it["q"], ans=it["ans"])
        for k in ("qs", "title"):
            if k in it:
                d[k] = it[k]
        short.append(d)

    # sanity checks
    assert len({x["q"] for x in mcq}) == len(mcq), "duplicate MCQ question"
    for p in short:
        if p["kind"] == "tafheem":
            assert len(p.get("qs", [])) == 5, p["q"][:40]

    json.dump(dict(board="kpk", **{"class": 9}, subject="urdu",
                   textbook="اردو، جماعت نہم، خیبر پختونخوا ٹیکسٹ بک بورڈ (KPTBB)، پشاور",
                   mcq=mcq, short=short, long=[]),
              open(f"src/data/banks/{KEY}.json", "w"), indent=1, ensure_ascii=False)

    # topics: one entry per unit, listing the kinds present as its sections (for "Make your own paper")
    chapters = {}
    for ch in sorted(set(x["ch"] for x in mcq + short)):
        kinds = sorted({x["kind"] for x in mcq + short if x["ch"] == ch}, key=lambda k: list(KIND_LABEL).index(k))
        chapters[str(ch)] = [dict(sec=k, label=f"{ch}.{i+1}", name=KIND_LABEL[k], page=0, removed=False)
                             for i, k in enumerate(kinds)]
    json.dump(dict(book="اردو 9 (KPTBB، پشاور)", names=u.NAMES, chapters=chapters),
              open(f"src/data/topics-{KEY}.json", "w"), indent=1, ensure_ascii=False)

    json.dump({}, open(f"src/data/urdu/{KEY}.json", "w"))

    print(len(mcq), "MCQs:", Counter(q["kind"] for q in mcq))
    print(len(short), "short:", Counter(q["kind"] for q in short))


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build()
