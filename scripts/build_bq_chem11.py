# -*- coding: utf-8 -*-
"""Build Balochistan Chemistry 11 (Grade XI) bank, topics and (empty) Urdu from scripts/drafts/bq_chem11.py.
English-only Inter bank. 16 units of the National Curriculum 2022-23 HSSC-I chemistry course that BBISE examines from
the 2026 session (as asked in the BBISE HSSC-I model paper; the new BTBB book was not found online). Long questions 6 marks."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts"))
import bq_chem11 as d
from build_inter import build

KEY, PRE = "balochistan-11-chemistry", "BQ11CH"
UNITS = {1: "Atomic Structure", 2: "Chemical Bonding", 3: "Stoichiometry", 4: "States of Matter", 5: "Oxidation and Reduction",
         6: "Chemical Energetics", 7: "Reaction Kinetics", 8: "Chemical Equilibrium", 9: "Acids and Bases",
         10: "Periodic Table and Periodicity", 11: "Chemistry of Selected Elements", 12: "Environmental Chemistry",
         13: "Fundamentals of Organic Chemistry and Hydrocarbons", 14: "Alkyl Halides and Alcohols",
         15: "Aldehydes, Ketones and Amines", 16: "Fuels and Energy"}
SECS = {
 "1.1": "Subatomic particles and atomic models", "1.2": "Quantum numbers, shells, subshells and orbitals",
 "1.3": "Electronic configuration", "1.4": "Isotopes and ionisation energy",
 "2.1": "Ionic, covalent and dative bonds", "2.2": "VSEPR and shapes of molecules", "2.3": "Hybridisation and sigma/pi bonds",
 "2.4": "Bond polarity, dipole moment and intermolecular forces",
 "3.1": "Mole and Avogadro's number", "3.2": "Empirical and molecular formulae", "3.3": "Limiting reactant and percentage yield",
 "3.4": "Molar gas volume",
 "4.1": "Gas laws and the ideal gas equation", "4.2": "Kinetic theory and real gases",
 "4.3": "Liquids, evaporation, vapour pressure and boiling point", "4.4": "Solids",
 "5.1": "Oxidation numbers", "5.2": "Redox reactions", "5.3": "Electrolysis",
 "6.1": "Exothermic and endothermic reactions", "6.2": "Enthalpy changes", "6.3": "Hess's law and Born-Haber cycle",
 "7.1": "Rate of reaction", "7.2": "Factors affecting rate and catalysis", "7.3": "Elementary reactions, order and activation energy",
 "8.1": "Reversible reactions and dynamic equilibrium", "8.2": "Equilibrium constant Kc", "8.3": "Le Chatelier's principle and industry",
 "9.1": "Arrhenius, Bronsted-Lowry and Lewis concepts", "9.2": "Strong and weak acids, pH", "9.3": "Salt hydrolysis and buffers",
 "10.1": "Blocks, groups and periods", "10.2": "Periodic trends", "10.3": "Metals, non-metals and metalloids",
 "11.1": "Halogens", "11.2": "Nitrogen, ammonia and the nitrogen cycle", "11.3": "Sulphur and its compounds",
 "12.1": "Atmosphere and its layers", "12.2": "Air pollution and acid rain", "12.3": "Ozone depletion and smog",
 "13.1": "Organic compounds, catenation and functional groups", "13.2": "Bond fission and reaction intermediates",
 "13.3": "Alkanes, alkenes and alkynes",
 "14.1": "Alkyl halides", "14.2": "Alcohols: classes and preparation", "14.3": "Reactions of alcohols",
 "15.1": "Aldehydes and ketones", "15.2": "Tests for carbonyl compounds", "15.3": "Amines",
 "16.1": "Petroleum and fractional distillation", "16.2": "Cracking", "16.3": "Renewable energy",
}

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    build([d], UNITS, SECS, KEY, PRE,
          "Chemistry Grade 11 (National Curriculum 2022-23 course, BBISE HSSC-I from the 2026 session); topics as asked in the BBISE HSSC-I model paper (the new BTBB book could not be found online)",
          "Chemistry 11, Balochistan (National Curriculum 2022-23 topics, from the BBISE model paper)", long_marks=6)
