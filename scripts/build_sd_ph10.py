"""Build the Sindh boards Physics 10 bank, topics and Urdu text (units 10-20, ZUEB Grade X Physics exam syllabus 2025)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
from build_sd_ph9 import build
import sd_ph10_a as a, sd_ph10_b as b

UNITS = {10: "General Wave Properties", 11: "Sound", 12: "Electromagnetic Spectrum", 13: "Geometrical Optics", 14: "Electrostatics",
         15: "Current Electricity", 16: "Electromagnetism", 17: "Introductory Electronics", 18: "Information and Communication Technology",
         19: "Atomic Structure", 20: "Nuclear Structure"}
SECS = {"10.1": "Waves and nature of waves", "10.2": "Properties of waves", "10.3": "Simple harmonic motion", "10.4": "Simple pendulum", "10.5": "Damped oscillation",
        "11.1": "Sound waves", "11.2": "Speed of sound", "11.4": "Noise pollution", "11.5": "Ultrasound",
        "12.1": "Dispersion of light", "12.2": "Characteristics of electromagnetic waves", "12.3": "Uses of electromagnetic waves",
        "13.1": "Reflection of light", "13.2": "Spherical mirror equation", "13.3": "Refraction of light", "13.4": "Total internal reflection",
        "13.6": "Lens equation", "13.8": "Compound microscope", "13.10": "Defects in vision",
        "14.1": "Electric charge", "14.2": "Electrostatic induction", "14.3": "Electroscope", "14.4": "Coulomb's law", "14.5": "Electric field and intensity",
        "14.7": "Applications of electrostatics", "14.8": "Capacitors and capacitance",
        "15.1": "Electric current", "15.3": "Ohm's law", "15.4": "Resistance", "15.5": "Series and parallel combinations", "15.7": "Electrical power and Joule's law",
        "15.9": "Measuring instruments", "15.10": "Alternating current", "15.11": "Safety measures",
        "16.1": "Magnetic effect of current", "16.2": "Force on a current-carrying conductor", "16.4": "D.C. motor", "16.5": "Electromagnetic induction",
        "16.6": "A.C. generator", "16.7": "Mutual induction", "16.8": "Transformer",
        "17.2": "Thermionic emission", "17.4": "Deflection of electrons", "17.6": "Cathode ray oscilloscope", "17.7": "Analogue and digital electronics", "17.8": "Logic gates",
        "18.1": "Components of ICT", "18.3": "Communication technology", "18.4": "Storing information", "18.5": "Handling information",
        "19.1": "Atom and atomic nucleus", "19.2": "Protons and neutrons", "19.4": "Isotopes",
        "20.1": "Natural radioactivity", "20.2": "Natural transmutations", "20.3": "Background radiation", "20.4": "Half-life", "20.5": "Radioisotopes",
        "20.6": "Fission and fusion", "20.7": "Hazards and safety measures"}

if __name__ == "__main__":
    build([a, b], UNITS, SECS, "sindh-10-physics", "SP10", "Sindh Textbook Board Physics X (Sindh revised curriculum); units as in the ZUEB Grade X syllabus 2025",
          "Physics X, Sindh Textbook Board")
