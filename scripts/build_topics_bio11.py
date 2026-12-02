"""Topics of the Class 11 Biology book (PECTAA 1st edition 2025, English medium), with ALP 2026-27 (Notification 1239) removals marked.
Page = printed page number (PDF page - 3). Chapter 7 is wholly removed."""
import json
X = "removed"
T = {
 1: [("1.1","Three-domain system of classification",1),("1.1R","How are Archaea unique?",2,X),("1.2","Taxonomic hierarchy",5,X),
     ("1.3","Salient features of kingdoms of domain Eukarya",7),("1.4","Classification of kingdom Animalia",10),("1.5","Classification of vertebrates",19,X),
     ("1.6","Classification of viruses",25,X),("1.7","Biodiversity",27,X),("1.8","Species and speciation",29,X)],
 2: [("2.1","Structure of bacteria",33),("2.2","Endospore formation in bacteria",36),("2.3","Motility in bacteria",37,X),("2.4","Flagella",38),
     ("2.5","Bacteria: ecology and diversity",39,X),("2.6","Importance of bacteria",41,X),("2.7","Normal flora",42),("2.8","Viruses (bacteriophage and HIV)",43)],
 3: [("3.1","Cells - the basic unit of life",48,X),("3.2","Cell theory",49,X),("3.3","Microscopy",51,X),
     ("3.4","Structure of cell (wall, membrane, nucleus and organelles)",54),("3.4R","Techniques to study the plasma membrane",58,X),
     ("3.5","Prokaryotic and eukaryotic cells (comparison table removed)",75),("3.6","Cell signalling",77),("3.7","Membrane transport mechanisms",79),("3.8","Stem cells",84)],
 4: [("4.1","Biological molecules",92,X),("4.2","Types of bonds in biology",93,X),("4.3","Condensation and hydrolysis",94,X),("4.4","Importance of water",95),
     ("4.5","Carbohydrates",100),("4.6","Proteins",107),("4.7","Lipids",114),("4.8","Nucleic acids (NAD structure removed)",119),("4.9","Conjugated molecules",124)],
 5: [("5.1","Enzymes and the active site",127),("5.2","Cofactors and coenzymes",128),("5.3","Mechanism of enzyme action",129),
     ("5.4","Factors affecting the rate of enzyme action",131,X),("5.5","Enzyme inhibition",133),("5.6","Classification of enzymes",136)],
 6: [("6.1K","ATP: the energy currency of cells",141,X),("6.1","Photosynthesis (role of pigments removed)",142),("6.2","Cellular respiration (other fuels removed)",152),("6.3","Photorespiration",161,X)],
 7: [("7.1","Applications of structural biology",167,X),("7.2","X-ray crystallography",169,X),("7.3","Computational biology",170,X),("7.4","Sequence homology",173,X)],
 8: [("8.1","Nutrition in plants",177,X),("8.2","Gas exchange in plants (stomata)",180),("8.3","Support in plants",182,X),("8.4","Water potential",183,X),
     ("8.5","Transport of water in plants",184),("8.6","Translocation of food in plants",187),("8.7","Growth in plants (growth regulators removed)",189),
     ("8.8","Osmoregulation in plants",194),("8.9","Thermoregulation in plants",197),("8.10","Movements in plants",197),("8.11","Photoperiodism",198),("8.12","Vernalisation",199)],
 9: [("9.1","Anatomy and physiology of the digestive system",202),("9.1R","Storage and metabolic role of the liver",212,X)],
 10: [("10.1","Respiratory system of man and breathing (respiratory surface removed)",215),("10.2","Transport of gases",221,X),
      ("10.3","Respiratory pigments",224),("10.4","Respiratory disorders (otitis media removed)",225)],
 11: [("11.1","Structure and functioning of the heart",232),("11.2R","Blood vessels",238,X),("11.2","Circulatory pathways",242),("11.3","Blood pressure",245),
      ("11.4","Cardiovascular disorders",246,X),("11.5","Lymphatic system",250)],
 12: [("12.1","Bones, cartilage, skeleton and joints (bone development removed)",255),("12.2","Disorders of the skeletal system",266,X),("12.3","Muscles",270)],
}
out = {"book": "Biology 11 (PECTAA 1st edition 2025, English medium)",
       "note": "Topics marked removed are excluded by the ALP 2026-27 notification (1239); chapter 7 is wholly removed; some exercise questions in live topics are excluded too.",
       "chapters": {str(c): [{"sec": t[0], "label": t[0].rstrip("RK"), "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-11-biology.json", "w"), indent=1)
print(sum(len(v) for v in T.values()), "topics,", sum(1 for v in T.values() for t in v if len(t) > 3), "removed")
