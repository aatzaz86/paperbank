# -*- coding: utf-8 -*-
"""Build KP (KPTBB) Computer Science 11 bank, topics and (empty) Urdu from scripts/drafts/kp_cs11.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_cs11 as d
from build_kp_inter import build

KEY, PRE = "kpk-11-computer", "KP11CS"
UNITS = {1: "Overview of Computer System", 2: "Computer Memory", 3: "Central Processing Unit", 4: "Inside System Unit",
         5: "Network Communication and Protocols", 6: "Wireless Communications", 7: "Database Fundamentals",
         8: "Database Development"}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, d.SECS, KEY, PRE, "Computer Science 11, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Computer Science 11, KPTBB Peshawar", part_marks={"a": 8})
