"""Build the Federal Board (FBISE) Pakistan Studies 10 (SSC-II) bank and topics from scripts/drafts/fb_ps10.py.
Units are the AF domains A-F (NCP 2022-23, Scheme of Studies 2024). Kinds: obj (MCQ, 1 mark), srq (5 marks), erq (10 marks)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
sys.path.insert(0, os.path.dirname(__file__))
import fb_ps10 as d
from fb12_build import build

UNITS = {1: "History of Pakistan", 2: "Geography of Pakistan", 3: "Resources and Economic Development", 4: "Cultural Diversity in Pakistan",
         5: "Constitution of Pakistan", 6: "Pakistan and International Affairs"}
SLO = {"A-01": "Ideology of Pakistan and the Two-Nation Theory", "A-02": "Freedom movement 1906-1947", "A-03": "British colonialism and its impacts",
       "B-01": "Location, physical features and strategic importance", "B-02": "Climate and rivers", "B-03": "Population and migration",
       "C-01": "Water resources", "C-02": "Agriculture, minerals and energy", "C-03": "Industry, CPEC and employment",
       "D-01": "Languages, literature and national integration", "D-02": "Sports and national heroes", "D-03": "Sufi heritage, architecture and festivals",
       "E-01": "Objectives Resolution and the 1973 Constitution", "E-02": "Parliament, executive and judiciary", "E-03": "Rights, duties and free press",
       "F-01": "Regional cooperation, China and the Muslim world", "F-02": "Foreign policy and the United Nations"}

if __name__ == "__main__":
    build(d, "S", "pakstudies", UNITS, {u: "ABCDEF"[u - 1] for u in UNITS}, SLO,
          "FBISE Assessment Framework and Model Question Paper, Pakistan Studies SSC-II, NCP 2022-23, Scheme of Studies 2024",
          "Pakistan Studies 10 (FBISE SSC-II, NCP 2022-23), units = AF domains", "PS", cls=10)
