"""Build the Sindh boards Islamiat (Compulsory) XI bank, topics and Urdu text from scripts/drafts/sd_isl11.py.
Standard HSSC-I Islamiat content (Sindh revised curriculum). Paper: 50 marks, prints in Urdu and English medium.
NOTE: the exact ZUEB Grade XI Islamiat marks grid could not be fetched; realign chapter weights if it differs."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_sd_ph9 import build
import sd_isl11 as a

UNITS = {1: "Holy Quran", 2: "Hadith", 3: "Tawheed and Aqaid (Faith)", 4: "Ibadaat (Worship)",
         5: "Seerah of the Holy Prophet (PBUH)", 6: "Akhlaq and Social Life", 7: "Islamic Personalities"}
SECS = {"1.1": "Introduction and virtues of the Holy Quran", "1.2": "Teachings of the Holy Quran",
        "2.1": "Importance of Hadith", "2.2": "Teachings of selected ahadith",
        "3.1": "Tawheed", "3.2": "Risalat and Khatm-e-Nubuwwat", "3.3": "Belief in the Hereafter (Aakhirat)",
        "4.1": "Salah (prayer)", "4.2": "Zakat (charity)", "4.3": "Sawm and Hajj",
        "5.1": "Early life of the Holy Prophet (PBUH)", "5.2": "Hijrat and Madani life", "5.3": "Akhlaq-e-Nabawi",
        "6.1": "Islamic morals (Akhlaq)", "6.2": "Rights (Huquq-ul-Ibad)",
        "7.1": "The Rightly-Guided Caliphs", "7.2": "Services of the Caliphs and famous Muslims"}

if __name__ == "__main__":
    build([a], UNITS, SECS, "sindh-11-islamiat", "SI11",
          "Islamiat (Compulsory) XI, Sindh revised curriculum (standard HSSC-I Islamiat content; ZUEB Grade XI Islamiat 2026)",
          "Islamiat (Compulsory) XI (Sindh revised curriculum)", long_marks=10)
