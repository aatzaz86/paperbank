# Chemistry 12: topic key -> (section, printed page, topic name). Shared by the drafts and scripts/build_topics_chem12.py.
# Checked against the PECTAA 2026 book (printed page = PDF page - 3). ALP 1258 page numbers run 1-3 pages off this print and
# some ALP section titles map to differently numbered book sections (ALP 20.6 = book 20.4.1-20.4.3, ALP 23.3 oxidation = book
# 23.3.2 tests, ALP 31.8 solar = solar part of book 31.8); removals were applied by content.
SECMAP = {
 17: {"props": ("17.1", 2, "Properties and trends of Group 2 elements"), "react": ("17.2", 3, "Chemical reactions of Group 2 elements (oxygen, water, acids)"),
      "thermal": ("17.4", 5, "Thermal decomposition of carbonates and nitrates"), "extr": ("17.7", 9, "Extraction of Group 2 elements: Dow process, quicklime")},
 18: {"config": ("18.1", 16, "First row transition elements and their electronic configuration"), "props": ("18.2", 16, "Properties: oxidation states, catalysis, magnetism"),
      "complex": ("18.3", 19, "Transition metal complexes, ligands, formula and geometry"), "colour": ("18.6", 23, "Colour of complexes and d-orbital splitting")},
 19: {"intro": ("19.1", 36, "Catenation and classification of organic compounds"), "fg": ("19.3", 37, "Functional groups"),
      "naming": ("19.4", 38, "Nomenclature of aliphatic organic compounds"), "reagents": ("19.7", 44, "Understanding organic reactions: bond fission, electrophiles and nucleophiles")},
 20: {"structure": ("20.1", 57, "Structure and stability of benzene"), "ese": ("20.3.1", 62, "Electrophilic aromatic substitution"),
      "directing": ("20.4", 65, "Orientation in electrophilic substitution")},
 21: {"class": ("21.1", 74, "Halogenoalkanes and their preparation"), "prep": ("21.1P", 74, "Preparation of halogenoalkanes"),
      "sn": ("21.3", 75, "Reactions: nucleophilic substitution (SN1, SN2)"), "elim": ("21.3E", 76, "Elimination reactions")},
 22: {"alc_class": ("22.1", 86, "Alcohols"), "alc_prep": ("22.3", 88, "Synthesis of alcohols"),
      "alc_react": ("22.4", 89, "Reactions of alcohols"), "phenol": ("22.6.1", 92, "Phenol: reactions of the –OH group")},
 23: {"prep": ("23.1", 99, "Preparation of aldehydes and ketones"), "nucadd": ("23.3.1", 101, "Nucleophilic addition reactions (HCN, reduction, 2,4-DNPH)"),
      "acid_prep": ("23.4", 105, "Carboxylic acids and their preparation"), "acid_react": ("23.5", 107, "Reactions of carboxylic acids and esters"),
      "acidity": ("23.6", 108, "Relative acidities of carboxylic acids")},
 24: {"class": ("24.1", 116, "Amines"), "prep": ("24.2", 117, "Preparation of amines"),
      "basicity": ("24.3.1", 119, "Basicity of amines"), "amino": ("24.6", 126, "Amino acids and peptides")},
 25: {"routes": ("25.1", 131, "Synthesis and retrosynthesis")},
 26: {"types": ("26.1", 143, "Addition and condensation polymerisation"), "uses": ("26.4", 151, "Using monomers to predict the type of polymer")},
 27: {"carbs": ("27.1", 158, "Carbohydrates"), "proteins": ("27.2", 161, "Proteins: structure-based classification"), "lipids": ("27.4", 166, "Lipids (simple, compound, derived)")},
 28: {"principle": ("28.1", 175, "Introduction: phases and Rf value"), "paper": ("28.2", 176, "Paper chromatography"), "tlc": ("28.3", 176, "Thin-layer chromatography")},
 29: {"basics": ("29.3", 187, "Spectroscopy"), "uv": ("29.4", 187, "UV/visible spectroscopy"), "ir": ("29.5", 189, "Infrared spectroscopy")},
 30: {"principle": ("30.1", 199, "Principle of proton NMR"), "tms": ("30.2", 200, "Solvents and TMS standard for NMR"),
      "shift": ("30.3", 200, "Chemical environment and chemical shift"), "split": ("30.4", 203, "Interpretation of ¹H NMR spectra and splitting")},
 31: {"alloys": ("31.1", 215, "Materials: metals, alloys and composites"), "ceramics": ("31.1.2", 217, "Ceramics"), "semi": ("31.1.5", 218, "Semiconductors"),
      "xray": ("31.3", 220, "X-ray crystallography and structure analysis"), "fuels": ("31.4", 221, "Fossil fuels, refining and petrochemicals"),
      "nuclear": ("31.8", 225, "Nuclear energy: fission and fusion")},
 32: {"ph": ("32.2", 231, "Importance of pH in stomach"), "drugs": ("32.3", 231, "Mechanism of drug action: penicillin"), "fert": ("32.5", 234, "Fertilizers"),
      "pest": ("32.6", 234, "Pesticides"), "acidrain": ("32.7", 235, "Acid rain"), "industry": ("32.10", 238, "Raw materials and chemical industries of Pakistan")},
 33: {"quality": ("33.1", 244, "Properties and quality of water"), "pollutants": ("33.3", 247, "Sources and common water pollutants"), "treat": ("33.6", 253, "Wastewater treatment")},
}
REMOVED = {
 17: [("17.5", 7, "Solubility of Group 2 sulphates and hydroxides"), ("17.6", 8, "Complex ion formation"), ("17.8", 10, "Uses of Group 2 compounds")],
 18: [("18.9", 28, "Stereoisomerism in transition metal complexes"), ("18.10", 30, "Redox reactions of transition metals")],
 19: [("19.8", 47, "Mechanisms of chemical reactions"), ("19.9", 48, "Isomerism"), ("19.10", 53, "Stereochemistry in drug development")],
 20: [("20.3", 61, "Comparison of reactivity of benzene with alkanes and alkenes"), ("20.4.1", 66, "Other reactions of benzene (combustion, side-chain oxidation, addition)")],
 21: [("21.4", 79, "Examples of reactions of halogenoalkanes"), ("21.5", 81, "Halogenoarenes")],
 22: [("22.2", 87, "Acidity of alcohols and phenols"), ("22.6.2", 93, "Reactions of the aromatic ring in phenols")],
 23: [("23.3.2", 103, "Tests of aldehydes and ketones (oxidation: Tollens, Fehling; iodoform)"), ("23.8", 111, "Acyl chlorides"), ("23.9", 111, "Hydrolysis of acyl, alkyl and aryl chlorides")],
 24: [("24.3.2", 120, "Distinction between primary and secondary amines"), ("24.3.3", 121, "Reactions of phenylamine"), ("24.4", 124, "Alkanenitriles"), ("24.5", 124, "Amides")],
 25: [("25.2", 134, "Retrosynthesis and synthesis of some compounds"), ("25.3", 136, "Synthesis of pharmaceutical products"), ("25.4", 139, "AI in drug design")],
 26: [("26.2", 147, "Nylon"), ("26.3", 149, "Identifying polymer type, repeat unit and monomers"), ("26.5", 152, "Challenge of non-degradable polymers"), ("26.6", 153, "Polymers in artificial organs")],
 27: [("27.1.1", 160, "Nutritional importance of carbohydrates"), ("27.2.2", 163, "Biological functions of proteins"), ("27.3", 164, "Enzymes as biocatalysts"),
      ("27.4.4", 168, "Nutritional and biological importance of lipids"), ("27.5", 169, "Nucleic acids"), ("27.6", 171, "Minerals")],
 28: [("28.4", 178, "Gas chromatography")],
 29: [("29.1", 184, "Index of hydrogen deficiency"), ("29.2", 186, "Atomic spectrum"), ("29.6", 192, "Mass spectrometry")],
 30: [("30.7", 209, "¹³C NMR spectroscopy")],
 31: [("31.2", 218, "Toxicity and recycling in materials science"), ("31.7", 225, "Energy density and specific energy"), ("31.8S", 226, "Solar energy and photovoltaic cells")],
 32: [("32.1", 230, "Therapeutic index and therapeutic window"), ("32.3.2", 232, "Opiates and opioid receptors"), ("32.4", 233, "Challenges in treating viral infections"),
      ("32.8", 236, "Effect of climate change on crops"), ("32.9", 237, "Genetic engineering"), ("32.13", 240, "Applications of industrial chemistry"), ("32.14", 240, "Safety measures and precautions")],
 33: [("33.4", 251, "Water pollution due to human activities"), ("33.5", 252, "Effects of water pollution on the environment"), ("33.7", 255, "Protection and conservation of water resources"),
      ("33.8", 256, "Rules and regulations on water pollution and conservation")],
}

def resolve(items):
    for q in items:
        if "key" in q:
            sec, page, _ = SECMAP[q["ch"]][q.pop("key")]
            q["sec"], q["page"] = sec, page
    return items
