"""Build the KP (Khyber Pakhtunkhwa) boards Biology 9 bank, topics and Urdu text
from scripts/drafts/kp_bio9_a.py (units 1-5) and kp_bio9_b.py (units 6-9).
Book: Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar — Biology Grade IX (Urdu medium; questions in our own words, EN+UR).
Paper: KP boards SSC pattern (65 marks): 12 MCQ x1 + 8 of 11 short (RRQ) x4 + 3 of 4 long (ERQ) x7.
Outputs src/data/banks/kpk-9-biology.json, topics-kpk-9-biology.json, urdu/kpk-9-biology.json.
Reuses the generic build() from build_kp_ph9.py.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_kp_ph9 import build
import kp_bio9_a as a, kp_bio9_b as b

UNITS = {1: "Introduction to Biology", 2: "Solving a Biological Problem", 3: "Biodiversity",
         4: "Cells and Tissues", 5: "Cell Cycle", 6: "Enzymes", 7: "Bioenergetics",
         8: "Nutrition", 9: "Transport"}

SECS = {
    # Unit 1 Introduction to Biology
    "1.1": "Biology and its branches", "1.2": "Relationship with other sciences",
    "1.3": "Muslim scientists and biology", "1.4": "Levels of biological organization",
    "1.5": "Cellular organization", "1.6": "Human welfare and biology",
    # Unit 2 Solving a Biological Problem
    "2.1": "Biological method", "2.2": "Steps of the biological method", "2.3": "The malaria story",
    "2.4": "Deductive and inductive reasoning", "2.5": "Theory and law", "2.6": "Data, ratio and proportion",
    "2.7": "Mathematics in biology",
    # Unit 3 Biodiversity
    "3.1": "Biodiversity and classification", "3.2": "Taxonomy and taxonomic hierarchy",
    "3.3": "Binomial nomenclature", "3.4": "Kingdom systems", "3.5": "The five kingdoms",
    "3.6": "Viruses", "3.7": "Conservation of biodiversity", "3.8": "Deforestation and endangered species",
    # Unit 4 Cells and Tissues
    "4.1": "Cell and cell theory", "4.2": "Microscopy", "4.3": "Prokaryotic and eukaryotic cells",
    "4.4": "Plant and animal cells", "4.5": "Cell organelles", "4.6": "Nucleus",
    "4.7": "Passage of molecules", "4.8": "Tissues",
    # Unit 5 Cell Cycle
    "5.1": "Cell cycle and interphase", "5.2": "Mitosis", "5.3": "Significance of mitosis",
    "5.4": "Meiosis", "5.5": "Significance of meiosis", "5.6": "Mitosis versus meiosis",
    "5.7": "Apoptosis and necrosis",
    # Unit 6 Enzymes
    "6.1": "Enzymes and their nature", "6.2": "Characteristics of enzymes", "6.3": "Mechanism of enzyme action",
    "6.4": "Specificity of enzymes", "6.5": "Factors affecting enzyme action", "6.6": "Naming of enzymes",
    # Unit 7 Bioenergetics
    "7.1": "Energy and ATP", "7.2": "Oxidation-reduction", "7.3": "Photosynthesis",
    "7.4": "Factors affecting photosynthesis", "7.5": "Respiration", "7.6": "Photosynthesis versus respiration",
    # Unit 8 Nutrition
    "8.1": "Nutrition and nutrients", "8.2": "Mineral nutrition in plants", "8.3": "Components of human food",
    "8.4": "Balanced diet and malnutrition", "8.5": "Human digestive system", "8.6": "Digestion and absorption",
    "8.7": "Associated glands (liver and pancreas)", "8.8": "Disorders of the digestive system",
    # Unit 9 Transport
    "9.1": "Transport in plants", "9.2": "Uptake of water and minerals", "9.3": "Transpiration",
    "9.4": "Transport of water and food", "9.5": "Blood and its components", "9.6": "Blood groups and transfusion",
    "9.7": "Blood vessels and the heart", "9.8": "Cardiac cycle and circulation",
}


if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([a, b], UNITS, SECS, "kpk-9-biology", "KP9BIO",
          "Biology Grade IX, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Biology Grade IX, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar", long_marks=7)
