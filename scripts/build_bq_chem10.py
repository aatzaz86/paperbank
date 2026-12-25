# -*- coding: utf-8 -*-
"""Build Balochistan (BTBB) Chemistry 10 bank, topics and Urdu from scripts/drafts/bq_chem10.py.
Bilingual chapter engine (English / Urdu / Both). Chapters 9-16 of the BTBB Chemistry 10 book
(National Curriculum 2006 edition — the edition currently prescribed for Class 10 in Balochistan)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_chem10 as d
from build_sd_ph9 import build

KEY, PRE = "balochistan-10-chemistry", "BQ10CH"
UNITS = {9: "Chemical Equilibrium", 10: "Acids, Bases and Salts", 11: "Organic Chemistry", 12: "Hydrocarbons",
         13: "Biochemistry", 14: "Environmental Chemistry-I (The Atmosphere)", 15: "Environmental Chemistry-II (Water)",
         16: "Chemical Industries"}
SECS = {
 "9.1": "Reversible reactions and dynamic equilibrium", "9.2": "Law of mass action", "9.3": "Equilibrium constant", "9.4": "Importance of the equilibrium constant",
 "10.1": "Concepts of acids and bases", "10.2": "The pH scale", "10.3": "Salts",
 "11.1": "Organic compounds", "11.2": "Sources of organic compounds", "11.3": "Uses of organic compounds", "11.4": "Alkanes and alkyl radicals", "11.5": "Functional groups",
 "12.1": "Classification of hydrocarbons", "12.2": "Alkanes", "12.3": "Alkenes", "12.4": "Alkynes",
 "13.1": "Carbohydrates", "13.2": "Proteins", "13.3": "Lipids", "13.4": "Nucleic acids", "13.5": "Vitamins",
 "14.1": "Composition of the atmosphere", "14.2": "Layers of the atmosphere", "14.3": "Air pollutants", "14.4": "Acid rain", "14.5": "Ozone depletion",
 "15.2": "Water as a solvent", "15.3": "Soft and hard water", "15.4": "Types of hardness", "15.5": "Removing hardness", "15.7": "Water pollution",
 "16.1": "Basic metallurgical operations", "16.2": "Solvay process", "16.3": "Urea", "16.4": "Petroleum industry",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Chemistry 10 (National Curriculum 2006 edition, currently prescribed), Balochistan Textbook Board (BTBB), Quetta",
          "Chemistry 10, Balochistan Textbook Board (BTBB), Quetta", long_marks=6)
