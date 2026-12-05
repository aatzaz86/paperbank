"""Build the Federal Board (FBISE) Chemistry 12 (HSSC-II) bank and topics from scripts/drafts/fb_ch12.py.
Units are the content areas of the FBISE Assessment Framework (NCP 2022-23). Kinds: obj (1), srq (3), erq (6-7)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts")); sys.path.insert(0, os.path.dirname(__file__))
import fb_ch12 as d
from fb12_build import build

UNITS = {1: "Electrochemistry", 2: "Chemical Equilibrium", 3: "Acid-Base Chemistry", 4: "Group 2 Elements", 5: "Transition Elements",
         6: "Stereoisomerism", 7: "Hydrocarbons (Arenes)", 8: "Halogenoalkanes", 9: "Hydroxy Compounds",
         10: "Carbonyl Compounds and Carboxylic Acids", 11: "Nitrogen Compounds", 12: "Polymers", 13: "Biochemistry",
         14: "Analytical Techniques", 15: "Chemistry in Materials, Medicine, Agriculture and Industry"}
LETTER = {1: "B", 2: "B", 3: "B", 4: "C", 5: "C", **{u: "E" for u in range(6, 14)}, 14: "F", 15: "F"}
SLO = {
    "B-02": "Oxidation numbers and balancing redox equations", "B-03": "Electrochemical series and displacement",
    "B-08": "Electrochemical cells", "B-09": "Standard hydrogen electrode", "B-10": "Standard electrode potentials",
    "B-11": "Calculating E°cell", "B-12": "Feasibility of redox reactions", "B-13": "Predicting reactions from E° values",
    "B-14": "Nernst equation", "B-15": "The Faraday constant", "B-16": "Quantitative electrolysis", "B-17": "Products of electrolysis",
    "B-22": "Equilibrium constant Kc", "B-23": "Factors affecting Kc", "B-24": "Le Chatelier's principle", "B-25": "Solubility product",
    "B-26": "Common ion effect and catalysts", "B-27": "Partition coefficient",
    "B-30": "Brønsted-Lowry acids and bases, Ka and Kb", "B-31": "pH calculations", "B-32": "Buffer solutions", "B-33": "pH curves and indicators",
    "C-02": "Reactions of Group 2 elements and oxides", "C-03": "Reactivity trend in Group 2", "C-05": "Thermal stability of carbonates and nitrates",
    "C-06": "Solubility of sulphates and hydroxides", "C-08": "Uses of Group 2 compounds in medicine", "C-09": "Uses of Group 2 compounds in agriculture",
    "C-18": "Electronic configurations of transition elements", "C-20": "General properties of transition elements",
    "C-22": "Transition metals as catalysts", "C-25": "Ligands: monodentate, bidentate, polydentate", "C-28": "Shapes of complexes",
    "C-29": "Isomerism in complexes", "C-30": "Coordination number and complex ions", "C-32": "Ligand exchange",
    "C-33": "Splitting of d orbitals", "C-35": "Colour of complexes", "C-38": "Stability constants",
    "E-01": "Types of stereoisomerism", "E-02": "Geometrical (cis-trans) isomerism", "E-03": "Conditions for cis-trans isomerism",
    "E-04": "Chiral centres", "E-05": "Optical activity", "E-06": "Racemic mixtures", "E-07": "Chirality in drugs",
    "E-10": "Structure and stability of benzene", "E-12": "Nitration and electrophilic substitution", "E-13": "Friedel-Crafts reactions",
    "E-14": "Directing effects of substituents", "E-15": "Side-chain reactions of methylbenzene",
    "E-19": "SN1 and SN2 mechanisms", "E-20": "Primary, secondary and tertiary halogenoalkanes", "E-21": "Reactivity of C-X bonds",
    "E-22": "Substitution and elimination reactions", "E-23": "Uses of halogenoalkanes and CFCs", "E-24": "Hydrolysis of acyl, alkyl and aryl chlorides",
    "E-26": "Oxidation of alcohols", "E-28": "Triiodomethane test", "E-29": "Acidity of phenol", "E-31": "Reactions of phenol",
    "E-35": "Tests for aldehydes and ketones", "E-36": "Nucleophilic addition of HCN", "E-37": "2,4-DNPH test",
    "E-39": "Relative acidity of carboxylic acids", "E-40": "Preparation of acyl chlorides", "E-41": "Esters from acyl chlorides",
    "E-44": "Basicity of amines", "E-45": "Preparation of amines", "E-46": "Basicity of phenylamine", "E-48": "Diazotisation and azo dyes",
    "E-52": "Amides", "E-53": "Hydrolysis of amides",
    "E-58": "Addition polymerisation", "E-59": "Condensation polymerisation", "E-60": "Polyamides", "E-61": "Polyesters",
    "E-62": "Identifying monomers", "E-65": "Non-biodegradable polymers", "E-66": "Biodegradable polymers",
    "E-74": "Amino acids and zwitterions", "E-75": "Electrophoresis", "E-76": "Secondary structure of proteins", "E-77": "Protein structure",
    "E-79": "Enzyme inhibition", "E-85": "DNA and RNA", "E-86": "Hydrogen bonding in DNA",
    "F-09": "M+1 peak and number of carbon atoms", "F-10": "Isotope peaks of chlorine and bromine", "F-12": "Deducing structures from mass spectra",
    "F-15": "Infrared spectroscopy", "F-22": "Solvents and TMS in NMR", "F-23": "Proton environments in ¹H NMR",
    "F-25": "Chemical shift and splitting", "F-26": "¹³C NMR", "F-33": "Partition chromatography and Rf", "F-35": "Thin-layer chromatography",
    "F-37": "Kevlar and high-strength materials", "F-38": "Modern materials", "F-42": "Medicines and drug design",
    "F-47": "Acid rain and soil chemistry", "F-51": "Fertilisers", "F-52": "Catalysts in industry",
}

if __name__ == "__main__":
    build(d, "H", "chemistry", UNITS, LETTER, SLO,
          "FBISE Assessment Framework and Model Question Paper, Chemistry HSSC-II (NCP 2022-23); National Book Foundation Chemistry 12",
          "Chemistry 12 (FBISE HSSC-II, NCP 2022-23), topics = Assessment Framework content areas", "C")
