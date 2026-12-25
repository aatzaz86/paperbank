# -*- coding: utf-8 -*-
"""Build Balochistan (BTBB) Chemistry 12 (Grade XII) bank, topics and (empty) Urdu from scripts/drafts/bq_chem12.py.
English-only Inter bank. 12 chapters (13-24) of the BTBB Chemistry Grade 12 (National Curriculum 2006 edition,
currently prescribed for Class 12)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_chem12 as d
from build_inter import build

KEY, PRE = "balochistan-12-chemistry", "BQ12CH"
UNITS = {13: "s- and p-Block Elements", 14: "d- and f-Block Elements (Transition Elements)", 15: "Organic Compounds",
         16: "Hydrocarbons", 17: "Alkyl Halides and Amines", 18: "Alcohols, Phenols and Ethers",
         19: "Aldehydes and Ketones", 20: "Carboxylic Acids and their Derivatives", 21: "Biochemistry",
         22: "Industrial Chemistry", 23: "Environmental Chemistry", 24: "Analytical Chemistry"}
SECS = {
 "13.1": "Period 3 elements", "13.2": "Group 1", "13.3": "Group 2", "13.4": "Group 14", "13.5": "Group 17 (halogens)",
 "14.1": "General features", "14.2": "Coordination compounds", "14.3": "Chemistry of transition elements",
 "15.1": "Sources of organic compounds", "15.3": "Characteristics of organic compounds", "15.5": "Allotropes of carbon", "15.6": "Functional groups and homologous series",
 "16.1": "Types of hydrocarbons", "16.2": "Alkanes", "16.5": "Alkenes", "16.6": "Isomerism", "16.8": "Benzene",
 "17.1": "Alkyl halides", "17.2": "Grignard reagents", "17.3": "Amines",
 "18.1": "Alcohols", "18.2": "Phenols", "18.3": "Ethers",
 "19.1": "Aldehydes and ketones", "19.6": "Reactions and tests",
 "20.1": "Carboxylic acids", "20.4": "Acidity", "20.5": "Esterification and reactions",
 "21.1": "Carbohydrates", "21.2": "Proteins", "21.3": "Enzymes",
 "22.1": "Chemical process industry", "22.4": "Pesticides", "22.5": "Petrochemicals", "22.6": "Synthetic polymers",
 "23.2": "Atmosphere and ozone", "23.3": "Water pollution and treatment", "23.4": "Green chemistry",
 "24.1": "Classical analysis", "24.2": "Modern methods of analysis",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Chemistry Grade 12 (National Curriculum 2006 edition, currently prescribed), Balochistan Textbook Board (BTBB), Quetta",
          "Chemistry Grade 12, Balochistan Textbook Board (BTBB), Quetta", long_marks=8)
