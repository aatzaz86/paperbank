# -*- coding: utf-8 -*-
"""Build the Balochistan (BTBB) English 11 (Grade XI) bank and topics from scripts/drafts/bq_eng11.py.
BBISE Quetta HSSC-I English model paper, 100 marks: 19 MCQ, any 17 of 20 short x3, then five questions with two
alternatives x6 (essay | paragraph, letter | email, story | critical review, precis | reflective paragraph,
dialogue | error correction). Units: 1 Prose lessons, 2 Poems, 3 Grammar, 4 Writing."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
sys.path.insert(0, os.path.dirname(__file__))
import bq_eng11 as e
from build_bq_eng_lessons import build, NOTE


def extra(S, ls):
    for q in e.ESSAY + e.ESSAY11: S("essay", 4, "essay", q, NOTE)
    for q in e.PARAGRAPH: S("paragraph", 4, "paragraph", q, NOTE)
    for q in e.LETTER + e.LETTER11: S("letter", 4, "letter", q, NOTE)
    for q in e.FEMAIL: S("femail", 4, "femail", q, NOTE)
    for q in e.STORY: S("story", 4, "story", q, NOTE)
    for q in e.REVIEW:
        hit = [t for t in ls if t != "General" and t.lower() in q.lower()]
        assert hit, q
        u, sec = ls[hit[0]]
        S("review", u, sec, q, NOTE)
    for title, text, ans in e.PRECIS:
        S("precis", 4, "precis", "Write a précis of the following passage and suggest a suitable title:\n" + text, ans, title=title)
    for q in e.RPARA: S("rpara", 4, "rpara", q, NOTE)
    for q in e.DIALOGUE + e.DIALOGUE11: S("dialogue", 4, "dialogue", q, NOTE)
    for text, ans in e.ERRCORR:
        S("errcorr", 3, "errcorr", "Correct the errors in the following paragraph and rewrite it:\n" + text, ans)


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build(e, 11, "BQ11E", extra,
          [("essay", "Argumentative essays"), ("paragraph", "Informative paragraphs"), ("letter", "Letters"), ("femail", "Formal emails"),
           ("story", "Story writing"), ("precis", "Précis writing"), ("rpara", "Reflective paragraphs"), ("dialogue", "Dialogue writing")],
          [("errcorr", "Error correction")],
          "BBISE Quetta HSSC-I English model paper; BTBB English Grade 11 (National Curriculum 2022-23), book not online")
