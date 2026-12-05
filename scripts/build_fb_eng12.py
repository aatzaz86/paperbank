"""Build the Federal Board (FBISE) English 12 (HSSC-II) bank and topics from scripts/drafts/fb_eng12_*.py.
FBISE English HSSC-II (NCP 2022-23) is curriculum-based: unseen passage, unseen poetry, fiction elements, essay and grammar.
Units are the competencies: 1 Reading, 2 Poetry and Fiction, 3 Vocabulary and Grammar, 4 Writing.
Passages and prompts are original; poems are public domain (published before 1929)."""
import json, os, random, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import fb_eng12_reading as r, fb_eng12_lang as l

TOPIC = {"pos": "Parts of speech", "phrase": "Phrases, clauses and sentence types", "vocab": "Vocabulary and idioms",
         "figure": "Figurative language", "fiction": "Elements of fiction"}
SECS = {1: [("fpassage", "Unseen passages: summary, comprehension and contextual meanings")],
        2: [("fpoemq", "Poetic extracts: imagery, figures of speech, rhyme scheme, paraphrase"), ("fiction", "Elements of fiction (90-120 words)")],
        3: [("fmcq-" + k, v) for k, v in TOPIC.items()] + [("fprep", "Prepositions and prepositional phrases"),
            ("fverb", "Verbs, verbals and tenses"), ("wordform", "Word formation"), ("ftrans", "Transitional devices")],
        4: [("essay", "Essay writing (250-300 words, with outline)"), ("edit", "Editing and proofreading")]}


def build():
    mcq, short = [], []
    def S(kind, ch, q, ans, **extra):
        short.append(dict(id=f"F12E-S{len(short)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft", q=q, ans=ans, **extra))
    for topic, q, opts, why in l.MCQ:
        assert len(opts) == 4 and len(set(opts)) == 4, q
        o = opts[:]; random.Random(f"E12-{q}").shuffle(o)
        mcq.append(dict(id=f"F12E-M{len(mcq)+1:03d}", kind="fmcq", ch=3, sec="fmcq-" + topic, page=0, diff="medium", status="draft",
                        q=re.sub(r"\*([^*]+)\*", r"**\1**", q), o=o, a=o.index(opts[0]), why=why))
    for title, text, qs, ans in r.PASSAGES:
        assert len(qs) == 6 and 240 <= len(text.split()) <= 340, (title, len(text.split()))
        S("fpassage", 1, text, ans, qs=qs, title=title)
    for title, poet, lines, qs, ans in r.POEMQ:
        S("fpoemq", 2, lines, f"“{title}” by {poet}. {ans}", qs=qs, title=title)
    for q, ans in r.FICTION:
        S("fiction", 2, q + " (90-120 words)", ans)
    for title, outline in l.ESSAY:
        S("essay", 4, f"{title}. (Outline: {outline})", "Answers will vary; check introduction, development of each point in the outline, organisation, language and conclusion (250-300 words).")
    for para, ans in l.EDIT:
        S("edit", 4, para, ans)
    for bar, text, ans in l.PREP:
        assert text.count("______") == 6, text
        S("fprep", 3, f"[ {bar} ]\n{text}", ans)
    for q, ans in l.VERB:
        S("fverb", 3, q, ans)
    for text, ans in l.WORDFORM:
        assert text.count("______") == 7, text
        S("wordform", 3, text, ans)
    for bar, text, ans in l.TRANS:
        assert text.count("______") == 6, text
        S("ftrans", 3, f"[ {bar} ]\n{text}", ans)
    assert len({q["q"] for q in mcq + short}) == len(mcq + short), "duplicate"
    bank = dict(board="federal", **{"class": 12}, subject="english",
                textbook="FBISE Assessment Framework and Model Question Paper, English (Compulsory) HSSC-II, NCP 2022-23 (no prescribed textbook passages)",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/federal-12-english.json", "w"), indent=1, ensure_ascii=False)
    topics = {str(ch): [dict(sec=s, label=f"{ch}.{i+1}", name=n, page=0, removed=False) for i, (s, n) in enumerate(secs)] for ch, secs in SECS.items()}
    json.dump(dict(book="English (Compulsory) 12, FBISE HSSC-II (curriculum-based)", chapters=topics), open("src/data/topics-federal-12-english.json", "w"), indent=1)
    from collections import Counter
    print(len(mcq), "MCQs;", Counter(q["kind"] for q in short))

if __name__ == "__main__":
    build()
