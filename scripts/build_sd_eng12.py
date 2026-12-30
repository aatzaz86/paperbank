"""Build the Sindh boards English XII (HSSC-II) bank and topics from scripts/drafts/sd_eng12_biek.py (task engine, English only).
Units are the texts of the new English XII book asked in the BIEK Karachi Model Paper 2026. Unit 0 = grammar and composition.
Questions are written in our own words; no textbook passage, poem or speech is reproduced. Comprehension, précis and
translation passages, personal statements, emails and essays are original."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import sd_eng12_biek as e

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
    for u, q, o, why in e.MEANING: M("meaning", 0, q, o, why)
    for q, o, why in e.GMCQ: M("grammar", 0, q, o, why)
    for u, q, a in e.QA: S("qa", u, q, a)
    for q, a in e.DIRECT: S("fsent", 0, q, a)
    for q, a in e.NARRATION: S("narration", 0, q, a)
    for q, a in e.VOICE: S("voice", 0, q, a)
    for q, a in e.PUNCT: S("punct", 0, q, a)
    for text, qs, a in e.PASSAGES:
        assert len(qs) == 5; S("passage", 0, text, a, qs=qs)
    for title, text, precis in e.PRECIS:
        S("precis", 0, "Write a précis of the following passage and suggest a suitable title:\n" + text, f"Title: {title}\n{precis}")
    for q, a in e.PSTATEMENT: S("pstatement", 0, q, a)
    for q, a in e.EMAILS: S("femail", 0, q, a)
    for title, a in e.ESSAYS: S("essay", 0, title, a)
    for text, urd in e.TRANSLATE: S("para", 0, text, urd)

    assert len({x["q"] for x in mcq + short}) == len(mcq + short), "duplicate question text"
    json.dump(dict(board="sindh", **{"class": 12}, subject="english",
                   textbook="English XII (new Sindh book); texts as asked in the BIEK Karachi Model Paper 2026",
                   mcq=mcq, short=short, long=[]), open(f"src/data/banks/{KEY}.json", "w"), indent=1, ensure_ascii=False)

    names = {"cmcq": "Textbook MCQs", "meaning": "Vocabulary MCQs", "grammar": "Grammar MCQs", "qa": "Short questions",
             "fsent": "Do as directed", "narration": "Change of narration", "voice": "Change of voice", "punct": "Punctuation",
             "passage": "Comprehension passages", "precis": "Précis writing", "pstatement": "Personal statements",
             "femail": "Formal emails", "essay": "Essays", "para": "Translation into Urdu"}
    chapters = {}
    for ch in range(0, len(e.UNITS) + 1):
        secs = sorted({x["sec"] for x in mcq + short if x["ch"] == ch}, key=lambda s: list(names).index(s))
        chapters[str(ch)] = [dict(sec=s, label=f"{ch}.{i+1}", name=names[s], page=0, removed=False) for i, s in enumerate(secs)]
    json.dump(dict(book="English XII (new Sindh book)", chapters=chapters),
              open(f"src/data/topics-{KEY}.json", "w"), indent=1, ensure_ascii=False)
    json.dump({}, open(f"src/data/urdu/{KEY}.json", "w"), indent=1, ensure_ascii=False)

    from collections import Counter
    ck = Counter(x["kind"] for x in mcq + short)
    print("English XII:", len(mcq), "MCQ,", len(short), "short", dict(ck))


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build()
