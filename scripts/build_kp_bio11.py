# -*- coding: utf-8 -*-
"""Build KP (KPTBB) Biology Class 11 bank, topics and (empty) Urdu from scripts/drafts/kp_bio11.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_bio11 as d
from build_kp_inter import build

KEY, PRE = "kpk-11-biology", "KP11BIO"
UNITS = {1: "Cell Structure and Function", 2: "Biological Molecules", 3: "Enzymes", 4: "Bioenergetics", 5: "Acellular Life",
         6: "Prokaryotes", 7: "Protists and Fungi", 8: "Diversity among Plants", 9: "Diversity among Animals",
         10: "Form and Functions in Plants", 11: "Digestion", 12: "Circulation", 13: "Immunity"}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, d.SECS, KEY, PRE, "Biology 11, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Biology 11, KPTBB Peshawar", part_marks={"a": 5, "b": 4})
