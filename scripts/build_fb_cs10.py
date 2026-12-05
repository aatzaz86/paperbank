"""Build the Federal Board (FBISE) Computer Science 10 (SSC-II) bank and topics from scripts/drafts/fb_cs10.py.
Units are the FBISE Assessment Framework domains A-H (NCP 2022-23, 2025 AF); topics are the SLOs (CS-10-A-01 ...).
Kinds: obj (MCQ, 1 mark), srq (2 marks), erq (5 marks)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
sys.path.insert(0, os.path.dirname(__file__))
import fb_cs10 as d
from fb12_build import build

UNITS = {1: "Computer Systems", 2: "Computational Thinking and Algorithms", 3: "Programming Fundamentals", 4: "Data and Analysis",
         5: "Applications of Computer Science", 6: "Impacts of Computing", 7: "Digital Literacy", 8: "Entrepreneurship"}
SLO = {
    "A-01": "Number systems and text encoding (binary, octal, hexadecimal, ASCII, Unicode)",
    "A-02": "System software and operating system functions",
    "A-03": "Software tools: system and application software, translators, IDEs, online/offline platforms, repositories",
    "B-01": "Searching and sorting algorithms",
    "B-02": "Abstraction and modular, generalised solutions",
    "C-01": "Front-end and back-end development",
    "C-02": "Advanced HTML and CSS",
    "C-03": "JavaScript lists (arrays) and dynamic websites",
    "C-04": "Algorithms with lists in JavaScript",
    "C-05": "Testing and debugging JavaScript (unit tests, breakpoints, watches)",
    "D-01": "Scope of data science, AI and machine learning",
    "D-02": "Describing and visualising data (shape, centre, spread)",
    "D-03": "Data science life cycle and model evaluation",
    "E-01": "IoT and blockchain",
    "E-02": "Applications of AI (NLP, robotics, speech recognition)",
    "E-03": "Social implications of AI",
    "F-01": "Safe and responsible internet use, information and data security",
    "F-02": "Cyberbullying and harassment",
    "F-03": "The digital divide",
    "G-01": "Communicating ideas with digital tools and media",
    "G-02": "Research methods and evaluating sources",
    "H-01": "Entrepreneurship: business plans and financial projections",
}
SLO = {k: f"{v} (SLO CS-10-{k})" for k, v in SLO.items()}

if __name__ == "__main__":
    build(d, "C", "computer", UNITS, {u: "ABCDEFGH"[u - 1] for u in UNITS}, SLO,
          "FBISE Assessment Framework and Model Question Paper, Computer Science SSC-II (NCP 2022-23, 2025)",
          "Computer Science 10 (FBISE SSC-II, NCP 2022-23), topics = FBISE SLOs", "CS", cls=10)
