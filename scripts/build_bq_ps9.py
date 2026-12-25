# -*- coding: utf-8 -*-
"""Build Balochistan (BTBB) Pakistan Studies 9 bank, topics and Urdu from scripts/drafts/bq_ps9.py.
Bilingual chapter engine (English / Urdu / Both). 9 chapters of the BTBB Pakistan Studies 9 book (National
Curriculum 2022-23, English medium)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_ps9 as d
from build_sd_ph9 import build

KEY, PRE = "balochistan-9-pakstudies", "BQ9PS"
UNITS = {1: "Ideological Basis of Pakistan", 2: "Establishment of Pakistan", 3: "Land of Pakistan",
         4: "The Natural Topography and Vegetation of Pakistan", 5: "Climate of Pakistan and Environmental Hazards",
         6: "Water Resources", 7: "Population Structure and Growth", 8: "Agriculture, Livestock and Fisheries",
         9: "Transport and Trade"}
SECS = {
 "1.1": "Ideology of Pakistan", "1.2": "The Two-Nation Theory", "1.3": "Pioneers of the ideology",
 "2.1": "The Muslim League and the Pakistan Movement", "2.2": "Creation of Pakistan",
 "3.1": "Location of Pakistan", "3.2": "Borders and importance",
 "4.1": "Mountains and plateaus", "4.2": "Plains, deserts and vegetation",
 "5.1": "Climate of Pakistan", "5.2": "Environmental hazards",
 "6.1": "Sources of water", "6.2": "Dams, barrages and conservation",
 "7.1": "Population and census", "7.2": "Population growth and urbanization",
 "8.1": "Importance of agriculture", "8.2": "Crops, livestock and fisheries",
 "9.1": "Means of transport", "9.2": "Trade, exports and imports",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Pakistan Studies 9 (National Curriculum 2022-23), Balochistan Textbook Board (BTBB), Quetta",
          "Pakistan Studies 9, Balochistan Textbook Board (BTBB), Quetta", long_marks=6)
