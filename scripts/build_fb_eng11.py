"""Build the Federal Board (FBISE) English 11 (HSSC-I) bank and topics from scripts/drafts/fb_eng11_*.py.
FBISE English HSSC-I (NCP 2022-23) is curriculum-based: unseen passage, unseen poetry, drama/story elements, writing and grammar.
Units: 1 Reading, 2 Poetry and Drama, 3 Vocabulary and Grammar, 4 Writing. Passages and prompts are original; poems are public domain."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import fb_eng11_reading as r, fb_eng11_lang as l

TOPIC = {"grammar": "Parts of speech, verbals, phrases, clauses and sentence types", "literary": "Literary terms", "vocab": "Vocabulary and spelling"}
SECS = {1: [("fpassage", "Unseen passages: summary, comprehension and contextual meanings")],
        2: [("fpoemq", "Poetic extracts"), ("drama", "Elements of drama and short story")],
        3: [("fmcq-" + k, v) for k, v in TOPIC.items()] + [("fidiom", "Idioms"), ("fnarr", "Direct and indirect narration"), ("punct", "Punctuation")],
        4: [("letter", "Job applications and formal letters"), ("report", "Report writing"), ("paragraph", "Paragraph writing (100-120 words)")]}


def build():
    mcq, short = [], []
    def S(kind, ch, q, ans, **extra):
        short.append(dict(id=f"F11E-S{len(short)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft", q=q, ans=ans, **extra))
    for topic, q, opts, why in l.MCQ:
        assert len(opts) == 4 and len(set(opts)) == 4, q
        o = opts[:]; random.Random(f"E11-{q}").shuffle(o)
        mcq.append(dict(id=f"F11E-M{len(mcq)+1:03d}", kind="fmcq", ch=3, sec="fmcq-" + topic, page=0, diff="medium", status="draft",
                        q=q, o=o, a=o.index(opts[0]), why=why))
    for title, text, qs, ans in r.PASSAGES:
        assert len(qs) == 6 and 250 <= len(text.split()) <= 350, (title, len(text.split()))
        S("fpassage", 1, text, ans, qs=qs, title=title)
    for title, poet, lines, qs, ans in r.POEMQ:
        S("fpoemq", 2, lines, f"“{title}” by {poet}. {ans}", qs=qs, title=title)
    for q, ans in r.DRAMA:
        S("drama", 2, q, ans)
    for idiom, right, wrong in l.IDIOM:
        a, b = (right, wrong) if random.Random(idiom).random() < 0.5 else (wrong, right)
        S("fidiom", 3, f"{idiom}: (a) {a}  (b) {b}", right)
    for text, ans in l.NARR:
        S("fnarr", 3, text, ans)
    for text, ans in l.PUNCT:
        S("punct", 3, text, ans)
    for q in l.LETTER:
        S("letter", 4, q, "Answers will vary; check format (address, date, salutation, subject, closing) and body (opening, purpose, details, closing).")
    for q in l.REPORT:
        S("report", 4, q, "Answers will vary; check heading (To, From, Subject, Date), introduction, body (nature, causes, impact, measures) and conclusion.")
    for t in l.PARAGRAPH:
        S("paragraph", 4, t, "Answers will vary; check topic sentence, supporting details, coherence and language (100-120 words).")
    assert len({q["q"] + str(q.get("o")) for q in mcq + short}) == len(mcq + short), "duplicate"
    bank = dict(board="federal", **{"class": 11}, subject="english",
                textbook="FBISE Assessment Framework and Model Question Paper, English (Compulsory) HSSC-I, NCP 2022-23 (no prescribed textbook passages)",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/federal-11-english.json", "w"), indent=1, ensure_ascii=False)
    topics = {str(ch): [dict(sec=s, label=f"{ch}.{i+1}", name=n, page=0, removed=False) for i, (s, n) in enumerate(secs)] for ch, secs in SECS.items()}
    json.dump(dict(book="English (Compulsory) 11, FBISE HSSC-I (curriculum-based)", chapters=topics), open("src/data/topics-federal-11-english.json", "w"), indent=1)
    from collections import Counter
    print(len(mcq), "MCQs;", Counter(q["kind"] for q in short))

if __name__ == "__main__":
    build()
