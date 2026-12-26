"""Build the KP (KPTBB Peshawar) English 9 bank and topics from scripts/drafts/kp_eng9_units.py and kp_eng9_grammar.py.
Task-engine subject, English only (no Urdu map). Book: A Textbook of English, Grade 9, Khyber Pakhtunkhwa Textbook Board, Peshawar.
Unit 0 = Grammar and Composition; units 1-7 = the lessons. Outputs banks/kpk-9-english.json, topics-kpk-9-english.json, urdu/kpk-9-english.json (empty)."""
import json, os, random, sys
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_eng9_units as u, kp_eng9_grammar as g

KEY, PRE = "kpk-9-english", "KP9E"


def build():
    mcq, short = [], []
    for it in u.MCQ + g.MCQ:
        opts = it["o"]; correct = opts[it["a"]]
        o = opts[:]; random.Random(f"{PRE}-{it['q']}-{correct}").shuffle(o)
        assert len(o) == 4 and len(set(o)) == 4, it["q"]
        mcq.append(dict(id=f"{PRE}-M{len(mcq)+1:03d}", kind=it["kind"], ch=it["ch"], sec=it["kind"],
                        page=0, diff="easy", status="draft", q=it["q"], o=o, a=o.index(correct), why=it.get("why", "")))
    for it in u.SHORT + g.SHORT:
        d = dict(id=f"{PRE}-S{len(short)+1:03d}", kind=it["kind"], ch=it["ch"], sec=it["kind"],
                 page=0, diff="medium", status="draft", q=it["q"], ans=it["ans"])
        for k in ("qs", "title"):
            if k in it: d[k] = it[k]
        short.append(d)
    # sanity: question text unique; passages have 5 questions; options nonempty
    assert len({x["q"] for x in mcq}) == len(mcq), "duplicate MCQ"
    for p in short:
        if p["kind"] == "passage":
            assert len(p.get("qs", [])) == 5, p["q"][:40]
    json.dump(dict(board="kpk", **{"class": 9}, subject="english",
                   textbook="A Textbook of English, Grade 9, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
                   mcq=mcq, short=short, long=[]),
              open(f"src/data/banks/{KEY}.json", "w"), indent=1, ensure_ascii=False)
    names = {"grammar": "Grammar MCQs", "verb": "Verb forms", "meaning": "Word meanings", "qa": "Short questions",
             "stanza": "Stanzas (paraphrase)", "poemq": "Stanza with questions", "passage": "Comprehension passages",
             "trans_eu": "Translation into Urdu", "urdu": "Translation into English", "letter": "Applications and letters",
             "story": "Stories", "dialogue": "Dialogue writing"}
    chapters = {}
    for ch in range(0, 8):
        secs = sorted({x["sec"] for x in mcq + short if x["ch"] == ch}, key=list(names).index)
        chapters[str(ch)] = [dict(sec=s, label=f"{ch}.{i+1}", name=names[s], page=0, removed=False) for i, s in enumerate(secs)]
    json.dump(dict(book="A Textbook of English, Grade 9 (KPTBB, Peshawar)", chapters=chapters),
              open(f"src/data/topics-{KEY}.json", "w"), indent=1, ensure_ascii=False)
    json.dump({}, open(f"src/data/urdu/{KEY}.json", "w"))
    print(len(mcq), "MCQs:", Counter(q["kind"] for q in mcq))
    print(len(short), "short:", Counter(q["kind"] for q in short))


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build()
