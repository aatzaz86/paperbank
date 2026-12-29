# -*- coding: utf-8 -*-
"""Build the KP (KPTBB / BISE Malakand pattern) mutalea-quran 10 task-paper bank from scripts/drafts/kp_mq10.py.
Arabic ayat are copied from the verified scripts/drafts/*ayat*.json files (Tanzil text, Jalandhari translation)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import kp_mq10 as d
from build_kp_task import build
import build_patterns_kpk as P
UNITS = dict(P.MQ10_UNITS)
if __name__ == "__main__":
    build(d, "kpk-10-mutalea-quran", "KP10MQ10", UNITS, "KPTBB Peshawar; KP boards SSC model paper and Table of Specification (BISE Malakand)", "KPTBB mutalea-quran 10")
