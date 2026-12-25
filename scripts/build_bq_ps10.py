# -*- coding: utf-8 -*-
"""Build Balochistan (BTBB) Pakistan Studies 10 bank, topics and Urdu from scripts/drafts/bq_ps10.py.
Bilingual chapter engine (English / Urdu / Both). 5 chapters of the BTBB Pakistan Studies 10 book
(National Curriculum 2006 edition — currently prescribed for Class 10 in Balochistan; English medium)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_ps10 as d
from build_sd_ph9 import build

KEY, PRE = "balochistan-10-pakstudies", "BQ10PS"
UNITS = {1: "History of Pakistan (Period-II)", 2: "Pakistan in World Affairs", 3: "Economic Developments (Part-I)",
         4: "Economic Developments (Part-II)", 5: "Population, Society and Culture"}
SECS = {
 "1.1": "Governments 1971-99", "1.2": "Zia-ul-Haq's era", "1.4": "Restoration of democracy", "1.5": "Nuclear tests",
 "2.1": "Geo-political importance", "2.2": "Foreign policy", "2.5": "Kashmir issue", "2.7": "Pakistan and the UNO",
 "3.3": "Agriculture", "3.4": "Water resources and irrigation", "3.5": "Crops", "3.9": "Agricultural problems", "3.10": "Industries",
 "4.1": "Energy resources", "4.2": "Foreign trade, imports and exports", "4.4": "Trade balance", "4.5": "Sea ports", "4.6": "Poverty",
 "5.1": "Population", "5.2": "Society and culture", "5.3": "Role of minorities",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Pakistan Studies 10 (National Curriculum 2006 edition, currently prescribed), Balochistan Textbook Board (BTBB), Quetta",
          "Pakistan Studies 10, Balochistan Textbook Board (BTBB), Quetta", long_marks=6)
