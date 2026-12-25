"""Build KP Biology 10 bank, topics and Urdu from scripts/drafts/kp_bio10.py.
Book: KPTBB Peshawar — Biology Grade 10 (National Curriculum 2006). Units 10-18.
Paper: KP boards SSC pattern (65 marks). Reuses build() from build_kp_ph9.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_kp_ph9 import build
import kp_bio10 as d

UNITS = {10: "Gaseous Exchange", 11: "Homeostasis", 12: "Coordination and Control", 13: "Support and Movement",
         14: "Reproduction", 15: "Inheritance", 16: "Man and His Environment", 17: "Biotechnology", 18: "Pharmacology"}
SECS = {
 "10.1": "Respiration, gas exchange and breathing", "10.2": "Gaseous exchange in plants", "10.3": "Air passageway and lungs",
 "10.4": "Mechanism of breathing", "10.7": "Respiratory diseases and smoking",
 "11.1": "Homeostasis", "11.2": "Excretion in humans", "11.3": "The nephron",
 "12.1": "Coordination", "12.2": "The neuron", "12.3": "Reflex action", "12.4": "Hormones",
 "13.1": "The human skeleton", "13.2": "Tendons and ligaments", "13.3": "Joints",
 "14.1": "Reproduction", "14.2": "Asexual and sexual reproduction", "14.3": "Asexual reproduction in plants", "14.4": "Fertilization",
 "15.1": "Genetics: genotype and phenotype", "15.2": "Genes, dominant and recessive characters", "15.3": "Monohybrid cross",
 "16.1": "Ecology", "16.2": "Food chain and energy flow", "16.3": "Biodiversity", "16.4": "Environmental pollution",
 "17.1": "Biotechnology", "17.2": "Fermentation", "17.3": "Products of biotechnology",
 "18.1": "Pharmacology", "18.2": "Antibiotics", "18.3": "Drug addiction",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, "kpk-10-biology", "KP10BIO",
          "Biology Grade 10 (National Curriculum 2006), Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Biology Grade 10, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar", long_marks=7)
