"""Build the Computer Science & Entrepreneurship (TECH) 9 bank, topics and Urdu text
from scripts/drafts/cstech9_a.py (units 1-5) and cstech9_b.py (units 6-10).

Book: Computer Science and Entrepreneurship (Tech) 9, Punjab Curriculum & Textbook Board (PCTB),
revised National Curriculum of Pakistan 2023 edition (Matric-Tech). Questions in our own words from the book.
Paper (PECTAA Matric-Tech pairing scheme, 40 marks, 2 hours): Q1 10 MCQ x1 (one from each chapter 1-10);
Q2 any 4 of 6 short x2; Q3 any 4 of 6 short x2; three 7-mark whole questions, attempt 2 (ch 5, ch 7, ch 2|10).
Reuses the bilingual chapter-engine builder in build_kp_ph9.py (long = whole 7-mark question).

Outputs src/data/banks/punjab-9-computertech.json, topics-punjab-9-computertech.json, urdu/punjab-9-computertech.json.
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import build_kp_ph9 as kp
import cstech9_a as a, cstech9_b as b

UNITS = {
    1: "Introduction to Systems",
    2: "Number Systems",
    3: "Digital Systems and Logic Design",
    4: "Software System",
    5: "Introduction to Computer Networks",
    6: "Computational Thinking",
    7: "Data Science and Data Gathering",
    8: "Emerging Technologies in Computer Science",
    9: "Ethical, Social and Legal Concerns in Computer Usage",
    10: "Entrepreneurship in the Digital Age",
}

SECS = {
    # Unit 1
    "1.1": "Systems and their components", "1.2": "Types of systems", "1.3": "The computer as a system",
    "1.4": "Computing systems", "1.5": "The internet as a system",
    # Unit 2
    "2.1": "Binary and number systems", "2.2": "Decimal and binary conversion", "2.3": "Character encoding (ASCII and Unicode)",
    "2.4": "Integer representation", "2.5": "Floating-point representation", "2.6": "Images and colour (pixels and RGB)",
    # Unit 3
    "3.1": "Analog and digital signals", "3.2": "Logic gates", "3.3": "Boolean algebra and its laws",
    "3.4": "Truth tables", "3.5": "Adder circuits",
    # Unit 4
    "4.1": "System software and the operating system", "4.2": "Utility software", "4.3": "Device drivers",
    "4.4": "Application software",
    # Unit 5
    "5.1": "Computer networks and their benefits", "5.2": "Network devices and types", "5.3": "Network topologies",
    "5.4": "The OSI model", "5.5": "Protocols (TCP/IP, HTTP, FTP)", "5.6": "IP, DNS and DHCP",
    "5.7": "Data transmission methods",
    # Unit 6
    "6.1": "Computational thinking and its pillars", "6.2": "Algorithms", "6.3": "Flowcharts",
    "6.4": "Pseudocode", "6.5": "Dry run and debugging",
    # Unit 7
    "7.1": "Data and its types", "7.2": "Structured and unstructured data", "7.3": "Data collection methods",
    "7.4": "Organising and analysing data",
    # Unit 8
    "8.1": "Artificial intelligence", "8.2": "AI subfields and machine learning", "8.3": "Explainable and blackbox AI",
    "8.4": "Internet of Things (IoT)", "8.5": "Impact of emerging technologies",
    # Unit 9
    "9.1": "Safe and responsible computing", "9.2": "Security (passwords, 2FA, antivirus)", "9.3": "Online threats",
    "9.4": "Privacy and privacy laws", "9.5": "Intellectual property and piracy", "9.6": "Reliable sources and internet addiction",
    # Unit 10
    "10.1": "Entrepreneurship and entrepreneurs", "10.2": "Digital entrepreneurship and tools",
    "10.3": "Idea generation and design thinking", "10.4": "Market research", "10.5": "Business planning",
    "10.6": "E-commerce", "10.7": "Ethical entrepreneurship",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    kp.build([a, b], UNITS, SECS, "punjab-9-computertech", "P9CT",
             "Computer Science and Entrepreneurship (Tech) 9, Punjab Curriculum & Textbook Board (PCTB)",
             "Computer Science and Entrepreneurship (Tech) 9, Punjab Curriculum & Textbook Board (PCTB)", long_marks=7)
