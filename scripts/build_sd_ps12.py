"""Build the Sindh boards Pakistan Studies XII (HSSC-II) bank, topics and Urdu text from scripts/drafts/sd_ps12.py.
Standard HSSC Pakistan Studies content (Sindh revised curriculum). Paper: 50 marks, prints in Urdu and English medium.
NOTE: the exact ZUEB Grade XII Pakistan Studies marks grid could not be fetched; realign chapter weights if it differs."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_sd_ph9 import build
import sd_ps12 as a

UNITS = {1: "Ideology of Pakistan", 2: "The Pakistan Movement", 3: "Land and Geography of Pakistan",
         4: "Constitutional Development", 5: "Economy of Pakistan", 6: "Society and Culture of Pakistan",
         7: "Pakistan and the World"}
SECS = {"1.1": "Meaning and basis of the ideology", "1.2": "Two-Nation Theory", "1.3": "Iqbal and the ideology", "1.4": "Quaid-e-Azam and the ideology",
        "2.1": "Causes of the freedom movement", "2.2": "Important milestones", "2.3": "The Pakistan Resolution 1940", "2.4": "The achievement of Pakistan",
        "3.1": "Location and importance", "3.2": "Physical features", "3.3": "Climate and rivers", "3.4": "Natural resources",
        "4.1": "Early constitutional problems", "4.2": "The 1956 and 1962 constitutions", "4.3": "The 1973 constitution", "4.4": "Features of the 1973 constitution",
        "5.1": "Agriculture", "5.2": "Industry", "5.3": "Trade and resources", "5.4": "Economic challenges",
        "6.1": "National languages and literature", "6.2": "Culture and heritage", "6.3": "Education and health", "6.4": "National integration",
        "7.1": "Principles of foreign policy", "7.2": "Relations with neighbours", "7.3": "Pakistan and the Muslim world", "7.4": "Pakistan and international organizations"}

if __name__ == "__main__":
    build([a], UNITS, SECS, "sindh-12-pakstudies", "SPS12",
          "Pakistan Studies XII, Sindh revised curriculum (standard HSSC Pakistan Studies content; ZUEB Grade XII 2026)",
          "Pakistan Studies XII (Sindh revised curriculum)", long_marks=10)
