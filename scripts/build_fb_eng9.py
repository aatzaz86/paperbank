"""Build the Federal Board (FBISE) English 9 bank and topics from scripts/drafts/fb_eng9_*.py.
FBISE English SSC-I (NCP 2022-23) is not tied to a textbook: the paper has unseen passages, unseen poetry, grammar and
writing. Units are the competencies: 1 Reading, 2 Poetry, 3 Vocabulary and Grammar, 4 Writing.
Passages and writing prompts are original; poems are public domain (published before 1929)."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import fb_eng9_reading as r, fb_eng9_lang as l

TOPIC = {"pos": "Parts of speech", "verbal": "Gerunds, participles and infinitives", "clause": "Phrases, clauses and sentence types",
         "conj": "Conjunctions and transitional devices", "prep": "Prepositions", "article": "Articles", "tense": "Tenses",
         "voice": "Voice and narration", "agree": "Subject-verb agreement", "vocab": "Vocabulary: synonyms, antonyms, connotation, spelling, idioms",
         "figure": "Figures of speech", "punct": "Punctuation"}
SECS = {1: [("fpassage", "Unseen passages: summary and comprehension")],
        2: [("fstanza", "Paraphrase of stanzas"), ("fpoemq", "Stanza-based questions")],
        3: [("fmcq-" + k, v) for k, v in TOPIC.items()] + [("ftrans", "Transitional devices (fill in the blanks)"),
            ("fsent", "Do as directed: tenses, voice, narration, prepositions, transformation"), ("punct", "Punctuation of a paragraph")],
        4: [("letter", "Formal letters"), ("paragraph", "Paragraph writing (80-100 words)"), ("dialogue", "Dialogue writing")]}


def build():
    mcq, short = [], []
    def S(kind, ch, q, ans, **extra):
        short.append(dict(id=f"F9E-S{len(short)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft", q=q, ans=ans, **extra))
    for topic, q, opts, why in l.MCQ:
        assert len(opts) == 4 and len(set(opts)) == 4, q
        o = opts[:]; random.Random(f"E9-{q}").shuffle(o)
        mcq.append(dict(id=f"F9E-M{len(mcq)+1:03d}", kind="fmcq", ch=3, sec="fmcq-" + topic, page=0, diff="medium", status="draft",
                        q=q, o=o, a=o.index(opts[0]), why=why))
    for title, text, qs, ans in r.PASSAGES:
        assert len(qs) == 5 and 230 <= len(text.split()) <= 360, (title, len(text.split()))
        S("fpassage", 1, text, ans, qs=qs, title=title)
    for title, poet, lines, ans in r.STANZAS:
        S("fstanza", 2, lines, f"“{title}” by {poet}. {ans}", title=title)
    for title, poet, lines, qs, ans in r.POEMQ:
        S("fpoemq", 2, lines, f"“{title}” by {poet}. {ans}", qs=qs, title=title)
    for words, text, ans in l.TRANS:
        assert text.count("______") == 5, text
        S("ftrans", 3, f"[ {words} ]\n{text}", ans)
    for q, ans in l.SENT:
        S("fsent", 3, q, ans)
    for q, ans in l.PUNCT:
        S("punct", 3, q, ans)
    for kind, rows in (("letter", l.LETTER), ("paragraph", l.PARAGRAPH), ("dialogue", l.DIALOGUE)):
        for q in rows:
            S(kind, 4, q, "Answers will vary; check format, content, organisation and language.")
    bank = dict(board="federal", **{"class": 9}, subject="english",
                textbook="FBISE Assessment Framework and Model Question Paper, English (Compulsory) SSC-I, NCP 2022-23 (no prescribed textbook passages)",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/federal-9-english.json", "w"), indent=1, ensure_ascii=False)
    topics = {str(ch): [dict(sec=s, label=f"{ch}.{i+1}", name=n, page=0, removed=False) for i, (s, n) in enumerate(secs)] for ch, secs in SECS.items()}
    json.dump(dict(book="English (Compulsory) 9, FBISE SSC-I (curriculum-based)", chapters=topics), open("src/data/topics-federal-9-english.json", "w"), indent=1)
    from collections import Counter
    print(len(mcq), "MCQs;", Counter(q["kind"] for q in short))

if __name__ == "__main__":
    build()
