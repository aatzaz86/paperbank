# -*- coding: utf-8 -*-
"""Build the KP (KPTBB / BISE Malakand pattern) islamiat 9 task-paper bank from scripts/drafts/kp_isl9.py.
Arabic ayat are copied from the verified scripts/drafts/*ayat*.json files (Tanzil text, Jalandhari translation)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import kp_isl9 as d
from build_kp_task import build
import build_patterns_kpk as P
UNITS = dict(P.ISL9_KP_UNITS)
if __name__ == "__main__":
    build(d, "kpk-9-islamiat", "KP9ISL9", UNITS, "KPTBB Peshawar; KP boards SSC model paper and Table of Specification (BISE Malakand)", "KPTBB islamiat 9")
