"""Topics of the Class 10 Biology book (PCTB new curriculum, 2025-26 English medium), with ALP 2026-27 removals
(PECTAA notification 1266) marked. Page = printed page number. 'R' sections are removed parts of a section that is
otherwise kept. Removed exercise items (MCQs, short and long questions) are left out of the bank too."""
import json
X = "removed"
T = {
 1: [("1.1","Nutrition and its importance",2,X),("1.2","Human digestive system",3),("1.3","Disorders of the digestive system",9,X)],
 2: [("2.1","Human respiratory system",13),("2.2","Mechanism of breathing",16),("2.3","Respiratory disorders and smoking",17,X)],
 3: [("3.1","Blood and its components",25),("3.2","Human heart",28),("3.3","Blood vessels",30),("3.4","Arterial and venous systems",32),
     ("3.5","Cardiovascular disorders and smoking",33,X)],
 4: [("4.1","Human urinary system (kidney and nephron)",39),("4.2","Functioning of the kidney and osmoregulation",41),
     ("4.3","Kidney disorders (stones, failure, dialysis)",43,X)],
 5: [("5.0","Coordinated action (background information)",49,X),("5.1","Neurons, synapse and neurotransmitters",49),
     ("5.2","Divisions of the nervous system and reflex action",52),("5.3","Endocrine system",57),("5.3R","Blood glucose concentration table",60,X)],
 6: [("6.1","Formation of gametes and fertilization",64),("6.2","Role of hormones in sexual development",67,X),
     ("6.3","Reproductive systems",68),("6.4","Sexually transmitted diseases (AIDS)",69)],
 7: [("7.1","Structure of chromosomes",74,X),("7.2","DNA, RNA, genes and alleles",75),("7.3","Mendel's laws of inheritance",77)],
 8: [("8.1","Introduction of biotechnology (yeast and bacteria)",87,X),("8.2","Genetic engineering",88),
     ("8.3","Applications of biotechnology",91),("8.4","Potential risks of biotechnology",93,X)],
 9: [("9.1","Disease and its types (incl. allergies)",97),("9.2","Pathogens",100,X),("9.3","Immunity and blood clotting",101)],
 10: [("10.1","Darwin's observations",107,X),("10.2","Theory of evolution by natural selection",108),("10.3","Species and speciation",110,X),
      ("10.4","Sources of variation",111),("10.5","Evidences of evolution",112)],
}
out = {"book": "Biology 10 (PCTB new curriculum; 2025-26 English medium edition)",
       "note": "Inquisitive questions of every chapter are removed for 2027. 'R' topics are removed parts of a section.",
       "chapters": {str(c): [{"sec": t[0], "label": t[0].rstrip("R"), "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-10-biology.json", "w"), indent=1)
print(sum(len(v) for v in T.values()), "topics,", sum(1 for v in T.values() for t in v if len(t) > 3), "removed")
