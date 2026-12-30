# -*- coding: utf-8 -*-
"""Build the Balochistan (BTBB) اردو 9 bank and topics from scripts/drafts/bq_urdu9.py.
BBISE Quetta SSC-I Urdu model paper (new syllabus 2026), 75 marks, prints in Urdu: 15 MCQ, 12 short x3, then any four
of five questions with two alternatives x6 (prose explanation, couplet explanation, application | letter,
sketch | literary term, summary | essay)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
sys.path.insert(0, os.path.dirname(__file__))
import bq_urdu9 as u
from build_bq_urdu_lessons import build

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build(u, 9, "BQ9U", [("app", u.APP), ("khat", u.KHAT), ("khaka", u.KHAKA), ("umazmoon", u.MAZMOON)],
          "اردو (لازمی) نہم، بلوچستان ٹیکسٹ بک بورڈ (BTBB)، کوئٹہ (قومی نصاب 2022-23)؛ BBISE کوئٹہ SSC-I ماڈل پیپر")
