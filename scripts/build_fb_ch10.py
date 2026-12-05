"""Build the Federal Board (FBISE) Chemistry 10 (SSC-II) bank and topics from scripts/drafts/fb_ch10.py.
Units are the 14 content domains of the FBISE model paper ToS (AF 2025, NCP 2022-23).
Kinds: obj (MCQ, 1 mark), srq (3 marks), erq (4 or 6 marks)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
sys.path.insert(0, os.path.dirname(__file__))
import fb_ch10 as d
from fb12_build import build

UNITS = {1: "History of Chemistry", 2: "Matter", 3: "Stoichiometry", 4: "Electrochemistry", 5: "Kinetics", 6: "Salts",
         7: "Nitrogen, Sulphur and Metals", 8: "Oxides", 9: "Basics of Organic Chemistry", 10: "Hydrocarbons",
         11: "Hydroxy Compounds", 12: "Carbonyl Compounds", 13: "Polymers", 14: "Biochemistry and Energy"}
LETTER = {1: "A", 2: "A", 3: "B", 4: "C", 5: "C", 6: "C", 7: "D", 8: "D", 9: "E", 10: "E", 11: "E", 12: "E", 13: "E", 14: "F"}
SLO = {"A-01": "Muslim and modern scientists' contributions to chemistry", "A-02": "States of matter, gas laws, solutions and colloids",
       "B-01": "Mole, molar mass, molar volume, molarity and reacting masses", "C-01": "Electrolysis, electrode potentials, fuel cells and corrosion",
       "C-02": "Rate of reaction and collision theory", "C-03": "Solubility and preparation of salts",
       "D-01": "Haber and Contact processes; reactivity of metals", "D-02": "Acidic, basic, amphoteric and neutral oxides; air pollution",
       "E-01": "Functional groups, nomenclature and isomerism", "E-02": "Alkanes, alkenes, petroleum and fossil fuels",
       "E-03": "Alcohols: preparation, properties and uses", "E-04": "Aldehydes, ketones, carboxylic acids and esters",
       "E-05": "Addition and condensation polymers", "F-01": "Carbohydrates, proteins, lipids and vitamins", "F-02": "Energy sources and fuels"}

if __name__ == "__main__":
    build(d, "H", "chemistry", UNITS, LETTER, SLO,
          "FBISE Assessment Framework and Model Question Paper, Chemistry SSC-II (NCP 2022-23, 2025)",
          "Chemistry 10 (FBISE SSC-II, NCP 2022-23), units = model paper content domains", "C", cls=10)
