# -*- coding: utf-8 -*-
"""Build Balochistan (BTBB) Chemistry 11 (Grade XI) bank, topics and (empty) Urdu from scripts/drafts/bq_chem11.py.
English-only Inter bank. 12 chapters (1-12) of the BTBB Chemistry Grade 11 (National Curriculum 2006 edition,
currently prescribed for Class 11)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_chem11 as d
from build_inter import build

KEY, PRE = "balochistan-11-chemistry", "BQ11CH"
UNITS = {1: "Stoichiometry", 2: "Atomic Structure", 3: "Theories of Covalent Bonding and Shapes of Molecules",
         4: "States of Matter I: Gases", 5: "States of Matter II: Liquids", 6: "States of Matter III: Solids",
         7: "Chemical Equilibrium", 8: "Acids, Bases and Salts", 9: "Chemical Kinetics", 10: "Solutions and Colloids",
         11: "Thermochemistry", 12: "Electrochemistry"}
SECS = {
 "1.1": "Mole and Avogadro's number", "1.2": "Mole calculations", "1.3": "Percentage composition",
 "1.4": "Excess and limiting reagents", "1.5": "Percentage yield",
 "2.2": "Discovery of the nucleus", "2.3": "Planck's quantum theory", "2.4": "Bohr's atomic model",
 "2.6": "Quantum numbers and orbitals", "2.7": "Electronic configuration",
 "3.1": "Shapes of molecules", "3.2": "Resonance", "3.3": "Theories of covalent bonding", "3.4": "Bond characteristics",
 "4.1": "Kinetic molecular theory of gases", "4.2": "Boyle's law", "4.3": "Charles's law", "4.5": "Ideal gas equation",
 "4.6": "Deviation from ideal behaviour", "4.8": "Dalton's law of partial pressure", "4.9": "Graham's law", "4.11": "Plasma",
 "5.2": "Intermolecular forces", "5.3": "Physical properties of liquids",
 "6.2": "Types of solids", "6.4": "Crystal lattice and unit cell",
 "7.1": "Reversible reactions and dynamic equilibrium", "7.2": "Le-Chatelier's principle",
 "7.3": "Industrial application of Le-Chatelier's principle", "7.4": "Solubility product", "7.5": "Common ion effect",
 "8.2": "Bronsted-Lowry acids and bases", "8.4": "Strength of acids and bases (pH)", "8.5": "Lewis acids and bases", "8.6": "Buffer solutions",
 "9.1": "Introduction to kinetics", "9.2": "Rates of reactions", "9.3": "Activation energy", "9.4": "Catalysis",
 "10.2": "Concentration units", "10.4": "Colligative properties", "10.5": "Colloids",
 "11.1": "Energy in chemical reactions", "11.4": "First law of thermodynamics", "11.8": "Hess's law",
 "12.1": "Oxidation-reduction concepts", "12.3": "Electrochemical cells", "12.4": "Standard cell potential", "12.6": "Corrosion",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Chemistry Grade 11 (National Curriculum 2006 edition, currently prescribed), Balochistan Textbook Board (BTBB), Quetta",
          "Chemistry Grade 11, Balochistan Textbook Board (BTBB), Quetta", long_marks=8)
