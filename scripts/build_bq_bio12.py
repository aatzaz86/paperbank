# -*- coding: utf-8 -*-
"""Build Balochistan (BTBB) Biology 12 (Grade XII) bank, topics and (empty) Urdu from scripts/drafts/bq_bio12.py.
English-only Inter bank. 14 chapters (14-27) of the BTBB "A Textbook of Biology Grade 12" (National Curriculum
2006 edition, currently prescribed for Class 12). Genetics ratios verified by scripts/check_bq_bio12.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_bio12 as d
from build_inter import build

KEY, PRE = "balochistan-12-biology", "BQ12BIO"
UNITS = {14: "Respiration", 15: "Homeostasis", 16: "Support and Movement", 17: "Nervous Coordination",
         18: "Chemical Coordination", 19: "Behaviour", 20: "Reproduction", 21: "Development and Ageing",
         22: "Inheritance", 23: "Chromosome and DNA", 24: "Evolution", 25: "Man and His Environment",
         26: "Biotechnology", 27: "Biology and Human Welfare"}
SECS = {
 "14.1": "Respiratory system", "14.2": "Transport of respiratory gases", "14.3": "Respiratory disorders",
 "15.1": "Homeostasis and feedback", "15.4": "Excretory system", "15.5": "Disorders of urinary tract", "15.6": "Thermoregulation",
 "16.1": "Human skeleton", "16.2": "Disorders of skeleton", "16.3": "Muscles",
 "17.2": "Neurons", "17.3": "Nerve impulse", "17.5": "Human nervous system", "17.6": "Effects of drugs",
 "18.1": "Hormones", "18.2": "Endocrine glands",
 "19.1": "Nature of behaviour", "19.3": "Learning",
 "20.1": "Reproductive system", "20.2": "Disorders of reproduction", "20.3": "Sexually transmitted diseases",
 "21.1": "Embryonic development", "21.3": "Human development", "21.7": "Ageing",
 "22.1": "Mendelian inheritance", "22.3": "Blood group system",
 "23.1": "Chromosomal theory", "23.2": "DNA as hereditary material", "23.3": "DNA replication", "23.4": "Gene expression",
 "24.1": "Concept of evolution", "24.2": "Evidences of evolution", "24.4": "Lamarckism", "24.5": "Darwinism",
 "25.1": "Biogeochemical cycles", "25.2": "Energy flow", "25.5": "Human impacts on environment",
 "26.1": "Gene cloning and PCR", "26.6": "Transgenic organisms",
 "27.1": "Vaccination", "27.3": "Crop improvement", "27.4": "Microbes in human welfare",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Biology Grade 12 (National Curriculum 2006 edition, currently prescribed), Balochistan Textbook Board (BTBB), Quetta",
          "Biology Grade 12, Balochistan Textbook Board (BTBB), Quetta", long_marks=8)
