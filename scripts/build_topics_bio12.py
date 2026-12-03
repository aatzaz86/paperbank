"""Topics of the Class 12 Biology book (PECTAA 2026, English medium), chapters 13-25, with ALP 2026-27 (Notification 1258)
removals marked. Page = printed page number (same as PDF page)."""
import json
X = "removed"
T = {
 13: [("13.1","Homeostasis",1),("13.1.1","Basic mechanism of homeostasis",1,X),("13.1.2","Feedback mechanisms",2),("13.2","Osmoregulation",4),("13.2.1","Osmoregulators and osmoconformers",4),
      ("13.2.2","Problems and methods of osmoregulation",4),("13.2.3","Nature of excretory products in relation to habitat",6,X),("13.3","Thermoregulation",7),("13.3.1","Ectotherms and endotherms (source of heat)",7),
      ("13.3.2","Poikilotherms and homeotherms",8),("13.3.3","Thermoregulation in humans",8)],
 14: [("14.1","Human urinary system",12),("14.1.1","Structure of kidney and nephron",13),("14.1.2","Blood supply of the kidney",15),("14.1.3","Functioning of kidney (urine formation)",16),
      ("14.2","Regulation of urine concentration",17),("14.2.1","Counter-current mechanism",17),("14.3","Disorders of urinary tract",18,X)],
 15: [("15.1","Nervous coordination",26),("15.1.1","Basic elements of nervous coordination",26),("15.2","Neurons",27),("15.2.1","Structure of neuron",27),("15.2.2","Types of neurons",28),("15.2.3","Reflex arc",29),
      ("15.3","Nerve impulse",30),("15.3.1","Generation and transmission of nerve impulse",30),("15.3.2","Velocities of nerve impulse",32),("15.4","Synapse",33),
      ("15.4.1","Mechanism of synaptic transmission",33),("15.4.2","Types of neurotransmitters",34),("15.5","Organization of human nervous system",36),
      ("15.5.1","Central nervous system: brain and spinal cord",36),("15.5.2","Peripheral nervous system: cranial and spinal nerves",40),("15.5.3","Divisions of the PNS",42),
      ("15.6","Receptors in human body",43,X),("15.7","Effects of drugs on nervous coordination",46,X),("15.8","Disorders of nervous system",49,X),("15.9","Diagnostic tests for nervous disorders",51,X)],
 16: [("16.1","Hormones: the chemical messengers",57),("16.1.1","Chemical nature of hormones",57,X),("16.2","Endocrine system of man",59),("16.2.1","Neurosecretory role of hypothalamus",60),
      ("16.2.2","Pituitary gland",61),("16.2.3","Thyroid gland",63),("16.2.4","Parathyroid glands",64),("16.2.5","Pancreas",64),("16.2.6","Adrenal glands",66),("16.2.7","Gonads",67),
      ("16.2.8","Other endocrine glands/tissues",68,X),("16.3","Feedback mechanism in endocrine system",69,X)],
 17: [("17.1","Reproductive systems",73),("17.1.1","Male reproductive system",73),("17.1.2","Female reproductive system",77),("17.1.3","The menstrual cycle",79)],
 18: [("18.1","Law of segregation",84),("18.2","Law of independent assortment",86),("18.2.1","Limitations to the law of independent assortment",88,X),
      ("18.2.2","Inheritance and mathematical probabilities",89,X),("18.3","Dominance relations",90),("18.3.1","Incomplete dominance",90),("18.3.2","Co-dominance",91),("18.3.3","Multiple alleles",92),
      ("18.4","Blood group systems",92),("18.4.1","ABO blood group system",92),("18.4.2","Rh blood group system",94),("18.4.3","Erythroblastosis foetalis",95),
      ("18.5","Polygenic inheritance and epistasis",96,X),("18.6","Gene linkage",100),("18.6.2","Crossing over",102),("18.7","Sex determination",103),("18.8","Sex linkage",105),
      ("18.8.1","Sex-linked traits in humans",106),("18.8.2","Sex-linked disorders in humans",108),("18.8.3","Sex-limited and sex-influenced traits",110,X)],
 19: [("19.1","Structure of chromosome",116),("19.1.1","Morphology of chromosomes",116),("19.1.2","Chemical composition and organization of chromosome",117),("19.1.3","Genes and alleles",118),
      ("19.2","DNA as the hereditary material",119),("19.2.1","Griffith's experiment",120),("19.2.2","Hershey-Chase experiments",121),("19.3","DNA replication",123),
      ("19.3.2","Meselson-Stahl experiment",124),("19.3.3","Mechanism of DNA replication",126),("19.4","Gene expression and genetic code",130),("19.4.2","Characteristics of genetic code",132),
      ("19.5","Transcription",133),("19.6","Translation",136),("19.7","Regulating gene expression",140,X),("19.8","Mutations",142),("19.8.1","Point mutations",143),("19.8.2","Chromosomal mutations",146)],
 20: [("20.1","Genetic engineering",155),("20.2","Recombinant DNA technology",155),("20.2.1","Tools of recombinant DNA technology",156),("20.2.2","Steps of recombinant DNA technology",157),
      ("20.3","Polymerase chain reaction",160),("20.3.1","Steps of PCR",160),("20.4","Genetically modified organisms",162,X),("20.5","Human insulin in bacteria",165)],
 21: [("21.1","First line of defence",170),("21.1.1","Defence by skin",170),("21.1.2","Defence by digestive and respiratory tracts",171),("21.2","Second line of defence",172),
      ("21.2.1","Germ-killer cells of blood",172),("21.2.2","Protective proteins",173),("21.2.3","Inflammatory response",174),("21.2.4","Temperature response",175),
      ("21.3","Third line of defence",175),("21.3.1","Components of the immune system",176),("21.3.2","Cell-mediated and antibody-mediated immunity",177,X),("21.3.3","Disorders of immune system",182)],
 22: [("22.1","Biostatistics (whole chapter)",186,X)],
 23: [("23.1","Drug discovery and development",208),("23.1.1","Stages of drug discovery",208),("23.1.2","Drug development process",209),("23.2","Classes of antibiotics",209),
      ("23.2.1","Penicillin",210),("23.2.2","Tetracycline",211),("23.2.3","Fluoroquinolones",211),("23.2.4","Sulfonamides",211),("23.3","Antiviral and antiretroviral drugs",212),
      ("23.4","Monoclonal antibodies",212,X)],
 24: [("24.1","The concept of evolution",215),("24.2","Darwinism",216),("24.2.1","Natural selection",217),("24.2.2","Neo-Darwinism and Hardy-Weinberg theorem",218),
      ("24.3","Evidences of evolution",219,X),("24.4","Evolution from prokaryotes to eukaryotes",222),("24.5","Lamarckism",223),("24.5.1","Drawbacks of Lamarckism",224)],
 25: [("25.1","Levels of ecological organization",228,X),("25.2","Biogeochemical cycles",230),("25.2.1","Water cycle",230),("25.2.2","Nitrogen cycle",232),("25.3","Flow of energy",234),
      ("25.3.1","Trophic levels",234),("25.3.2","Loss of energy between trophic levels",234),("25.4","Characteristics of population",235,X),("25.5","Greenhouse effect and climate change",238),
      ("25.6","Important ecosystems of Pakistan",241,X)],
}
out = {"book": "Biology 12 (PECTAA 2026, English medium)",
       "note": "Topics marked removed are excluded by the ALP 2026-27 notification (1258); chapter 22 is wholly excluded; listed exercise questions and all inquisitive questions are excluded too.",
       "chapters": {str(c): [{"sec": t[0], "label": t[0], "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-12-biology.json", "w"), indent=1, ensure_ascii=False)
print(sum(len(v) for v in T.values()), "topics")
