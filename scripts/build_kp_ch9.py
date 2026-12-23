"""Build the KP (Khyber Pakhtunkhwa) boards Chemistry 9 bank, topics and Urdu text
from scripts/drafts/kp_ch9_a.py (units 1-4) and kp_ch9_b.py (units 5-8).
Book: Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar — A Textbook of Chemistry, Grade IX (English medium).
Paper: KP boards SSC pattern (65 marks): 12 MCQ x1 + 8 of 11 short (RRQ) x4 + 3 of 4 long (ERQ) x7.
Questions written in our own words from the book; all numericals recalculated with code.
Outputs src/data/banks/kpk-9-chemistry.json, topics-kpk-9-chemistry.json, urdu/kpk-9-chemistry.json.
Reuses the generic build() from build_kp_ph9.py.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_kp_ph9 import build
import kp_ch9_a as a, kp_ch9_b as b

UNITS = {1: "Fundamentals of Chemistry", 2: "Structure of Atom", 3: "Periodic Table and Periodicity of Properties",
         4: "Structure of Molecules", 5: "Physical States of Matter", 6: "Solutions",
         7: "Electrochemistry", 8: "Chemical Reactivity"}

SECS = {
    # Unit 1 Fundamentals of Chemistry
    "1.1": "Branches of chemistry", "1.2": "Elements, compounds and mixtures",
    "1.3": "Atomic number and mass number", "1.4": "Ions, molecular ions and free radicals",
    "1.5": "Molecules and their types", "1.6": "Empirical and molecular formula",
    "1.7": "Molecular mass and formula mass", "1.8": "Mole and Avogadro's number",
    # Unit 2 Structure of Atom
    "2.1": "Dalton's atomic theory", "2.2": "Sub-atomic particles", "2.3": "Rutherford's atomic model",
    "2.4": "Bohr's atomic model", "2.5": "Atomic number and mass number", "2.6": "Isotopes",
    "2.7": "Electronic configuration",
    # Unit 3 Periodic Table and Periodicity of Properties
    "3.1": "Historical development of the periodic table", "3.2": "Modern periodic table and periodic law",
    "3.3": "Periods, groups and blocks", "3.4": "Atomic and covalent radii", "3.5": "Ionization energy",
    "3.6": "Electron affinity", "3.7": "Electronegativity", "3.8": "Shielding effect",
    # Unit 4 Structure of Molecules
    "4.1": "Why atoms combine (octet rule)", "4.2": "Types of chemical bonds", "4.3": "Ionic bond",
    "4.4": "Covalent bond", "4.5": "Coordinate covalent bond", "4.6": "Metallic bond",
    "4.7": "Intermolecular forces", "4.8": "Properties of ionic and covalent compounds",
    # Unit 5 Physical States of Matter
    "5.1": "States of matter and intermolecular forces", "5.2": "Boyle's law", "5.3": "Charles's law",
    "5.4": "Properties of gases", "5.5": "Properties of liquids", "5.6": "Properties of solids",
    "5.7": "Amorphous and crystalline solids", "5.8": "Allotropy",
    # Unit 6 Solutions
    "6.1": "Solution and its components", "6.2": "Types of solutions",
    "6.3": "Saturated, unsaturated and supersaturated solutions", "6.4": "Concentrated and dilute solutions",
    "6.5": "Solubility and its factors", "6.6": "Concentration units", "6.7": "Solutions, colloids and suspensions",
    # Unit 7 Electrochemistry
    "7.1": "Oxidation and reduction", "7.2": "Oxidizing and reducing agents", "7.3": "Oxidation number",
    "7.4": "Electrochemical cells", "7.5": "Electrolytic cell and electrolysis", "7.6": "Electroplating",
    "7.7": "Voltaic (Daniel) cell", "7.8": "Corrosion and its prevention",
    # Unit 8 Chemical Reactivity
    "8.1": "Metals and non-metals", "8.2": "Alkali metals", "8.3": "Alkaline earth metals",
    "8.4": "Sodium and its properties", "8.5": "Calcium and magnesium", "8.6": "Soft and hard metals",
    "8.7": "Noble metals", "8.8": "Reactions of halogens",
}


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([a, b], UNITS, SECS, "kpk-9-chemistry", "KP9CH",
          "A Textbook of Chemistry, Grade IX, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "A Textbook of Chemistry, Grade IX, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar", long_marks=7)
