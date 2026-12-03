# Chemistry 12: topic key -> (section, printed page, topic name). Shared by the drafts and scripts/build_topics_chem12.py.
# PROVISIONAL: built from ALP 1258 (which gives the numbers and pages of the deleted sections) while the textbook
# PDF could not be fetched; check against the book and adjust here only.
SECMAP = {
 17: {"props": ("17.1", 1, "Physical properties and trends of Group 2 elements"), "react": ("17.2", 3, "Reactions of Group 2 elements, their oxides and hydroxides"),
      "thermal": ("17.4", 6, "Thermal decomposition of Group 2 nitrates and carbonates"), "extr": ("17.7", 9, "Extraction of magnesium (Dow's process)")},
 18: {"config": ("18.1", 16, "Electronic configuration of transition elements"), "props": ("18.3", 19, "General properties: oxidation states, catalysis, magnetism"),
      "complex": ("18.6", 22, "Complex compounds: ligands and coordination number"), "colour": ("18.8", 26, "Splitting of d orbitals and colour of complexes")},
 19: {"intro": ("19.1", 36, "Introduction and nature of organic compounds"), "fg": ("19.3", 38, "Classification and functional groups"),
      "naming": ("19.4", 40, "IUPAC nomenclature"), "hybrid": ("19.5", 42, "Hybridization and bonding in carbon compounds"),
      "reagents": ("19.7", 45, "Bond fission, electrophiles and nucleophiles")},
 20: {"structure": ("20.1", 56, "Structure and stability of benzene"), "ese": ("20.5", 62, "Electrophilic substitution reactions of benzene"),
      "directing": ("20.7", 67, "Directing effects of substituents")},
 21: {"class": ("21.1", 72, "Classification and nomenclature of halogenoalkanes"), "prep": ("21.2", 73, "Preparation of halogenoalkanes"),
      "sn": ("21.3", 75, "Nucleophilic substitution (SN1, SN2)"), "elim": ("21.3E", 77, "Elimination reactions")},
 22: {"alc_class": ("22.1", 84, "Alcohols: classification and nomenclature"), "alc_prep": ("22.3", 87, "Preparation of alcohols"),
      "alc_react": ("22.4", 89, "Reactions of alcohols"), "phenol": ("22.6", 91, "Phenol: preparation and reactions of the –OH group")},
 23: {"prep": ("23.2", 100, "Preparation of aldehydes and ketones"), "nucadd": ("23.4", 103, "Nucleophilic addition and reduction of carbonyl compounds"),
      "tests": ("23.5", 105, "Tests for carbonyl compounds"), "acid_prep": ("23.6", 106, "Preparation of carboxylic acids"),
      "acid_react": ("23.7", 108, "Reactions of carboxylic acids"), "acidity": ("23.7A", 109, "Acidity of substituted carboxylic acids")},
 24: {"class": ("24.1", 116, "Amines: classification and nomenclature"), "basicity": ("24.2", 117, "Basicity of amines"),
      "prep": ("24.3", 118, "Preparation of amines"), "amino": ("24.6", 124, "Amino acids and peptides")},
 25: {"routes": ("25.1", 130, "Functional group interconversion and synthetic routes")},
 26: {"types": ("26.1", 142, "Addition and condensation polymerization"), "uses": ("26.4", 148, "Properties and uses of common polymers")},
 27: {"carbs": ("27.1", 156, "Carbohydrates"), "proteins": ("27.2", 160, "Proteins and their structure"), "lipids": ("27.4", 164, "Lipids: fats and oils")},
 28: {"principle": ("28.1", 172, "Principles of chromatography and Rf value"), "paper": ("28.2", 173, "Paper chromatography"),
      "tlc": ("28.3", 174, "Thin layer chromatography"), "column": ("28.3C", 175, "Column chromatography")},
 29: {"basics": ("29.3", 185, "Electromagnetic spectrum and spectroscopy"), "uv": ("29.4", 186, "UV-visible spectroscopy"), "ir": ("29.5", 188, "Infrared spectroscopy")},
 30: {"principle": ("30.1", 198, "Principle of NMR spectroscopy"), "tms": ("30.3", 201, "TMS and solvents in ¹H NMR"),
      "shift": ("30.4", 202, "Chemical shift and integration"), "split": ("30.5", 204, "Spin–spin splitting and interpretation")},
 31: {"alloys": ("31.1", 214, "Materials: alloys and composites"), "ceramics": ("31.3", 218, "Ceramics"), "semi": ("31.4", 219, "Semiconductors"),
      "xray": ("31.5", 220, "X-ray crystallography"), "nano": ("31.6", 222, "Nanomaterials")},
 32: {"drugs": ("32.2", 229, "Antibiotics: penicillin"), "fert": ("32.5", 231, "Fertilizers"), "pest": ("32.6", 232, "Pesticides")},
 33: {"quality": ("33.2", 244, "Water quality parameters"), "pollutants": ("33.3", 246, "Chemical pollutants of water"), "treat": ("33.6", 251, "Water treatment technologies")},
}
REMOVED = {
 17: [("17.5", 7, "Solubility of Group 2 sulphates and hydroxides"), ("17.6", 8, "Complex ion formation"), ("17.8", 10, "Uses of Group 2 compounds")],
 18: [("18.9", 28, "Stereoisomerism in transition metal complexes"), ("18.10", 30, "Redox reactions of transition metals")],
 19: [("19.8", 46, "Mechanisms of chemical reactions"), ("19.9", 47, "Isomerism"), ("19.10", 52, "Stereochemistry in drug development")],
 20: [("20.3", 60, "Reactivity of benzene compared with alkanes and alkenes"), ("20.6", 65, "Other reactions of benzene")],
 21: [("21.4", 78, "Examples of reactions of halogenoalkanes"), ("21.5", 80, "Halogenoarenes")],
 22: [("22.2", 86, "Acidity of alcohols and phenols"), ("22.6.2", 92, "Reactions of the aromatic ring in phenols")],
 23: [("23.3", 102, "Oxidation of aldehydes and ketones"), ("23.8", 110, "Acyl chlorides"), ("23.9", 110, "Hydrolysis of acyl, alkyl and aryl chlorides")],
 24: [("24.3.2", 119, "Distinction between primary and secondary amines"), ("24.3.3", 119, "Reactions of phenylamine"), ("24.4", 122, "Alkanenitriles"), ("24.5", 122, "Amides")],
 25: [("25.2", 132, "Retrosynthesis and synthesis of some compounds"), ("25.3", 134, "Synthesis of pharmaceutical products"), ("25.4", 137, "AI in drug design")],
 26: [("26.2", 145, "Nylon"), ("26.3", 147, "Identifying polymer type, repeat unit and monomers"), ("26.5", 150, "Challenge of non-degradable polymers"), ("26.6", 151, "Polymers in artificial organs")],
 27: [("27.1.1", 158, "Nutritional importance of carbohydrates"), ("27.2.2", 161, "Biological functions of proteins"), ("27.3", 162, "Enzymes as biocatalysts"),
      ("27.4.4", 166, "Nutritional and biological importance of lipids"), ("27.5", 167, "Nucleic acids"), ("27.6", 169, "Minerals")],
 28: [("28.4", 176, "Gas chromatography")],
 29: [("29.1", 182, "Index of hydrogen deficiency"), ("29.2", 184, "Atomic spectrum"), ("29.6", 190, "Mass spectrometry")],
 30: [("30.7", 209, "¹³C NMR spectroscopy")],
 31: [("31.2", 216, "Toxicity and recycling in materials science"), ("31.7", 223, "Energy density and specific energy"), ("31.8", 224, "Solar energy and photovoltaic cells")],
 32: [("32.1", 228, "Therapeutic index and therapeutic window"), ("32.3.2", 230, "Opiates and opioid receptors"), ("32.4", 231, "Challenges in treating viral infections"),
      ("32.8", 234, "Effect of climate change on crops"), ("32.9", 235, "Genetic engineering"), ("32.13", 238, "Applications of industrial chemistry"), ("32.14", 238, "Safety measures and precautions")],
 33: [("33.4", 249, "Water pollution due to human activities"), ("33.5", 250, "Effects of water pollution on the environment"), ("33.7", 253, "Protection and conservation of water resources"),
      ("33.8", 254, "Rules and regulations on water pollution and conservation")],
}

def resolve(items):
    for q in items:
        if "key" in q:
            sec, page, _ = SECMAP[q["ch"]][q.pop("key")]
            q["sec"], q["page"] = sec, page
    return items
