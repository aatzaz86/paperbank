# -*- coding: utf-8 -*-
"""Build Balochistan (BTBB) Physics 9 bank, topics and Urdu from scripts/drafts/bq_ph9.py.
Bilingual (English + Urdu) chapter engine, so the app offers English / Urdu / Both. Units 1-11 of the
BTBB Physics 9 book (National Curriculum 2022-23); units 12-13 (Particle Theory, Magnetism) pending a
complete PDF. Numericals verified by scripts/check_bq_ph9.py. Uses the shared bilingual builder."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_ph9 as d
from build_sd_ph9 import build

KEY, PRE = "balochistan-9-physics", "BQ9PH"
UNITS = {1: "Introduction", 2: "Physical Quantities", 3: "Kinematics", 4: "Dynamics and Forces",
         5: "Momentum", 6: "Turning Effect of Forces", 7: "Centripetal Force", 8: "Work, Energy and Power",
         9: "Pressure", 10: "Deformation of Solids", 11: "Density", 12: "Particle Theory of Matter", 13: "Magnetism"}
SECS = {
 "1.1": "What is Science?", "1.2": "Introduction to Physics", "1.3": "Importance of Physics", "1.4": "Who is a Physicist?",
 "1.5": "Hypothesis, Theory and Law", "1.6": "Falsifiability of a Theory", "1.7": "Science, Technology and Engineering",
 "2.1": "Physical and non-physical quantities", "2.2": "Types of physical quantities", "2.3": "International System of Units",
 "2.4": "Prefixes", "2.5": "Scientific notation", "2.6": "Scalar and vector quantities", "2.7": "Measuring instruments",
 "2.8": "Measurement of length", "2.9": "Measurement of volume", "2.10": "Measurement of time", "2.11": "Errors and uncertainties",
 "2.12": "Significant figures",
 "3.1": "Rest and motion", "3.2": "Types of motion", "3.3": "Distance and displacement", "3.4": "Speed and velocity",
 "3.5": "Acceleration", "3.6": "Motion graphs", "3.7": "Equations of motion", "3.8": "Motion under gravity", "3.9": "Speed limit of an object",
 "4.1": "Mass and inertia", "4.2": "Force", "4.3": "Types of forces", "4.4": "Weight", "4.5": "Gravitational force",
 "4.6": "Fundamental forces of nature", "4.7": "Newton's laws of motion", "4.8": "Limitations of Newton's laws", "4.9": "States of equilibrium",
 "4.10": "Friction", "4.11": "Static, sliding and rolling friction", "4.12": "Advantages and disadvantages of friction", "4.13": "Reducing friction",
 "5.1": "Momentum", "5.2": "Law of conservation of momentum", "5.3": "Momentum and Newton's second law", "5.4": "Impulse of a force",
 "6.1": "Like and unlike forces", "6.2": "Moment of force (torque)", "6.3": "Principle of moments", "6.4": "Centre of gravity",
 "6.5": "Stability of objects", "6.6": "Motion of rotating objects",
 "7.1": "Circular motion", "7.2": "Centripetal force", "7.3": "Centrifugal force", "7.4": "Real-life examples",
 "8.1": "Work", "8.2": "Energy", "8.3": "Interconversion of energy", "8.4": "Kinetic energy", "8.5": "Potential energy",
 "8.6": "Dissipation of energy", "8.7": "Conservation of energy", "8.8": "Major sources of energy", "8.9": "Non-renewable sources",
 "8.10": "Renewable sources", "8.11": "Efficiency", "8.12": "Power",
 "9.1": "Pressure", "9.2": "Atmospheric pressure", "9.3": "Measurement of atmospheric pressure", "9.4": "Variation of pressure with altitude",
 "9.5": "Pressure in liquids", "9.6": "Manometer", "9.7": "Pascal's law", "9.8": "Applications of Pascal's law",
 "10.1": "Deformation of solids", "10.2": "Hooke's law", "10.3": "Load-extension graph", "10.4": "Applications of Hooke's law",
 "11.1": "Density", "11.2": "Density of a regular solid", "11.3": "Density of an irregular solid", "11.4": "Density of a liquid",
 "12.1": "Introduction", "12.2": "Particle theory of matter", "12.3": "Solid, liquid and gas", "12.4": "Plasma",
 "12.5": "Motion of particles and temperature", "12.6": "Temperature and heat", "12.7": "Thermometer",
 "12.8": "Scales of temperature", "12.9": "Sensitivity, range and linearity",
 "13.1": "The magnet", "13.2": "Magnetic and non-magnetic materials", "13.3": "Forces between poles", "13.4": "Induced magnetism",
 "13.5": "Temporary and permanent magnets", "13.6": "Magnetic field", "13.7": "Magnetic field lines",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Physics 9 (National Curriculum 2022-23), Balochistan Textbook Board (BTBB), Quetta",
          "Physics 9, Balochistan Textbook Board (BTBB), Quetta", long_marks=6)
