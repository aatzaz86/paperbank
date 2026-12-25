# -*- coding: utf-8 -*-
"""Build Balochistan (BTBB) Physics 12 (Grade XII) bank, topics and (empty) Urdu from scripts/drafts/bq_phys12.py.
English-only Inter bank. 10 chapters (11-20) of the BTBB Physics Grade 12 (National Curriculum 2006 edition,
currently prescribed for Class 12)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_phys12 as d
from build_inter import build

KEY, PRE = "balochistan-12-physics", "BQ12PH"
UNITS = {11: "Electrostatics", 12: "Current Electricity", 13: "Electromagnetism", 14: "Electromagnetic Induction",
         15: "Alternating Current", 16: "Physics of Solids", 17: "Electronics", 18: "Dawn of Modern Physics",
         19: "Atomic Spectra", 20: "Nuclear Physics"}
SECS = {
 "11.1": "Charge and its properties", "11.2": "Coulomb's law", "11.9": "Gauss's law", "11.14": "Electron volt",
 "11.15": "Capacitor and capacitance", "11.19": "Energy stored in a capacitor",
 "12.3": "Ohm's law", "12.6": "e.m.f and potential difference", "12.8": "Kirchhoff's laws", "12.10": "Wheatstone bridge",
 "13.2": "Force on a current-carrying conductor", "13.3": "Magnetic flux density", "13.4": "Ampere's law",
 "13.5": "Force on a moving charge", "13.7": "Torque on a coil", "13.9": "Avometer (multimeter)",
 "14.3": "Faraday's law", "14.4": "Lenz's law", "14.6": "Self-induction", "14.12": "Transformer",
 "15.6": "Impedance", "15.11": "Resonance in RLC circuit", "15.15": "Electromagnetic waves",
 "16.1": "Classification of solids", "16.3": "Hooke's law", "16.6": "Superconductor",
 "17.1": "Semiconductors", "17.2": "PN junction", "17.4": "Rectification", "17.5": "Transistor",
 "18.3": "Special theory of relativity", "18.6": "Photon theory", "18.7": "Photoelectric effect", "18.12": "Pair production",
 "19.1": "Atomic spectra", "19.2": "Bohr's atomic model", "19.4": "Ionization energy", "19.6": "Laser",
 "20.1": "Composition of the nucleus / mass-energy", "20.3": "Radioactivity", "20.4": "Half-life",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Physics Grade 12 (National Curriculum 2006 edition, currently prescribed), Balochistan Textbook Board (BTBB), Quetta",
          "Physics Grade 12, Balochistan Textbook Board (BTBB), Quetta", long_marks=8)
