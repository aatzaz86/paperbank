# -*- coding: utf-8 -*-
"""Build KP (KPTBB) Biology 12 bank, topics and (empty) Urdu from scripts/drafts/kp_bio12.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_bio12 as d
from build_kp_inter import build

KEY, PRE = "kpk-12-biology", "KP12BIO"
UNITS = {14: "Respiration", 15: "Homeostasis", 16: "Support and Movement", 17: "Nervous Coordination", 18: "Chemical Coordination",
         19: "Behaviour", 20: "Reproduction", 21: "Development and Ageing", 22: "Inheritance", 23: "Chromosomes and DNA",
         24: "Evolution", 25: "Man and His Environment", 26: "Biotechnology", 27: "Biology and Human Welfare"}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, d.SECS, KEY, PRE, "Biology 12, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Biology 12, KPTBB Peshawar", part_marks={"a": 5, "b": 4})
