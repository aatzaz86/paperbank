"""Build PCTB General Science 8 (pctb-8-science) bank, topics and Urdu from scripts/drafts/mid_sci8.py.
Book: PCTB General Science Grade 8 (2025 edition), 12 chapters. Standard middle-school term paper (60 marks)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import mid_sci8 as d
from build_sd_ph9 import build

UNITS = {1: "Ecology", 2: "Human Nervous System", 3: "Variations, Heredity and Cell Division", 4: "Biotechnology",
         5: "Periodic Table", 6: "Chemical Reactions", 7: "Acids, Bases and Salts", 8: "Force and Pressure",
         9: "Reflection and Refraction of Light", 10: "Electricity and Magnetism",
         11: "Technology in Everyday Life", 12: "Our Universe"}
SECS = {f"{u}.{s}": n for u, names in {
    1: ["Ecosystem and food chains", "Producers, consumers and decomposers"],
    2: ["Brain and nervous system", "Neurons and reflex actions"],
    3: ["Heredity and genes", "Variations and cell division"],
    4: ["Biotechnology and its uses", "Microbes in food and medicine"],
    5: ["Periods and groups", "Metals and non-metals"],
    6: ["Reactants and products", "Law of conservation of mass"],
    7: ["Acids and bases", "Neutralization and pH"],
    8: ["Pressure and its formula", "Pressure in everyday life"],
    9: ["Reflection of light", "Refraction of light"],
    10: ["Electric current and conductors", "Magnetism and electromagnets"],
    11: ["Hardware and software", "Technology and energy sources"],
    12: ["Stars and galaxies", "Satellites and space"],
}.items() for s, n in enumerate(names, 1)}

if __name__ == "__main__":
    build([d], UNITS, SECS, "pctb-8-science", "P8SC",
          "PCTB General Science Grade 8 (2025 edition); standard school term paper, no board exam at this level",
          "General Science 8, Punjab Curriculum and Textbook Board")
