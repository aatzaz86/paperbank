# -*- coding: utf-8 -*-
"""Build the Balochistan (BTBB) English 9 bank and topics from scripts/drafts/bq_eng9.py.
BBISE Quetta SSC-I English, 75 marks, task paper; curriculum-based with UNSEEN texts (like the Federal SLO
paper) to stay clear of copyright on textbook lessons. Units: 1 Reading, 2 Poetry, 3 Vocabulary and Grammar,
4 Writing."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_eng9 as e

TOPIC = {"pos": "Parts of speech", "prep": "Prepositions", "article": "Articles", "tense": "Tenses",
         "voice": "Voice and narration", "agree": "Subject-verb agreement", "conj": "Conjunctions and transitional devices",
         "vocab": "Vocabulary: synonyms, antonyms, spelling, idioms"}
SECS = {1: [("fpassage", "Unseen passages: summary and comprehension")],
        2: [("fstanza", "Paraphrase of stanzas"), ("fpoemq", "Stanza-based questions")],
        3: [("fmcq-" + k, v) for k, v in TOPIC.items()] + [("ftrans", "Transitional devices (fill in the blanks)"),
            ("fsent", "Do as directed"), ("punct", "Punctuation of a paragraph")],
        4: [("letter", "Letters and applications"), ("paragraph", "Paragraph writing (80-100 words)"), ("dialogue", "Dialogue writing")]}


def build():
    mcq, short = [], []
    def S(kind, ch, q, ans, **extra):
        short.append(dict(id=f"BQ9E-S{len(short)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft", q=q, ans=ans, **extra))
    for topic, q, opts, why in e.MCQ:
        assert len(opts) == 4 and len(set(opts)) == 4 and topic in TOPIC, q
        o = opts[:]; random.Random(f"BQE9-{q}").shuffle(o)
        mcq.append(dict(id=f"BQ9E-M{len(mcq)+1:03d}", kind="fmcq", ch=3, sec="fmcq-" + topic, page=0, diff="medium", status="draft",
                        q=q, o=o, a=o.index(opts[0]), why=why))
    for title, text, qs, ans in e.PASSAGES:
        assert len(qs) == 5 and 200 <= len(text.split()) <= 400, (title, len(text.split()))
        S("fpassage", 1, text, ans, qs=qs, title=title)
    for title, poet, lines, ans in e.STANZAS:
        S("fstanza", 2, lines, f"\u201c{title}\u201d by {poet}. {ans}", title=title)
    for title, poet, lines, qs, ans in e.POEMQ:
        S("fpoemq", 2, lines, f"\u201c{title}\u201d by {poet}. {ans}", qs=qs, title=title)
    for words, text, ans in e.TRANS:
        assert text.count("______") == 5, text
        S("ftrans", 3, f"[ {words} ]\n{text}", ans)
    for q, ans in e.SENT: S("fsent", 3, q, ans)
    for q, ans in e.PUNCT: S("punct", 3, q, ans)
    for kind, rows in (("letter", e.LETTER), ("paragraph", e.PARAGRAPH), ("dialogue", e.DIALOGUE)):
        for q in rows:
            S(kind, 4, q, "Answers will vary; check format, content, organisation and language.")
    bank = dict(board="balochistan", **{"class": 9}, subject="english",
                textbook="BBISE Quetta SSC-I English; BTBB English 9 (National Curriculum 2022-23); curriculum-based, unseen texts",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/balochistan-9-english.json", "w"), indent=1, ensure_ascii=False)
    topics = {str(ch): [dict(sec=s, label=f"{ch}.{i+1}", name=n, page=0, removed=False) for i, (s, n) in enumerate(secs)] for ch, secs in SECS.items()}
    json.dump(dict(book="English 9, Balochistan Board (curriculum-based, unseen texts)", chapters=topics),
              open("src/data/topics-balochistan-9-english.json", "w"), indent=1)
    from collections import Counter
    print(len(mcq), "MCQs;", Counter(q["kind"] for q in short))


if __name__ == "__main__":
    build()
