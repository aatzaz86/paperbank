"""Topics of the Class 9 Biology book (PCTB new curriculum, 2025-26 English medium), with ALP 2026-27 removals marked.
Page = printed page number (same as the PDF page). 'R' sections are removed parts of a section that is otherwise kept."""
import json
X = "removed"
T = {
 1: [("1.1","Biology and its branches",6),("1.2","Relation of biology with other sciences",8,X),("1.3","Careers in biology",10,X),
     ("1.4","Quranic instructions to reveal the study of life",12),("1.5","Science as a collaborative field",13,X),("1.6","Scientific method",14),
     ("1.7","Theory and law (principle)",16),("1.8","Malaria: an example of the biological method",17,X)],
 2: [("2.1","Biodiversity",26),("2.2","Classification (aims and basis)",26),("2.2R","Advantages of classification",27,X),("2.3","Taxonomic ranks",27),
     ("2.4","History of classification",29,X),("2.5","Domains of living organisms",31),("2.6","Kingdoms of domain Eukarya",33),
     ("2.7","Status of viruses in classification",34),("2.8","Binomial nomenclature",36)],
 3: [("3.1","Cell and cell theory",42),("3.2","Structure of the cell (cell wall, membrane, organelles)",42),("3.3","Structural advantages of plant and animal cells",53,X),
     ("3.4","Cell specialization",54),("3.4R","Division of labour within and across cells",56,X),("3.5","Stem cells",57)],
 4: [("4.1","Cell cycle (interphase and division)",63),("4.2","Mitosis",65),("4.3","Meiosis",69),("4.4","Comparison between meiosis and mitosis",73,X)],
 5: [("5.1","Levels of organization",79),("5.1R","Emergent properties",81,X),("5.2","Organs and organ systems in plants",82),
     ("5.3","Organs and organ systems in humans",85),("5.4","Homeostasis",87),("5.4R","Role of organ systems in homeostasis",89,X)],
 6: [("6.1","Biomolecules and their importance",93),("6.2","Carbohydrates",95),("6.3","Proteins",98),("6.4","Lipids",99),
     ("6.5","Nucleic acids (DNA and RNA)",101),("6.6","The working of DNA and RNA",104)],
 7: [("7.1","Metabolism",109),("7.2","Enzymes and their characteristics",110),("7.3","Mechanism of enzyme action",112),
     ("7.4","Factors affecting enzyme activity",113),("7.5","Enzyme inhibition",115)],
 8: [("8.1","ATP: the cell's energy currency",120),("8.2","Photosynthesis",121),("8.3","Cellular respiration",124),
     ("8.3R","Use of respiratory energy in the body",128,X)],
 9: [("9.1","Nutrition in plants",134),("9.1R","Roles of nitrogen and magnesium",135,X),("9.2","Transport in plants",136),("9.3","Transpiration",138),
     ("9.4","Transport of water and salts",140),("9.5","Translocation of food",141),("9.6","Gaseous exchange in plants",142),
     ("9.7","Excretion in plants",144),("9.8","Osmotic adjustments in plants",146)],
 10: [("10.1","Types of asexual reproduction",151),("10.2","Artificial propagation",156),("10.3","Sexual reproduction in plants",158)],
}
out = {"book": "Biology 9 (PCTB new curriculum; 2025-26 English medium edition)",
       "note": "Chapter 11 (Biostatistics) and the glossary are removed for 2027. 'R' topics are removed parts of a section.",
       "chapters": {str(c): [{"sec": t[0], "label": t[0].rstrip("R"), "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-9-biology.json", "w"), indent=1)
print(sum(len(v) for v in T.values()), "topics,", sum(1 for v in T.values() for t in v if len(t) > 3), "removed")
