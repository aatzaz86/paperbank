"""Build the Federal Board (FBISE) Tarjuma-tul-Quran 12 bank and topics from scripts/drafts/fb_tq12.py.
FBISE HSSC-II Translation of the Holy Quran (Inclusive Scheme of Studies 2024): 50 marks, 17 prescribed surahs
(An-Nisa, Al-Ma'idah, An-Nur, Al-Ahzab, Muhammad, Al-Fath, Al-Hujurat, Al-Hadid, Al-Mujadilah, Al-Hashr, Al-Mumtahanah,
As-Saff, Al-Jumu'ah, Al-Munafiqun, At-Taghabun, At-Talaq, At-Tahrim). Each surah is a unit."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import fb_tq12 as d

NAMES = {"tmcq": "معروضی سوالات", "tsq": "مختصر سوالات (موضوع، وجہ تسمیہ، واقعات)", "tlafz": "قرآنی الفاظ کے معانی",
         "tayat": "آیات کا ترجمہ اور وضاحت", "terq": "تفصیلی سوالات"}


def build():
    mcq, short = [], []
    def S(kind, ch, q, ans, **extra):
        short.append(dict(id=f"F12Q-S{len(short)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft", q=q, ans=ans, **extra))
    for u, s in d.S.items():
        for q, opts in s["MCQ"]:
            assert len(opts) == 4 and len(set(opts)) == 4, q
            o = opts[:]; random.Random(f"Q12-{q}").shuffle(o)
            mcq.append(dict(id=f"F12Q-M{len(mcq)+1:03d}", kind="tmcq", ch=u, sec="tmcq", page=0, diff="medium", status="draft", q=q, o=o, a=o.index(opts[0]), why=s["name"]))
        for q, a in s["SQ"]: S("tsq", u, q, a)
        for w, m in s["WORDS"]: S("tlafz", u, w, m)
        for ar, ref, tr in s["AYAT"]: S("tayat", u, f"{ar}\n({ref})", tr)
        for q, a in s["ERQ"]: S("terq", u, q, a)
    bank = dict(board="federal", **{"class": 12}, subject="tarjuma",
                textbook="FBISE Assessment Framework and Model Question Paper, Tarjuma-tul-Quran HSSC-II (Inclusive Scheme of Studies 2024): 17 surahs, An-Nisa to At-Tahrim",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/federal-12-tarjuma.json", "w"), indent=1, ensure_ascii=False)
    topics = {}
    for u in d.S:
        kinds = [k for k in NAMES if any(q["ch"] == u and q["kind"] == k for q in mcq + short)]
        topics[str(u)] = [dict(sec=k, label=f"{u}.{i+1}", name=NAMES[k], page=0, removed=False) for i, k in enumerate(kinds)]
    json.dump(dict(book="ترجمۃ القرآن المجید دوازدہم، وفاقی بورڈ (سورۃ النساء تا سورۃ التحریم)", chapters=topics), open("src/data/topics-federal-12-tarjuma.json", "w"), indent=1, ensure_ascii=False)
    from collections import Counter
    print(len(mcq), "MCQs;", Counter(q["kind"] for q in short))

if __name__ == "__main__":
    build()
