# -*- coding: utf-8 -*-
"""Build Balochistan (BTBB) Computer Science 9 bank, topics and Urdu from scripts/drafts/bq_cs9.py.
Bilingual chapter engine (English / Urdu / Both). 9 units (domains A-G) of the BTBB Computer Science 9 book
(National Curriculum 2022-23)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_cs9 as d
from build_sd_ph9 import build

KEY, PRE = "balochistan-9-computer", "BQ9CS"
UNITS = {1: "Computer Systems", 2: "Computer Software", 3: "Data Communication & Networks",
         4: "Computational Thinking & Algorithms", 5: "Web Designing", 6: "Data & Analysis",
         7: "Applications of Computer Science", 8: "Impacts of Computing", 9: "Entrepreneurship in Digital Age"}
SECS = {
 "1.1": "Hardware and software", "1.2": "Functional units of a computer", "1.3": "Number systems",
 "2.1": "System and application software", "2.2": "Operating system",
 "3.1": "Computer networks", "3.2": "Types of networks", "3.3": "Protocols",
 "4.1": "Computational thinking and algorithms", "4.2": "Flowcharts",
 "5.1": "Introduction to HTML", "5.2": "Web pages and browsers",
 "6.1": "Data and information", "6.2": "Spreadsheets and data analysis",
 "7.1": "Artificial intelligence", "7.2": "Robotics and other applications",
 "8.1": "Cyber security", "8.2": "Digital citizenship and ethics",
 "9.1": "Entrepreneurship", "9.2": "E-commerce and freelancing",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Computer Science 9 (National Curriculum 2022-23), Balochistan Textbook Board (BTBB), Quetta",
          "Computer Science 9, Balochistan Textbook Board (BTBB), Quetta", long_marks=6)
