"""Build the Sindh boards Biology 9 bank, topics and Urdu text from scripts/drafts/sd_bio9_a.py and sd_bio9_b.py.
Book: Sindh Textbook Board Biology IX (Sindh revised curriculum); units follow the ZUEB Grade IX Biology exam syllabus 2025.
Paper: Karachi Board SSC-I 2026 pattern (60 marks)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_sd_ph9 import build
import sd_bio9_a as a, sd_bio9_b as b

UNITS = {1: "Introduction to Biology", 2: "Solving a Biological Problem", 3: "Biodiversity", 4: "Cells and Tissues", 5: "Cell Cycle",
         6: "Enzymes", 7: "Bioenergetics", 8: "Nutrition", 9: "Transport"}
SECS = {"1.1": "Branches of biology", "1.2": "Levels of organisation", "1.3": "Bio-elements and biomolecules",
        "2.1": "Biological method", "2.2": "Ratio, proportion and data analysis",
        "3.1": "Biodiversity and classification", "3.2": "Five-kingdom system", "3.3": "Viruses", "3.4": "Conservation of biodiversity",
        "4.1": "Microscopy and cell theory", "4.2": "Cell structure and organelles", "4.3": "Prokaryotic and eukaryotic cells",
        "4.4": "Transport across the cell membrane", "4.5": "Animal and plant tissues",
        "5.1": "Cell cycle and interphase", "5.2": "Mitosis", "5.3": "Meiosis", "5.4": "Necrosis and apoptosis",
        "6.1": "Metabolism and characteristics of enzymes", "6.2": "Factors affecting enzyme activity", "6.3": "Mechanism of enzyme action",
        "7.1": "ATP and redox reactions", "7.2": "Photosynthesis", "7.3": "Respiration",
        "8.1": "Mineral nutrition in plants", "8.2": "Balanced diet and malnutrition", "8.3": "Digestion in man", "8.4": "Role of the liver",
        "9.1": "Transport in plants", "9.2": "Blood", "9.3": "Heart and blood circulation", "9.4": "Cardiovascular disorders"}

if __name__ == "__main__":
    build([a, b], UNITS, SECS, "sindh-9-biology", "SB9", "Sindh Textbook Board Biology IX (Sindh revised curriculum); units as in the ZUEB Grade IX syllabus 2025",
          "Biology IX, Sindh Textbook Board")
