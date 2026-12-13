"""Build the Sindh boards English XII (HSSC-II) bank and topics from scripts/drafts/sd_eng12.py (task engine, English only).
Units are the prose, drama, poetry and novel named in the ZUEB Grade XII English (Compulsory) model paper 2025. Unit 0 =
grammar and composition. Questions are written in our own words; the textbook passages, poems, play and novel are never
reproduced (short questions and answers only). Comprehension passages are original."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import sd_eng12 as e

KEY, PRE = "sindh-12-english", "SE12"


def build():
    mcq, short = [], []

    def M(kind, ch, q, opts, why):
        assert len(opts) == 4 and len(set(opts)) == 4, q
        o = opts[:]; random.Random(f"{PRE}-{q}").shuffle(o)
        mcq.append(dict(id=f"{PRE}-M{len(mcq)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft", q=q, o=o, a=o.index(opts[0]), why=why))

    def S(kind, ch, q, ans, **extra):
        short.append(dict(id=f"{PRE}-S{len(short)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft", q=q, ans=ans, **extra))

    for u, q, o, why in e.CMCQ: M("cmcq", u, q, o, why)
    for q, o, why in e.MEANING: M("meaning", 0, q, o, why)
    for q, o, why in e.GMCQ: M("grammar", 0, q, o, why)
    for u, q, a in e.QA: S("qa", u, q, a)
    for u, q, a in e.PLAYQ: S("play", u, q, a)
    for q, a in e.PAIRS: S("pair", 0, q, a)
    for q, a in e.PHRASAL: S("phrasal", 0, q, a)
    for q, a in e.WORDS: S("word", 0, q, a)
    for u, q, a in e.RTC: S("rtc", u, q, a)
    for q, a in e.NARRATION: S("narration", 0, q, a)
    for text, qs, a in e.PASSAGES:
        assert len(qs) == 5; S("passage", 0, text, a, qs=qs)
    note = "Answers will vary; check format, content, organisation and language."
    for q in e.ESSAYS: S("essay", 0, q, note)

    assert len({x["q"] for x in mcq + short}) == len(mcq + short), "duplicate question text"
    json.dump(dict(board="sindh", **{"class": 12}, subject="english",
                   textbook="English (Compulsory) XII, Sindh revised curriculum; prose, drama, poetry and the novel from the ZUEB Grade XII English model paper 2025",
                   mcq=mcq, short=short, long=[]), open(f"src/data/banks/{KEY}.json", "w"), indent=1, ensure_ascii=False)

    names = {"cmcq": "Textbook MCQs", "meaning": "Vocabulary MCQs", "grammar": "Grammar MCQs", "qa": "Short questions",
             "play": "Questions from the drama / novel", "pair": "Pairs of words", "phrasal": "Phrasal verbs", "word": "Word meanings",
             "rtc": "Reference to the context", "narration": "Change of narration", "passage": "Comprehension passages", "essay": "Essays"}
    chapters = {}
    for ch in range(0, len(e.UNITS) + 1):
        secs = sorted({x["sec"] for x in mcq + short if x["ch"] == ch}, key=lambda s: list(names).index(s))
        chapters[str(ch)] = [dict(sec=s, label=f"{ch}.{i+1}", name=names[s], page=0, removed=False) for i, s in enumerate(secs)]
    json.dump(dict(book="English (Compulsory) XII (Sindh revised curriculum)", chapters=chapters),
              open(f"src/data/topics-{KEY}.json", "w"), indent=1, ensure_ascii=False)
    json.dump({}, open(f"src/data/urdu/{KEY}.json", "w"), indent=1, ensure_ascii=False)

    from collections import Counter
    ck = Counter(x["kind"] for x in mcq + short)
    print("English XII:", len(mcq), "MCQ,", len(short), "short.", dict(ck))


if __name__ == "__main__":
    build()
