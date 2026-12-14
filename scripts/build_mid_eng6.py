"""Build the PCTB English 6 bank and topics from scripts/drafts/mid_eng6.py (task engine, English only: empty Urdu map).
Middle-school term paper (no board exam at this level). Skill-based: everything lives in unit 0
(Grammar, Comprehension and Composition). Outputs src/data/banks/pctb-6-english.json and topics-pctb-6-english.json."""
import json, os, random, sys
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import mid_eng6 as e

KEY, PRE = "pctb-6-english", "P6E"


def build():
    mcq, short = [], []
    def M(kind, sec, q, opts, why):
        assert len(opts) == 4 and len(set(opts)) == 4, q
        o = opts[:]; random.Random(f"{PRE}-{q}").shuffle(o)
        mcq.append(dict(id=f"{PRE}-M{len(mcq)+1:03d}", kind=kind, ch=0, sec=sec, page=0, diff="medium", status="draft",
                        q=q, o=o, a=o.index(opts[0]), why=why))
    def S(kind, sec, q, ans, **extra):
        short.append(dict(id=f"{PRE}-S{len(short)+1:03d}", kind=kind, ch=0, sec=sec, page=0, diff="medium", status="draft",
                          q=q, ans=ans, **extra))
    for q, o, why in e.VERB: M("verb", "verb", q, o, why)
    for q, o, why in e.MEANING: M("meaning", "meaning", q, o, why)
    for q, o, why in e.GMCQ: M("grammar", "grammar", q, o, why)
    for q, a in e.DIRECT: S("fsent", "fsent", q, a)
    for w in e.WORDS: S("word", "word", w, "Sentences will vary.")
    for text, qs, a in e.PASSAGES:
        assert len(qs) == 5; S("passage", "passage", text, a, qs=qs)
    for eng, urd in e.TRANS: S("para", "para", eng, urd)
    note = "Answers will vary; check format, content, organisation and language."
    for t in e.STORIES: S("story", "story", t, note)
    for t in e.LETTERS: S("letter", "letter", t, note)
    for t in e.ESSAYS: S("essay10", "essay10", t, note)
    assert len({x["q"] for x in mcq + short}) == len(mcq + short), "duplicate"
    json.dump(dict(board="pctb", **{"class": 6}, subject="english",
                   textbook="PCTB English Grade 6 (Single National Curriculum); middle-school term paper, no board exam at this level",
                   mcq=mcq, short=short, long=[]), open(f"src/data/banks/{KEY}.json", "w"), indent=1, ensure_ascii=False)
    names = {"verb": "Verb forms", "meaning": "Word meanings", "grammar": "Grammar MCQs", "fsent": "Do as directed",
             "word": "Words and phrases", "passage": "Comprehension passages", "para": "Translation into Urdu",
             "story": "Stories", "letter": "Letters", "essay10": "Composition (ten sentences)"}
    secs = sorted({x["sec"] for x in mcq + short}, key=list(names).index)
    chapters = {"0": [dict(sec=s, label=f"0.{i+1}", name=names[s], page=0, removed=False) for i, s in enumerate(secs)]}
    json.dump(dict(book="PCTB English Grade 6 (Single National Curriculum)", chapters=chapters),
              open(f"src/data/topics-{KEY}.json", "w"), indent=1, ensure_ascii=False)
    json.dump({}, open(f"src/data/urdu/{KEY}.json", "w"))
    print(len(mcq), "MCQs;", dict(Counter(q["kind"] for q in short)))


if __name__ == "__main__":
    build()
