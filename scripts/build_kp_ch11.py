# -*- coding: utf-8 -*-
"""Build KP (KPTBB) Chemistry Class 11 bank, topics and (empty) Urdu from scripts/drafts/kp_ch11.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_ch11 as d
from build_kp_inter import build

KEY, PRE = "kpk-11-chemistry", "KP11CH"
UNITS = {1: "Stoichiometry", 2: "Atomic Structure", 3: "Theories of Covalent Bonding and Shapes of Molecules",
         4: "States of Matter I: Gases", 5: "States of Matter II: Liquids", 6: "States of Matter III: Solids",
         7: "Chemical Equilibrium", 8: "Acids, Bases and Salts", 9: "Chemical Kinetics", 10: "Solutions and Colloids",
         11: "Thermochemistry", 12: "Electrochemistry"}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, d.SECS, KEY, PRE, "Chemistry 11, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Chemistry 11, KPTBB Peshawar", part_marks={"a": 5, "b": 4})
