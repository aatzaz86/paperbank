# -*- coding: utf-8 -*-
"""Build Balochistan (BTBB) Physics 11 (Grade XI) bank, topics and (empty) Urdu from scripts/drafts/bq_phys11.py.
English-only Inter bank. 11 units of the BTBB "A Textbook of Physics Grade 11" (Based on National Curriculum
2022-23). Numericals verified by scripts/check_bq_phys11.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_phys11 as d
from build_inter import build

KEY, PRE = "balochistan-11-physics", "BQ11PH"
UNITS = {1: "Measurements", 2: "Vectors and Scalar Quantities", 3: "Mechanics", 4: "Rotational Motion",
         5: "Physics of Solids", 6: "Fluid Dynamics", 7: "Thermodynamics", 8: "Waves",
         9: "Electrostatics and Electricity", 10: "Electromagnetism", 11: "Modern Physics"}
SECS = {
 "1.1": "Physical quantities and units", "1.2": "Dimensions", "1.3": "Significant figures", "1.4": "Precision, accuracy and errors",
 "2.1": "Scalars and vectors", "2.2": "Addition of vectors", "2.3": "Product of vectors",
 "3.1": "Momentum", "3.2": "Work and energy", "3.3": "Power", "3.4": "Projectile motion", "3.5": "Impulse and collisions",
 "4.1": "Angular motion", "4.2": "Torque and moment of inertia", "4.3": "Circular motion", "4.4": "Gravitation and orbital motion",
 "5.1": "Stress and strain", "5.2": "Elastic moduli",
 "6.1": "Fluids and viscosity", "6.2": "Bernoulli's principle",
 "7.1": "Internal energy and ideal gas", "7.2": "First law of thermodynamics", "7.3": "Temperature and second law", "7.4": "Heat engines and the Carnot cycle",
 "8.1": "Types of waves", "8.2": "Wave equation and resonance", "8.3": "Doppler effect, interference and polarisation",
 "9.1": "Electrostatics", "9.2": "Current electricity and Ohm's law",
 "10.1": "Magnetic effects of current", "10.2": "Electromagnetic induction",
 "11.1": "Quantum theory", "11.2": "Photoelectric effect", "11.3": "Special relativity",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Physics Grade 11 (Based on National Curriculum 2022-23), Balochistan Textbook Board (BTBB), Quetta",
          "Physics Grade 11, Balochistan Textbook Board (BTBB), Quetta", long_marks=6)
