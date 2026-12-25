"""Build KP Pakistan Studies 10 bank, topics and Urdu from scripts/drafts/kp_ps10.py.
Book: KPTBB Peshawar — Pakistan Studies (Mutalia-e-Pakistan) Grade 10 (National Curriculum 2006), 4 chapters.
Urdu-medium book; bilingual bank. Reuses build() from build_kp_ph9.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_kp_ph9 import build
import kp_ps10 as d

UNITS = {1: "History of Pakistan", 2: "Pakistan and the Outside World", 3: "Economic Development",
         4: "Population, Society and Culture of Pakistan"}
SECS = {
 "1.1": "Constitution of 1956", "1.2": "Constitution of 1973", "1.3": "Separation of East Pakistan",
 "2.1": "Foreign policy of Pakistan", "2.2": "Pakistan and the United Nations", "2.3": "Pakistan and the Muslim world",
 "3.1": "Agriculture", "3.2": "Crops of Pakistan", "3.3": "Industries and remittances",
 "4.1": "Culture of Pakistan", "4.2": "Population growth", "4.3": "National language (Urdu)",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, "kpk-10-pakstudies", "KP10PS",
          "Pakistan Studies Grade 10 (National Curriculum 2006), Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "Pakistan Studies Grade 10, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar", long_marks=8)
