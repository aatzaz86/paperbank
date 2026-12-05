"""Build the Sindh boards Islamiat 9 bank, topics and Urdu text from scripts/drafts/sd_isl9.py.
Book: Sindh Textbook Board Islamiat IX; units as in the ZUEB Grade IX Islamiyat exam syllabus 2025. Paper: 75 marks."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_sd_ph9 import build
import sd_isl9 as a

UNITS = {1: "Holy Quran", 2: "Hadith", 3: "Faith and Worship", 4: "Seerah", 5: "Akhlaq and Adab", 6: "Sources of Guidance: Famous Muslims"}
SECS = {"1.1": "Introduction and virtues of the Quran", "1.2": "Al-Baqarah 177: righteousness", "1.3": "An-Nisa: orphans and inheritance",
        "1.4": "Al-Ma'idah 31-34: sanctity of life", "1.5": "Al-Hajj 39-42: defence and duties", "1.6": "An-Nisa 36: tawheed and rights",
        "2.1": "Virtues of the Quran, dhikr and dua", "2.2": "Love for Allah and the Prophet", "2.3": "Knowledge, prayer and fasting",
        "2.4": "Responsibility and good character", "2.5": "Mercy, bribery and good deeds", "2.6": "Neighbours, guests and suspicion",
        "3.1": "Tawheed", "3.2": "Risalat and Khatm-e-Nubuwwat", "3.3": "Ibadat", "3.4": "Jihad",
        "4.1": "Bi'that", "4.2": "Hijrat and Ghazwat", "4.3": "Khasail, Ahl-e-Bait and Sahaba", "4.4": "Da'wat-o-Tabligh",
        "5.1": "Importance of knowledge", "5.2": "Family in Islam", "5.3": "Respect for humanity", "5.4": "Social justice", "5.5": "Iffat and haya",
        "6.1": "Hazrat Imam Husain (RA)", "6.2": "Hazrat Abu Ubaidah bin Al-Jarrah (RA)", "6.3": "Jabir bin Hayyan", "6.4": "Pir Muhammad Rashid Rozay Dhani"}

if __name__ == "__main__":
    build([a], UNITS, SECS, "sindh-9-islamiat", "SI9", "Sindh Textbook Board Islamiat IX; units as in the ZUEB Grade IX Islamiyat syllabus 2025",
          "Islamiat IX, Sindh Textbook Board", long_marks=10)
