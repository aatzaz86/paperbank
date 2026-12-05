"""Build the Sindh boards Chemistry 9 bank, topics and Urdu text from scripts/drafts/sd_ch9_a.py and sd_ch9_b.py.
Book: Sindh Textbook Board Chemistry IX (Sindh revised curriculum); units and sections follow the ZUEB Grade IX Chemistry
exam syllabus 2025. Paper: Karachi Board SSC-I 2026 pattern (60 marks)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_sd_ph9 import build
import sd_ch9_a as a, sd_ch9_b as b

UNITS = {1: "Fundamentals of Chemistry", 2: "Structure of Atoms", 3: "Periodic Table and Periodicity of Properties", 4: "Structure of Molecules (Chemical Bonding)",
         5: "Physical States of Matter", 6: "Solutions", 7: "Electrochemistry", 8: "Chemical Reactivity"}
SECS = {"1.1": "Chemistry and its importance", "1.2": "Branches of chemistry", "1.3": "Basic definitions", "1.4": "Chemical species", "1.6": "Mole and Avogadro's number",
        "2.1": "Discovery of electron, proton and neutron", "2.2": "Rutherford's and Bohr's atomic models", "2.3": "Modern atomic theory",
        "2.4": "Shells, subshells and electronic configuration", "2.5": "Isotopes", "3.1": "Periodic table", "3.2": "Periodic trends",
        "4.1": "Why atoms form bonds", "4.3": "Types of bonds", "4.4": "Intermolecular forces", "4.5": "Nature of bonding and properties",
        "5.1": "Gaseous state", "5.2": "Gas laws", "5.3": "Liquid state", "5.4": "Solid state", "5.5": "Allotropy", "5.6": "Plasma and Bose-Einstein condensate",
        "6.1": "Solution, solute and solvent", "6.2": "Saturated, unsaturated and supersaturated solutions", "6.3": "Types of solutions",
        "6.4": "Concentration units", "6.5": "Solubility", "6.6": "Colloids and suspensions", "7.1": "Oxidation and reduction",
        "7.2": "Electrochemical cells", "7.3": "Corrosion and its prevention", "7.4": "Electroplating and batteries",
        "8.1": "Metals, non-metals and metalloids", "8.2": "Alkali and alkaline earth metals", "8.3": "Soft, hard and noble metals", "8.4": "Halogens"}

if __name__ == "__main__":
    build([a, b], UNITS, SECS, "sindh-9-chemistry", "SC9", "Sindh Textbook Board Chemistry IX (Sindh revised curriculum); units as in the ZUEB Grade IX syllabus 2025",
          "Chemistry IX, Sindh Textbook Board")
