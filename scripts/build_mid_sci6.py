"""Build PCTB General Science Grade 6 (punjab-6-science) bank, topics and Urdu text from scripts/drafts/mid_sci6.py.
Standard school term paper (60 marks). Prints in English and Urdu medium. Book: PCTB (SNC) General Science 6."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_sd_ph9 import build
import mid_sci6 as a

UNITS = {1: "Cellular Organization", 2: "Reproduction in Plants", 3: "Balanced Diet", 4: "Human Digestive System",
         5: "Matter as Particles", 6: "Elements and Compounds", 7: "Mixtures", 8: "Energy",
         9: "Electricity", 10: "Magnetism", 11: "Technology in Everyday Life", 12: "Solar System"}
SECS = {
    "1.1": "The cell and its parts", "1.2": "Plant and animal cells; organ systems",
    "2.1": "Parts of a flower", "2.2": "Pollination and seed formation",
    "3.1": "Components of food", "3.2": "Balanced diet and deficiency",
    "4.1": "Organs of the digestive system", "4.2": "Digestion of food",
    "5.1": "States of matter", "5.2": "The particle model",
    "6.1": "Elements and symbols", "6.2": "Compounds",
    "7.1": "Mixtures and solutions", "7.2": "Separation of mixtures",
    "8.1": "Forms of energy", "8.2": "Energy changes and sources",
    "9.1": "Electric current and circuits", "9.2": "Conductors and insulators",
    "10.1": "Magnets and their properties", "10.2": "Uses of magnets",
    "11.1": "Machines and technology", "11.2": "Information technology",
    "12.1": "The Sun, planets and moon", "12.2": "Day, night and seasons",
}

if __name__ == "__main__":
    build([a], UNITS, SECS, "punjab-6-science", "P6SC",
          "PCTB (SNC) General Science Grade 6, Punjab Curriculum and Textbook Board",
          "General Science 6, Punjab Curriculum and Textbook Board", long_marks=6)
