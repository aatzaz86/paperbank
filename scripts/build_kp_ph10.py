"""Build KP Physics 10 bank, topics and Urdu from scripts/drafts/kp_ph10.py.
Book: KPTBB Peshawar — A Textbook of Physics Grade 10 (National Curriculum 2006). Units 10-18.
Paper: KP boards SSC pattern (65 marks). Reuses build() from build_kp_ph9.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_kp_ph9 import build
import kp_ph10 as d

UNITS = {10: "Simple Harmonic Motion and Waves", 11: "Sound", 12: "Geometrical Optics", 13: "Electrostatics",
         14: "Current Electricity", 15: "Electromagnetism", 16: "Introductory Electronics",
         17: "Information and Communication Technology", 18: "Radioactivity"}
SECS = {
 "10.1": "Simple harmonic motion", "10.3": "Simple pendulum", "10.5": "Wave terms", "10.6": "Types of waves",
 "11.1": "Production of sound", "11.2": "Sound needs a medium", "11.3": "Speed of sound", "11.5": "Loudness",
 "11.6": "Echo", "11.7": "Characteristics of sound", "11.8": "Audible range and ultrasound",
 "12.1": "Reflection of light", "12.3": "Refraction of light", "12.4": "Refractive index", "12.5": "Refractive index",
 "12.6": "Lenses", "12.7": "Convex and concave lenses", "12.8": "Lens formula",
 "13.1": "Electric charge", "13.2": "Coulomb's law", "13.3": "Electric field", "13.5": "Capacitor", "13.6": "Capacitance",
 "14.1": "Electric current", "14.2": "e.m.f and potential difference", "14.3": "Ohm's law",
 "14.5": "Combination of resistors", "14.6": "Electric power",
 "15.1": "Magnetic effect of current", "15.2": "Electric motor", "15.3": "Transformer",
 "15.4": "Electromagnetic induction",
 "16.1": "Semiconductors", "16.3": "Diode and rectification",
 "17.1": "Computer", "17.2": "Hardware and software", "17.3": "Internet", "17.4": "Uses of ICT",
 "18.2": "Radioactivity", "18.3": "Types of radiation", "18.4": "Half-life",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, "kpk-10-physics", "KP10PH",
          "A Textbook of Physics Grade 10 (National Curriculum 2006), Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar",
          "A Textbook of Physics Grade 10, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar", long_marks=7)
