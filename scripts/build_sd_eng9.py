"""Build the Sindh boards English 9 bank and topics from scripts/drafts/sd_eng9.py (task engine, English only: no Urdu map entries).
Book: Secondary Stage English Book-I, Class IX (units as in the ZUEB Grade IX English exam syllabus 2025). Unit 0 = grammar and composition."""
import json, os, random, sys
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import sd_eng9 as e

KEY, PRE = "sindh-9-english", "SE9"


def build():
    mcq, short = [], []
    def M(kind, ch, sec, q, opts, why):
        assert len(opts) == 4 and len(set(opts)) == 4, q
        o = opts[:]; random.Random(f"{PRE}-{q}").shuffle(o)
        mcq.append(dict(id=f"{PRE}-M{len(mcq)+1:03d}", kind=kind, ch=ch, sec=sec, page=0, diff="medium", status="draft", q=q, o=o, a=o.index(opts[0]), why=why))
    def S(kind, ch, sec, q, ans, **extra):
        short.append(dict(id=f"{PRE}-S{len(short)+1:03d}", kind=kind, ch=ch, sec=sec, page=0, diff="medium", status="draft", q=q, ans=ans, **extra))
    for u, q, o, why in e.CMCQ: M("cmcq", u, "cmcq", q, o, why)
    for q, o, why in e.GMCQ: M("grammar", 0, "grammar", q, o, why)
    for u, q, a in e.QA: S("qa", u, "qa", q, a)
    for u, w in e.WORDS: S("word", u, "word", w, "Sentences will vary.")
    for q, a in e.DIRECT: S("fsent", 0, "fsent", q, a)
    for i, (lines, a) in enumerate(e.STANZAS, 1): S("stanza", 9, "stanza", lines, a, title=f"Daffodils (stanza {i})")
    for text, qs, a in e.PASSAGES:
        assert len(qs) == 5; S("passage", 0, "passage", text, a, qs=qs)
    note = "Answers will vary; check format, content, organisation and language."
    for kind, q in e.LETTERS: S(kind, 0, kind, q, note)
    for t in e.ESSAYS: S("essay", 0, "essay", t, note)
    for q, a in e.URDU: S("urdu", 0, "urdu", q, a)
    assert len({x["q"] for x in mcq + short}) == len(mcq + short), "duplicate"
    json.dump(dict(board="sindh", **{"class": 9}, subject="english", textbook="Secondary Stage English Book-I, Class IX (Sindh); units as in the ZUEB Grade IX English syllabus 2025",
                   mcq=mcq, short=short, long=[]), open(f"src/data/banks/{KEY}.json", "w"), indent=1, ensure_ascii=False)
    names = {"cmcq": "Textbook MCQs", "qa": "Short questions", "word": "Words and phrases", "stanza": "Stanzas", "grammar": "Grammar MCQs",
             "fsent": "Do as directed", "passage": "Comprehension passages", "letter": "Letters and emails", "application": "Applications",
             "essay": "Essays", "urdu": "Translation into English"}
    chapters = {}
    for ch in range(0, 10):
        secs = sorted({x["sec"] for x in mcq + short if x["ch"] == ch}, key=list(names).index)
        chapters[str(ch)] = [dict(sec=s, label=f"{ch}.{i+1}", name=names[s], page=0, removed=False) for i, s in enumerate(secs)]
    json.dump(dict(book="Secondary Stage English Book-I, Class IX (Sindh)", chapters=chapters), open(f"src/data/topics-{KEY}.json", "w"), indent=1, ensure_ascii=False)
    json.dump({}, open(f"src/data/urdu/{KEY}.json", "w"))
    print(len(mcq), "MCQs;", Counter(q["kind"] for q in short), Counter(q["ch"] for q in short if q["kind"] == "qa"))

if __name__ == "__main__":
    build()
