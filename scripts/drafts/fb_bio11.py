"""Federal Board Biology 11 (HSSC-I, NCP 2022-23, 50% MCQ pattern 2026), units follow the model paper's topics.
Units: 1 Cell Biology, 2 Biomolecules, 3 Enzymes, 4 Bioenergetics, 5 Viruses, 6 Bacteria, 7 Fungi and Protists,
8 Plant Diversity, 9 Plant Structure and Physiology, 10 Animal Diversity, 11 Ecology and Environment, 12 Evolution,
13 Molecular Biology, 14 Genetics and Inheritance, 15 Human Reproduction.
Topic codes are internal (unit letter A-O + number). MCQ / MCQS (situation-based): (code, diff, q, [correct, w, w, w], why);
SRQ / ERQ: (code, diff, q, ans)."""

U = {}

U[1] = dict(MCQ=[
("A-01", "easy", "ATP is mainly produced in the:", ["Mitochondria", "Ribosomes", "Golgi apparatus", "Lysosomes"], "Aerobic respiration."),
("A-02", "easy", "Prokaryotic cells lack a:", ["Membrane-bound nucleus", "Cell membrane", "Ribosome", "Cytoplasm"], "Nucleoid only."),
("A-03", "easy", "The fluid mosaic model describes the structure of the:", ["Cell membrane", "Cell wall", "Nucleus only", "Ribosome"], "Lipids and proteins."),
("A-04", "medium", "Movement of ions against their concentration gradient using ATP is:", ["Active transport", "Diffusion", "Osmosis", "Facilitated diffusion"], "Energy needed."),
("A-05", "easy", "Undifferentiated cells that can divide and become specialised are:", ["Stem cells", "Red blood cells", "Neurons", "Guard cells"], "Potency."),
("A-01", "easy", "Lysosomes contain:", ["Hydrolytic (digestive) enzymes", "Chlorophyll", "DNA only", "Ribosomes"], "Cell digestion."),
("A-06", "medium", "The primary cell wall of plants is mainly made of:", ["Cellulose", "Chitin", "Peptidoglycan", "Lignin only"], "Cellulose microfibrils."),
], MCQS=[
("A-07", "medium", "A protein hormone such as adrenaline reaches a liver cell. It cannot enter the cell because it is large and water-soluble, so it acts by:", ["Binding to a receptor on the cell surface", "Diffusing through the lipid bilayer", "Entering the nucleus directly", "Being engulfed by lysosomes"], "Surface receptor."),
("A-07", "medium", "After adrenaline binds its surface receptor, a molecule inside the cell carries the signal onward. This molecule, cyclic AMP, is called a:", ["Second messenger", "First messenger", "Hormone", "Receptor"], "Relays the signal."),
("A-07", "medium", "One hormone molecule binding to a receptor can activate thousands of enzyme molecules inside the cell. This is called:", ["Signal amplification", "Signal termination", "Osmosis", "Feedback inhibition"], "Cascade."),
("A-07", "medium", "In this signalling pathway, the enzyme that makes cAMP from ATP is:", ["Adenylyl cyclase", "ATP synthase", "Protein kinase only", "Amylase"], "Membrane enzyme."),
("A-07", "medium", "A steroid hormone, unlike adrenaline, usually acts by:", ["Passing through the membrane and binding to receptors inside the cell", "Binding only to surface receptors", "Producing cAMP directly", "Staying in the blood"], "Lipid-soluble."),
], SRQ=[
("A-06", "medium", "Describe the chemical composition and significance of primary and secondary cell walls.", "Primary wall: thin, flexible, mainly cellulose microfibrils with hemicellulose and pectin; allows cell growth. Secondary wall: thick, rigid, laid inside the primary wall, has more cellulose and lignin; gives strength and support (e.g. xylem, fibres)."),
("A-04", "medium", "Differentiate between diffusion, facilitated diffusion and active transport.", "Diffusion: down the gradient, no carrier, no energy. Facilitated diffusion: down the gradient through channel/carrier proteins, no ATP. Active transport: against the gradient via carrier proteins, uses ATP (e.g. Na⁺/K⁺ pump)."),
], ERQ=[])

U[2] = dict(MCQ=[
("B-01", "easy", "Maltose is made of:", ["Two glucose units", "Glucose and fructose", "Glucose and galactose", "Two fructose units"], "Disaccharide."),
("B-01", "easy", "The bond joining two monosaccharides is a:", ["Glycosidic bond", "Peptide bond", "Ester bond", "Hydrogen bond"], "Condensation."),
("B-02", "easy", "A triglyceride is formed from:", ["Glycerol and three fatty acids", "Three glucose molecules", "Amino acids", "Nucleotides"], "Lipid."),
("B-03", "easy", "A nucleotide consists of a pentose sugar, a phosphate group and a:", ["Nitrogenous base", "Fatty acid", "Amino acid", "Glycerol"], "Three parts."),
("B-01", "medium", "The storage polysaccharide in animals is:", ["Glycogen", "Starch", "Cellulose", "Chitin"], "Liver and muscle."),
("B-01", "medium", "Cellulose is made of:", ["β-glucose units", "α-glucose units", "Fructose units", "Amino acids"], "β-1,4 links."),
], SRQ=[
("B-01", "medium", "Differentiate between reducing and non-reducing sugars with examples.", "Reducing sugars have a free aldehyde/ketone group and reduce Benedict's solution (glucose, maltose); non-reducing sugars do not (sucrose)."),
("B-02", "medium", "Differentiate between saturated and unsaturated fatty acids.", "Saturated: no C=C double bonds, solid at room temperature (animal fats). Unsaturated: one or more C=C, kinked chains, liquid oils (plant oils)."),
], ERQ=[
("B-01", "medium", "Describe the chemical structures of starch, glycogen, cellulose and chitin.", "Starch: α-glucose; amylose unbranched α-1,4 helix, amylopectin with α-1,6 branches. Glycogen: α-glucose, α-1,4 with many α-1,6 branches (more branched). Cellulose: β-glucose with β-1,4 links, alternate units inverted, straight chains held by H-bonds into microfibrils. Chitin: β-1,4 linked N-acetylglucosamine, forms strong fibres in fungal walls and arthropod exoskeletons."),
("B-04", "medium", "Describe the structure of proteins at the primary, secondary, tertiary and quaternary levels, with the bonds involved.", "Primary: sequence of amino acids (peptide bonds). Secondary: α-helix and β-pleated sheet (H-bonds between backbone groups). Tertiary: 3-D folding of one chain (ionic, disulphide, H-bonds, hydrophobic interactions). Quaternary: two or more chains together (e.g. haemoglobin with four chains)."),
])

U[3] = dict(MCQ=[
("C-01", "easy", "The region of an enzyme where the substrate binds is the:", ["Active site", "Allosteric site only", "Cofactor", "Product"], "Specific site."),
("C-02", "medium", "A competitive inhibitor:", ["Competes with the substrate for the active site", "Binds elsewhere and changes the shape", "Increases the rate", "Is used up"], "Similar shape."),
("C-03", "medium", "Pepsin works best at a pH of about:", ["2", "7", "8", "12"], "Stomach."),
("C-01", "medium", "The induced-fit model says that the active site:", ["Changes shape slightly to fit the substrate", "Is rigid", "Binds any molecule", "Is destroyed after use"], "Flexible."),
], SRQ=[
("C-04", "medium", "Name four carbohydrate-digesting (hydrolytic) enzymes with their substrates and products.", "Amylase: starch → maltose; maltase: maltose → glucose + glucose; sucrase: sucrose → glucose + fructose; lactase: lactose → glucose + galactose."),
("C-03", "medium", "Explain the effect of temperature on enzyme activity.", "Rate rises with temperature (more collisions) up to the optimum; above it the enzyme denatures as bonds holding the active site break, and the rate falls sharply."),
], ERQ=[])

U[4] = dict(MCQ=[
("D-01", "easy", "The light-dependent reactions of photosynthesis take place in the:", ["Thylakoid membranes", "Stroma", "Cytoplasm", "Mitochondria"], "Grana."),
("D-02", "medium", "The CO₂ acceptor in the Calvin cycle is:", ["RuBP", "PEP", "Glucose", "Pyruvate"], "Ribulose bisphosphate."),
("D-04", "easy", "Glycolysis takes place in the:", ["Cytoplasm", "Mitochondrial matrix", "Inner mitochondrial membrane", "Chloroplast"], "First stage."),
("D-05", "medium", "The final electron acceptor in the electron transport chain is:", ["Oxygen", "NAD⁺", "Water", "Carbon dioxide"], "Forms water."),
("D-04", "medium", "The net gain of ATP from glycolysis of one glucose molecule is:", ["2", "4", "36", "38"], "4 made, 2 used."),
("D-03", "medium", "The Krebs cycle takes place in the:", ["Mitochondrial matrix", "Cytoplasm", "Thylakoid", "Outer membrane"], "Matrix."),
("D-01", "medium", "Oxygen released in photosynthesis comes from:", ["Water", "Carbon dioxide", "Glucose", "Chlorophyll"], "Photolysis."),
], MCQS=[
("D-02", "medium", "In the Calvin cycle, the enzyme RuBisCO fixes CO₂ onto RuBP. When the CO₂ level in the leaf is low and O₂ is high, RuBisCO also acts as a(n):", ["Oxygenase, causing photorespiration", "Hydrolase", "ATP synthase", "Dehydrogenase only"], "O₂ competes."),
("D-02", "medium", "Photorespiration in C₃ plants on hot, dry days is wasteful because it:", ["Releases fixed carbon as CO₂ without making sugar", "Produces extra glucose", "Makes extra ATP", "Splits water"], "Loss of carbon."),
("D-06", "medium", "Maize and sugarcane avoid much photorespiration because they are:", ["C₄ plants that concentrate CO₂ in bundle-sheath cells", "C₃ plants", "Parasitic plants", "Non-vascular plants"], "Kranz anatomy."),
("D-06", "medium", "In C₄ plants, CO₂ is first fixed in mesophyll cells by:", ["PEP carboxylase", "RuBisCO", "ATP synthase", "Amylase"], "4-carbon acid."),
("D-02", "medium", "To fix one molecule of CO₂, the Calvin cycle uses:", ["3 ATP and 2 NADPH", "2 ATP and 3 NADPH", "1 ATP and 1 NADPH", "6 ATP and 6 NADPH"], "Per CO₂."),
], SRQ=[
("D-02", "hard", "How many ATP and NADPH are needed by the Calvin cycle to make one glucose molecule? How is the extra ATP supplied when non-cyclic photophosphorylation is not enough?", "Per CO₂: 3 ATP and 2 NADPH; for glucose (6 CO₂): 18 ATP and 12 NADPH. Non-cyclic photophosphorylation gives ATP and NADPH in roughly equal amounts, so the extra ATP comes from cyclic photophosphorylation (PS I only), which makes ATP without NADPH."),
("D-05", "medium", "Differentiate between aerobic and anaerobic respiration.", "Aerobic: needs O₂, complete breakdown to CO₂ and H₂O, about 36-38 ATP per glucose, in cytoplasm and mitochondria. Anaerobic: no O₂, incomplete breakdown to lactic acid or ethanol + CO₂, 2 ATP, in cytoplasm."),
], ERQ=[
("D-05", "hard", "Describe the components of the electron transport chain in mitochondria and explain how ATP is generated. Draw a labelled diagram of electron passage.", "NADH and FADH₂ pass electrons to carriers in the inner membrane: complex I (NADH dehydrogenase), ubiquinone, complex III (cytochrome b-c₁), cytochrome c, complex IV (cytochrome oxidase); O₂ accepts electrons and H⁺ to form water. Energy released pumps H⁺ into the intermembrane space; H⁺ flows back through ATP synthase, making ATP (chemiosmosis, oxidative phosphorylation). Diagram: NADH → I → Q → III → cyt c → IV → O₂."),
("D-01", "medium", "Describe the light-dependent reactions of photosynthesis (non-cyclic photophosphorylation).", "Light excites PS II; water is split (photolysis) giving electrons, H⁺ and O₂; electrons pass along an electron transport chain to PS I, pumping H⁺ and making ATP by chemiosmosis; PS I re-excites electrons which reduce NADP⁺ to NADPH. Products: ATP, NADPH, O₂."),
])

U[5] = dict(MCQ=[
("E-01", "easy", "The protein coat of a virus is called the:", ["Capsid", "Envelope only", "Cell wall", "Nucleoid"], "Made of capsomeres."),
("E-02", "medium", "In the lysogenic cycle, the viral DNA:", ["Integrates into the host chromosome", "Destroys the host immediately", "Leaves the cell", "Forms spores"], "Prophage."),
("E-03", "medium", "HIV mainly attacks:", ["Helper T (CD4) cells", "Red blood cells", "Platelets", "Liver cells"], "Immune system."),
("E-01", "easy", "Viruses can reproduce only inside living cells, so they are:", ["Obligate intracellular parasites", "Free-living", "Autotrophs", "Saprotrophs"], "Need host."),
("E-03", "medium", "HIV is a retrovirus because it uses reverse transcriptase to make:", ["DNA from RNA", "RNA from DNA", "Protein from DNA", "RNA from protein"], "Reverse transcription."),
("E-02", "medium", "In the lytic cycle, new phages are released by:", ["Bursting (lysis) of the host cell", "Budding only", "Binary fission", "Spore formation"], "Lysis."),
], SRQ=[
("E-03", "medium", "A new drug blocks reverse transcriptase. How would it affect the HIV life cycle? Would integrase still have a role?", "Viral RNA could not be copied into DNA, so no viral DNA would form, stopping replication early. Integrase inserts viral DNA into the host genome; without viral DNA it would have nothing to integrate, so it would have no role."),
("E-02", "medium", "Compare the lytic and lysogenic cycles of a bacteriophage.", "Lytic: phage DNA takes over the cell, makes new phages and bursts the cell quickly. Lysogenic: phage DNA joins the host chromosome as a prophage and is copied with it; it may later enter the lytic cycle."),
], ERQ=[])

U[6] = dict(MCQ=[
("F-01", "easy", "The bacterial cell wall is made of:", ["Peptidoglycan", "Cellulose", "Chitin", "Pectin"], "Murein."),
("F-02", "easy", "Bacteria reproduce asexually by:", ["Binary fission", "Budding of spores only", "Mitosis with spindle", "Meiosis"], "Splitting."),
("F-03", "medium", "An autoclave sterilises equipment using:", ["Steam under pressure at about 121 °C", "Ultraviolet light", "Freezing", "Filtration"], "Moist heat."),
("F-01", "medium", "Gram-positive bacteria have:", ["A thick peptidoglycan wall", "An outer lipid membrane", "No cell wall", "Chitin walls"], "Retain crystal violet."),
], SRQ=[
("F-03", "medium", "Describe four physical methods used to control harmful bacteria.", "Moist heat (autoclaving, boiling, pasteurisation); dry heat (hot-air oven); filtration through membrane filters; radiation (UV, gamma rays); low temperature (refrigeration/freezing) and drying."),
("F-04", "easy", "Give two useful and two harmful roles of bacteria.", "Useful: nitrogen fixation (Rhizobium), making yoghurt and antibiotics, decomposition. Harmful: diseases (cholera, typhoid, TB), food spoilage."),
], ERQ=[])

U[7] = dict(MCQ=[
("G-01", "easy", "The cell walls of fungi are made of:", ["Chitin", "Cellulose", "Peptidoglycan", "Silica only"], "Chitin."),
("G-02", "easy", "Malaria is caused by the protist:", ["Plasmodium", "Amoeba", "Euglena", "Paramecium"], "Mosquito-borne."),
("G-01", "medium", "A mass of fungal hyphae is called:", ["Mycelium", "Thallus of algae", "Capsid", "Rhizoid"], "Network."),
("G-01", "medium", "Fungi obtain food by:", ["Absorbing digested food (absorptive heterotrophs)", "Photosynthesis", "Engulfing food only", "Chemosynthesis"], "External digestion."),
("G-02", "medium", "Euglena is unusual among protists because it can:", ["Photosynthesise and also feed heterotrophically", "Form mycelium", "Live only as a parasite", "Make chitin walls"], "Mixotroph."),
], SRQ=[
("G-03", "medium", "Name four fungal diseases of humans and their pathogens.", "Ringworm (Trichophyton), athlete's foot (Trichophyton/Epidermophyton), candidiasis/thrush (Candida albicans), aspergillosis (Aspergillus fumigatus)."),
("G-01", "easy", "Give three economic importances of fungi.", "Yeast in baking and brewing; Penicillium for penicillin; mushrooms as food; decomposers recycling nutrients; some cause crop diseases (rusts, smuts)."),
], ERQ=[])

U[8] = dict(MCQ=[
("H-01", "easy", "Mosses and liverworts are:", ["Non-vascular plants (bryophytes)", "Vascular seed plants", "Flowering plants", "Gymnosperms"], "No xylem/phloem."),
("H-02", "medium", "Plants with vascular tissue but no seeds are:", ["Ferns", "Mosses", "Conifers", "Flowering plants"], "Pteridophytes."),
("H-03", "medium", "Double fertilisation is a feature of:", ["Angiosperms", "Gymnosperms", "Mosses", "Ferns"], "Flowering plants."),
("H-03", "easy", "Seeds enclosed in a fruit are characteristic of:", ["Angiosperms", "Gymnosperms", "Ferns", "Bryophytes"], "Ovary becomes fruit."),
], SRQ=[
("H-01", "easy", "Write four general features of non-vascular plants (bryophytes).", "No xylem or phloem; small and grow in damp places; gametophyte is the dominant generation; anchored by rhizoids; need water for sperm to swim to the egg."),
("H-03", "medium", "Differentiate between monocots and dicots (four points).", "Monocots: one cotyledon, parallel veins, scattered vascular bundles, floral parts in threes, fibrous roots. Dicots: two cotyledons, net veins, ring of vascular bundles, parts in fours/fives, taproot."),
], ERQ=[])

U[9] = dict(MCQ=[
("I-01", "medium", "Carnivorous plants such as the pitcher plant trap insects mainly to obtain:", ["Nitrogen", "Water", "Carbon dioxide", "Oxygen"], "Nitrogen-poor soils."),
("I-02", "easy", "Photosynthesis in a leaf mainly occurs in the:", ["Palisade mesophyll", "Epidermis", "Xylem", "Cuticle"], "Many chloroplasts."),
("I-03", "medium", "Water rises in tall trees mainly by:", ["Transpiration pull (cohesion-tension)", "Root pressure alone", "Active transport in xylem", "Gravity"], "Cohesion of water."),
("I-04", "easy", "Opening and closing of stomata is controlled by:", ["Guard cells", "Palisade cells", "Root hairs", "Phloem"], "Turgor."),
("I-05", "medium", "A cell placed in a hypertonic solution will:", ["Lose water and become plasmolysed", "Gain water and burst", "Stay unchanged", "Divide"], "Osmosis."),
("I-06", "medium", "Auxins mainly promote:", ["Cell elongation", "Leaf fall", "Seed dormancy", "Fruit ripening only"], "Growth hormone."),
("I-07", "medium", "A plant that flowers only when nights are longer than a critical length is a:", ["Short-day plant", "Long-day plant", "Day-neutral plant", "C₄ plant"], "Photoperiodism."),
("I-03", "easy", "Sugars are transported in plants through the:", ["Phloem", "Xylem", "Cortex", "Epidermis"], "Translocation."),
], SRQ=[
("I-08", "medium", "Name two supporting tissues in plants and give three characteristics of each.", "Collenchyma: living cells, walls thickened at corners with cellulose/pectin, gives flexible support (young stems, petioles). Sclerenchyma: dead at maturity, thick lignified walls, rigid support (fibres and sclereids)."),
("I-03", "hard", "During a drought, the water column in the xylem of a plant breaks. Explain why, and how this affects mineral transport.", "High transpiration with little soil water raises tension in the xylem until air bubbles form (cavitation) and the cohesive water column breaks. Water movement stops in those vessels, and since minerals are carried dissolved in xylem water, their transport to the leaves falls."),
("I-04", "medium", "Explain the mechanism of opening and closing of stomata.", "In light, K⁺ ions move into guard cells, water potential falls, water enters by osmosis, guard cells swell and bend (thick inner walls), opening the pore. In darkness or water stress (ABA), K⁺ leaves, water leaves and the pore closes."),
], ERQ=[])

U[10] = dict(MCQ=[
("J-01", "easy", "Flatworms such as Planaria are:", ["Acoelomate with bilateral symmetry", "Coelomate and segmented", "Radially symmetrical", "Chordates"], "Platyhelminthes."),
("J-02", "easy", "Arthropods are characterised by:", ["Jointed legs and a chitinous exoskeleton", "Notochord", "Shells of calcium only", "Segmented body without legs"], "Insects, crabs."),
("J-03", "medium", "A feature present in all chordates at some stage is a:", ["Notochord", "Backbone of bone", "Exoskeleton", "Shell"], "Dorsal rod."),
("J-02", "medium", "Earthworms belong to the phylum:", ["Annelida", "Arthropoda", "Mollusca", "Nematoda"], "Segmented worms."),
], SRQ=[
("J-03", "easy", "State four basic characteristics of chordates.", "Notochord; dorsal hollow nerve cord; pharyngeal slits; post-anal tail (all present at some stage)."),
("J-01", "medium", "Give four adaptations of tapeworms for parasitic life.", "Hooks and suckers for attachment; no digestive system (absorbs digested food through body surface); thick tegument resisting host enzymes; huge numbers of eggs; hermaphrodite."),
], ERQ=[])

U[11] = dict(MCQ=[
("K-01", "easy", "Organisms that feed on dead organic matter are:", ["Saprotrophs", "Autotrophs", "Parasites", "Predators"], "Decomposers."),
("K-02", "medium", "Nitrogen-fixing bacteria in root nodules of legumes belong to the genus:", ["Rhizobium", "Nitrosomonas", "Pseudomonas", "Escherichia"], "Symbiotic."),
], MCQS=[
("K-03", "medium", "Burning fossil fuels and cutting forests raise atmospheric CO₂. CO₂ is a greenhouse gas because it:", ["Absorbs infrared radiation emitted by the Earth", "Blocks all sunlight", "Destroys ozone", "Reflects UV light"], "Traps heat."),
("K-03", "medium", "Besides CO₂, a greenhouse gas released from rice fields and livestock is:", ["Methane", "Oxygen", "Nitrogen", "Argon"], "CH₄."),
("K-03", "medium", "A likely effect of global warming on Pakistan is:", ["Faster melting of glaciers and more floods", "More snowfall in Karachi", "Lower sea levels", "Colder summers"], "Climate change."),
("K-03", "medium", "Planting trees helps reduce global warming because trees:", ["Absorb CO₂ in photosynthesis", "Release methane", "Absorb oxygen only", "Cool the oceans directly"], "Carbon sink."),
("K-03", "medium", "The natural greenhouse effect is necessary because without it the Earth would be:", ["Too cold for most life", "Too hot", "Without oxygen", "Without water vapour only"], "Average −18 °C."),
], SRQ=[
("K-02", "medium", "Describe the two steps of nitrification and name the bacteria involved in each.", "Step 1: ammonium (NH₄⁺) is oxidised to nitrite (NO₂⁻) by Nitrosomonas. Step 2: nitrite is oxidised to nitrate (NO₃⁻) by Nitrobacter. Nitrate is absorbed by plant roots."),
("K-03", "medium", "Give three effects of global warming and two ways to reduce it.", "Effects: glacier melting and floods, sea-level rise, heatwaves and droughts, crop losses. Reduce: renewable energy, afforestation, energy efficiency, less fossil fuel use."),
], ERQ=[])

U[12] = dict(MCQ=[
("L-01", "medium", "Lamarck proposed the theory of:", ["Inheritance of acquired characteristics", "Natural selection", "Endosymbiosis", "Spontaneous generation"], "Use and disuse."),
("L-02", "medium", "The forelimbs of a human, whale and bat are:", ["Homologous organs", "Analogous organs", "Vestigial organs", "Unrelated"], "Same basic structure."),
("L-03", "medium", "The endosymbiotic theory explains the origin of:", ["Mitochondria and chloroplasts", "Ribosomes", "Cell walls", "Nuclei of bacteria"], "Engulfed prokaryotes."),
("L-04", "medium", "The same genetic code in almost all organisms is evidence of:", ["Common ancestry", "Spontaneous generation", "Lamarckism", "Special creation of each cell"], "Shared origin."),
("L-02", "medium", "The wings of a butterfly and a bird are:", ["Analogous organs", "Homologous organs", "Vestigial organs", "Identical organs"], "Same function, different origin."),
], SRQ=[
("L-05", "medium", "How would Darwin explain the evolution of the long neck of the giraffe by natural selection?", "Ancestral giraffes varied in neck length; more young were produced than could survive; when food was scarce, longer-necked individuals reached higher leaves, survived and reproduced more; they passed the trait on, so over many generations average neck length increased."),
("L-03", "medium", "Give three pieces of evidence for the endosymbiotic theory.", "Mitochondria and chloroplasts have their own circular DNA; 70S ribosomes like bacteria; double membranes; divide by binary fission; similar size to bacteria."),
], ERQ=[])

U[13] = dict(MCQ=[
("M-01", "medium", "A gene is best defined as a:", ["Segment of DNA that codes for a polypeptide or RNA", "Whole chromosome", "Protein", "Ribosome"], "Unit of heredity."),
("M-02", "easy", "The anticodon is found on:", ["tRNA", "mRNA", "rRNA", "DNA"], "Pairs with codon."),
("M-03", "medium", "Radioactive labelling experiments (Hershey and Chase) showed that the genetic material of phages is:", ["DNA", "Protein", "Lipid", "RNA"], "³²P entered bacteria."),
], MCQS=[
("M-04", "medium", "Griffith injected mice with live harmless R-strain bacteria mixed with heat-killed virulent S-strain bacteria. The mice:", ["Died, and live S-strain bacteria were found in them", "Survived", "Died, but only R-strain was found", "Became immune"], "Transformation."),
("M-04", "medium", "In Griffith's experiment, the change of R-strain into S-strain is called:", ["Transformation", "Transduction", "Mutation by heat", "Conjugation"], "Uptake of genetic material."),
("M-04", "medium", "Later, Avery and co-workers showed that the 'transforming principle' in Griffith's experiment was:", ["DNA", "Protein", "Carbohydrate capsule", "RNA"], "DNase stopped it."),
("M-04", "medium", "In Griffith's experiment, mice injected with heat-killed S-strain alone:", ["Survived", "Died", "Developed S-strain infection", "Became R-strain"], "Dead bacteria harmless."),
("M-05", "medium", "One complete turn of the DNA double helix is 3.4 nm long and contains 10 base pairs. The distance between adjacent base pairs is:", ["0.34 nm", "3.4 nm", "34 nm", "0.034 nm"], "3.4/10."),
("M-05", "medium", "A DNA molecule has 20% adenine. Its guanine content is:", ["30%", "20%", "40%", "60%"], "A = T = 20%, G = C = 30%."),
("M-05", "medium", "The number of hydrogen bonds between G and C is:", ["3", "2", "1", "4"], "G≡C."),
("M-05", "medium", "A DNA segment of 100 base pairs makes how many complete turns of the helix?", ["10", "100", "34", "3.4"], "10 bp per turn."),
("M-05", "medium", "Adenine pairs with thymine by:", ["2 hydrogen bonds", "3 hydrogen bonds", "A covalent bond", "An ionic bond"], "A=T."),
], SRQ=[
("M-06", "hard", "A DNA template strand reads 3′-TAC GGA TTC ACT-5′. Write (a) the mRNA (b) the coding strand (c) the tRNA anticodons (d) the polypeptide. (Codons: AUG Met, CCU Pro, AAG Lys, UGA stop.)", "(a) mRNA 5′-AUG CCU AAG UGA-3′. (b) Coding strand 5′-ATG CCT AAG TGA-3′. (c) Anticodons UAC, GGA, UUC (none for the stop codon). (d) Met-Pro-Lys."),
("M-05", "medium", "Describe the Watson-Crick model of DNA.", "Two antiparallel polynucleotide strands twisted into a double helix; sugar-phosphate backbone outside, bases inside; A pairs with T (2 H-bonds), G with C (3 H-bonds); diameter 2 nm, one turn 3.4 nm with 10 base pairs."),
], ERQ=[
("M-07", "hard", "Describe the initiation of transcription in prokaryotes and eukaryotes, with diagrams.", "Prokaryotes: RNA polymerase holoenzyme with sigma factor recognises the promoter (−10 and −35 regions), unwinds DNA and starts RNA synthesis; sigma then leaves. Eukaryotes: general transcription factors bind the TATA box of the promoter first, then RNA polymerase II joins to form the initiation complex; DNA unwinds and transcription begins. Diagrams: promoter, polymerase, transcription start site."),
("M-06", "medium", "Describe the process of translation (initiation, elongation and termination).", "Initiation: small ribosomal subunit binds mRNA, initiator tRNA (Met) pairs with AUG, large subunit joins. Elongation: tRNAs bring amino acids to the A site, peptide bonds form, ribosome moves one codon. Termination: stop codon (UAA, UAG, UGA) binds release factor, polypeptide is released and subunits separate."),
])

U[14] = dict(MCQ=[
("N-01", "medium", "Skin colour in humans, controlled by several genes, is an example of:", ["Polygenic inheritance", "Incomplete dominance", "Codominance", "Sex linkage"], "Many genes."),
("N-02", "medium", "When one gene masks the expression of another gene, it is called:", ["Epistasis", "Dominance", "Codominance", "Linkage"], "Gene interaction."),
("N-03", "medium", "Red and white snapdragons produce pink offspring. This shows:", ["Incomplete dominance", "Complete dominance", "Codominance", "Epistasis"], "Blending."),
("N-04", "easy", "The AB blood group is an example of:", ["Codominance", "Incomplete dominance", "Polygenic inheritance", "Epistasis"], "Both expressed."),
], MCQS=[
("N-05", "medium", "In humans, a male has the sex chromosomes:", ["XY", "XX", "XO", "XXY"], "Heterogametic."),
("N-05", "medium", "The sex of a child is determined by the:", ["Sperm, which carries X or Y", "Egg, which carries X or Y", "Mother's age", "Number of autosomes"], "Father's gamete."),
("N-06", "medium", "A person with Klinefelter's syndrome has the karyotype:", ["47, XXY", "45, XO", "47, XXX", "46, XY"], "Extra X."),
("N-06", "medium", "Klinefelter's syndrome results from:", ["Non-disjunction of sex chromosomes during meiosis", "A gene mutation on chromosome 21", "Infection", "Polygenic inheritance"], "Chromosomal error."),
("N-05", "medium", "The probability that a couple's child will be a boy is:", ["50%", "25%", "75%", "100%"], "X or Y sperm."),
], SRQ=[
("N-03", "medium", "Explain incomplete dominance with a cross between red and white snapdragons up to the F₂ generation.", "RR (red) × rr (white) → F₁ Rr pink. Rr × Rr → 1 RR red : 2 Rr pink : 1 rr white; phenotype and genotype ratios are both 1 : 2 : 1."),
("N-06", "easy", "What is non-disjunction? Name two disorders caused by it.", "Failure of chromosomes or chromatids to separate during meiosis, giving gametes with extra or missing chromosomes. Down's syndrome (trisomy 21), Klinefelter's (XXY), Turner's (XO)."),
], ERQ=[
("N-02", "hard", "Explain recessive epistasis with an example in animals and show the cross giving the modified Mendelian ratio.", "A homozygous recessive allele at one gene masks the other gene. Mouse coat colour: B (black) > b (brown); C allows pigment, cc gives albino whatever B/b is. BbCc × BbCc → 9 B_C_ black : 3 bbC_ brown : 4 (3 B_cc + 1 bbcc) albino = 9 : 3 : 4 instead of 9 : 3 : 3 : 1."),
("N-01", "medium", "Explain polygenic inheritance with an example. Why does it produce continuous variation?", "A trait controlled by several genes with additive effects, e.g. human skin colour or height (three genes A, B, C: each dominant allele adds pigment). Many combinations of alleles plus environmental effects give a range of phenotypes forming a bell-shaped (normal) distribution."),
])

U[15] = dict(MCQ=[
("O-01", "easy", "Sperm are stored and mature in the:", ["Epididymis", "Prostate gland", "Urethra", "Seminal vesicle only"], "Coiled tube."),
("O-02", "medium", "Testosterone is secreted by the:", ["Interstitial (Leydig) cells of the testes", "Sertoli cells", "Pituitary gland", "Prostate gland"], "Stimulated by LH."),
("O-03", "easy", "Implantation of the embryo occurs in the:", ["Uterus", "Ovary", "Oviduct", "Cervix"], "Endometrium."),
("O-04", "medium", "Ovulation is triggered by a surge of:", ["LH", "FSH alone", "Progesterone", "Testosterone"], "Mid-cycle."),
("O-04", "medium", "After ovulation, the corpus luteum mainly secretes:", ["Progesterone", "FSH", "LH", "Testosterone"], "Maintains endometrium."),
("O-02", "medium", "Sertoli cells in the testes are stimulated by:", ["FSH", "LH", "Oxytocin", "Prolactin"], "Spermatogenesis."),
], SRQ=[
("O-02", "medium", "Draw a flow chart of the hormonal control of the male reproductive system, showing feedback.", "Hypothalamus → GnRH → anterior pituitary → FSH and LH. LH → Leydig cells → testosterone; FSH (with testosterone) → Sertoli cells → spermatogenesis and inhibin. Testosterone inhibits the hypothalamus and pituitary (negative feedback); inhibin inhibits FSH secretion."),
("O-04", "medium", "Describe the role of FSH, LH, oestrogen and progesterone in the menstrual cycle.", "FSH: follicle growth and oestrogen secretion. Oestrogen: repairs endometrium, triggers LH surge. LH: ovulation and corpus luteum formation. Progesterone: maintains the endometrium; its fall leads to menstruation."),
], ERQ=[])
