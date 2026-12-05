"""Build the Sindh boards Biology 10 bank, topics and Urdu text (ZUEB Grade X Biology exam syllabus 2025, 9 chapters)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_sd_ph9 import build
import sd_bio10 as a

UNITS = {1: "Gaseous Exchange", 2: "Homeostasis", 3: "Control and Coordination", 4: "Support and Movement", 5: "Reproduction", 6: "Inheritance",
         7: "Man and his Environment", 8: "Biotechnology", 9: "Pharmacology"}
SECS = {"1.1": "Gaseous exchange in plants", "1.2": "Human respiratory system and breathing", "1.3": "Inspired and expired air", "1.4": "Respiratory disorders and smoking",
        "2.1": "Homeostasis", "2.2": "Homeostasis in plants and man", "2.3": "Urinary system and nephron", "2.4": "Kidney disorders and dialysis",
        "3.1": "Nervous and hormonal coordination", "3.2": "Brain and spinal cord", "3.3": "Neurons and reflex arc", "3.4": "Receptors: eye and ear",
        "3.5": "Endocrine glands", "3.6": "Nervous disorders",
        "4.1": "Human skeleton", "4.2": "Joints", "4.3": "Muscles and movement", "4.4": "Disorders of the skeleton",
        "5.1": "Asexual reproduction", "5.2": "Sexual reproduction in flowering plants", "5.3": "Vegetative propagation", "5.4": "Seed and germination",
        "5.5": "Reproduction in rabbit/man and AIDS",
        "6.1": "Genes and chromosomes", "6.2": "Central dogma", "6.3": "Mendel's laws", "6.4": "Types of dominance", "6.5": "Variation", "6.6": "Artificial selection",
        "7.1": "Ecosystem", "7.2": "Food chains and food webs", "7.3": "Energy flow and nutrient cycles", "7.4": "Interactions (symbiosis)", "7.5": "Environmental problems",
        "8.1": "Fermentation", "8.2": "Fermenter", "8.3": "Genetic engineering", "8.4": "Single-cell protein",
        "9.1": "Drugs and their sources", "9.2": "Antibiotics", "9.3": "Sedatives", "9.4": "Narcotics and hallucinogens", "9.5": "Antibiotic resistance"}

if __name__ == "__main__":
    build([a], UNITS, SECS, "sindh-10-biology", "SB10", "Sindh Textbook Board Biology X (Sindh revised curriculum); chapters as in the ZUEB Grade X syllabus 2025",
          "Biology X, Sindh Textbook Board")
