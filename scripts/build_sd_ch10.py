"""Build the Sindh boards Chemistry 10 bank, topics and Urdu text (ZUEB Grade X Chemistry exam syllabus 2025, 8 units)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_sd_ph9 import build
import sd_ch10 as a

UNITS = {1: "Chemical Equilibrium", 2: "Acids, Bases and Salts", 3: "Organic Chemistry", 4: "Biochemistry", 5: "Environmental Chemistry I: The Atmosphere",
         6: "Environmental Chemistry II: Water", 7: "Analytical Chemistry", 8: "Chemical Industries"}
SECS = {"1.1": "Reversible reactions and equilibrium", "1.2": "Law of mass action", "1.3": "Equilibrium constant",
        "2.1": "Arrhenius concept", "2.2": "Brønsted-Lowry concept", "2.3": "Lewis concept", "2.4": "Self-ionisation of water and pH", "2.5": "Neutralisation and buffers", "2.6": "Salts",
        "3.1": "Organic compounds: characteristics and sources", "3.2": "Hydrocarbons and alkyl radicals", "3.3": "Functional groups", "3.4": "Nomenclature",
        "4.1": "Carbohydrates", "4.2": "Proteins", "4.3": "Lipids", "4.4": "Nucleic acids", "4.5": "Vitamins",
        "5.1": "Atmosphere and its composition", "5.2": "Air pollutants", "5.3": "Ozone", "5.4": "Acid rain", "5.5": "Global warming",
        "6.1": "Water and its properties", "6.2": "Soft and hard water", "6.3": "Removal of hardness", "6.4": "Water pollution and diseases",
        "7.1": "Qualitative and quantitative analysis", "7.2": "Accuracy, precision and errors", "7.3": "Classical and instrumental methods", "7.4": "Chromatography", "7.5": "Electrochemical methods",
        "8.1": "Soap", "8.2": "Sugar", "8.3": "Soft drinks", "8.4": "Pharmaceutical industry", "8.5": "Petroleum and natural gas"}

if __name__ == "__main__":
    build([a], UNITS, SECS, "sindh-10-chemistry", "SC10", "Sindh Textbook Board Chemistry X (Sindh revised curriculum); units as in the ZUEB Grade X syllabus 2025",
          "Chemistry X, Sindh Textbook Board")
