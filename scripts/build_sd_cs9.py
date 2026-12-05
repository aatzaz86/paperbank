"""Build the Sindh boards Computer Science 9 bank, topics and Urdu text from scripts/drafts/sd_cs9.py.
Book: Sindh Textbook Board Computer Science for Grade 9 (curriculum 2018, six units). Paper: Karachi Board SSC-I 2026 (60 marks theory)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_sd_ph9 import build
import sd_cs9 as a

UNITS = {1: "Fundamentals of Computer", 2: "Fundamentals of Operating System", 3: "Office Automation", 4: "Data Communication and Computer Networks",
         5: "Computer Security and Ethics", 6: "Web Development"}
SECS = {"1.1": "History of computing", "1.2": "Generations of computers", "1.3": "Computer system and memory", "1.4": "Input and output devices", "1.5": "Software",
        "2.1": "Operating system and user interface", "2.2": "Types of operating systems", "2.3": "Functions of an operating system", "2.4": "Utility programs",
        "3.1": "Office automation", "3.2": "Word processing", "3.3": "Spreadsheets", "3.4": "Presentations",
        "4.1": "Data communication", "4.2": "Transmission media", "4.3": "Types of networks", "4.4": "Network topologies", "4.5": "Protocols and addressing",
        "5.1": "Malware", "5.2": "Cyber crime and hacking", "5.3": "Security measures", "5.4": "Computer ethics",
        "6.1": "Web, websites and browsers", "6.2": "HTML basics and text formatting", "6.3": "Lists, images, links and tables"}

if __name__ == "__main__":
    build([a], UNITS, SECS, "sindh-9-computer", "SCS9", "Sindh Textbook Board Computer Science for Grade 9 (curriculum 2018)", "Computer Science 9, Sindh Textbook Board")
