# -*- coding: utf-8 -*-
"""Build Balochistan (BTBB) Chemistry 9 bank, topics and Urdu from scripts/drafts/bq_chem9.py.
Bilingual chapter engine (English / Urdu / Both). 16 units of the BTBB Chemistry 9 book (National
Curriculum 2022-23). Numericals verified by scripts/check_bq_chem9.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_chem9 as d
from build_sd_ph9 import build

KEY, PRE = "balochistan-9-chemistry", "BQ9CH"
UNITS = {1: "Nature of Science in Chemistry", 2: "Matter", 3: "Atomic Structure", 4: "Chemical Bonding",
         5: "Stoichiometry", 6: "Electrochemistry", 7: "Chemical Energetics", 8: "Chemical Equilibrium",
         9: "Acids and Bases", 10: "Periodic Table and Group Properties", 11: "Environmental Chemistry",
         12: "Organic Chemistry", 13: "Biochemistry", 14: "Empirical Data Collection and Analysis",
         15: "Separation Techniques", 16: "Qualitative Analysis"}
SECS = {
 "1.1": "Chemistry and matter", "1.2": "Branches of chemistry",
 "2.1": "Elements, compounds and mixtures", "2.2": "Atoms, molecules and ions", "2.3": "Mixtures",
 "3.1": "Sub-atomic particles", "3.2": "Isotopes", "3.3": "Electronic configuration",
 "4.1": "Ionic bonding", "4.2": "Covalent bonding",
 "5.1": "The mole and molar mass", "5.2": "Mole calculations",
 "6.1": "Oxidation and reduction", "6.2": "Electrolysis",
 "7.1": "Exothermic and endothermic reactions", "7.2": "Enthalpy change",
 "8.1": "Reversible reactions", "8.2": "Chemical equilibrium",
 "9.1": "Acids, bases and alkalis", "9.2": "The pH scale", "9.3": "Neutralization",
 "10.1": "The periodic table", "10.2": "Group properties",
 "11.1": "Atmosphere and the greenhouse effect", "11.2": "Pollution and acid rain",
 "12.1": "Introduction to organic chemistry", "12.2": "Hydrocarbons",
 "13.1": "Carbohydrates and lipids", "13.2": "Proteins", "13.3": "Enzymes",
 "14.1": "Empirical data", "14.2": "Accuracy and precision",
 "15.1": "Filtration", "15.2": "Distillation", "15.3": "Chromatography",
 "16.1": "Qualitative analysis and flame tests",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Chemistry 9 (National Curriculum 2022-23), Balochistan Textbook Board (BTBB), Quetta",
          "Chemistry 9, Balochistan Textbook Board (BTBB), Quetta", long_marks=6)
