# -*- coding: utf-8 -*-
"""Build KP (KPTBB) Chemistry Class 12 bank, topics and (empty) Urdu from scripts/drafts/kp_ch12.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_ch12 as d
from build_kp_inter import build

KEY, PRE = "kpk-12-chemistry", "KP12CH"
UNITS = {13: "s- and p-Block Elements", 14: "d- and f-Block Elements", 15: "Organic Compounds", 16: "Hydrocarbons",
         17: "Alkyl Halides and Amines", 18: "Alcohols, Phenols and Ethers", 19: "Carbonyl Compounds I: Aldehydes and Ketones",
         20: "Carbonyl Compounds II: Carboxylic Acids and Functional Derivatives", 21: "Biochemistry",
         22: "Industrial Chemistry", 23: "Environmental Chemistry", 24: "Analytical Chemistry"}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, d.SECS, KEY, PRE, "Chemistry 12, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Chemistry 12, KPTBB Peshawar", part_marks={"a": 5, "b": 4})
