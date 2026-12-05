"""Build the Federal Board (FBISE) Computer Science 11 (HSSC-I) bank and topics from scripts/drafts/fb_cs11.py.
Units are the FBISE Assessment Framework domains A-H (NCP 2022-23). Kinds: obj (1), srq (3), erq (6)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts")); sys.path.insert(0, os.path.dirname(__file__))
import fb_cs11 as d
from fb12_build import build

UNITS = {1: "Computer Systems", 2: "Computational Thinking and Algorithms", 3: "Programming Fundamentals", 4: "Data and Analysis",
         5: "Applications of Computer Science", 6: "Impacts of Computing", 7: "Digital Literacy", 8: "Entrepreneurship in the Digital Age"}
LETTER = {u: "ABCDEFGH"[u - 1] for u in UNITS}
SLO = {
    "A-01": "Logic gates, truth tables, Boolean algebra and Karnaugh maps", "A-02": "Software development life cycle and methodologies",
    "A-03": "Network topologies, scalability and reliability", "A-04": "Cybersecurity and encryption",
    "B-01": "Pseudocode, flowcharts and testing", "B-02": "Searching and sorting algorithms, abstraction and decomposition",
    "C-01": "Importance of programming", "C-02": "Python basics: data types, operators and input/output", "C-04": "Turtle graphics and third-party libraries",
    "C-05": "Lists and loops", "C-06": "Functions and variable scope", "C-07": "Debugging",
    "D-01": "Linear models, regression and machine learning", "D-02": "Experimental design, sampling and correlation vs causation",
    "D-03": "Summary statistics and visualisation",
    "E-01": "IoT, cloud computing and blockchain", "E-02": "Artificial intelligence: stakeholders and design",
    "F-01": "Reliable information and bias", "F-02": "Connectivity, assistive technology and the digital divide",
    "G-01": "Advanced searching, data collection and presenting data", "H-01": "Prototyping a business idea",
}

if __name__ == "__main__":
    build(d, "C", "computer", UNITS, LETTER, SLO,
          "FBISE Assessment Framework and Model Question Paper, Computer Science HSSC-I (NCP 2022-23); National Book Foundation Computer Science 11",
          "Computer Science 11 (FBISE HSSC-I, NCP 2022-23), topics = FBISE SLOs", "CS", cls=11)
