# -*- coding: utf-8 -*-
"""Class 11 Biology (Punjab) - the book's END-OF-CHAPTER EXERCISE, chapters 7-9. See biology11_exercise_helpers.py.
Exercise pages (printed): chapter 7 p. 175-176 (PDF 178-179), chapter 8 p. 200-201 (PDF 203-204), chapter 9 p. 213-214
(PDF 216-217). Chapter 7 is deleted whole by the ALP; its items are added anyway (rem is automatic) on chapter 7's own topics.
Nothing left out: every printed item of the three exercises is here (ch 7: 5 MCQ, 6 short, 3 long, 4 inquisitive;
ch 8: 12 MCQ, 10 short, 5 long, 6 inquisitive; ch 9: 10 MCQ, 15 short, 6 long, 5 inquisitive).
Misprints fixed: MCQ 8.7 option "Xerophhytes" -> "Xerophytes"; MCQ 9.4 "Why does the enzyme activity drops" -> "drop";
Short 7.2 "How corona virus enters" -> "How does the coronavirus enter"; Short 7.5 "What is GenBank. Describe" -> "What is GenBank?
Describe"; Inquisitive 8.3 "schlerenchyma" -> "sclerenchyma"; Long 8.5 "what role does phytochrome plays" -> "play".
Short 9.11 is printed "What is role of the role of the pyloric sphincter in digestion?" (listed as a duplicate of the bank
question "What is the role of the pyloric sphincter in digestion?").
Topics: MCQ 8.8 (water potential) and MCQ 8.5 (perforated wall) are live items, so they sit on the live topics 8.8 and 8.5
instead of the removed 8.4 (water potential) and 8.3 (support).
Duplicates (X): ch 8 short 4-10 and long 1-4; ch 9 short 1-15 and long 1-6. Short 8.5 "What are halophytes?" is matched to the
bank's "What are halophytes? Give an example." (same question; the bank only asks for the example that any answer gives).
Long 9.2 "Describe the structure and function of the stomach in digestion." is in the bank twice with this exact text (one long
(a) and one long (b)), so export_bank.py marks both copies as Long 9.2.
Not listed as duplicates on purpose: Long 8.5 (the bank has two narrower photoperiodism questions, one without the plant types and
one without phytochrome); Inquisitive 8.5 (pressure flow) is close to the bank's pressure-flow long questions, but every
Inquisitive item is excluded by the ALP and a DUP mark would carry rem onto a live bank question, so it is added as its own item."""
exec(open("scripts/drafts/biology11_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 7: Structural and Computational Biology (exercise p. 175-176) - deleted whole by the ALP
 M(7, 1, 175, "7.1", "Generally, the function of a protein depends on its:",
   ["One-dimensional structure", "Two-dimensional structure", "Three-dimensional structure", "Four-dimensional structure"], 2,
   "A protein works through the 3-D shape of its folded chain, e.g. the shape of an enzyme's active site."),
 M(7, 2, 175, "7.1", "The protein domains are:",
   ["Functional and structural units within protein", "Secondary structural elements", "Linear sequences of amino acids",
    "Specific regions for post-translational modification"], 0,
   "A domain is a part of a protein that folds on its own and does a particular job."),
 M(7, 3, 175, "7.2", "The first step in x-ray crystallography experiment is:",
   ["Compute an electron density", "Build a model of your molecule", "Measure a diffraction pattern", "Grow a crystal"], 3,
   "The pure protein must first be grown as a crystal; only then can X-rays be diffracted, the density computed and a model built."),
 M(7, 4, 175, "7.3", "What is primary role of computational biology?",
   ["Using computer algorithms to analyze data", "Identifying genetic mutations", "Studying protein functions", "Analyzing the expression patterns"], 0,
   "Computational biology uses computer programs and algorithms to store and analyse biological data; the others are uses of it."),
 M(7, 5, 175, "7.4", "Which computational approach is used to predict protein structure based on amino acid sequence?",
   ["Multiple sequence alignment", "Homology modelling", "Clustering analysis", "BLAST searches"], 1,
   "Homology modelling builds a 3-D model of a protein from a similar protein whose structure is already known.", "medium"),
 S(7, 1, 175, "7.1", "Define domains of the protein.",
   "A protein domain is a distinct part of a polypeptide chain that folds into a stable 3-D structure on its own and performs a "
   "particular function, e.g. a DNA-binding domain or an ATP-binding domain. One protein may have one or several domains."),
 S(7, 2, 175, "7.1", "How does the coronavirus enter the host cells?",
   "The spike (S) protein on the coronavirus envelope binds to the ACE2 receptor on the host cell membrane. The spike is then cut by "
   "host proteases, the viral envelope fuses with the cell membrane (or the virus is taken in by endocytosis) and the RNA genome "
   "is released into the cytoplasm.", "medium"),
 S(7, 3, 175, "7.3", "Define genomics.",
   "Genomics is the study of the whole genome of an organism: the sequencing, mapping, structure, function and evolution of all "
   "its genes and DNA, usually with the help of computers."),
 S(7, 4, 175, "7.3", "Differentiate between genomics and proteomics.",
   "Genomics studies the complete set of genes (genome, DNA) of an organism, which is nearly the same in all its cells. Proteomics "
   "studies the complete set of proteins (proteome) made by a cell or organism, their structures, functions and interactions; "
   "the proteome changes with cell type, time and conditions."),
 S(7, 5, 175, "7.3", "What is GenBank? Describe it briefly.",
   "GenBank is a public database of all published DNA and RNA sequences, kept by the NCBI (USA). It shares data daily with the "
   "European (ENA) and Japanese (DDBJ) databases; each sequence gets an accession number and notes on its source, and it can be "
   "searched with tools such as BLAST."),
 S(7, 6, 175, "7.3", "Write a short note on protein data bank.",
   "The Protein Data Bank (PDB) is a free worldwide database of 3-D structures of proteins, nucleic acids and their complexes, "
   "found by X-ray crystallography, NMR and cryo-electron microscopy. Each entry has a four-character PDB ID with atomic coordinates "
   "that can be viewed as 3-D models; it is used in research and drug design."),
 L(7, 1, 175, "7.1", "Describe the applications of structural biology.",
   "Structural biology finds the 3-D structures of biomolecules (by X-ray crystallography, NMR, cryo-EM) and relates structure to function.\n"
   "1. Understanding function: the shape of active sites, binding sites and domains explains how enzymes, receptors and antibodies work.\n"
   "2. Drug design: drugs are designed to fit the target protein, e.g. HIV protease inhibitors; structure-based drug design saves time and cost.\n"
   "3. Disease: it shows how mutations change protein shape (e.g. sickle cell haemoglobin, misfolded proteins in Alzheimer's disease).\n"
   "4. Viruses and vaccines: structures of viral proteins such as the coronavirus spike protein help to design vaccines and antiviral drugs.\n"
   "5. Protein engineering and biotechnology: enzymes are modified for industry; evolution is studied by comparing structures."),
 L(7, 2, 175, "7.2", "Write a note on principle and working of x-ray crystallography.",
   "Principle: X-rays have a wavelength (about 0.1 nm) close to the distance between atoms. When a beam falls on a crystal, the "
   "electrons of the regularly arranged atoms scatter (diffract) it; the scattered rays reinforce in some directions and give a "
   "pattern of spots. The positions and intensities of the spots depend on the arrangement of atoms.\n"
   "Working: (1) The pure protein is crystallised. (2) The crystal is mounted and exposed to a narrow X-ray beam while being rotated. "
   "(3) A detector records the diffraction pattern. (4) Computers use the pattern (with the phase problem solved) to calculate an "
   "electron-density map. (5) The amino acid chain is fitted into the map to build an atomic model, which is refined and deposited in the PDB.\n"
   "Use: structures of DNA (Franklin's photographs), myoglobin, haemoglobin and many enzymes were found this way."),
 L(7, 3, 175, "7.3", "Briefly describe key databases of computational biology.",
   "Biological databases store data in computers so that it can be searched and analysed.\n"
   "1. Nucleotide sequence databases: GenBank (NCBI, USA), ENA (Europe) and DDBJ (Japan) hold DNA/RNA sequences and exchange data daily.\n"
   "2. Protein sequence database: UniProt (Swiss-Prot and TrEMBL) has protein sequences with notes on function.\n"
   "3. Structure database: PDB (Protein Data Bank) holds 3-D structures of proteins and nucleic acids.\n"
   "4. Others: PubMed (research articles), KEGG (metabolic pathways), Pfam (protein families and domains), OMIM (human genetic diseases).\n"
   "Tools such as BLAST search these databases to find similar sequences."),
 I(7, 1, 176, "7.1", "Consider there is a pandemic of a new unknown disease, and the causative agent is a virus. You also know that virus belongs to X family. How structural biology can be helpful in preventing the disease?",
   "Structural biology can quickly find the 3-D structures of the new virus's key proteins (surface spike protein, protease, "
   "polymerase) by X-ray crystallography or cryo-EM, or model them from known structures of viruses of family X. The structure of "
   "the surface protein bound to its host receptor shows which part must be blocked, so vaccines and neutralising antibodies can be "
   "designed against it. The shapes of viral enzymes allow design or screening of drugs that fit their active sites, and known "
   "drugs for related viruses can be tested. This was done for the coronavirus spike protein in COVID-19."),
 I(7, 2, 176, "7.3", "Suppose you find an unknown protein and determine amino acid sequence by Edman degradation/mass spectrometry. How you can exploit the computational biology to predict the structure and function of the protein.",
   "The sequence is searched against protein databases (UniProt, GenBank) with BLAST to find similar (homologous) proteins of known "
   "function; high similarity suggests a similar function. Pfam/domain searches find known domains and motifs (e.g. binding sites). "
   "If a homologue with a known structure is in the PDB, homology modelling builds a 3-D model; otherwise threading or AI tools "
   "such as AlphaFold predict the fold. The model shows the likely active site and binding partners, which can then be tested in the lab."),
 I(7, 3, 176, "7.4", "Homology models of macromolecules differ from experimentally determined structures of the macromolecules. Please comment.",
   "A homology model is a prediction: it is built by computer from the known structure of a similar protein (template), assuming "
   "that similar sequences fold alike. Its accuracy depends on how similar the sequences are; loops, side chains and regions with "
   "no match in the template are often wrong. An experimental structure (X-ray crystallography, NMR, cryo-EM) is measured from the "
   "real molecule, so it shows the actual atomic positions, though it too has limits (crystal packing, resolution). So models are "
   "useful guides, but experimental structures are the standard against which models are checked."),
 I(7, 4, 176, "7.1", "Draw a flow chart to describe the steps involved in drug development till its prescription.",
   "Flow chart (in words): Identify the disease and target (protein) → Determine target structure (structural biology) → Discover/design "
   "lead compounds (screening, computer-aided drug design) → Optimise the lead → Preclinical testing (cells and animals: safety, "
   "dose, toxicity) → Clinical trials Phase I (few healthy volunteers: safety) → Phase II (patients: effectiveness, dose) → Phase III "
   "(large trials: comparison with existing drugs) → Approval by the drug regulatory authority → Manufacture and marketing → "
   "Prescription by doctors → Phase IV (post-marketing monitoring of side effects)."),

 # ---- Chapter 8: Plant Physiology (exercise p. 200-201)
 M(8, 1, 200, "8.5", "Process by which water evaporates from surface of leaf primarily through stomata:",
   ["Transpiration", "Guttation", "Imbibition", "Cohesion"], 0,
   "Loss of water vapour from the leaf, mostly through stomata, is transpiration."),
 M(8, 2, 200, "8.2", "Through which structure does most of transpiration occur?",
   ["Root hairs", "Phloem", "Xylem", "Stomata"], 3,
   "About 90% of transpiration takes place through stomata."),
 M(8, 3, 200, "8.5", "The TACT theory primarily explains",
   ["The movement of nutrients in the plants", "The transport of water in plants", "The absorption of minerals", "The process of photosynthesis"], 1,
   "The transpiration pull-cohesion-tension (TACT) theory explains the ascent of water in xylem."),
 M(8, 4, 200, "8.5", "Which of the following is not a function of xylem?",
   ["Transport of water", "Transport of minerals", "Transport of food", "Mechanical support"], 2,
   "Food is carried by phloem; xylem carries water and minerals and gives support."),
 M(8, 5, 200, "8.5", "Which of the following has a perforated cell wall?",
   ["Vessel", "Fibre", "Tracheid", "Sclereid"], 0,
   "Vessel elements have perforated end walls (perforation plates); tracheids have only pits.", "medium"),
 M(8, 6, 200, "8.12", "Exposure to low temperature stimulates the process of flowering in biennial or perennial plants:",
   ["Dormancy", "Photoperiodism", "Vernalization", "All of above"], 2,
   "Promotion of flowering by a cold treatment is vernalisation."),
 M(8, 7, 200, "8.8", "Plants that are adapted to survive in dry conditions:",
   ["Xerophytes", "Hydrophytes", "Mesophytes", "Halophytes"], 0,
   "Xerophytes live in dry habitats such as deserts."),
 M(8, 8, 200, "8.8", "When sugar content in a cell increases the concentration of solute increases, what happens to the water potential?",
   ["Raises", "Drops", "Unchanged", "None of these"], 1,
   "More solute makes the solute potential more negative, so the water potential falls.", "medium"),
 M(8, 9, 200, "8.6", "In higher plant, transport of food materials occurs through:",
   ["Companion cells", "Sieve tubes", "Vessel elements", "Tracheids"], 1,
   "Food (sucrose) moves through the sieve tubes of phloem; companion cells only support them."),
 M(8, 10, 200, "8.7", "The plant hormone which inhibits the stem and root growth is",
   ["Auxin", "Ethylene", "Cytokinin", "Gibberellin"], 1,
   "Ethylene inhibits elongation of stems and roots; the other three promote growth.", "medium"),
 M(8, 11, 200, "8.8", "The leaves of some hydrophyte float on the surface of water. In such a leaf, stomata are found in:",
   ["Lower epidermis", "Upper epidermis", "Sides of leaf", "Deep depressions in leaf"], 1,
   "The lower surface of a floating leaf touches water, so stomata are on the upper epidermis (e.g. water lily)."),
 M(8, 12, 201, "8.8", "Mesophytes are adapted to survive in:",
   ["Moderate environments", "Dry conditions", "Water environments", "All of above"], 0,
   "Mesophytes grow where water supply is moderate (neither too dry nor too wet)."),
 S(8, 1, 201, "8.1", "Differentiate between macronutrients and micronutrients?",
   "Macronutrients are needed by plants in large amounts (more than about 1 mg per g of dry mass), e.g. N, P, K, Ca, Mg, S. "
   "Micronutrients are needed in very small (trace) amounts, e.g. Fe, Mn, Zn, Cu, B, Mo, Cl, Ni; they mostly act as cofactors of enzymes."),
 S(8, 2, 201, "8.4", "What is water potential?",
   "Water potential (ψ) is the potential energy of water per unit volume compared with pure water; it shows the tendency of water to "
   "move. Pure water has ψ = 0 and solutions have negative values; water moves from higher (less negative) to lower (more negative) "
   "water potential. ψ = ψs (solute potential) + ψp (pressure potential)."),
 S(8, 3, 201, "8.5", "What are the main three pathways for the movement of water between plant cells?",
   "(1) Apoplast pathway: through cell walls and intercellular spaces, without crossing membranes. (2) Symplast pathway: from "
   "cytoplasm to cytoplasm through plasmodesmata. (3) Vacuolar (transmembrane) pathway: from vacuole to vacuole, crossing the cell "
   "membranes and tonoplasts.", "medium"),
 X("Short", 8, 4, "8.8", "Differentiate between hypertonic and hypotonic solutions."),
 X("Short", 8, 5, "8.8", "What are halophytes? Give an example."),
 X("Short", 8, 6, "8.11", "Differentiate between long-day and short-day plants."),
 X("Short", 8, 7, "8.7", "Write the phases of plant growth."),
 X("Short", 8, 8, "8.12", "Differentiate between vernalin and florigen."),
 X("Short", 8, 9, "8.10", "Differentiate between thigmotropism and geotropism."),
 X("Short", 8, 10, "8.7", "How is intercalary meristem different from apical meristem?"),
 X("Long", 8, 1, "8.8", "Describe osmoregulation in hydrophytes and halophytes."),
 X("Long", 8, 2, "8.9", "Describe the physiological adaptations of plants to extreme temperatures. How do they adjust membranes and proteins?"),
 X("Long", 8, 3, "8.7", "What is the role of meristems in the growth of plants?"),
 X("Long", 8, 4, "8.2", "Describe the mechanism of opening and closing of stomata."),
 L(8, 5, 201, "8.11", "Explain the concept of photoperiodism and its influence on plant flowering. How do short-day, long-day and day-neutral plants differ in their flowering responses, and what role does phytochrome play in this process?",
   "Photoperiodism: the response of plants (mainly flowering) to the relative lengths of day and night. Flowering is controlled by "
   "the length of the uninterrupted dark period; the stimulus is sensed by leaves, which make a flowering signal (florigen) that "
   "travels in phloem to the buds.\n"
   "Short-day plants (long-night plants): flower when the night is longer than a critical length, e.g. cocklebur, chrysanthemum, "
   "soybean, tobacco; a flash of light in the night prevents flowering.\n"
   "Long-day plants (short-night plants): flower when the night is shorter than a critical length, e.g. henbane, spinach, cabbage, wheat.\n"
   "Day-neutral plants: flowering is independent of photoperiod, e.g. cucumber, tomato, garden pea, maize.\n"
   "Role of phytochrome: a blue-green pigment in two interconvertible forms. P660 (Pr) absorbs red light and changes to P730 (Pfr); "
   "P730 absorbs far-red light or slowly changes back to P660 in the dark. P730 builds up in the day and falls at night; it inhibits "
   "flowering in short-day plants and promotes it in long-day plants, so the plant measures night length through the P730/P660 "
   "balance (together with its biological clock)."),
 I(8, 1, 201, "8.2", "Can you explain the hypothesis regarding the opening and closing of stomata?",
   "The accepted K⁺ ion (proton pump) hypothesis: in light, blue light activates H⁺-ATPase pumps in guard cell membranes, which push "
   "H⁺ out; K⁺ (with Cl⁻, and malate made inside) then enters the guard cells. Their solute potential falls, water enters by osmosis "
   "and the guard cells become turgid; because the inner wall is thicker, they bow apart and the pore opens. In darkness or water "
   "stress (ABA), K⁺ leaves, water follows, the guard cells become flaccid and the stoma closes. The older starch-sugar hypothesis "
   "said light raises pH so starch changes to sugar in guard cells, but it is not accepted now because the changes are too slow."),
 I(8, 2, 201, "8.1", "What mechanisms enable carnivorous plants to supplement their nutrient uptake despite being autotrophs?",
   "Carnivorous plants (pitcher plant, sundew, Venus flytrap, bladderwort) grow in soils poor in nitrogen, such as bogs. They still "
   "make their own food by photosynthesis, but their leaves are modified to trap insects: pitchers with slippery walls, sticky "
   "glandular hairs (sundew), snap traps triggered by touch-sensitive hairs (Venus flytrap) or suction bladders. Glands then "
   "secrete digestive enzymes (proteases, phosphatases) that break down the prey, and the leaf absorbs the nitrogen, phosphorus "
   "and other minerals released. So animal prey supplies minerals, not energy."),
 I(8, 3, 201, "8.3", "How can you say that parenchyma and sclerenchyma provide support to plants?",
   "Parenchyma cells have thin walls, but when their vacuoles are full of water they become turgid and press against each other; "
   "this turgor keeps herbaceous stems and leaves firm, which is why such plants wilt when they lose water. Sclerenchyma cells "
   "(fibres and sclereids) have thick, lignified walls and are usually dead at maturity; their rigid walls give mechanical "
   "strength to stems, leaves, seed coats and nut shells even without water. So parenchyma supports by turgidity and "
   "sclerenchyma by its hard lignified walls."),
 I(8, 4, 201, "8.7", "How do the annual rings depict climatic variability?",
   "Each year the vascular cambium forms spring (early) wood with wide, light vessels when water and warmth are plentiful, and "
   "autumn (late) wood with narrow, dark cells when growth slows; one light and one dark band make an annual ring. In a good year "
   "(enough rain, suitable temperature) the ring is wide; in drought, cold or other stress it is narrow. Fire scars or frost damage "
   "also show in rings. So counting and measuring rings (dendrochronology) gives the age of a tree and a record of past climate."),
 I(8, 5, 201, "8.6", "How does Pressure Flow Theory explain the movement of sugars through a plant?",
   "According to Münch's pressure-flow theory, sucrose made in leaves (source) is actively loaded into sieve tubes by companion "
   "cells. This lowers the water potential of the sieve tube, so water enters from nearby xylem by osmosis and a high turgor pressure "
   "builds at the source end. At the sink (roots, fruits, growing tips) sucrose is unloaded and used or stored, so water leaves and "
   "pressure falls. The pressure difference pushes the sap by mass flow through the sieve tubes from source to sink, and water "
   "returns to the xylem."),
 I(8, 6, 201, "8.11", "What strategies would you adopt to induce flowering in a plant?",
   "Control the photoperiod: give short-day plants long nights (cover them in black cloth) and give long-day plants extra light "
   "or a light break at night, as is done for chrysanthemums in greenhouses. Give a cold treatment (vernalisation) to biennials "
   "and winter cereals that need it. Use growth regulators: gibberellins can induce flowering in some long-day plants and "
   "rosette plants, and ethylene (ethephon) induces flowering in pineapple. Good nutrition and a suitable temperature also help."),

 # ---- Chapter 9: Human Digestive System (exercise p. 213-214)
 M(9, 1, 213, "9.1", "Where does chemical digestion of carbohydrates begin?",
   ["Stomach", "Oesophagus", "Small intestine", "Mouth"], 3,
   "Salivary amylase starts digesting starch in the mouth."),
 M(9, 2, 213, "9.1", "Which enzyme in saliva starts breaking down starch?",
   ["Lipase", "Amylase (Ptyalin)", "Trypsin", "Pepsin"], 1,
   "Salivary amylase (ptyalin) breaks starch into maltose."),
 M(9, 3, 213, "9.1", "What prevents food from entering the trachea during swallowing?",
   ["Epiglottis", "Oesophageal sphincter", "Uvula", "Tongue"], 0,
   "The epiglottis covers the glottis (opening of the larynx) during swallowing."),
 M(9, 4, 213, "9.1", "Why does the enzyme activity drop in the stomach when pH rises?",
   ["Acid blocks food entry", "Enzymes denature in low pH", "Enzymes need acidic pH to work", "Saliva dilutes gastric juice"], 2,
   "Pepsin works best at about pH 2; when the pH rises its activity falls.", "medium"),
 M(9, 5, 213, "9.1", "Which change would most affect protein digestion?",
   ["Blocking bile release", "Inhibiting salivary glands", "Inhibiting pepsin production", "Slowing peristalsis"], 2,
   "Pepsin is a protein-digesting enzyme; bile acts on fats and saliva on starch.", "medium"),
 M(9, 6, 213, "9.1", "Why is lipase not active in the stomach?",
   ["It is destroyed by acid", "It needs alkaline pH to work", "It is secreted by the liver", "It digests only proteins"], 1,
   "Pancreatic lipase works in the alkaline medium of the small intestine, not in the acid stomach.", "medium"),
 M(9, 7, 213, "9.1", "Which stomach secretion activates pepsin and kills bacteria?",
   ["Bile", "Hydrochloric acid (HCl)", "Sodium bicarbonate", "Mucus"], 1,
   "HCl changes pepsinogen into pepsin and kills germs in food."),
 M(9, 8, 213, "9.1", "Why is segmentation important in the small intestine?",
   ["It absorbs bile", "It breaks down enzymes", "It mixes food with digestive juices", "It pushes food to the rectum"], 2,
   "Segmentation contractions mix chyme with digestive juices and bring it into contact with the villi."),
 M(9, 9, 213, "9.1", "What is the function of villi and microvilli in the small intestine?",
   ["Produce enzymes", "Increase surface area for absorption", "Store bile", "Neutralize stomach acid"], 1,
   "Villi and microvilli greatly increase the surface area for absorption."),
 M(9, 10, 213, "9.1", "Which best explains the liver's role in digestion?",
   ["It produces insulin", "It stores undigested food", "It produces bile for fat digestion", "It secretes enzymes into the colon"], 2,
   "The liver makes bile, which emulsifies fats; insulin comes from the pancreas."),
 X("Short", 9, 1, "9.1", "What is the main function of the digestive system?"),
 X("Short", 9, 2, "9.1", "What is the mode of action of saliva in the mouth?"),
 X("Short", 9, 3, "9.1", "What is the role of the tongue in the mouth?"),
 X("Short", 9, 4, "9.1", "What role does the epiglottis play during swallowing?"),
 X("Short", 9, 5, "9.1", "What is the composition of gastric juice?"),
 X("Short", 9, 6, "9.1", "Why is HCl important in the stomach?"),
 X("Short", 9, 7, "9.1", "Differentiate between bolus and chyme."),
 X("Short", 9, 8, "9.1", "Which organ produces bile? What is its function?"),
 X("Short", 9, 9, "9.1", "Differentiate between physical and chemical digestion."),
 X("Short", 9, 10, "9.1", "What do you understand by emulsification of fats?"),
 X("Short", 9, 11, "9.1", "What is the role of the pyloric sphincter in digestion?"),
 X("Short", 9, 12, "9.1", "How do villi and microvilli help in nutrient absorption?"),
 X("Short", 9, 13, "9.1", "What are the main functions of the large intestine?"),
 X("Short", 9, 14, "9.1", "What causes jaundice?"),
 X("Short", 9, 15, "9.1", "How does stress negatively impact digestion?"),
 X("Long", 9, 1, "9.1", "Explain the process of digestion from ingestion in the mouth to egestion, including mechanical and chemical digestion."),
 X("Long", 9, 2, "9.1", "Describe the structure and function of the stomach in digestion."),
 X("Long", 9, 3, "9.1", "Compare and contrast the roles of the small intestine and large intestine in digestion."),
 X("Long", 9, 4, "9.1", "Explain the absorption of food from the small intestine."),
 X("Long", 9, 5, "9.1", "Discuss the accessory organs (liver, gall bladder and pancreas) and their contributions to digestion."),
 X("Long", 9, 6, "9.1", "Describe the hormonal and nervous regulation of gastric acid secretion."),
 I(9, 1, 214, "9.1", "Why does the small intestine need both peristalsis and segmentation?",
   "The two movements do different jobs. Peristalsis is a wave of contraction that moves chyme forward along the intestine, so "
   "food passes from duodenum to ileum and on to the large intestine. Segmentation is a rhythmic contraction of circular muscle "
   "at separate points that churns the chyme back and forth without moving it much; it mixes food with bile and pancreatic and "
   "intestinal juices and keeps bringing new chyme into contact with the villi. With only peristalsis food would pass too fast to be "
   "digested and absorbed; with only segmentation it would not move on."),
 I(9, 2, 214, "9.1", "How does the liver help digestion without using enzymes?",
   "The liver makes bile, which has no digestive enzymes. Bile salts emulsify fats, breaking large fat drops into tiny droplets, so "
   "the surface area for pancreatic lipase increases greatly. Bile salts also form micelles that carry fatty acids, monoglycerides "
   "and fat-soluble vitamins (A, D, E, K) to the intestinal lining for absorption. The bicarbonate in bile helps neutralise acid "
   "chyme, giving the alkaline pH that intestinal enzymes need. So the liver helps by physical and chemical conditions, not enzymes."),
 I(9, 3, 214, "9.1", "Why do we need bile if we already have enzymes for fat digestion?",
   "Fats do not mix with water, so in the intestine they form large globules; lipase is water-soluble and can act only on the "
   "surface of these globules, which is very small. Bile salts emulsify the fat into many tiny droplets, increasing the surface "
   "area for lipase many times, so fat digestion becomes fast and complete. Bile salts then form micelles that carry the products "
   "to the villi for absorption, and bile's bicarbonate gives the alkaline pH lipase needs. Without bile much fat passes out undigested "
   "(fatty stools) and fat-soluble vitamins are poorly absorbed."),
 I(9, 4, 214, "9.1", "How does the pancreas \"know\" when to release its enzymes?",
   "It is signalled by nerves and hormones. When acid chyme enters the duodenum, its acidity makes the duodenal wall release the "
   "hormone secretin into the blood, which makes the pancreas secrete a juice rich in bicarbonate. Partly digested proteins and fats "
   "in the chyme make the duodenum release cholecystokinin (CCK), which makes the pancreas release enzyme-rich juice (and the "
   "gallbladder release bile). The vagus nerve also stimulates pancreatic secretion during the cephalic and gastric phases, when "
   "food is seen, tasted or is in the stomach."),
 I(9, 5, 214, "9.1", "Why are pancreatic secretions alkaline, not acidic?",
   "Pancreatic juice contains sodium bicarbonate, which makes it alkaline (pH about 8). Chyme coming from the stomach is strongly "
   "acidic because of HCl; the bicarbonate neutralises this acid, protecting the duodenal lining, which has no thick mucus layer like "
   "the stomach, from acid damage and ulcers. It also stops pepsin from working further and gives the alkaline pH at which "
   "pancreatic enzymes (trypsin, amylase, lipase) and intestinal enzymes work best."),
]

globals().update(split(ITEMS))
