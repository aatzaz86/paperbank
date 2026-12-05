"""Build the Federal Board (FBISE) Chemistry 11 (HSSC-I) bank and topics from scripts/drafts/fb_ch11.py.
Units are the content areas of the FBISE Assessment Framework (NCP 2022-23). Kinds: obj / obj_s (0.5), srq (4), erq (6)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts")); sys.path.insert(0, os.path.dirname(__file__))
import fb_ch11 as d
from fb12_build import build

UNITS = {1: "Atomic Structure", 2: "Chemical Bonding", 3: "Stoichiometry", 4: "States of Matter", 5: "Electrochemistry", 6: "Energetics",
         7: "Chemical Kinetics", 8: "Chemical Equilibrium", 9: "Acids, Bases and Salts", 10: "Periodic Table and Periodicity",
         11: "Halogens, Nitrogen and Sulphur", 12: "Environmental Chemistry", 13: "Hydrocarbons", 14: "Halogenoalkanes and Hydroxy Compounds",
         15: "Carbonyl and Nitrogen Compounds", 16: "Energy Resources"}
LETTER = {**{u: "B" for u in range(1, 10)}, 10: "C", 11: "C", 12: "D", 13: "E", 14: "E", 15: "E", 16: "F"}
SLO = {
    "B-01": "Protons, neutrons and electrons", "B-03": "Shells and subshells", "B-04": "Orbitals, Hund's rule", "B-05": "Electronic configuration",
    "B-06": "Isotopes and relative atomic mass", "B-07": "Ionisation energy",
    "B-35": "VSEPR shapes", "B-36": "Bond angles", "B-37": "Hybridisation", "B-40": "Ionic, covalent and dative bonds", "B-42": "Covalent bonding",
    "B-43": "Bond polarity", "B-44": "Hydrogen bonding and intermolecular forces", "B-46": "Dipole moment and molecular polarity",
    "B-51": "The mole and limiting reagent", "B-52": "Mass and moles", "B-53": "Percentage yield", "B-55": "Empirical and molecular formulae",
    "B-58": "Molar gas volume", "B-60": "Gas laws", "B-62": "Real and ideal gases", "B-64": "Ideal gas equation", "B-65": "Liquids and vapour pressure",
    "B-66": "Solid structures", "B-70": "Oxidation and reduction", "B-72": "Oxidation numbers", "B-74": "Electrolysis",
    "B-80": "Exothermic and endothermic reactions", "B-82": "Standard enthalpy changes and electron affinity", "B-84": "Lattice energy",
    "B-85": "Born-Haber cycle", "B-86": "Hess's law", "B-105": "Rate of reaction", "B-106": "Factors affecting rate",
    "B-108": "Boltzmann distribution and temperature", "B-109": "Catalysis", "B-117": "Dynamic equilibrium", "B-118": "Features of equilibrium",
    "B-122": "Equilibrium constant", "B-124": "Kc expressions and calculations", "B-125": "Effect of temperature", "B-126": "Le Chatelier and the Haber process",
    "B-127": "Industrial equilibria", "B-129": "Salt hydrolysis", "B-130": "Bronsted-Lowry acids and bases", "B-131": "Conjugate acid-base pairs",
    "B-133": "Strong and weak acids", "B-134": "pH calculations", "B-135": "Lewis acids and bases", "B-140": "Solubility product and common ion effect",
    "C-02": "Blocks and groups of the periodic table", "C-03": "Periods and electronic configuration", "C-04": "Properties from position",
    "C-05": "Metals, non-metals and metalloids", "C-18": "Periodic trends", "C-25": "Halide ions as reducing agents", "C-26": "Tests for halide ions",
    "C-30": "Nitrogen", "C-31": "Ammonia", "C-33": "Sulphur dioxide",
    "D-02": "Acid rain", "D-03": "Controlling air pollution", "D-04": "Ozone depletion", "D-06": "Photochemical smog",
    "E-05": "IUPAC nomenclature", "E-18": "Free-radical substitution", "E-20": "Reactions of alkenes", "E-29": "Electrophilic addition and Markovnikov's rule",
    "E-30": "Classification of halogenoalkanes", "E-34": "Diols and ester hydrolysis", "E-40": "Classification of alcohols",
    "E-41": "Oxidation of alcohols", "E-42": "Triiodomethane test", "E-48": "Tests for aldehydes", "E-50": "Nitriles and their hydrolysis",
    "E-56": "Preparation of amines", "F-01": "Fractional distillation of petroleum", "F-03": "Cracking", "F-05": "Renewable and nuclear energy",
}

if __name__ == "__main__":
    build(d, "H", "chemistry", UNITS, LETTER, SLO,
          "FBISE Assessment Framework and Model Question Paper, Chemistry HSSC-I, 50% MCQs (NCP 2022-23); National Book Foundation Chemistry 11",
          "Chemistry 11 (FBISE HSSC-I, NCP 2022-23), topics = Assessment Framework content areas", "C", cls=11)
