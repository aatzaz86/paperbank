# -*- coding: utf-8 -*-
"""Build the Balochistan (BTBB) English 9 bank and topics from scripts/drafts/bq_eng9.py.
BBISE Quetta SSC-I English model paper (new syllabus 2026), 75 marks: 15 MCQ, any 12 of 15 short x3, poem OR stanza
summary, letter OR dialogue, passage with five questions, translation into Urdu OR into English (6 each).
Units: 1 Prose lessons, 2 Poems, 3 Grammar and vocabulary, 4 Writing and translation."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
sys.path.insert(0, os.path.dirname(__file__))
import bq_eng9 as e
from build_bq_eng_lessons import build, NOTE


def extra(S, ls):
    for title, poet, year, ans in e.POEMS:
        S("poem", 2, "poem", f"Write the summary of the poem \u201c{title}\u201d by {poet}.", ans, title=title)
    for title, poet, lines, ans in e.STANZA9 + e.STANZAS:
        S("stanza", 2, "stanza", lines, f"\u201c{title}\u201d by {poet}. {ans}", title=title)
    for title, text, qs, ans in e.PASSAGE5:
        assert len(qs) == 5 and 150 <= len(text.split()) <= 330, (title, len(text.split()))
        S("fpassage", 1, "fpassage", text, ans, qs=qs, title=title)
    for sents, ans in e.TOURDU:
        assert len(sents) == 7
        S("tourdu", 4, "tourdu", "Translate any SIX of the following sentences into Urdu:\n" + "\n".join(f"({i + 1}) {s}" for i, s in enumerate(sents)), ans)
    for sents, ans in e.TOENGLISH:
        assert len(sents) == 5
        S("toenglish", 4, "toenglish", "Translate the following sentences into English:\n" + "\n".join(f"({i + 1}) {s}" for i, s in enumerate(sents)), ans)
    for q in e.LETTER + e.LETTER9: S("letter", 4, "letter", q, NOTE)
    for q in e.DIALOGUE + e.DIALOGUE9: S("dialogue", 4, "dialogue", q, NOTE)


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build(e, 9, "BQ9E", extra,
          [("letter", "Letters"), ("dialogue", "Dialogue writing"), ("tourdu", "Translation into Urdu"), ("toenglish", "Translation into English")],
          [],
          "BBISE Quetta SSC-I English model paper (new syllabus 2026); BTBB English 9 (National Curriculum 2022-23), book not online")
