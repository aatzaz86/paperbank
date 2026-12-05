"""Build the Federal Board (FBISE) Physics 11 (HSSC-I) bank and topics from scripts/drafts/fb_ph11.py.
Units are the content areas of the FBISE Assessment Framework (NCP 2022-23). Kinds: obj (1), srq (3), erq (6)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts")); sys.path.insert(0, os.path.dirname(__file__))
import fb_ph11 as d
from fb12_build import build

UNITS = {1: "Measurements", 2: "Vectors and Equilibrium", 3: "Translatory Motion and Momentum", 4: "Rotational and Circular Motion",
         5: "Deformation of Solids", 6: "Work, Energy and Power", 7: "Fluid Dynamics", 8: "Heat and Thermodynamics", 9: "Waves",
         10: "Electrostatics", 11: "Current Electricity", 12: "Magnetism and Electromagnetic Induction", 13: "Special Relativity", 14: "Particle Physics"}
LETTER = {1: "A", **{u: "B" for u in range(2, 8)}, 8: "C", 9: "D", 10: "E", 11: "E", 12: "E", 13: "F", 14: "F"}
SLO = {
    "A-02": "SI base and derived units", "A-03": "Dimensions and dimensional analysis", "A-04": "Precision and accuracy", "A-05": "Uncertainties",
    "B-01": "Vector components and addition", "B-02": "Scalar and vector products", "B-04": "Displacement, velocity and acceleration",
    "B-05": "Projectile motion", "B-06": "Range and height of a projectile", "B-08": "Angular displacement and acceleration",
    "B-12": "Elastic and inelastic collisions", "B-13": "Momentum and impulse", "B-14": "Centripetal force", "B-15": "Circular motion",
    "B-16": "Rotational kinetic energy", "B-19": "Moment of inertia and torque", "B-20": "Conservation of angular momentum",
    "B-22": "Crystalline and amorphous solids", "B-24": "Stress, strain and Young's modulus", "B-25": "Young's modulus calculations",
    "B-26": "Stress-strain curve", "B-29": "Work-energy theorem and conservation of energy", "B-30": "Conservative forces",
    "B-31": "Conservative and non-conservative forces", "B-32": "Power", "B-35": "Types of fluid flow and ideal fluids",
    "B-37": "Viscosity and Stokes' law", "B-38": "Equation of continuity", "B-40": "Bernoulli's principle", "B-42": "Torricelli's theorem",
    "C-01": "Temperature scales and absolute zero", "C-02": "Gas laws and ideal gas equation", "C-08": "First law of thermodynamics", "C-10": "Isothermal and adiabatic processes",
    "C-12": "Second law of thermodynamics", "C-16": "Carnot engine", "C-20": "Entropy",
    "D-06": "Polarisation", "D-08": "Superposition and interference", "D-11": "Stationary waves", "D-12": "Stationary waves on strings", "D-14": "Doppler effect", "D-16": "Beats",
    "E-01": "Coulomb's law", "E-02": "Electric field and potential gradient", "E-04": "Electric field lines", "E-05": "Units of electric field", "E-07": "Electric field inside conductors",
    "E-11": "Electric potential difference", "E-12": "Resistivity", "E-13": "Resistance and resistivity", "E-14": "LDRs and thermistors", "E-17": "Series and parallel resistors", "E-18": "Electric power",
    "E-20": "Kirchhoff's rules", "E-23": "Potentiometer and Wheatstone bridge", "E-30": "Force on a current-carrying conductor",
    "E-32": "Motion of charges in a magnetic field", "E-33": "Cyclotron and charged particles", "E-35": "Magnetic field of a solenoid", "E-38": "Magnetic flux",
    "E-41": "Faraday's and Lenz's laws", "E-43": "Applications of electromagnetic induction",
    "F-02": "Frames of reference", "F-03": "Postulates of special relativity", "F-04": "Special theory of relativity",
    "F-05": "Time dilation, length contraction and mass variation", "F-08": "Mass-energy equivalence and applications", "F-11": "Hadrons and leptons", "F-12": "Quarks",
    "F-13": "The quark family", "F-14": "Baryon and lepton numbers", "F-15": "Antiparticles", "F-16": "Lepton number", "F-17": "Force carriers",
}

if __name__ == "__main__":
    build(d, "P", "physics", UNITS, LETTER, SLO,
          "FBISE Assessment Framework and Model Question Paper, Physics HSSC-I (NCP 2022-23); National Book Foundation Physics 11",
          "Physics 11 (FBISE HSSC-I, NCP 2022-23), topics = Assessment Framework content areas", "P", cls=11)
