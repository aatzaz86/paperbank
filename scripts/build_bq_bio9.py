# -*- coding: utf-8 -*-
"""Build Balochistan (BTBB) Biology 9 bank, topics and Urdu from scripts/drafts/bq_bio9.py.
Bilingual chapter engine (English / Urdu / Both). 8 chapters of the BTBB Biology 9 book (National
Curriculum 2022-23)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_bio9 as d
from build_sd_ph9 import build

KEY, PRE = "balochistan-9-biology", "BQ9BIO"
UNITS = {1: "Nature of Science in Biology", 2: "Molecular Biology", 3: "Cell and Subcellular Organelles",
         4: "Tissues, Organs and Systems", 5: "Metabolism", 6: "Biodiversity", 7: "Form and Function in Plants",
         8: "Evolution and Natural Selection"}
SECS = {
 "1.1": "Biology and the scientific method", "1.2": "Branches of biology",
 "2.1": "Carbohydrates and lipids", "2.2": "Proteins", "2.3": "Nucleic acids",
 "3.1": "The cell and cell theory", "3.2": "Cell organelles",
 "4.1": "Levels of organization", "4.2": "Tissues in plants and animals",
 "5.1": "Metabolism", "5.2": "Photosynthesis", "5.3": "Respiration",
 "6.1": "Biodiversity", "6.2": "Classification and nomenclature",
 "7.1": "Roots, stems and leaves", "7.2": "Transpiration and gas exchange",
 "8.1": "Evolution", "8.2": "Natural selection and evidence",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Biology 9 (National Curriculum 2022-23), Balochistan Textbook Board (BTBB), Quetta",
          "Biology 9, Balochistan Textbook Board (BTBB), Quetta", long_marks=6)
