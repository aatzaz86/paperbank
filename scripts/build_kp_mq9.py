# -*- coding: utf-8 -*-
"""Build the KP (KPTBB Peshawar) مطالعہ قرآن حکیم (Mutalea-e-Quran) Class 9 bank and topics.
Task-engine subject, prints in Urdu. The KPTBB Class 9 book (حصہ چہارم) carries 22 lessons:
five prophet stories (قصے) + 17 surahs (Maryam to Al-Ahqaf). The 17 surahs are the same surahs as
the FBISE/Punjab Tarjuma-tul-Quran 9 course, so their questions are reused from scripts/drafts/fb_tq9.py
(PaperBank's own-words content); the five قصے come from scripts/drafts/kp_mq_stories.py (written from the
KPTBB book). Kinds: tmcq (MCQ), tsq (short), tlafz (Quranic word meanings), tayat (ayat translation), terq
(detailed). Word meanings and ayat come from the 17 surahs only. Outputs banks/kpk-9-mutalea-quran.json,
topics-kpk-9-mutalea-quran.json, urdu/kpk-9-mutalea-quran.json (empty: the bank text is already Urdu)."""
import json, os, random, sys
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import fb_tq9 as q          # q.S[1..17] = the 17 surahs
import kp_mq_stories as st   # st.ST[...] = the 5 prophet stories

KEY, PRE = "kpk-9-mutalea-quran", "KP9MQ"
NAMES = {"tmcq": "معروضی سوالات", "tsq": "مختصر سوالات", "tlafz": "قرآنی الفاظ کے معانی",
         "tayat": "آیات کا ترجمہ", "terq": "تفصیلی سوالات"}

# KP book order: 22 chapters (stories interleaved with surahs). Each entry is (chapter_no, lesson dict).
CH = [
    (1, st.ST["zakariya"]), (2, st.ST["maryam"]), (3, st.ST["esa"]),
    (4, q.S[1]), (5, q.S[2]), (6, q.S[3]), (7, q.S[4]), (8, q.S[5]),
    (9, st.ST["lut"]),
    (10, q.S[6]),
    (11, st.ST["sulaiman"]),
    (12, q.S[7]), (13, q.S[8]), (14, q.S[9]), (15, q.S[10]), (16, q.S[11]),
    (17, q.S[12]), (18, q.S[13]), (19, q.S[14]), (20, q.S[15]), (21, q.S[16]), (22, q.S[17]),
]


def build():
    mcq, short = [], []

    def S(kind, ch, question, ans, **extra):
        short.append(dict(id=f"{PRE}-S{len(short)+1:03d}", kind=kind, ch=ch, sec=kind,
                          page=0, diff="medium", status="draft", q=question, ans=ans, **extra))

    for ch, s in CH:
        for question, opts in s["MCQ"]:
            assert len(opts) == 4 and len(set(opts)) == 4, question
            o = opts[:]
            random.Random(f"{PRE}-{question}").shuffle(o)
            mcq.append(dict(id=f"{PRE}-M{len(mcq)+1:03d}", kind="tmcq", ch=ch, sec="tmcq",
                            page=0, diff="medium", status="draft", q=question, o=o, a=o.index(opts[0]), why=s["name"]))
        for question, a in s["SQ"]:
            S("tsq", ch, question, a)
        for w, m in s.get("WORDS", []):
            S("tlafz", ch, w, m)
        for ar, ref, tr in s.get("AYAT", []):
            S("tayat", ch, f"{ar}\n({ref})", tr)
        for question, a in s["ERQ"]:
            S("terq", ch, question, a)

    assert len({x["q"] for x in mcq}) == len(mcq), "duplicate MCQ"

    json.dump(dict(board="kpk", **{"class": 9}, subject="mutalea-quran",
                   textbook="مطالعہ قرآن حکیم (حصہ چہارم)، جماعت نہم، خیبر پختونخوا ٹیکسٹ بک بورڈ (KPTBB)، پشاور",
                   mcq=mcq, short=short, long=[]),
              open(f"src/data/banks/{KEY}.json", "w"), indent=1, ensure_ascii=False)

    # topics: one entry per chapter, listing the kinds present as its sections (for "Make your own paper")
    chapters = {}
    for ch, _ in CH:
        kinds = [k for k in NAMES if any(x["ch"] == ch and x["kind"] == k for x in mcq + short)]
        chapters[str(ch)] = [dict(sec=k, label=f"{ch}.{i+1}", name=NAMES[k], page=0, removed=False)
                             for i, k in enumerate(kinds)]
    json.dump(dict(book="مطالعہ قرآن حکیم، جماعت نہم (KPTBB، پشاور)", chapters=chapters),
              open(f"src/data/topics-{KEY}.json", "w"), indent=1, ensure_ascii=False)

    json.dump({}, open(f"src/data/urdu/{KEY}.json", "w"))

    print(len(mcq), "MCQs;", len(short), "short:", Counter(x["kind"] for x in short))


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build()
