"""Federal Board Biology 10 (SSC-II, NCP 2022-23), FBISE Assessment Framework 2025; units are the 11 chapters of the model
paper's Table of Specification: 1 Coordination, 2 Reproduction, 3 Inheritance, 4 Diseases, 5 Immunity, 6 Biotechnology,
7 Biostatistics and Data Analysis, 8 Digestive System, 9 Circulatory System, 10 Respiratory System, 11 Urinary System.
SLO keys are topic keys of this bank (letters as the AF domains G-K and R).
MCQ: (slo, diff, q, [correct, w, w, w], why); SRQ (3 marks) / ERQ (5 marks): (slo, diff, q, ans)."""

U = {}

U[1] = dict(MCQ=[
("G-01", "easy", "The part of a neuron that carries impulses away from the cell body is the:", ["Axon", "Dendrite", "Myelin sheath", "Node of Ranvier"], "Outgoing fibre."),
("G-01", "medium", "Conscious thought and intelligence are controlled by the:", ["Cerebrum", "Cerebellum", "Medulla oblongata", "Hypothalamus"], "Largest part of the brain."),
("G-01", "medium", "Balance and coordination of muscles are controlled by the:", ["Cerebellum", "Cerebrum", "Pons", "Thalamus"], "Hind brain."),
("G-01", "easy", "The gap between two neurons is called a:", ["Synapse", "Node", "Ganglion", "Nerve"], "Junction."),
("G-02", "medium", "Insulin is secreted by the:", ["Pancreas", "Thyroid", "Adrenal gland", "Pituitary"], "Islets of Langerhans."),
("G-02", "medium", "The 'master gland' of the body is the:", ["Pituitary", "Thyroid", "Pancreas", "Adrenal"], "Controls other glands."),
("G-01", "medium", "In a reflex arc, the impulse passes from the sensory neuron to the motor neuron through the:", ["Relay (inter) neuron", "Receptor", "Effector", "Brain only"], "Spinal cord."),
("G-03", "medium", "The part of the eye that controls the amount of light entering is the:", ["Iris", "Retina", "Lens", "Cornea"], "Changes pupil size."),
("G-03", "medium", "The organ of hearing in the inner ear is the:", ["Cochlea", "Pinna", "Ear drum", "Eustachian tube"], "Contains hair cells."),
], SRQ=[
("G-01", "easy", "List the components of a reflex arc.", "Receptor, sensory neuron, relay (inter) neuron in the spinal cord, motor neuron, effector (muscle or gland)."),
("G-02", "medium", "Give the hormone and its function for the thyroid, ovary and parathyroid glands.", "Thyroid: thyroxine, controls metabolic rate. Ovary: oestrogen/progesterone, female characteristics and menstrual cycle. Parathyroid: parathormone, raises blood calcium level."),
("G-01", "medium", "Identify the types of neurons and state the importance of the myelin sheath.", "Sensory, motor and relay (inter) neurons. Myelin sheath insulates the axon and speeds up the impulse, which jumps from node to node; damage slows or blocks nerve conduction."),
("G-01", "medium", "Differentiate between voluntary and involuntary (reflex) actions with examples.", "Voluntary: conscious, controlled by cerebrum, slower (writing). Involuntary/reflex: automatic, through spinal cord, fast (pulling hand from hot object, blinking)."),
("G-03", "medium", "How does the eye adjust to see near and distant objects?", "Accommodation: for near objects ciliary muscles contract, lens becomes thicker (more convex); for distant objects they relax, lens becomes thinner."),
("G-02", "medium", "Differentiate between nervous and hormonal coordination.", "Nervous: electrical impulses through neurons, fast, short-lived, specific. Hormonal: chemical messengers through blood, slow, long-lasting, widespread."),
], ERQ=[
("G-01", "medium", "Describe the structure of a neuron and explain how a nerve impulse passes across a synapse.", "Cell body with nucleus, dendrites bring impulses in, axon carries them out, myelin sheath and nodes of Ranvier. At the synapse the impulse releases neurotransmitter from vesicles; it diffuses across the gap and binds receptors on the next neuron, starting a new impulse."),
("G-01", "medium", "Describe the main parts of the human brain and their functions.", "Forebrain: cerebrum (thinking, memory, voluntary actions), thalamus, hypothalamus (temperature, hunger, controls pituitary). Midbrain: relay of visual/auditory reflexes. Hindbrain: cerebellum (balance), pons, medulla (breathing, heartbeat)."),
])

U[2] = dict(MCQ=[
("H-01", "medium", "Which is a modified form of sexual reproduction?", ["Parthenogenesis", "Fragmentation", "Budding", "Binary fission"], "Egg develops without fertilisation."),
("H-01", "easy", "The male gamete in humans is the:", ["Sperm", "Ovum", "Zygote", "Embryo"], "Male sex cell."),
("H-01", "medium", "Sperms are produced in the:", ["Seminiferous tubules of testes", "Prostate gland", "Vas deferens", "Urethra"], "Spermatogenesis."),
("H-01", "medium", "Fertilisation in humans normally takes place in the:", ["Oviduct (fallopian tube)", "Uterus", "Ovary", "Vagina"], "Site of fertilisation."),
("H-02", "medium", "Vegetative propagation in potato occurs through:", ["Stem tubers", "Roots", "Leaves", "Seeds"], "Eyes on tubers."),
("H-01", "medium", "A kinetochore helps chromosomes to:", ["Attach to spindle fibres", "Replicate DNA", "Form the nucleus", "Make proteins"], "Movement in division."),
], SRQ=[
("H-01", "medium", "What are the benefits of internal fertilisation in land animals?", "Gametes are protected from drying out; higher chance of fertilisation as sperms are placed near the egg; embryo can be protected inside the body."),
("H-01", "medium", "Draw a flow sheet to show how sperms are formed.", "Spermatogonia (2n) → mitosis → primary spermatocyte (2n) → meiosis I → secondary spermatocytes (n) → meiosis II → spermatids (n) → differentiate → sperms (n)."),
("H-02", "easy", "Name three methods of asexual reproduction with one example each.", "Binary fission (Amoeba), budding (yeast/Hydra), vegetative propagation (potato tubers) (also spore formation, fragmentation)."),
("H-01", "medium", "What would happen if a chromosome lacked a kinetochore during cell division?", "Spindle fibres could not attach, so the chromosome would not move to a pole; daughter cells would get unequal chromosome numbers (non-disjunction/aneuploidy)."),
("H-01", "medium", "Give the functions of the ovary, oviduct and uterus.", "Ovary: produces eggs and hormones. Oviduct: carries egg, site of fertilisation. Uterus: implantation and development of embryo."),
], ERQ=[
("H-01", "medium", "Describe the human female reproductive system and the menstrual cycle.", "Ovaries, oviducts, uterus, cervix, vagina. Cycle about 28 days: menstruation (days 1-5), follicle grows under FSH and oestrogen thickens lining, ovulation about day 14 (LH surge), corpus luteum makes progesterone; if no fertilisation, lining breaks down."),
])

U[3] = dict(MCQ=[
("I-01", "medium", "A cross between two heterozygous tall pea plants (Tt × Tt) gives a phenotypic ratio of:", ["3 : 1", "1 : 2 : 1", "1 : 1", "9 : 3 : 3 : 1"], "Monohybrid cross."),
("I-01", "easy", "An allele that is expressed in the heterozygote is:", ["Dominant", "Recessive", "Codominant only", "Mutant"], "Masks the other."),
("I-01", "medium", "The phenotypic ratio of a dihybrid cross of two heterozygotes is:", ["9 : 3 : 3 : 1", "3 : 1", "1 : 1 : 1 : 1", "1 : 2 : 1"], "Independent assortment."),
("I-01", "easy", "Physical appearance of an organism is its:", ["Phenotype", "Genotype", "Allele", "Locus"], "Observable traits."),
("I-01", "medium", "Mendel's law of independent assortment applies to:", ["Genes on different chromosomes", "Genes on the same chromosome close together", "Only one gene", "Mitochondrial genes"], "Separate pairs."),
("I-02", "medium", "Blood group AB is an example of:", ["Codominance", "Complete dominance", "Incomplete dominance", "Mutation"], "Both alleles expressed."),
], SRQ=[
("I-01", "easy", "List any three traits of the pea plant with their contrasting phenotypes studied by Mendel.", "Seed shape: round/wrinkled; seed colour: yellow/green; plant height: tall/dwarf (also flower colour purple/white, pod colour green/yellow)."),
("I-01", "medium", "Differentiate between genotype and phenotype with examples.", "Genotype: genetic make-up (TT, Tt, tt). Phenotype: observable character (tall or dwarf)."),
("I-01", "medium", "Show a cross between a homozygous tall (TT) and a dwarf (tt) pea plant up to F₂.", "F₁: all Tt tall. F₁ × F₁: TT, Tt, Tt, tt → 3 tall : 1 dwarf; genotypes 1 : 2 : 1."),
("I-02", "medium", "Explain codominance and incomplete dominance with one example each.", "Codominance: both alleles fully expressed (AB blood group). Incomplete dominance: heterozygote shows intermediate trait (red × white four o'clock gives pink)."),
], ERQ=[
("I-01", "medium", "State the concerned law and explain the inheritance in a dihybrid cross using seed shape and colour in pea plants.", "Law of independent assortment. RRYY (round yellow) × rryy (wrinkled green) → F₁ RrYy all round yellow. F₁ gametes RY, Ry, rY, ry; Punnett square gives 9 round yellow : 3 round green : 3 wrinkled yellow : 1 wrinkled green."),
("I-01", "medium", "Explain Mendel's law of segregation with a monohybrid cross and a Punnett square.", "Two alleles of a gene separate during gamete formation so each gamete gets one. Tt × Tt: gametes T and t; offspring TT, Tt, Tt, tt; 3 : 1 phenotype, 1 : 2 : 1 genotype."),
])

U[4] = dict(MCQ=[
("J-01", "medium", "A bacterial infection no longer responds to the usual antibiotic. The best strategy is to:", ["Use a combination of different antibiotics", "Increase the dosage indefinitely", "Stop prescribing antibiotics altogether", "Switch to painkillers"], "Antibiotic resistance."),
("J-01", "easy", "Typhoid is caused by:", ["Salmonella typhi (bacterium)", "A virus", "A fungus", "A protozoan"], "Bacterial disease."),
("J-01", "easy", "Malaria is caused by:", ["Plasmodium (protozoan)", "A bacterium", "A virus", "A fungus"], "Spread by mosquito."),
("J-01", "medium", "Ringworm is a disease caused by a:", ["Fungus", "Worm", "Virus", "Bacterium"], "Skin infection."),
("J-02", "medium", "Type 1 diabetes is caused by:", ["Lack of insulin production", "Excess insulin", "Insulin resistance only", "Lack of glucagon"], "Autoimmune destruction of beta cells."),
("J-01", "medium", "Dengue fever is transmitted by:", ["Aedes mosquito", "Anopheles mosquito", "Housefly", "Contaminated water"], "Vector."),
], SRQ=[
("J-01", "medium", "Complete: pathogen type, example and disease for Salmonella typhi, ringworm and protozoa.", "Salmonella typhi: bacterium, typhoid. Ringworm: fungus (Trichophyton), ringworm. Protozoa: Plasmodium, malaria."),
("J-02", "medium", "Compare the main types of diabetes.", "Type 1: body makes little/no insulin, usually in young people, needs insulin injections. Type 2: body resists insulin or makes too little, usually adults, linked to obesity, controlled by diet, exercise, tablets."),
("J-01", "medium", "What is antibiotic resistance? Give two ways to reduce it.", "Bacteria survive antibiotics that once killed them. Reduce by completing the full course and not using antibiotics for viral infections (also only on prescription)."),
("J-01", "easy", "Give three ways to prevent the spread of dengue.", "Remove standing water, use mosquito nets and repellents, wear full-sleeve clothes (also spraying)."),
("J-01", "medium", "Differentiate between communicable and non-communicable diseases with examples.", "Communicable: caused by pathogens and spread from person to person (TB, flu). Non-communicable: not spread (diabetes, heart disease)."),
], ERQ=[
("J-01", "medium", "Describe the causes, symptoms, transmission and prevention of tuberculosis and hepatitis.", "TB: Mycobacterium tuberculosis; cough, fever, weight loss; air droplets; BCG vaccine, early treatment. Hepatitis B/C: viruses; jaundice, fatigue; blood and body fluids, unsafe needles; vaccination (B), screened blood, sterile needles."),
])

U[5] = dict(MCQ=[
("K-01", "easy", "Antibodies are produced by:", ["B-lymphocytes (plasma cells)", "Red blood cells", "Platelets", "Neutrophils only"], "Humoral immunity."),
("K-01", "medium", "Immunity gained by vaccination is:", ["Artificially acquired active immunity", "Natural passive immunity", "Artificial passive immunity", "Innate immunity"], "Body makes antibodies."),
("K-01", "medium", "The first line of defence of the body includes:", ["Skin and mucous membranes", "Antibodies", "T-cells", "Memory cells"], "Barriers."),
("K-01", "medium", "Antibodies passed from mother to baby through milk give:", ["Natural passive immunity", "Artificial active immunity", "Natural active immunity", "Innate immunity"], "Ready-made antibodies."),
("K-01", "medium", "Phagocytosis is performed mainly by:", ["Neutrophils and macrophages", "Red blood cells", "Platelets", "B-cells"], "Engulf microbes."),
], SRQ=[
("K-01", "medium", "Why do some vaccines require booster shots after some time?", "Memory cells and antibody levels fall over time; a booster re-exposes the immune system to the antigen so it makes more memory cells and stronger, longer protection."),
("K-01", "medium", "What is adaptive immunity? How does it help defend the body against infections?", "Specific immunity developed after exposure to an antigen. B-cells make antibodies, T-cells kill infected cells, and memory cells give a faster, stronger response on re-infection."),
("K-01", "easy", "Differentiate between active and passive immunity.", "Active: body makes its own antibodies (infection, vaccine), long-lasting. Passive: ready-made antibodies received (mother's milk, antiserum), immediate but short-lived."),
("K-01", "medium", "What is a vaccine? How does it work?", "A preparation of dead/weakened pathogens or their antigens; it stimulates the immune system to make antibodies and memory cells without causing disease."),
], ERQ=[
("K-01", "medium", "Describe the types of white blood cells, highlighting the role of each type.", "Neutrophils: phagocytosis of bacteria. Monocytes/macrophages: engulf microbes and debris. Lymphocytes: B-cells make antibodies, T-cells kill infected cells. Eosinophils: fight parasites, allergy. Basophils: release histamine in inflammation."),
("K-01", "medium", "Explain the first, second and third lines of defence of the human body.", "First: skin, mucus, cilia, stomach acid, tears. Second: inflammation, fever, phagocytes, interferon (non-specific). Third: specific immune response by B- and T-lymphocytes with antibodies and memory cells."),
])

U[6] = dict(MCQ=[
("R-01", "medium", "The most suitable role of biotechnology in medicine is:", ["Developing new drugs from marine organisms", "Using ocean water to treat infections", "Producing artificial fish for food", "Using marine plants to clean oil spills"], "Drug discovery."),
("R-01", "easy", "Insulin for diabetics is now produced mainly by:", ["Genetically modified bacteria", "Sheep", "Plants only", "Chemical synthesis from oil"], "Recombinant DNA."),
("R-01", "medium", "Bt cotton is resistant to:", ["Insect pests (bollworm)", "Drought", "Floods", "Viruses"], "Bacillus thuringiensis gene."),
("R-01", "medium", "The enzyme used to cut DNA at specific sites is:", ["Restriction enzyme", "Ligase", "Amylase", "Pepsin"], "Molecular scissors."),
("R-02", "medium", "Using microorganisms to clean up pollutants is called:", ["Bioremediation", "Fermentation", "Cloning", "Hybridisation"], "Environmental biotech."),
("R-01", "medium", "Yogurt is made by the fermentation of milk by:", ["Lactobacillus bacteria", "Yeast", "Viruses", "Algae"], "Lactic acid."),
], SRQ=[
("R-01", "medium", "What is Bt cotton, and why is it important in Pakistan?", "Cotton with a gene from Bacillus thuringiensis that makes a protein toxic to bollworms. It reduces pest damage and pesticide use, increasing yield of a major cash crop."),
("R-02", "medium", "Differentiate between in-situ and ex-situ bioremediation.", "In-situ: pollutants treated at the site (adding microbes or nutrients to contaminated soil/water). Ex-situ: contaminated material removed and treated elsewhere (bioreactors, land farming)."),
("R-01", "medium", "List the steps of genetic engineering to make insulin.", "Isolate insulin gene; cut gene and plasmid with restriction enzyme; join with ligase (recombinant DNA); insert into bacteria; grow bacteria in fermenters; extract and purify insulin."),
("R-01", "easy", "Give three applications of biotechnology in agriculture.", "Pest-resistant crops (Bt cotton), high-yield or drought-tolerant varieties, tissue culture for disease-free plants (also biofertilisers)."),
], ERQ=[
("R-01", "medium", "How has biotechnology helped in the improvement of food crops and dairy livestock in Pakistan?", "Crops: Bt cotton, disease-resistant wheat and rice varieties, tissue culture of sugarcane and banana, biofertilisers. Livestock: artificial insemination and embryo transfer for high-milk breeds, vaccines, better feed."),
("R-01", "medium", "Explain recombinant DNA technology with the role of restriction enzymes, ligase and vectors. Give two products.", "Restriction enzymes cut DNA at specific sites; ligase joins the gene into a vector (plasmid); vector carries it into a host which multiplies and expresses it. Products: human insulin, growth hormone, hepatitis B vaccine."),
])

U[7] = dict(MCQ=[
("R-03", "easy", "The value that occurs most often in a data set is the:", ["Mode", "Mean", "Median", "Range"], "Most frequent."),
("R-03", "medium", "The mean of 4, 6, 8, 10, 12 is:", ["8", "6", "10", "40"], "40 ÷ 5."),
("R-03", "medium", "Which graph is best for showing the number of patients in different age groups?", ["Histogram / bar chart", "Line graph", "Pie chart only", "Scatter graph only"], "Frequency of groups."),
("R-03", "medium", "Biostatistics is the application of statistics to:", ["Biological and health data", "Physics experiments only", "Business accounts", "Weather only"], "Definition."),
("R-03", "medium", "The median of 3, 7, 2, 9, 5 is:", ["5", "7", "3", "9"], "Sorted: 2, 3, 5, 7, 9."),
], SRQ=[
("R-03", "medium", "How does biostatistics help in the management of public health?", "It tracks disease spread and identifies outbreaks; evaluates treatments and vaccines; helps plan resources (hospitals, staff) using data."),
("R-03", "medium", "The heights (cm) of 6 plants are 12, 15, 14, 12, 18, 13. Find the mean, median and mode.", "Mean = 84 ÷ 6 = 14; median = (13 + 14) ÷ 2 = 13.5; mode = 12."),
("R-03", "easy", "Why are large sample sizes important in biological experiments?", "They reduce the effect of chance/individual variation, make results more reliable and representative."),
], ERQ=[
("R-03", "medium", "The pulse rates (beats per minute) of 10 students after exercise are: 90, 96, 102, 96, 110, 88, 96, 104, 100, 98. (a) Find the mean, median, mode and range. (b) Suggest a suitable graph and explain one conclusion.", "(a) Sum 980, mean 98; sorted 88, 90, 96, 96, 96, 98, 100, 102, 104, 110 → median 97; mode 96; range 22. (b) Bar chart/dot plot; most students' pulse rose to about 96-100 bpm."),
("R-03", "medium", "Explain how data are collected, organised and presented in a biological study, using an example of measuring leaf lengths.", "Collect: measure a random sample of leaves with a ruler and record in a table. Organise: tally into class intervals and frequencies. Present: histogram/frequency polygon; calculate mean, median, mode to describe variation."),
])

U[8] = dict(MCQ=[
("G-04", "medium", "Pepsin in the stomach digests:", ["Proteins", "Starch", "Fats", "Vitamins"], "Protease."),
("G-04", "easy", "Bile is produced by the:", ["Liver", "Pancreas", "Gall bladder", "Stomach"], "Stored in gall bladder."),
("G-04", "medium", "Most absorption of digested food takes place in the:", ["Small intestine", "Stomach", "Large intestine", "Oesophagus"], "Villi."),
("G-04", "medium", "Peristalsis is:", ["Wave-like muscle contractions that move food", "Digestion of fats", "Absorption of water", "Secretion of saliva"], "Movement of food."),
("G-04", "medium", "Hydrochloric acid in the stomach:", ["Kills germs and activates pepsin", "Digests starch", "Emulsifies fats", "Absorbs water"], "Acidic medium."),
("G-04", "medium", "The large intestine mainly absorbs:", ["Water", "Glucose", "Amino acids", "Fatty acids"], "Forms faeces."),
], SRQ=[
("G-04", "medium", "Narrate the series of events that take place during swallowing of food.", "Tongue pushes the bolus to the pharynx; soft palate closes the nasal passage; epiglottis closes the windpipe; bolus enters oesophagus and peristalsis carries it to the stomach."),
("G-04", "medium", "Name the components of gastric juice and give the role of each in digestion.", "HCl: kills germs and gives acidic medium, activates pepsinogen. Pepsin: digests proteins to peptides. Mucus: protects stomach lining (also rennin in infants curdles milk)."),
("G-04", "medium", "What is the role of bile in digestion?", "Bile salts emulsify fats into small droplets, increasing surface area for lipase; bile also neutralises acidic chyme."),
("G-04", "medium", "Give three causes and preventions of peptic ulcer.", "Causes: H. pylori infection, excess acid, painkillers/stress. Prevention: avoid NSAIDs and spicy food, treat infection, regular meals."),
], ERQ=[
("G-04", "medium", "Write about the structure of a villus. How are villi involved in the absorption of food in the small intestine?", "Finger-like projection with thin epithelium, microvilli, network of blood capillaries and a central lacteal. They increase surface area; glucose and amino acids enter capillaries by diffusion/active transport; fatty acids and glycerol enter lacteals."),
("G-04", "medium", "Describe the digestion of carbohydrates, proteins and fats in the human alimentary canal, naming the enzymes involved.", "Carbohydrates: salivary amylase in mouth, pancreatic amylase and maltase in small intestine → glucose. Proteins: pepsin in stomach, trypsin and peptidases in small intestine → amino acids. Fats: bile emulsifies, lipase → fatty acids and glycerol."),
])

U[9] = dict(MCQ=[
("G-05", "medium", "Veins have valves to:", ["Prevent backflow of blood", "Increase blood pressure", "Pump blood", "Make blood cells"], "Low pressure."),
("G-05", "easy", "The heart chamber that pumps blood to the whole body is the:", ["Left ventricle", "Right ventricle", "Left atrium", "Right atrium"], "Thickest wall."),
("G-05", "medium", "The blood vessel that carries oxygenated blood from the lungs to the heart is the:", ["Pulmonary vein", "Pulmonary artery", "Aorta", "Vena cava"], "Exception."),
("G-05", "medium", "Platelets help in:", ["Blood clotting", "Carrying oxygen", "Making antibodies", "Digesting food"], "Thrombocytes."),
("G-05", "medium", "Myocardial infarction is commonly called a:", ["Heart attack", "Stroke", "Hypertension", "Anaemia"], "Blocked coronary artery."),
("G-05", "medium", "Haemoglobin is found in:", ["Red blood cells", "White blood cells", "Platelets", "Plasma"], "Carries oxygen."),
], SRQ=[
("G-05", "medium", "Why do veins have valves but arteries do not?", "Blood in veins is at low pressure and may flow backwards, especially in limbs, so valves keep it moving towards the heart; in arteries high pressure from the heart pushes blood forward."),
("G-05", "medium", "How is myocardial infarction life threatening?", "A coronary artery is blocked (clot/plaque), so part of the heart muscle gets no oxygen and dies; the heart may beat irregularly or stop pumping, causing death."),
("G-05", "medium", "The left ventricle wall is thicker than the right ventricle wall. Give the significance. What would happen if there was a hole in the septum?", "Left ventricle pumps blood to the whole body at high pressure. A hole would mix oxygenated and deoxygenated blood, lowering oxygen supply to the body."),
("G-05", "easy", "Differentiate between arteries and veins (three points).", "Arteries: carry blood away from heart, thick muscular walls, no valves. Veins: carry blood to heart, thin walls, valves, wide lumen."),
("G-05", "medium", "Give the composition of blood plasma.", "About 90% water, plasma proteins (albumin, fibrinogen, antibodies), dissolved nutrients, salts, hormones, wastes (urea, CO₂)."),
], ERQ=[
("G-05", "medium", "Describe the structure of the human heart and the path of blood through it (double circulation).", "Four chambers, septum, valves (tricuspid, bicuspid, semilunar). Deoxygenated blood: vena cava → right atrium → right ventricle → pulmonary artery → lungs. Oxygenated: pulmonary vein → left atrium → left ventricle → aorta → body."),
("G-05", "medium", "Describe the types of white blood cells and the components of blood with their functions.", "Plasma transports substances; RBCs carry oxygen with haemoglobin; platelets clot blood; WBCs: neutrophils and monocytes (phagocytosis), lymphocytes (antibodies), eosinophils, basophils."),
])

U[10] = dict(MCQ=[
("G-06", "medium", "Which function is NOT related to the nasal cavity?", ["Gas exchange", "Filtering dust", "Warming air", "Moistening air"], "Gas exchange is in alveoli."),
("G-06", "easy", "Gas exchange in the lungs takes place in the:", ["Alveoli", "Trachea", "Bronchi", "Larynx"], "Air sacs."),
("G-06", "medium", "During inhalation the diaphragm:", ["Contracts and flattens", "Relaxes and domes up", "Does not move", "Moves into the lungs"], "Chest volume increases."),
("G-06", "medium", "Expired air contains more of:", ["Carbon dioxide", "Oxygen", "Nitrogen only", "Argon"], "CO₂ 4%."),
("G-06", "medium", "Emphysema is a disease in which:", ["Alveoli walls break down", "Bronchi fill with mucus only", "The heart enlarges", "Kidneys fail"], "Less surface area."),
], SRQ=[
("G-06", "easy", "Compare the composition of inspired and expired air in a table.", "Oxygen 21% / 16%; CO₂ 0.04% / 4%; nitrogen 78% / 78%; water vapour less / saturated; temperature lower / warmer."),
("G-06", "medium", "Which characteristics of alveoli make them suitable for gaseous exchange?", "Large surface area; thin walls (one cell thick); moist lining; rich blood capillary network (also large numbers)."),
("G-06", "medium", "Give two harmful effects of smoking on the respiratory system.", "Tar damages cilia and alveoli causing bronchitis/emphysema; carcinogens cause lung cancer (CO reduces oxygen carrying)."),
("G-06", "easy", "Differentiate between breathing and respiration.", "Breathing: physical process of moving air in and out of lungs. Respiration: chemical breakdown of food in cells to release energy."),
], ERQ=[
("G-06", "medium", "Interpret the changes which occur during inhalation and exhalation in humans.", "Inhalation: intercostal muscles contract, ribs move up and out, diaphragm contracts and flattens, chest volume increases, pressure falls, air enters. Exhalation: muscles relax, ribs move down and in, diaphragm domes up, volume decreases, pressure rises, air leaves."),
("G-06", "medium", "Describe the structure of the human respiratory system from nose to alveoli.", "Nasal cavity (filters, warms), pharynx, larynx (voice box), trachea with C-shaped cartilage rings, two bronchi, bronchioles, alveoli surrounded by capillaries; lungs in pleural membranes, diaphragm below."),
])

U[11] = dict(MCQ=[
("G-07", "easy", "Urine flows from the kidneys to the bladder through the:", ["Ureter", "Urethra", "Renal pelvis", "Urinary bladder"], "Tube."),
("G-07", "medium", "The functional unit of the kidney is the:", ["Nephron", "Neuron", "Alveolus", "Villus"], "About a million per kidney."),
("G-07", "medium", "Ultrafiltration takes place in the:", ["Glomerulus and Bowman's capsule", "Loop of Henle", "Collecting duct", "Ureter"], "High pressure."),
("G-07", "medium", "Glucose is reabsorbed mainly in the:", ["Proximal convoluted tubule", "Glomerulus", "Collecting duct", "Bladder"], "Selective reabsorption."),
("G-07", "medium", "Kidney stones are mostly made of:", ["Calcium oxalate", "Glucose", "Proteins", "Urea crystals only"], "Common type."),
], SRQ=[
("G-07", "medium", "How does a kidney transplant help a patient with kidney failure?", "A healthy donor kidney replaces the failed ones, filtering blood, removing wastes and balancing water and salts; it frees the patient from dialysis. Immunosuppressants prevent rejection."),
("G-07", "medium", "What is dialysis? When is it needed?", "Artificial filtering of blood through a machine with a partially permeable membrane to remove urea and excess salts; needed when kidneys fail."),
("G-07", "easy", "Name three substances found in normal urine.", "Water, urea, salts (also uric acid, creatinine)."),
("G-07", "medium", "Give two causes and two preventions of kidney stones.", "Causes: less water intake, excess oxalate/calcium or salt in diet. Prevention: drink plenty of water, reduce salt and oxalate-rich foods."),
], ERQ=[
("G-07", "medium", "Relate the structure of the nephron with urine formation in the human kidney.", "Glomerulus and Bowman's capsule: ultrafiltration of water, glucose, salts, urea. Proximal tubule: reabsorption of glucose, amino acids, water. Loop of Henle: water and salt reabsorption. Distal tubule and collecting duct: water reabsorption under ADH; remaining fluid is urine."),
])
