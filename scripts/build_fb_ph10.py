"""Build the Federal Board (FBISE) Physics 10 (SSC-II) bank and topics from scripts/drafts/fb_ph10.py.
Units are the 12 content areas of the FBISE model paper ToS (AF 2025, NCP 2022-23); topics are the AF sub-areas.
Kinds: obj (MCQ, 1 mark), srq (3 marks), erq (5 marks)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
sys.path.insert(0, os.path.dirname(__file__))
import fb_ph10 as d
from fb12_build import build

UNITS = {1: "Heat Capacity and Heat Transfer", 2: "Thermal Expansion and Change of State", 3: "Waves", 4: "Sound", 5: "Optics",
         6: "Electrostatics", 7: "Current Electricity", 8: "Electric Circuits", 9: "Electronics", 10: "Electromagnetism",
         11: "Electromagnetic Waves", 12: "Nuclear Physics"}
LETTER = {1: "C", 2: "C", 3: "D", 4: "D", 5: "D", 6: "E", 7: "E", 8: "E", 9: "E", 10: "E", 11: "E", 12: "F"}
SLO = {"C-01": "Specific heat capacity and calorimetry", "C-02": "Conduction, convection and radiation",
       "C-03": "Thermal expansion and kinetic theory of matter", "C-04": "Change of state, latent heat and evaporation",
       "D-01": "Wave properties and the wave equation", "D-02": "Sound: echo, ultrasound and characteristics",
       "D-03": "Reflection, refraction, lenses and total internal reflection",
       "E-01": "Electric charge, induction and electric field", "E-02": "Current, Ohm's law, resistance, power and energy",
       "E-03": "Series and parallel circuits and household electricity", "E-04": "Diodes, logic gates, analogue and digital electronics",
       "E-05": "Motor effect, induction, generators and transformers", "E-06": "Electromagnetic spectrum",
       "F-01": "Isotopes, radioactivity, half-life and nuclear energy"}

if __name__ == "__main__":
    build(d, "P", "physics", UNITS, LETTER, SLO,
          "FBISE Assessment Framework and Model Question Paper, Physics SSC-II (NCP 2022-23, 2025)",
          "Physics 10 (FBISE SSC-II, NCP 2022-23), units = model paper content areas", "P", cls=10)
