# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_eng12 as d
from build_kp_task import build
UNITS = {1: "Seerat-e-Tayyiba and the Muslim Youth", 2: "Jinnah's Vision of Pakistan", 3: "The Solitary Reaper",
         4: "Truck Art", 5: "The Last Leaf", 6: "If", 7: "Hubble", 8: "Lessons from the Battle of Uhud",
         9: "The Toys", 10: "Gender Inequality and its Implications", 11: "Jahangir Khan the Conqueror",
         12: "All the World's a Stage", 13: "Technical Education", 14: "Lingkuan Gorge", 15: "Once Upon a Time",
         16: "Tourist Attractions in Pakistan", 17: "Désirée's Baby", 18: "Lines from The Deserted Village",
         19: "Lord of the Flies", 20: "Grammar and Vocabulary", 21: "Unseen Passages", 22: "Writing"}
if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build(d, "kpk-12-english", "KP12EN", UNITS,
          "English 12, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar; BISE Peshawar HSSC-II pattern",
          "English 12, KPTBB Peshawar")
