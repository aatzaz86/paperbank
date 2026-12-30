# -*- coding: utf-8 -*-
"""Build the Balochistan (BTBB) اردو 11 bank and topics from scripts/drafts/bq_urdu11.py.
BBISE Quetta HSSC-I Urdu model paper, 100 marks, prints in Urdu: 19 MCQ, any 17 of 22 short x3, summary with title,
prose explanation, nazm | ghazal couplet, application | letter, dialogue | report (6 each)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
sys.path.insert(0, os.path.dirname(__file__))
import bq_urdu11 as u
from build_bq_urdu_lessons import build

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build(u, 11, "BQ11U", [("app", u.APP), ("khat", u.KHAT), ("mukalma", u.MUKALMA), ("roodad", u.ROODAD)],
          "اردو (لازمی) گیارہویں، بلوچستان ٹیکسٹ بک بورڈ (BTBB)، کوئٹہ (قومی نصاب 2022-23)؛ BBISE کوئٹہ HSSC-I ماڈل پیپر")
