"""Build the Federal Board (FBISE) Tarjuma-tul-Quran 10 (SSC-II) bank and topics.
FBISE Scheme of Studies (Grade X surahs): Al-An'am, Al-A'raf, Yunus, Hud, Ar-Ra'd, Ibrahim, Al-Hijr, An-Nahl, Al-Isra, Al-Kahf,
Al-Mu'minun, Az-Zumar, Ghafir, Fussilat, Ash-Shura: the same 15 surahs as the Punjab class-10 book, so the content comes from
src/data/banks/punjab-10-tarjuma.json (built from the PCTB book; ayat from scripts/drafts/tq10_ayat.json), re-cut into the
Federal kinds: tmcq, tsq, tlafz, tayat, terq (the book's notes on each surah's basic themes, 8 marks)."""
import json, random

KIND = {"mcq": "tmcq", "sq": "tsq", "word": "tlafz", "ayat": "tayat", "note": "terq"}
NAMES = {"tmcq": "معروضی سوالات", "tsq": "مختصر سوالات (تعارف، مضامین، واقعات)", "tlafz": "قرآنی الفاظ کے معانی",
         "tayat": "آیات کا ترجمہ اور وضاحت", "terq": "تفصیلی سوالات (بنیادی مضامین پر نوٹ)"}


def build():
    src = json.load(open("src/data/banks/punjab-10-tarjuma.json"))
    names = [c["name"] for c in next(p for p in json.load(open("src/data/patterns.json"))["patterns"] if p["subject"] == "tarjuma" and p["class"] == 10)["chapters"]]
    mcq, short = [], []
    for q in src["mcq"]:
        o = q["o"] if isinstance(q["o"], list) else eval(q["o"])
        assert len(o) == 4
        mcq.append(dict(id=f"F10Q-M{len(mcq)+1:03d}", kind="tmcq", ch=int(q["ch"]), sec="tmcq", page=0, diff=q.get("diff", "medium"),
                        status="draft", q=q["q"], o=o, a=int(q["a"]), why=names[int(q["ch"]) - 1]))
    for q in src["short"]:
        k = KIND.get(q["kind"])
        if not k:
            continue
        text = f"{q['ar']}\n({q['ref']})" if k == "tayat" else q["q"]
        item = dict(id=f"F10Q-S{len(short)+1:03d}", kind=k, ch=int(q["ch"]), sec=k, page=0, diff=q.get("diff", "medium"), status="draft", q=text, ans=q["ans"])
        if k == "tlafz" and q.get("ar"): item["ar"] = q["ar"]
        short.append(item)
    bank = dict(board="federal", **{"class": 10}, subject="tarjuma",
                textbook="FBISE Translation of the Holy Quran SSC-II (Scheme of Studies, Grade X surahs Al-An'am to Ash-Shura); content from the PCTB class-10 book",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/federal-10-tarjuma.json", "w"), indent=1, ensure_ascii=False)
    topics = {}
    for u in range(1, 16):
        kinds = [k for k in NAMES if any(q["ch"] == u and q["kind"] == k for q in mcq + short)]
        topics[str(u)] = [dict(sec=k, label=f"{u}.{i+1}", name=NAMES[k], page=0, removed=False) for i, k in enumerate(kinds)]
    json.dump(dict(book="ترجمۃ القرآن المجید دہم، وفاقی بورڈ (سورۃ الانعام تا سورۃ الشوریٰ)", chapters=topics),
              open("src/data/topics-federal-10-tarjuma.json", "w"), indent=1, ensure_ascii=False)
    from collections import Counter
    print(len(mcq), "MCQs;", Counter(q["kind"] for q in short))

if __name__ == "__main__":
    build()
