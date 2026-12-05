"""Federal Board Biology 12 (HSSC-II, NCP 2022-23), FBISE Assessment Framework content areas.
Units: 1 Gaseous Exchange (R), 2 Excretion and Osmoregulation (R), 3 Digestion (R), 4 Circulation (R), 5 Support and Movement (R),
6 Thermoregulation and Homeostasis (R), 7 Nervous System and Sense Receptors (G), 8 Endocrine System (G), 9 Immunity (I),
10 Biotechnology (J), 11 Biostatistics (K), 12 Structural and Computational Biology (L), 13 Pharmacological Drugs (T),
14 Climate Change (U), 15 Selected Topics (V).
MCQ: (slo, diff, q, [correct, w, w, w], why); SRQ / ERQ: (slo, diff, q, ans). Questions are original, written to the FBISE SLOs."""

U = {}

U[1] = dict(MCQ=[
("R-03", "medium", "Which muscles contract during normal inspiration?", ["Diaphragm and external intercostal muscles", "Internal intercostal muscles only", "Abdominal muscles only", "Diaphragm relaxes and internal intercostals contract"], "Thoracic volume increases."),
("R-02", "easy", "Gaseous exchange in the lungs takes place in the:", ["Alveoli", "Trachea", "Bronchi", "Larynx"], "Thin moist walls."),
("R-05", "medium", "Most oxygen is carried in the blood as:", ["Oxyhaemoglobin", "Dissolved in plasma", "Carbaminohaemoglobin", "Bicarbonate ions"], "About 97%."),
("R-07", "medium", "Most carbon dioxide is transported in the blood as:", ["Bicarbonate ions in plasma", "Dissolved CO₂", "Carbaminohaemoglobin", "Carbonic acid in red cells only"], "About 70%."),
], SRQ=[
("R-08", "easy", "List three effects of smoking on the human respiratory system.", "Tar paralyses and destroys cilia so mucus collects (smoker's cough); chronic bronchitis and emphysema (alveolar walls break down, less surface area); carbon monoxide binds haemoglobin; risk of lung cancer."),
("R-01", "medium", "Define respiratory surface. Give two features that make human lungs an efficient respiratory surface.", "A surface where gases are exchanged between the body and the environment. Very large surface area (about 300 million alveoli); thin one-cell walls; moist; rich blood supply; ventilated to keep a concentration gradient."),
("R-04", "medium", "Describe the role of the medulla oblongata in controlling the rate of breathing.", "Chemoreceptors detect a rise in CO₂ (fall in pH) in blood; the respiratory centre in the medulla sends impulses to the diaphragm and intercostal muscles to increase rate and depth of breathing; excess CO₂ is removed."),
("R-06", "medium", "What is the chloride shift?", "As HCO₃⁻ formed in red cells diffuses into plasma, Cl⁻ moves from plasma into the red cell to keep electrical neutrality."),
], ERQ=[
("R-07", "medium", "With the help of a sketch, describe how most carbon dioxide is transported in blood from the tissues to the lungs.", "CO₂ diffuses into red cells; carbonic anhydrase: CO₂ + H₂O → H₂CO₃ → H⁺ + HCO₃⁻; H⁺ buffered by haemoglobin (forms HHb, helps release O₂); HCO₃⁻ diffuses into plasma, Cl⁻ moves in (chloride shift); in the lungs the reactions reverse and CO₂ diffuses into alveoli. Also about 7% dissolved and 23% as carbaminohaemoglobin."),
("R-03", "medium", "Describe the mechanism of breathing in humans, explaining inspiration and expiration with the role of pressure changes.", "Inspiration: diaphragm contracts and flattens, external intercostals raise ribs, thoracic volume increases, pressure falls below atmospheric, air enters. Expiration: muscles relax, elastic recoil, volume decreases, pressure rises above atmospheric, air leaves; forced expiration uses internal intercostals and abdominal muscles."),
])

U[2] = dict(MCQ=[
("R-14", "medium", "A drug blocks Na⁺ reabsorption in the loop of Henle. The most likely effect is:", ["Increased urine output", "Decreased urine output", "Glucose in urine", "More concentrated urine"], "Less water reabsorbed."),
("R-12", "easy", "Ultrafiltration in the kidney takes place in the:", ["Glomerulus and Bowman's capsule", "Loop of Henle", "Collecting duct", "Ureter"], "High pressure."),
("R-16", "medium", "ADH increases the permeability of the:", ["Collecting duct to water", "Glomerulus to proteins", "Loop of Henle to glucose", "Bladder to urea"], "Water reabsorption."),
("R-10", "medium", "Marine bony fish face the problem of:", ["Losing water to the sea by osmosis", "Gaining water by osmosis", "Losing salts", "Excess urea"], "Hypertonic sea water."),
("R-19", "easy", "Kidney stones are mostly made of:", ["Calcium oxalate", "Sodium chloride", "Urea", "Glucose"], "Most common type."),
], SRQ=[
("R-21", "easy", "Name two types of urinary tract infection by site, one causative bacterium, and one method of prevention.", "Cystitis (bladder), urethritis, pyelonephritis (kidney); E. coli; drinking plenty of water, personal hygiene, not delaying urination."),
("R-11", "medium", "State the role of (a) glomerulus (b) proximal convoluted tubule (c) collecting duct in the nephron.", "(a) Ultrafiltration of blood under high pressure. (b) Selective reabsorption of glucose, amino acids, most Na⁺ and water. (c) Reabsorption of water under the control of ADH; forms concentrated urine."),
("R-10", "medium", "Give one osmoregulatory problem each for freshwater, marine and terrestrial animals.", "Freshwater: gain water and lose salts by osmosis (dilute urine, active salt uptake). Marine: lose water, gain salts (drink sea water, excrete salts). Terrestrial: water loss by evaporation (waterproof skin, concentrated urine)."),
("R-22", "medium", "When is a kidney transplant needed? Give two characteristics of a suitable donor.", "In end-stage renal failure when dialysis is no longer enough; donor tissue type (HLA) and blood group must match closely; donor should be healthy and free of infection."),
("R-15", "medium", "Explain how the loop of Henle helps produce concentrated urine.", "Descending limb permeable to water, ascending limb pumps out Na⁺ and Cl⁻; this counter-current multiplier makes the medulla hypertonic, so water leaves the collecting duct by osmosis."),
], ERQ=[])

U[3] = dict(MCQ=[
("R-28", "medium", "The enzyme mixture of the small intestine that converts dipeptides to amino acids is:", ["Erepsin", "Trypsin", "Enterokinase", "Amylase"], "Peptidases."),
("R-27", "easy", "Bile is produced by the:", ["Liver", "Gall bladder", "Pancreas", "Stomach"], "Stored in gall bladder."),
("R-26", "medium", "HCl in the stomach is secreted by:", ["Parietal (oxyntic) cells", "Chief cells", "Goblet cells", "Islets of Langerhans"], "Gastric glands."),
("R-30", "medium", "Absorption of fatty acids and glycerol mainly takes place into the:", ["Lacteals", "Hepatic vein", "Gall bladder", "Large intestine"], "Lymphatic vessels."),
], SRQ=[
("R-27", "medium", "Name the site of production, the site of storage and the site of action of bile. What is its role in digestion?", "Produced in liver, stored in gall bladder, acts in duodenum; bile salts emulsify fats (increasing surface area for lipase) and neutralise acidic chyme."),
("R-29", "medium", "Name the substrates and products of amylopsin, trypsin and enterokinase.", "Amylopsin: starch → maltose. Trypsin: proteins/polypeptides → smaller peptides. Enterokinase: trypsinogen → trypsin (activates it)."),
("R-31", "medium", "How is the small intestine adapted for absorption?", "Very long; folds, villi and microvilli give a huge surface area; thin epithelium; rich blood capillaries and lacteals in each villus."),
("R-33", "easy", "What are peptic ulcers? Give two causes.", "Open sores in the lining of stomach or duodenum; Helicobacter pylori infection, excess acid, NSAIDs (aspirin), stress and smoking."),
], ERQ=[
("R-26", "medium", "Describe the internal structure of the stomach with a labelled sketch. Relate its parts to mechanical and chemical digestion.", "Layers: mucosa with gastric pits and glands (parietal cells: HCl; chief cells: pepsinogen; mucous cells), submucosa, three muscle layers (longitudinal, circular, oblique), serosa; rugae; cardiac and pyloric sphincters. Mechanical: muscular churning mixes food into chyme. Chemical: pepsin (activated by HCl) digests proteins; HCl kills microbes."),
("R-31", "medium", "Describe the structure of a villus and explain how digested food is absorbed in the small intestine.", "Finger-like projection with microvilli, single-cell epithelium, network of blood capillaries and a central lacteal. Glucose and amino acids absorbed by diffusion and active transport into capillaries → hepatic portal vein to liver; fatty acids and glycerol form chylomicrons → lacteals → lymph."),
])

U[4] = dict(MCQ=[
("R-42", "medium", "During ventricular systole:", ["Atrioventricular valves close", "Atria contract", "Ventricles relax", "AV valves open"], "First heart sound."),
("R-44", "medium", "The pacemaker of the heart is the:", ["Sinoatrial node", "Atrioventricular node", "Bundle of His", "Purkinje fibres"], "Initiates beat."),
("R-46", "medium", "In an ECG, the QRS complex represents:", ["Ventricular depolarisation", "Atrial depolarisation", "Ventricular repolarisation", "Atrial repolarisation"], "Ventricular contraction."),
("R-38", "easy", "The double membrane sac around the heart is the:", ["Pericardium", "Pleura", "Peritoneum", "Meninges"], "With fluid."),
("R-55", "medium", "Atherosclerosis is caused by:", ["Deposition of cholesterol in artery walls", "Loss of elasticity due to calcium only", "Blood clot in a vein", "Low blood pressure"], "Plaque."),
], SRQ=[
("R-46", "medium", "State what the P wave, QRS complex and T wave of an ECG represent.", "P wave: atrial depolarisation (atrial contraction). QRS: ventricular depolarisation (ventricular contraction). T wave: ventricular repolarisation (recovery)."),
("R-38", "easy", "Define pericardium and describe its structure.", "Double-layered membranous sac enclosing the heart: outer fibrous pericardium and inner serous pericardium (parietal and visceral layers) with pericardial fluid between them to reduce friction."),
("R-48", "medium", "Differentiate between systolic and diastolic blood pressure. What is the normal value?", "Systolic: pressure when ventricles contract (about 120 mm Hg). Diastolic: pressure when ventricles relax (about 80 mm Hg). Normal 120/80 mm Hg."),
("R-53", "medium", "What is the role of the lymphatic system?", "Returns tissue fluid to the blood; absorbs fats from lacteals; lymph nodes filter and contain lymphocytes for defence."),
], ERQ=[
("R-44", "medium", "(a) Define a pacemaker and give two uses of an artificial pacemaker. (b) Explain the roles of the SA node, AV node, bundle of His and Purkinje fibres in the heartbeat.", "(a) The SA node that starts each beat; artificial pacemaker for heart block and slow/irregular rhythm (bradycardia). (b) SA node fires impulses that spread over atria (contraction); AV node delays (~0.1 s) so atria empty; bundle of His carries impulse down the septum; Purkinje fibres spread it through ventricle walls from apex upward so ventricles contract together."),
("R-42", "medium", "Describe the cardiac cycle, including the events of atrial systole, ventricular systole and diastole and the heart sounds.", "Atrial systole: atria contract, blood into ventricles (0.1 s). Ventricular systole: AV valves close (lub), ventricles contract, semilunar valves open, blood into aorta and pulmonary artery (0.3 s). Diastole: semilunar valves close (dub), heart fills (0.4 s). One cycle ≈ 0.8 s."),
])

U[5] = dict(MCQ=[
("R-68", "medium", "During muscle relaxation:", ["Z-lines move apart", "The I band shortens", "The H zone disappears", "The sarcomere shortens"], "Filaments slide back."),
("R-67", "medium", "Tropomyosin is a:", ["Thin thread-like protein wound around actin", "Globular protein forming heads", "Calcium storing organelle", "Component of myosin heads"], "Covers binding sites."),
("R-69", "medium", "Ca²⁺ ions for muscle contraction are released from the:", ["Sarcoplasmic reticulum", "Mitochondria", "Nucleus", "T-tubule fluid"], "Calcium store."),
("R-63", "easy", "The joint between the humerus and the ulna at the elbow is a:", ["Hinge joint", "Ball and socket joint", "Pivot joint", "Gliding joint"], "One plane."),
("R-65", "easy", "Inflammation of joints is called:", ["Arthritis", "Osteoporosis", "Sciatica", "Spondylosis"], "Joint disorder."),
], SRQ=[
("R-68", "medium", "During muscle contraction, describe the changes in the I band, A band, H zone and sarcomere length.", "I band shortens; A band stays the same; H zone shortens or disappears; sarcomere shortens (Z-lines move closer) as actin slides over myosin."),
("R-69", "medium", "From where and how is Ca²⁺ released in a muscle cell? What is its role?", "From the sarcoplasmic reticulum when an action potential travels along T-tubules; Ca²⁺ binds troponin, which moves tropomyosin away from actin's binding sites so myosin heads can form cross bridges."),
("R-64", "medium", "Name the components of an intervertebral disc and two causes of disc slip.", "Outer fibrous ring (annulus fibrosus) and inner gel-like nucleus pulposus. Causes: lifting heavy weights with a bent back, ageing (disc dehydration), sudden twisting, injury."),
("R-66", "medium", "Distinguish between osteoporosis and arthritis.", "Osteoporosis: loss of bone density, bones brittle (low calcium, oestrogen loss). Arthritis: inflammation of joints causing pain and stiffness (osteoarthritis, rheumatoid arthritis)."),
("R-70", "medium", "What is muscle fatigue and tetany?", "Fatigue: decline in contraction due to lactic acid build-up and ATP shortage. Tetany: sustained involuntary contraction due to low blood Ca²⁺."),
], ERQ=[
("R-62", "medium", "Describe the steps of repair of a bone fracture with diagrams.", "1 Haematoma forms from broken vessels; 2 fibrocartilaginous (soft) callus formed by fibroblasts and chondroblasts; 3 bony callus as osteoblasts lay spongy bone; 4 remodelling by osteoclasts and osteoblasts restores shape (weeks to months). Labelled diagrams of each stage."),
("R-67", "hard", "Describe the ultrastructure of a skeletal muscle fibre and explain the sliding filament theory of contraction.", "Fibre has sarcolemma, sarcoplasm, myofibrils with sarcomeres between Z-lines; thick myosin and thin actin (with troponin, tropomyosin); A band, I band, H zone. Contraction: Ca²⁺ released, binding sites exposed, myosin heads attach (cross bridges), power stroke pulls actin, ATP detaches heads; repeated cycles shorten sarcomere."),
])

U[6] = dict(MCQ=[
("R-77", "medium", "When the outside temperature is higher than body temperature, the body mainly:", ["Sweats and dilates skin blood vessels", "Shivers", "Constricts skin vessels", "Raises its metabolic rate"], "Heat loss."),
("R-74", "easy", "Animals whose body temperature changes with the environment are:", ["Ectotherms", "Endotherms", "Homeotherms", "Heterotherms only"], "Poikilotherms."),
("R-80", "medium", "The thermostat of the human body is the:", ["Hypothalamus", "Cerebellum", "Thyroid gland", "Medulla"], "Temperature centre."),
], SRQ=[
("R-78", "medium", "Name two strategies used by mammals to gain or conserve heat in cold conditions.", "Shivering (muscle heat); vasoconstriction of skin vessels; hair erection (insulating air layer); increased metabolic rate via thyroxine; brown fat (non-shivering thermogenesis)."),
("R-83", "medium", "What is fever? How is it useful?", "A raised body temperature reset by pyrogens acting on the hypothalamus; inhibits growth of microbes and speeds up immune responses."),
("R-75", "medium", "Explain negative feedback with an example of homeostasis.", "A change triggers responses that reverse it: e.g. high blood glucose → insulin → glucose taken up by cells → level falls back to normal."),
], ERQ=[])

U[7] = dict(MCQ=[
("G-06", "medium", "ATP is used to maintain the resting membrane potential when:", ["Na⁺ is pumped out of the neuron", "Na⁺ enters the neuron", "K⁺ diffuses out", "Cl⁻ enters"], "Sodium-potassium pump."),
("G-09", "medium", "Saltatory conduction occurs in:", ["Myelinated neurons", "Non-myelinated neurons", "Muscle fibres", "Synaptic clefts"], "Node to node."),
("G-12", "easy", "The neurotransmitter at the neuromuscular junction is:", ["Acetylcholine", "Insulin", "Adrenaline only", "Thyroxine"], "ACh."),
("G-20", "medium", "Parkinson's disease is linked to deficiency of:", ["Dopamine", "Insulin", "Acetylcholinesterase", "Serotonin only"], "Basal ganglia."),
("G-16", "easy", "Pacinian corpuscles in the skin detect:", ["Deep pressure", "Light touch", "Heat", "Pain"], "Mechanoreceptors."),
], SRQ=[
("G-11", "medium", "Why do neurons have synaptic gaps? Explain how an impulse crosses a synapse.", "Gaps allow one-way transmission, integration and control of impulses. Impulse arrives, Ca²⁺ enters, vesicles release neurotransmitter by exocytosis, it diffuses across and binds receptors on postsynaptic membrane, opening Na⁺ channels; enzyme then breaks it down."),
("G-06", "medium", "Name the transporter protein that moves Na⁺ and K⁺ in a resting neuron and state the direction of each ion.", "Sodium-potassium pump (Na⁺/K⁺ ATPase); 3 Na⁺ pumped out, 2 K⁺ pumped in per ATP."),
("G-16", "easy", "Name three sensory receptors in the skin and state their roles.", "Meissner's corpuscles: light touch; Pacinian corpuscles: deep pressure; free nerve endings: pain and temperature; Ruffini endings: warmth/stretch."),
("G-22", "medium", "What is the effect of drugs such as nicotine and narcotics on the nervous system?", "Nicotine mimics acetylcholine, stimulating and then causing dependence; narcotics (opiates) bind endorphin receptors, reducing pain but causing addiction and depression of breathing."),
("G-08", "medium", "Describe the events of an action potential.", "Stimulus opens Na⁺ channels; Na⁺ rushes in, depolarisation to about +40 mV; Na⁺ channels close, K⁺ channels open, K⁺ leaves (repolarisation), slight hyperpolarisation; pump restores resting potential (−70 mV)."),
], ERQ=[])

U[8] = dict(MCQ=[
("G-30", "medium", "The anterior pituitary hormone that stimulates the thyroid gland is:", ["TSH", "ACTH", "STH", "MSH"], "Thyroid stimulating hormone."),
("G-33", "easy", "Insulin is secreted by the:", ["β cells of the islets of Langerhans", "α cells", "Adrenal cortex", "Thyroid"], "Lowers blood glucose."),
("G-29", "medium", "Deficiency of growth hormone in childhood causes:", ["Dwarfism", "Gigantism", "Acromegaly", "Goitre"], "STH."),
("G-35", "medium", "The 'fight or flight' hormone is:", ["Adrenaline", "Insulin", "Thyroxine", "Oxytocin"], "Adrenal medulla."),
], SRQ=[
("G-30", "medium", "Name two pituitary gonadotrophins and one function of each.", "FSH: development of follicles in ovary and sperm production in testes. LH: ovulation and corpus luteum formation; stimulates testosterone secretion."),
("G-36", "medium", "Differentiate between nervous and hormonal coordination (three points).", "Nervous: electrical impulses, very fast, short-lived, localised. Hormonal: chemicals in blood, slower, longer-lasting, widespread effects."),
("G-33", "medium", "Explain how blood glucose is regulated by insulin and glucagon.", "High glucose: β cells release insulin, cells take up glucose, liver converts it to glycogen. Low glucose: α cells release glucagon, liver breaks glycogen to glucose."),
], ERQ=[
("G-31", "medium", "Name the hormones of the thyroid gland, state their functions, and describe the problems caused by abnormal secretion at different stages of life.", "Thyroxine (T4), triiodothyronine (T3): raise metabolic rate, growth and development; calcitonin: lowers blood Ca²⁺. Hyposecretion: cretinism in infants (stunted, mental retardation), myxoedema in adults; goitre with iodine deficiency. Hypersecretion: Graves' disease (exophthalmic goitre), high metabolism, weight loss."),
("G-29", "medium", "Describe the hormones of the anterior and posterior pituitary and the role of the hypothalamus in controlling them.", "Anterior: STH (growth), TSH, ACTH, FSH, LH, prolactin. Posterior: ADH (water reabsorption) and oxytocin (uterine contraction, milk ejection), made in hypothalamus and stored. Hypothalamus releases releasing/inhibiting hormones to the anterior lobe through portal vessels; negative feedback."),
])

U[9] = dict(MCQ=[
("I-12", "medium", "Injection of ready-made antibodies against hepatitis B gives:", ["Artificially acquired passive immunity", "Artificially acquired active immunity", "Naturally acquired active immunity", "Naturally acquired passive immunity"], "No memory cells."),
("I-08", "easy", "Antibodies are produced by:", ["Plasma cells", "T helper cells", "Macrophages", "Red blood cells"], "From B cells."),
("I-15", "medium", "Interferons are produced by cells infected with:", ["Viruses", "Bacteria only", "Fungi only", "Parasites"], "Antiviral."),
("I-20", "medium", "An exaggerated immune response to a harmless antigen is:", ["Allergy", "Autoimmunity", "Immunodeficiency", "Vaccination"], "Hypersensitivity."),
], SRQ=[
("I-15", "medium", "Define interferons and explain how they inhibit viral infection.", "Proteins released by virus-infected cells; bind neighbouring cells and induce antiviral proteins that block viral replication (protein synthesis); also activate natural killer cells."),
("I-05", "medium", "How would a reduced number of macrophages affect the second line of defence and specific immunity?", "Less phagocytosis of pathogens during inflammation (second line weakened); fewer antigens presented to T helper cells, so specific (B and T cell) responses are slower and weaker."),
("I-21", "medium", "What is autoimmunity? Give two examples.", "Immune system attacks the body's own tissues; rheumatoid arthritis, type 1 diabetes, multiple sclerosis, myasthenia gravis."),
("I-03", "easy", "How does the skin act as a first line of defence?", "Tough keratinised barrier; acidic sebum and sweat; lysozyme; normal skin flora compete with pathogens."),
], ERQ=[
("I-09", "medium", "(a) Describe the role of B cells in antibody-mediated immunity. (b) Describe the structure of an antibody and its modes of action.", "(a) B cell with matching receptor binds antigen, activated by helper T cell, clonal selection and proliferation into plasma cells (secrete antibodies) and memory cells (secondary response). (b) Y-shaped: two heavy and two light chains joined by disulphide bonds, constant and variable regions, two antigen-binding sites. Action: neutralisation, agglutination, opsonisation for phagocytosis, complement activation."),
("I-07", "medium", "Describe the inflammatory response and the role of fever and phagocytes in non-specific defence.", "Damaged cells and mast cells release histamine; vessels dilate and become leaky (redness, heat, swelling); neutrophils and macrophages move in and engulf microbes; pus forms. Fever: pyrogens reset hypothalamus, high temperature inhibits microbes and speeds repair."),
])

U[10] = dict(MCQ=[
("J-02", "medium", "Which sequence is palindromic (reads the same on both strands 5′→3′)?", ["GATC", "GGTT", "CGAT", "TTCC"], "Complement CTAG reversed is GATC."),
("J-03", "medium", "Which tool is INCORRECTLY paired with its use?", ["DNA ligase: production of sticky ends", "Restriction endonuclease: cutting DNA", "Reverse transcriptase: making cDNA", "PCR: amplifying DNA"], "Ligase joins fragments."),
("J-04", "medium", "The enzyme used in PCR is:", ["Taq polymerase", "DNA ligase", "Restriction enzyme", "Reverse transcriptase"], "Heat stable."),
("J-05", "easy", "Human insulin is made commercially by inserting its gene into:", ["E. coli", "Influenza virus", "Red blood cells", "Yeast mitochondria only"], "Recombinant bacteria."),
], SRQ=[
("J-05", "medium", "Name one plasmid vector used for the human insulin gene and give two essential properties of a plasmid vector.", "pBR322 (or pUC). Properties: origin of replication; restriction sites for inserting genes; marker genes (antibiotic resistance) to identify transformed cells; small size."),
("J-06", "medium", "Give two benefits and one concern of genetically modified crops.", "Benefits: pest resistance (Bt cotton), higher yield, herbicide tolerance, better nutrition (golden rice). Concern: spread of genes to wild plants, effects on biodiversity, allergenicity."),
("J-02", "medium", "What are restriction enzymes? Explain sticky ends.", "Bacterial enzymes that cut DNA at specific palindromic sequences; staggered cuts leave short single-stranded overhangs (sticky ends) that pair with complementary ends."),
], ERQ=[
("J-04", "medium", "In a forensic case only a tiny sample of DNA is found at a crime scene. Explain how it is amplified in vitro by PCR, with the steps and a labelled diagram.", "Mix DNA, primers, free nucleotides, Taq polymerase and buffer. Denaturation at ~94 °C separates strands; annealing at ~55 °C primers bind; extension at ~72 °C Taq builds new strands. Each cycle doubles DNA (n cycles → 2ⁿ copies); ~30 cycles give over a billion copies for DNA fingerprinting."),
("J-03", "medium", "Describe the steps of making recombinant DNA to produce human insulin in bacteria.", "Isolate insulin mRNA and make cDNA with reverse transcriptase; cut plasmid and gene with the same restriction enzyme; join with DNA ligase; introduce into E. coli (transformation); select with marker genes; culture in fermenters; extract and purify insulin."),
])

U[11] = dict(MCQ=[
("K-02", "easy", "The sum of values divided by the number of values is the:", ["Mean", "Median", "Mode", "Range"], "Average."),
("K-02", "easy", "The middle value of an ordered data set is the:", ["Median", "Mean", "Mode", "Range"], "Definition."),
("K-04", "medium", "Error bars on a graph show:", ["Variability or uncertainty in the data", "The mean only", "The independent variable", "The sample size only"], "SD or SE."),
], SRQ=[
("K-02", "medium", "Define range and percentile, with one example each.", "Range: highest − lowest value (heights 150-180 cm, range 30 cm). Percentile: value below which a given percentage of data lies (90th percentile: 90% score below it)."),
("K-03", "medium", "Find the mean, median and mode of the pulse rates 72, 75, 72, 80, 76.", "Mean = 375/5 = 75; ordered 72, 72, 75, 76, 80: median 75; mode 72."),
("K-06", "medium", "Why are controls and replicates important in an experiment?", "Control shows the effect is due to the independent variable only; replicates reduce the effect of random errors and allow mean and reliability to be calculated."),
], ERQ=[])

U[12] = dict(MCQ=[
("L-04", "medium", "Similarity of three-dimensional structure between molecules from different organisms is called:", ["Structural homology", "Convergence", "Mutation", "Denaturation"], "Common ancestry."),
("L-05", "easy", "A biological database that stores protein structures is the:", ["Protein Data Bank (PDB)", "GenBank only", "PubMed", "A spreadsheet"], "3-D coordinates."),
("L-01", "medium", "Structural biology mainly studies the:", ["Three-dimensional shape of biological molecules", "Behaviour of animals", "Classification of plants", "Ecosystems"], "Structure-function."),
], SRQ=[
("L-04", "medium", "What is the term for similar 3-D structures of molecules from different organisms? What conclusion can be drawn?", "Structural homology; the organisms share a common ancestor and the molecules probably have similar functions."),
("L-06", "medium", "Give three uses of computational biology.", "Sequence alignment and gene finding; predicting protein structure; drug design by docking; building evolutionary trees; modelling epidemics."),
("L-05", "easy", "Name two biological databases and the data each stores.", "GenBank: nucleotide sequences; UniProt: protein sequences and functions; PDB: 3-D structures of proteins and nucleic acids."),
], ERQ=[])

U[13] = dict(MCQ=[
("T-05", "medium", "Antiretroviral drugs differ from general antivirals because they:", ["Specifically target retroviruses such as HIV", "Only treat bacteria", "Cure all viral infections", "Work only against influenza"], "Reverse transcriptase etc."),
("T-04", "medium", "Penicillin kills bacteria by:", ["Inhibiting cell wall synthesis", "Blocking DNA replication in humans", "Dissolving cell membranes of all cells", "Stopping photosynthesis"], "Peptidoglycan."),
("T-05", "medium", "Monoclonal antibodies are produced by:", ["Hybridoma cells", "Red blood cells", "Bacteria only", "Platelets"], "B cell + myeloma."),
], SRQ=[
("T-05", "medium", "List three applications of monoclonal antibodies.", "Pregnancy test kits; targeted cancer therapy (e.g. trastuzumab); diagnosis of infections; blood typing; preventing transplant rejection."),
("T-01", "medium", "Write three steps of drug discovery.", "Identify target (receptor/enzyme); screen or design lead compounds; preclinical testing on cells and animals; clinical trials (phases I-III); approval and monitoring."),
("T-04", "medium", "What is antibiotic resistance and how can it be reduced?", "Bacteria survive antibiotics due to mutations and selection; reduced by completing courses, not using antibiotics for viral infections, limiting use in livestock, developing new drugs."),
], ERQ=[])

U[14] = dict(MCQ=[
("U-02", "medium", "Which oceanic regions are most at risk of acidification?", ["Arctic and Southern Oceans", "Equatorial Pacific", "Subtropical gyres", "Red Sea"], "Cold water absorbs more CO₂."),
("U-01", "easy", "The main gas responsible for the enhanced greenhouse effect is:", ["Carbon dioxide", "Oxygen", "Nitrogen", "Argon"], "Fossil fuels."),
("U-03", "medium", "Coral bleaching is mainly caused by:", ["Rise in sea water temperature", "Fall in salinity only", "Increase in oxygen", "Overfishing only"], "Algae expelled."),
], SRQ=[
("U-01", "medium", "Name three natural factors that cause climate change and describe the effect of one.", "Volcanic eruptions (ash and SO₂ reflect sunlight, cooling), changes in solar output, Earth's orbital changes (Milankovitch cycles), ocean currents (El Niño)."),
("U-02", "medium", "List three ways climate change affects ocean temperature and marine life.", "Surface warming and marine heatwaves; stronger stratification reduces nutrient mixing and oxygen; melting ice changes currents; leads to coral bleaching and fish migrating poleward."),
("U-03", "medium", "How does climate change affect flora?", "Earlier flowering and leafing, shifts of species to higher altitudes and latitudes, droughts and wildfires, mismatch with pollinators, loss of species."),
], ERQ=[
("U-03", "medium", "Describe the impacts of climate change on fauna.", "Habitat loss (melting Arctic ice affects polar bears); range shifts to cooler areas; changed migration and breeding times; mismatch with food supply; ocean acidification harms shellfish and corals; spread of vector-borne diseases; increased extinction risk for species with narrow tolerance."),
("U-02", "medium", "Explain ocean acidification and its effects on marine organisms and ecosystems.", "Oceans absorb CO₂: CO₂ + H₂O → H₂CO₃ → H⁺ + HCO₃⁻; pH falls and carbonate ions decrease. Corals, molluscs and plankton struggle to build CaCO₃ shells and skeletons; reefs weaken; food webs and fisheries are disrupted."),
])

U[15] = dict(MCQ=[
("V-04", "medium", "Biological computers differ from electronic ones because they:", ["Use biological components such as DNA and proteins", "Use silicon microchips", "Do not process information", "Need high voltage"], "Biomolecules."),
("V-04", "medium", "Synthetic biology involves:", ["Designing and building new biological parts and systems", "Only classifying organisms", "Studying fossils", "Weather forecasting"], "Engineering approach."),
("V-04", "easy", "The study of all the proteins of an organism is called:", ["Proteomics", "Genomics", "Ecology", "Taxonomy"], "Omics."),
], SRQ=[
("V-04", "medium", "List three applications of biological computers.", "Massively parallel calculations with DNA; detecting disease markers inside the body and releasing drugs; data storage in DNA; biosensors."),
("V-04", "medium", "Differentiate between genomics and proteomics.", "Genomics: study of the entire set of genes (DNA) of an organism. Proteomics: study of the full set of proteins, their structure, function and interactions."),
("V-04", "medium", "Give two applications of synthetic biology.", "Bacteria engineered to make drugs (artemisinin) or biofuels; biosensors detecting pollutants; designing synthetic vaccines."),
], ERQ=[])
