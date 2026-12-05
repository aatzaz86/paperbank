"""Build the Federal Board (FBISE) English 10 (SSC-II) bank and topics from scripts/drafts/fb_eng10.py.
FBISE English SSC-II (NCP 2022-23, AF 2025) is not tied to a textbook: unseen passage with precis, unseen poetry, grammar and writing.
Units: 1 Reading, 2 Poetry, 3 Vocabulary and Grammar, 4 Writing. Passages and prompts are original; poems are public domain."""
import json, os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import fb_eng10 as e

TOPIC = {"pos": "Parts of speech", "verbal": "Gerunds, participles and infinitives", "clause": "Phrases, clauses and sentence types",
         "conj": "Conjunctions", "prep": "Prepositions", "article": "Articles", "tense": "Tenses", "voice": "Voice and narration",
         "modal": "Modal auxiliaries", "adverb": "Adverbs", "vocab": "Vocabulary: synonyms, antonyms, spelling, idioms, connotation",
         "figure": "Figures of speech and rhyme scheme", "punct": "Punctuation"}
SECS = {1: [("fpassage", "Unseen passages: precis and comprehension")],
        2: [("fstanza", "Paraphrase of stanzas"), ("fpoemq", "Poetic extracts with questions")],
        3: [("fmcq-" + k, v) for k, v in TOPIC.items()] + [("fmodal", "Modal auxiliaries (fill in the blanks)"),
            ("fadverb", "Adverbs (rewrite sentences)"), ("fnarr", "Direct and indirect speech (paragraph)"), ("fconj", "Conjunctions (passage with blanks)")],
        4: [("narrative", "Narrative writing (100-125 words)"), ("essay", "Informative/explanatory essay (200-250 words)")]}


def build():
    mcq, short = [], []
    def S(kind, ch, q, ans, **extra):
        short.append(dict(id=f"F10E-S{len(short)+1:03d}", kind=kind, ch=ch, sec=kind, page=0, diff="medium", status="draft", q=q, ans=ans, **extra))
    seen = set()
    for topic, q, opts, why in e.MCQ:
        assert len(opts) == 4 and len(set(opts)) == 4 and topic in TOPIC and q not in seen, q
        seen.add(q)
        o = opts[:]; random.Random(f"E10-{q}").shuffle(o)
        mcq.append(dict(id=f"F10E-M{len(mcq)+1:03d}", kind="fmcq", ch=3, sec="fmcq-" + topic, page=0, diff="medium", status="draft",
                        q=q, o=o, a=o.index(opts[0]), why=why))
    for title, text, qs, ans in e.PASSAGES:
        assert len(qs) == 5 and 240 <= len(text.split()) <= 340, (title, len(text.split()))
        S("fpassage", 1, text, ans, qs=qs, title=title)
    for title, poet, lines, ans in e.STANZAS:
        S("fstanza", 2, lines, f"“{title}” by {poet}. {ans}", title=title)
    for title, poet, lines, qs, ans in e.POEMQ:
        assert len(qs) == 3
        S("fpoemq", 2, lines, f"“{title}” by {poet}. {ans}", qs=qs, title=title)
    for q, ans in e.MODAL: S("fmodal", 3, q, ans)
    for q, ans in e.ADVERB: S("fadverb", 3, q, ans)
    for q, ans in e.NARR: S("fnarr", 3, q, ans)
    for words, text, ans in e.CONJ:
        assert text.count("______") == 6, text
        S("fconj", 3, f"[ {words} ]\n{text}", ans)
    note = "Answers will vary; check content, organisation, coherence and language."
    for q in e.NARRATIVE: S("narrative", 4, q, note)
    for t in e.ESSAY: S("essay", 4, f"Write an informative/explanatory essay of about 200-250 words on: {t}", note)
    bank = dict(board="federal", **{"class": 10}, subject="english",
                textbook="FBISE Assessment Framework and Model Question Paper, English (Compulsory) SSC-II, NCP 2022-23 (2025; no prescribed textbook passages)",
                mcq=mcq, short=short, long=[])
    json.dump(bank, open("src/data/banks/federal-10-english.json", "w"), indent=1, ensure_ascii=False)
    topics = {str(ch): [dict(sec=s, label=f"{ch}.{i+1}", name=n, page=0, removed=False) for i, (s, n) in enumerate(secs)] for ch, secs in SECS.items()}
    json.dump(dict(book="English (Compulsory) 10, FBISE SSC-II (curriculum-based)", chapters=topics), open("src/data/topics-federal-10-english.json", "w"), indent=1)
    from collections import Counter
    print(len(mcq), "MCQs;", Counter(q["kind"] for q in short))

if __name__ == "__main__":
    build()
