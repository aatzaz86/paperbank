# -*- coding: utf-8 -*-
"""Build KP (KPTBB) Computer Science Class 12 bank, topics and (empty) Urdu from scripts/drafts/kp_cs12.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_cs12 as d
from build_kp_inter import build

KEY, PRE = "kpk-12-computer", "KP12CS"
UNITS = {1: "Operating System", 2: "System Development Life Cycle", 3: "Object Oriented Programming Using C++",
         4: "Control Structures", 5: "Arrays and Strings", 6: "Functions", 7: "Pointers", 8: "Objects and Classes",
         9: "File Handling"}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, d.SECS, KEY, PRE, "Computer Science 12, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Computer Science 12, KPTBB Peshawar", part_marks={"a": 8})
