"""Build KP Chemistry 10 bank, topics and Urdu from scripts/drafts/kp_ch10.py.
Book: KPTBB Peshawar — Chemistry Grade 10 (National Curriculum 2006). Chapters 9-16.
Paper: KP boards SSC pattern (65 marks). Reuses build() from build_kp_ph9.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_kp_ph9 import build
import kp_ch10 as d

UNITS = {9: "Chemical Equilibrium", 10: "Acids, Bases and Salts", 11: "Organic Chemistry", 12: "Hydrocarbons",
         13: "Biochemistry", 14: "Environmental Chemistry I (The Atmosphere)", 15: "Environmental Chemistry II (Water)",
         16: "Chemical Industries"}
SECS = {
 "9.1": "Reversible reactions and dynamic equilibrium", "9.2": "Le-Chatelier's principle", "9.3": "Equilibrium constant",
 "10.2": "Bronsted-Lowry acids and bases", "10.3": "Neutralization", "10.4": "pH", "10.5": "Salts",
 "11.1": "Organic compounds", "11.2": "Homologous series", "11.3": "Functional groups",
 "12.1": "Saturated and unsaturated hydrocarbons / isomerism", "12.2": "Alkanes, alkenes and alkynes", "12.3": "Unsaturated hydrocarbons",
 "13.1": "Carbohydrates", "13.2": "Proteins", "13.3": "Enzymes",
 "14.1": "The atmosphere", "14.2": "Composition of air", "14.3": "Acid rain", "14.4": "Greenhouse effect",
 "15.1": "Hard and soft water", "15.2": "Water pollution", "15.3": "Treatment of water",
 "16.1": "Chemical industry", "16.2": "Solvay process", "16.3": "Fertilizers",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, "kpk-10-chemistry", "KP10CH",
          "Chemistry Grade 10 (National Curriculum 2006), Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Chemistry Grade 10, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar", long_marks=7)
