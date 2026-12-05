"""Build the Sindh boards Pakistan Studies 10 bank, topics and Urdu text (STBB Pakistan Studies IX-X 2023, 13 chapters)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_sd_ph9 import build
import sd_ps10 as a

UNITS = {1: "Ideological Basis of Pakistan", 2: "Making of Pakistan", 3: "Constitutional Development in Islamic Republic of Pakistan",
         4: "Land and Climate of Pakistan", 5: "Resources of Pakistan", 6: "Industrial Development in Pakistan", 7: "The Population of Pakistan",
         8: "Culture of Pakistan", 9: "Education in Pakistan", 10: "Pakistan - A Welfare State", 11: "The Civic Life in Pakistan",
         12: "Protection of Human Rights", 13: "Protection of Citizen's Rights and the Role of Institutions"}
SECS = {"1.1": "Ideology of Pakistan", "1.2": "Two-Nation Theory", "1.3": "Views of Iqbal and Quaid-e-Azam",
        "2.1": "All-India Muslim League", "2.2": "Lucknow Pact and Fourteen Points", "2.3": "Lahore Resolution", "2.4": "Establishment of Pakistan",
        "3.1": "Objectives Resolution", "3.2": "Constitutions of 1956 and 1962", "3.3": "Constitution of 1973",
        "4.1": "Physical features", "4.2": "Deserts and regions", "4.3": "Climate",
        "5.1": "Water resources", "5.2": "Minerals and energy", "5.3": "Agriculture",
        "6.1": "Importance of industry", "6.2": "Major industries", "6.3": "Cottage and small industries",
        "7.1": "Population size", "7.2": "Population growth", "7.3": "Urbanisation and migration",
        "8.1": "Pakistani culture", "8.2": "Regional cultures and languages",
        "9.1": "Education system", "9.2": "Technical education", "9.3": "Problems and solutions",
        "10.1": "Welfare state", "10.2": "Islamic welfare state and Pakistan",
        "11.1": "Citizens' rights and duties", "11.2": "Local government",
        "12.1": "Human rights", "12.2": "Human rights in Islam", "12.3": "Protection of human rights in Pakistan",
        "13.1": "Judiciary", "13.2": "Institutions protecting citizens' rights"}

if __name__ == "__main__":
    build([a], UNITS, SECS, "sindh-10-pakstudies", "SPS10", "Sindh Textbook Board Pakistan Studies IX-X (2023)", "Pakistan Studies IX-X, Sindh Textbook Board", long_marks=5)
