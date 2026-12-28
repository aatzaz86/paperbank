# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import kp_eng11 as d
from build_kp_task import build
UNITS = {1: "Responsibilities of the Youth", 2: "His First Flight", 3: "Good Timber", 4: "From Mother with Love",
         5: "It's Country for Me", 6: "Mother to Son", 7: "Choice of Career", 8: "Wasteland", 9: "The White Lamb",
         10: "The World Is Too Much with Us", 11: "The Importance of Family", 12: "The Blanket", 13: "Ozymandias",
         14: "A Long Walk Home", 15: "University Days", 16: "School vs Education", 17: "What You Do Is What You Are",
         18: "A Dream within a Dream", 19: "Drug Abuse in the Youth of Pakistan", 20: "How to Take a Job Interview",
         21: "The Road Not Taken", 22: "Progress (a play in one act)", 23: "Grammar and Vocabulary",
         24: "Unseen Passages", 25: "Writing"}
if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build(d, "kpk-11-english", "KP11EN", UNITS,
          "English 11, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar; BISE Peshawar HSSC-I pattern", "English 11, KPTBB Peshawar")
