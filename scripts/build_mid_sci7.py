"""Build PCTB General Science 7 (pctb-7-science) bank, topics and Urdu from scripts/drafts/mid_sci7.py.
Book: PCTB General Science Grade 7 (2025 edition), 12 chapters. Standard middle-school term paper (60 marks)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import mid_sci7 as d
from build_sd_ph9 import build

UNITS = {1: "Plant System", 2: "Human Respiratory and Circulatory Systems", 3: "Immunity and Diseases",
         4: "Structure of an Atom", 5: "Physical and Chemical Changes", 6: "Chemical Bonds", 7: "Solutions",
         8: "Force and Motion", 9: "Waves and Energy", 10: "Heat and Temperature",
         11: "Technology in Everyday Life", 12: "Earth and Space"}
SECS = {f"{u}.{s}": n for u, names in {
    1: ["Respiration and transpiration in plants", "Photosynthesis and plant nutrition"],
    2: ["Respiratory system", "Circulatory system and blood"],
    3: ["Immunity and kinds of diseases", "Vaccines and prevention"],
    4: ["Atoms and their particles", "Atomic number and mass number"],
    5: ["Physical changes", "Chemical changes"],
    6: ["Chemical bonds and ionic bonding", "Covalent bonding"],
    7: ["Solute, solvent and solution", "Dissolving and saturation"],
    8: ["Force and speed", "Friction and motion"],
    9: ["Waves and sound", "Travel of sound and light"],
    10: ["Heat and temperature", "Transfer of heat"],
    11: ["Computer and devices", "Technology in daily life"],
    12: ["The solar system", "Rotation and revolution of the Earth"],
}.items() for s, n in enumerate(names, 1)}

if __name__ == "__main__":
    build([d], UNITS, SECS, "pctb-7-science", "P7SC",
          "PCTB General Science Grade 7 (2025 edition); standard school term paper, no board exam at this level",
          "General Science 7, Punjab Curriculum and Textbook Board")
