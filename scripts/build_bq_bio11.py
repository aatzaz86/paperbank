# -*- coding: utf-8 -*-
"""Build Balochistan (BTBB) Biology 11 (Grade XI) bank, topics and (empty) Urdu from scripts/drafts/bq_bio11.py.
English-only Inter bank (prints English only). 14 chapters of the BTBB "A Textbook of Biology Grade 11"
(Based on National Curriculum 2022-23)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_bio11 as d
from build_inter import build

KEY, PRE = "balochistan-11-biology", "BQ11BIO"
UNITS = {1: "Cell Structure and Function", 2: "Stem Cell and Cell Cycle", 3: "Biological Molecules", 4: "Enzymes",
         5: "Bioenergetics", 6: "Acellular Life", 7: "Prokaryotes", 8: "Protists and Fungi", 9: "Diversity among Plants",
         10: "Form and Functions in Plants", 11: "Biodiversity of Animals", 12: "Chromosome and DNA", 13: "Evolution",
         14: "Ecology"}
SECS = {
 "1.1": "Properties of life and cell", "1.2": "Sub-cellular organelles", "1.3": "Cell signaling",
 "2.1": "Stem cells", "2.2": "Cell cycle and cell division",
 "3.1": "Carbohydrates", "3.2": "Proteins", "3.3": "Lipids", "3.4": "Nucleic acids",
 "4.1": "Nature of enzymes", "4.2": "Mechanism of enzyme action", "4.3": "Factors affecting enzymes",
 "5.1": "Photosynthesis", "5.2": "ATP and energy", "5.3": "Respiration",
 "6.1": "Viruses", "6.2": "Structure and reproduction of viruses", "6.3": "Viral diseases",
 "7.1": "Prokaryotic cell", "7.2": "Reproduction in bacteria", "7.3": "Importance of bacteria",
 "8.1": "Protists", "8.2": "Fungi",
 "9.1": "Non-seed plants", "9.2": "Seed plants",
 "10.1": "Transport in plants", "10.2": "Translocation", "10.3": "Transpiration",
 "11.1": "Classification of animals", "11.2": "Major animal groups",
 "12.1": "Chromosomes", "12.2": "Structure of DNA", "12.3": "Genes",
 "13.1": "Evolution", "13.2": "Natural selection", "13.3": "Evidences of evolution",
 "14.1": "Ecosystem", "14.2": "Energy flow and food chains", "14.3": "Decomposers and recycling",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Biology Grade 11 (Based on National Curriculum 2022-23), Balochistan Textbook Board (BTBB), Quetta",
          "Biology Grade 11, Balochistan Textbook Board (BTBB), Quetta", long_marks=8)
