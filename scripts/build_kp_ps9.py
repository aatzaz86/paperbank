"""Build KP Pakistan Studies 9 bank, topics and Urdu from scripts/drafts/kp_ps9.py.
Book: KPTBB Peshawar — Pakistan Studies (Mutalia-e-Pakistan) Grade 9 (National Curriculum 2006), 4 chapters.
Urdu-medium book; bilingual bank. Reuses build() from build_kp_ph9.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_kp_ph9 import build
import kp_ps9 as d

UNITS = {1: "Ideological Basis of Pakistan", 2: "Creation of Pakistan", 3: "Land of Pakistan", 4: "History of Pakistan"}
SECS = {
 "1.1": "Two-Nation Theory", "1.2": "Ideology of Pakistan", "1.3": "Allama Iqbal and Sir Syed Ahmad Khan",
 "2.1": "All-India Muslim League", "2.2": "Pakistan Resolution", "2.3": "Creation of Pakistan",
 "3.1": "Location of Pakistan", "3.2": "Mountains and physical features", "3.3": "Rivers", "3.4": "Importance of location",
 "4.1": "War of Independence 1857", "4.2": "Capital of Pakistan", "4.3": "Quaid-e-Azam Muhammad Ali Jinnah",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, "kpk-9-pakstudies", "KP9PS",
          "Pakistan Studies Grade 9 (National Curriculum 2006), Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Pakistan Studies Grade 9, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar", long_marks=8)
