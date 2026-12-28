# -*- coding: utf-8 -*-
"""KP (KPTBB) Biology Class 11 — English only. Written by PaperBank in our own words from the KPTBB Biology 11.
Format — MCQ: (sec, diff, q, [correct, w, w, w], why); SHORT: (sec, diff, q, ans); LONG: (sec, diff, part, q, ans)."""

SECS = {
 "1.1": "Cell Theory and Techniques in Cell Biology", "1.2": "Cell Wall and Plasma Membrane",
 "1.3": "Cytoplasm and Cell Organelles", "1.4": "Prokaryotic and Eukaryotic Cells",
 "2.1": "Water", "2.2": "Carbohydrates", "2.3": "Proteins", "2.4": "Lipids", "2.5": "Nucleic Acids",
 "3.1": "Characteristics of Enzymes", "3.2": "Mechanism of Enzyme Action", "3.3": "Factors Affecting Enzyme Activity",
 "3.4": "Enzyme Inhibition and Classification",
 "4.1": "ATP and Energy in Cells", "4.2": "Photosynthetic Pigments and Light Reactions",
 "4.3": "Calvin Cycle and Photorespiration", "4.4": "Cellular Respiration",
 "5.1": "Discovery and Structure of Viruses", "5.2": "Viral Replication", "5.3": "Viral Diseases, Viroids and Prions",
 "6.1": "Structure of Bacteria", "6.2": "Nutrition, Growth and Reproduction in Bacteria",
 "6.3": "Importance of Bacteria and Bacterial Diseases", "6.4": "Cyanobacteria",
 "7.1": "Protists: Major Groups", "7.2": "Importance of Protists", "7.3": "Fungi: Characteristics and Classification",
 "7.4": "Importance of Fungi",
 "8.1": "Bryophytes", "8.2": "Tracheophytes and Seedless Vascular Plants", "8.3": "Evolution of Leaf and Seed",
 "8.4": "Gymnosperms and Angiosperms",
 "9.1": "Criteria for Classification of Animals", "9.2": "Porifera, Cnidaria and Platyhelminthes",
 "9.3": "Nematoda, Annelida, Mollusca, Arthropoda and Echinodermata", "9.4": "Phylum Chordata",
 "10.1": "Transport of Water and Minerals", "10.2": "Transpiration and Stomata", "10.3": "Translocation of Food",
 "10.4": "Support in Plants", "10.5": "Growth, Plant Hormones and Photoperiodism",
 "11.1": "Digestion in the Mouth and Stomach", "11.2": "Small Intestine, Liver and Pancreas",
 "11.3": "Large Intestine and Digestive Disorders",
 "12.1": "Blood and Its Composition", "12.2": "Human Heart and Heartbeat",
 "12.3": "Blood Vessels, Blood Pressure and Lymphatic System", "12.4": "Disorders of the Circulatory System",
 "13.1": "Non-specific Defence Mechanisms", "13.2": "Specific Defence: Lymphocytes", "13.3": "Antibodies",
 "13.4": "Immunization and Immune Disorders",
}

U = {}

# ---------------------------------------------------------------- 1 Cell Structure and Function
U[1] = dict(MCQ=[
 ("1.1", "easy", "Which scientist concluded that all animals are made of cells?",
  ["Theodor Schwann", "Robert Hooke", "Rudolf Virchow", "Robert Brown"],
  "Schwann (1839) stated that animal bodies are composed of cells, as Schleiden did for plants."),
 ("1.1", "medium", "An electron microscope has a much higher resolving power than a light microscope because:",
  ["electrons have a much shorter wavelength than light", "it uses glass lenses of higher quality",
   "specimens are always stained with dyes", "it gives a coloured image"],
  "Resolution improves as the wavelength of the radiation used becomes shorter."),
 ("1.2", "easy", "The fluid mosaic model of the plasma membrane was proposed by:",
  ["Singer and Nicolson", "Watson and Crick", "Schleiden and Schwann", "Davson and Danielli"],
  "Singer and Nicolson proposed the fluid mosaic model in 1972."),
 ("1.2", "medium", "The middle lamella between two plant cells is mainly made of:",
  ["calcium and magnesium pectates", "cellulose", "lignin", "chitin"],
  "Pectates of calcium and magnesium cement adjacent plant cells together."),
 ("1.3", "medium", "Microtubules of the cytoskeleton are made of the protein:",
  ["tubulin", "actin", "keratin", "myosin"],
  "Microtubules are hollow tubes built from tubulin subunits."),
 ("1.4", "medium", "The ribosomes of a prokaryotic cell are of the type:",
  ["70S", "80S", "60S", "40S"],
  "Prokaryotes have smaller 70S ribosomes; eukaryotic cytoplasm has 80S ribosomes."),
 ("1.3", "hard", "Which eukaryotic organelle contains its own circular DNA and 70S ribosomes?",
  ["Mitochondrion", "Golgi apparatus", "Lysosome", "Endoplasmic reticulum"],
  "Mitochondria (and chloroplasts) are semi-autonomous, with their own DNA and 70S ribosomes."),
], SHORT=[
 ("1.1", "easy", "Differentiate between magnification and resolution of a microscope.",
  "Magnification is how many times larger the image is than the actual object. Resolution (resolving power) is the "
  "ability to show two very close points as separate. A light microscope resolves about 0.2 μm, while an electron "
  "microscope resolves about 0.2 nm. Magnifying beyond the resolution limit gives no extra detail."),
 ("1.3", "medium", "Write the functions of smooth endoplasmic reticulum.",
  "Smooth ER has no ribosomes. It synthesizes lipids such as phospholipids and steroid hormones, detoxifies drugs and "
  "poisons (especially in liver cells), stores and releases calcium ions in muscle cells (sarcoplasmic reticulum) and "
  "helps in the metabolism of carbohydrates such as glycogen breakdown."),
 ("1.4", "easy", "Give four differences between prokaryotic and eukaryotic cells.",
  "1. Prokaryotes have no true nucleus (DNA lies in a nucleoid); eukaryotes have a nucleus bounded by a nuclear envelope. "
  "2. Prokaryotes lack membrane-bound organelles such as mitochondria and ER; eukaryotes have them. "
  "3. Prokaryotic ribosomes are 70S; eukaryotic cytoplasmic ribosomes are 80S. "
  "4. Prokaryotic DNA is a single circular molecule without histones; eukaryotic DNA is linear, in several chromosomes with histones."),
 ("1.2", "medium", "What is meant by the selectively permeable nature of the plasma membrane?",
  "The plasma membrane allows some substances to pass through it while stopping others. Small non-polar molecules such as "
  "O₂ and CO₂ diffuse through the lipid bilayer easily, while ions and large polar molecules such as glucose need channel "
  "or carrier proteins. In this way the membrane controls the composition of the cell's interior."),
], LONG=[
 ("1.3", "medium", "b", "Describe the cytoskeleton of a eukaryotic cell and give its functions.",
  "The cytoskeleton is a network of protein fibres in the cytoplasm. 1. Microtubules: hollow tubes about 25 nm wide made of "
  "tubulin; they form the spindle during cell division, the core of cilia, flagella and centrioles, and act as tracks for "
  "moving vesicles and organelles. 2. Microfilaments: solid fibres about 7 nm wide made of actin; with myosin they cause "
  "muscle contraction, cytoplasmic streaming, amoeboid movement and division of the cytoplasm. 3. Intermediate filaments: "
  "about 8–12 nm, rope-like (e.g. keratin); they give mechanical strength and anchor the nucleus. Functions: maintains cell "
  "shape, supports the cell, helps in movement of the cell and of organelles, and positions organelles."),
 ("1.3", "easy", "b", "Describe the structure and functions of mitochondria.",
  "Structure: rod-shaped or oval organelles bounded by two membranes. The outer membrane is smooth; the inner membrane is "
  "folded into cristae which bear stalked particles (ATP synthase / F₁ particles). The space inside is the matrix, which "
  "contains enzymes of the Krebs cycle, circular DNA and 70S ribosomes, so mitochondria are semi-autonomous. "
  "Functions: site of aerobic respiration — the Krebs cycle occurs in the matrix and the electron transport chain with "
  "oxidative phosphorylation on the cristae — producing most of the cell's ATP; hence called the powerhouse of the cell."),
 ("1.2", "medium", "b", "Describe the structure of the cell wall of a plant cell.",
  "The plant cell wall has three layers. 1. Middle lamella: the outermost layer shared by neighbouring cells, made of calcium "
  "and magnesium pectates; it cements cells together. 2. Primary wall: formed first, inside the middle lamella; thin and "
  "elastic, made of cellulose microfibrils in a matrix of hemicellulose and pectin; allows the cell to grow. 3. Secondary "
  "wall: laid down inside the primary wall after growth stops, in cells such as xylem and sclerenchyma; thick and rigid, "
  "with layers of cellulose and lignin. Pits and plasmodesmata connect adjacent cells. The wall gives shape, support and "
  "protection and prevents bursting of the cell in water."),
 ("1.2", "hard", "a", "Describe the fluid mosaic model of the plasma membrane. Give the functions of the plasma membrane.",
  "Proposed by Singer and Nicolson (1972). 1. Lipid bilayer: two layers of phospholipids with hydrophilic phosphate heads "
  "facing the watery outside and inside, and hydrophobic fatty-acid tails facing each other in the middle. 2. Proteins: "
  "integral (intrinsic) proteins span the bilayer and form channels and carriers; peripheral (extrinsic) proteins lie on "
  "the surfaces. They are scattered like tiles of a mosaic. 3. Cholesterol among the phospholipids of animal cells "
  "regulates fluidity and stability. 4. Carbohydrate chains attached to proteins and lipids (glycoproteins, glycolipids) "
  "form the glycocalyx on the outer surface. The membrane is 'fluid' because lipids and many proteins move sideways. "
  "Functions: forms the boundary of the cell; is selectively permeable; transports substances by diffusion, facilitated "
  "diffusion, active transport, endocytosis and exocytosis; its receptors receive hormones and signals; glycoproteins "
  "allow cell recognition; some proteins act as enzymes."),
])

# ---------------------------------------------------------------- 2 Biological Molecules
U[2] = dict(MCQ=[
 ("2.1", "easy", "The high specific heat of water is mainly due to:",
  ["hydrogen bonds between its molecules", "covalent bonds between its molecules", "its low density", "its ionic nature"],
  "Much heat is needed to break hydrogen bonds before water molecules move faster."),
 ("2.2", "easy", "Glucose is classified as:",
  ["an aldohexose", "a ketohexose", "an aldopentose", "a ketopentose"],
  "Glucose has six carbons and an aldehyde group."),
 ("2.2", "medium", "Cellulose is a polymer of:",
  ["β-glucose", "α-glucose", "fructose", "galactose"],
  "Cellulose consists of β-glucose units joined by β-1,4 glycosidic bonds."),
 ("2.2", "hard", "Which of the following is a non-reducing sugar?",
  ["Sucrose", "Maltose", "Lactose", "Glucose"],
  "In sucrose the reducing groups of glucose and fructose are both used in the glycosidic bond."),
 ("2.3", "medium", "A peptide bond is formed between:",
  ["the carboxyl group of one amino acid and the amino group of another", "two amino groups",
   "two carboxyl groups", "the R groups of two amino acids"],
  "Condensation of –COOH and –NH₂ of two amino acids forms a peptide (–CO–NH–) bond."),
 ("2.4", "medium", "A phospholipid molecule contains glycerol, a phosphate group and:",
  ["two fatty acids", "three fatty acids", "one fatty acid", "four fatty acids"],
  "In a phospholipid one fatty acid of a triglyceride is replaced by a phosphate group."),
 ("2.5", "medium", "The number of hydrogen bonds between guanine and cytosine in DNA is:",
  ["three", "two", "one", "four"],
  "G pairs with C by three hydrogen bonds; A pairs with T by two."),
], SHORT=[
 ("2.1", "easy", "Why is water called a universal solvent? Give two biological roles of this property.",
  "Water is polar, so it dissolves more substances than any other liquid: ions and polar molecules are surrounded by water "
  "molecules and separate. Roles: most chemical reactions of the cell take place in aqueous solution; dissolved substances "
  "such as glucose, salts and urea are transported in blood, lymph, xylem and phloem."),
 ("2.2", "medium", "Differentiate between starch and glycogen.",
  "Both are polymers of α-glucose. Starch is the storage carbohydrate of plants, made of amylose (unbranched) and "
  "amylopectin (branched), and gives a blue-black colour with iodine. Glycogen is the storage carbohydrate of animals and "
  "fungi, stored in liver and muscles; it is more highly branched than amylopectin and gives a red-brown colour with iodine."),
 ("2.4", "easy", "What are saturated and unsaturated fatty acids? Give one example of each.",
  "Saturated fatty acids have only single bonds between carbon atoms, so they carry the maximum number of hydrogen atoms, "
  "e.g. palmitic acid and stearic acid; fats made of them are usually solid. Unsaturated fatty acids have one or more "
  "C=C double bonds, e.g. oleic acid and linoleic acid; they form oils that are liquid at room temperature."),
 ("2.5", "medium", "Give four differences between DNA and RNA.",
  "1. DNA contains deoxyribose sugar; RNA contains ribose. 2. DNA has thymine; RNA has uracil instead. "
  "3. DNA is usually double-stranded (double helix); RNA is usually single-stranded. 4. DNA is found mainly in the nucleus "
  "and carries genetic information; RNA (mRNA, tRNA, rRNA) is found in nucleus and cytoplasm and works in protein synthesis."),
], LONG=[
 ("2.2", "medium", "a", "What are monosaccharides? Describe their classification, the structure of glucose and their importance.",
  "Monosaccharides are the simplest sugars, with general formula (CH₂O)ₙ where n = 3 to 7; they cannot be hydrolysed into "
  "smaller sugars. They are sweet, crystalline, soluble in water and reducing. Classification: by number of carbons — "
  "trioses (glyceraldehyde, dihydroxyacetone), pentoses (ribose, deoxyribose, ribulose), hexoses (glucose, fructose, "
  "galactose); by functional group — aldoses (aldehyde group, e.g. glucose) and ketoses (ketone group, e.g. fructose). "
  "Glucose (C₆H₁₂O₆): in the open-chain form C-1 carries the aldehyde group. In water the OH on C-5 reacts with C-1 to form "
  "a six-membered pyranose ring; if the OH on C-1 lies below the ring it is α-glucose, if above it is β-glucose. Fructose "
  "forms a five-membered furanose ring. Importance: glucose is the main respiratory fuel; monosaccharides are the units of "
  "disaccharides and polysaccharides (starch, glycogen, cellulose); ribose and deoxyribose are parts of RNA, DNA and ATP; "
  "ribulose bisphosphate accepts CO₂ in photosynthesis."),
 ("2.3", "medium", "a", "Describe the four levels of structure of proteins.",
  "1. Primary structure: the sequence of amino acids in a polypeptide chain, held by peptide bonds; it decides all higher "
  "levels (e.g. insulin has 51 amino acids in two chains). 2. Secondary structure: regular coiling or folding of the chain "
  "into an α-helix or β-pleated sheet, held by hydrogen bonds between C=O and N–H groups of the backbone (e.g. keratin, "
  "silk fibroin). 3. Tertiary structure: further folding of the chain into a specific three-dimensional globular shape, "
  "held by hydrogen bonds, ionic bonds, disulphide bridges and hydrophobic interactions between R groups (e.g. myoglobin, "
  "enzymes). 4. Quaternary structure: two or more polypeptide chains joined together, e.g. haemoglobin with two α and two β "
  "chains and four haem groups. Loss of this shape by heat or pH (denaturation) destroys the protein's function."),
 ("2.5", "hard", "a", "Describe the Watson and Crick model of the structure of DNA.",
  "Proposed by Watson and Crick in 1953, using X-ray diffraction data of Franklin and Wilkins and Chargaff's rules. "
  "1. DNA is a polymer of deoxyribonucleotides; each nucleotide has deoxyribose, a phosphate and a nitrogenous base "
  "(adenine, guanine, cytosine or thymine). 2. Two polynucleotide strands are twisted around each other in a right-handed "
  "double helix. 3. The sugar-phosphate backbones are on the outside; the bases project inward. 4. The strands are "
  "antiparallel: one runs 5'→3', the other 3'→5'. 5. Bases pair complementarily: A with T by two hydrogen bonds and G with "
  "C by three hydrogen bonds, so A = T and G = C in amount. 6. The helix is about 2 nm wide; one complete turn is 3.4 nm "
  "long and contains 10 base pairs, 0.34 nm apart. Significance: complementary pairing explains how DNA is copied "
  "(semi-conservative replication) and how the base sequence stores genetic information."),
 ("2.4", "easy", "b", "What are acylglycerols? Describe how a triglyceride is formed and differentiate between fats and oils.",
  "Acylglycerols are esters of glycerol with fatty acids (mono-, di- and triglycerides). Formation: one glycerol molecule "
  "(with three –OH groups) reacts with three fatty acid molecules; the –OH of glycerol and –COOH of each fatty acid join "
  "by condensation forming three ester bonds and releasing three molecules of water. Fats contain mostly saturated fatty "
  "acids, are solid at room temperature and are mostly of animal origin (e.g. butter, ghee). Oils contain more unsaturated "
  "fatty acids, are liquid at room temperature and are mostly of plant origin (e.g. olive and sunflower oil)."),
])

# ---------------------------------------------------------------- 3 Enzymes
U[3] = dict(MCQ=[
 ("3.1", "easy", "The protein part of a conjugated enzyme is called:",
  ["apoenzyme", "holoenzyme", "coenzyme", "prosthetic group"],
  "Apoenzyme + cofactor = holoenzyme (the active enzyme)."),
 ("3.2", "easy", "The lock-and-key model of enzyme action was proposed by:",
  ["Emil Fischer", "Daniel Koshland", "Louis Pasteur", "Eduard Buchner"],
  "Emil Fischer proposed the lock-and-key model in 1894."),
 ("3.1", "medium", "A non-protein organic group that is tightly and permanently bound to an enzyme is called a:",
  ["prosthetic group", "coenzyme", "activator", "substrate"],
  "Prosthetic groups are firmly attached, while coenzymes are loosely attached."),
 ("3.4", "medium", "A competitive inhibitor binds to the:",
  ["active site of the enzyme", "allosteric site of the enzyme", "product of the reaction", "coenzyme only"],
  "A competitive inhibitor resembles the substrate and occupies the active site."),
 ("3.3", "medium", "The optimum pH of pepsin is about:",
  ["2", "7", "8", "10"],
  "Pepsin works in the acidic stomach, with optimum pH about 2."),
 ("3.3", "hard", "When all active sites of the enzyme molecules are occupied, further increase in substrate concentration:",
  ["does not increase the rate of reaction", "doubles the rate of reaction",
   "denatures the enzyme", "lowers the activation energy further"],
  "At saturation the enzyme works at its maximum rate, so extra substrate has no effect."),
], SHORT=[
 ("3.1", "easy", "What are cofactors? Name their types.",
  "Cofactors are non-protein substances needed by some enzymes for activity. Types: 1. Inorganic ions (activators) such as "
  "Mg²⁺, Zn²⁺ and Cl⁻ (e.g. Cl⁻ for salivary amylase). 2. Prosthetic groups: organic groups tightly bound to the enzyme, "
  "e.g. haem in catalase. 3. Coenzymes: organic molecules loosely attached, often derived from vitamins, e.g. NAD⁺ and FAD."),
 ("3.2", "medium", "What is activation energy? How do enzymes affect it?",
  "Activation energy is the minimum energy that reacting molecules need before a reaction can start. Enzymes lower the "
  "activation energy by binding the substrate at the active site to form an enzyme-substrate complex, which strains bonds "
  "or brings reactants close together. Thus the reaction proceeds quickly at body temperature without changing the "
  "overall energy change of the reaction."),
 ("3.3", "medium", "How does temperature affect the activity of an enzyme?",
  "As temperature rises, molecules move faster and collide more often, so the rate increases (roughly doubling for each "
  "10 °C rise) up to the optimum temperature, about 37 °C for most human enzymes. Above the optimum, hydrogen and other "
  "bonds holding the enzyme's shape break, the active site changes and the enzyme is denatured, so the rate falls sharply. "
  "At low temperatures enzymes are inactive but not destroyed."),
 ("3.4", "hard", "How are enzymes classified on the basis of the reaction they catalyse? Name the six classes.",
  "Enzymes are grouped into six classes by the type of reaction: 1. Oxidoreductases — oxidation-reduction (e.g. dehydrogenases). "
  "2. Transferases — transfer of a group from one molecule to another (e.g. kinases). 3. Hydrolases — hydrolysis "
  "(e.g. amylase, lipase). 4. Lyases — removal or addition of groups without hydrolysis, forming double bonds (e.g. "
  "decarboxylases). 5. Isomerases — rearrangement within a molecule. 6. Ligases — joining two molecules using ATP "
  "(e.g. DNA ligase)."),
], LONG=[
 ("3.2", "medium", "b", "Compare the lock-and-key model and the induced-fit model of enzyme action.",
  "Lock-and-key model (Emil Fischer, 1894): the active site has a fixed, rigid shape that exactly fits the substrate, as "
  "a key fits only its own lock. The enzyme-substrate complex forms, products are released and the enzyme is unchanged. "
  "It explains the specificity of enzymes but cannot explain why some enzymes act on several related substrates. "
  "Induced-fit model (Daniel Koshland, 1958): the active site is flexible; when the substrate binds, the active site "
  "changes its shape to fit the substrate closely, like a glove fitting a hand. This change also puts strain on the "
  "substrate's bonds, helping catalysis. It explains broad specificity and the effect of some inhibitors and activators."),
 ("3.3", "medium", "b", "Explain the effect of substrate concentration and enzyme concentration on the rate of an enzyme-catalysed reaction.",
  "Substrate concentration: at a fixed enzyme amount, the rate increases with substrate concentration because more "
  "enzyme-substrate complexes form. At higher concentrations the increase becomes smaller, and finally all active sites "
  "are occupied (saturation); the rate then stays constant at its maximum (Vmax), and the curve levels off. "
  "Enzyme concentration: if substrate is in excess, the rate is directly proportional to the amount of enzyme, because "
  "more active sites are available; the graph is a straight line. If substrate becomes limiting, the rate stops rising."),
 ("3.3", "easy", "b", "Explain the effect of pH on enzyme activity. Give examples of optimum pH.",
  "Every enzyme works best at a particular pH called its optimum pH. A change in pH alters the charges (ionization) of "
  "amino-acid R groups, especially at the active site, so the shape of the enzyme and its binding with the substrate "
  "change and activity falls. Small changes are reversible; extreme pH breaks bonds and denatures the enzyme permanently. "
  "Examples: pepsin about pH 2 (stomach), salivary amylase about 6.8 (mouth), trypsin about 8 (small intestine)."),
 ("3.4", "hard", "a", "What are enzyme inhibitors? Describe irreversible and reversible (competitive and non-competitive) inhibition with examples.",
  "Inhibitors are substances that reduce or stop the activity of an enzyme. 1. Irreversible inhibitors bind permanently, "
  "often by covalent bonds, to the active site or another essential group and destroy the enzyme's activity, e.g. cyanide "
  "inhibits cytochrome oxidase of respiration; nerve gases and organophosphate pesticides inhibit acetylcholinesterase; "
  "heavy metals such as mercury and lead. 2. Reversible inhibitors bind loosely and can be removed. (a) Competitive "
  "inhibition: the inhibitor resembles the substrate and competes for the active site; it can be overcome by increasing "
  "substrate concentration, e.g. malonate inhibits succinate dehydrogenase by competing with succinate. (b) Non-competitive "
  "inhibition: the inhibitor binds at a site other than the active site (allosteric site), changing the shape of the "
  "enzyme so the substrate cannot be converted; adding more substrate does not remove the effect. Inhibitors also act in "
  "feedback control of metabolic pathways and are the basis of many drugs and poisons."),
])

# ---------------------------------------------------------------- 4 Bioenergetics
U[4] = dict(MCQ=[
 ("4.2", "easy", "The light-dependent reactions of photosynthesis take place in the:",
  ["thylakoid membranes", "stroma", "cytoplasm", "mitochondrial matrix"],
  "Pigments, photosystems and electron carriers lie in the thylakoid membranes."),
 ("4.3", "easy", "In the Calvin cycle, CO₂ is accepted by:",
  ["ribulose bisphosphate", "phosphoglycerate", "oxaloacetate", "pyruvate"],
  "RuBisCO joins CO₂ to the five-carbon ribulose bisphosphate (RuBP)."),
 ("4.4", "easy", "Glycolysis takes place in the:",
  ["cytoplasm", "mitochondrial matrix", "inner mitochondrial membrane", "chloroplast"],
  "Glycolysis enzymes are present in the cytosol."),
 ("4.2", "medium", "Chlorophyll a absorbs light most strongly in the:",
  ["blue-violet and red regions", "green and yellow regions", "orange and green regions", "infrared region only"],
  "Chlorophyll absorbs blue-violet and red light and reflects green."),
 ("4.3", "medium", "The first stable product of CO₂ fixation in C₃ plants is:",
  ["3-phosphoglycerate", "glucose", "oxaloacetate", "glyceraldehyde phosphate"],
  "The unstable six-carbon compound splits into two molecules of 3-phosphoglycerate (PGA)."),
 ("4.2", "medium", "The oxygen released during photosynthesis comes from:",
  ["water", "carbon dioxide", "glucose", "chlorophyll"],
  "Photolysis of water at photosystem II releases O₂."),
 ("4.3", "hard", "To fix one molecule of CO₂ in the Calvin cycle, the number of ATP and NADPH used is:",
  ["3 ATP and 2 NADPH", "2 ATP and 3 NADPH", "2 ATP and 2 NADPH", "3 ATP and 3 NADPH"],
  "Fixing 3 CO₂ uses 9 ATP and 6 NADPH, i.e. 3 ATP and 2 NADPH per CO₂."),
], SHORT=[
 ("4.1", "easy", "What is ATP? Why is it called the energy currency of the cell?",
  "ATP (adenosine triphosphate) is a nucleotide made of adenine, ribose and three phosphate groups. Hydrolysis of its "
  "terminal phosphate bond releases about 30.5 kJ mol⁻¹ (7.3 kcal) of energy (ATP → ADP + Pi). It is called energy "
  "currency because it is made in respiration and photosynthesis and is 'spent' in almost all energy-requiring "
  "activities such as muscle contraction, active transport and synthesis of molecules."),
 ("4.2", "medium", "Differentiate between cyclic and non-cyclic photophosphorylation.",
  "Non-cyclic: involves both photosystems II and I; electrons from water flow to NADP⁺ and do not return; produces ATP, "
  "NADPH and O₂ (from photolysis of water). Cyclic: involves only photosystem I; electrons from P700 pass through the "
  "electron transport chain and return to P700; produces only ATP, with no NADPH and no O₂."),
 ("4.4", "medium", "Differentiate between alcoholic fermentation and lactic acid fermentation.",
  "Both are anaerobic and produce 2 ATP per glucose by glycolysis. In alcoholic fermentation (yeast, some bacteria) "
  "pyruvate is converted to ethanol and CO₂. In lactic acid fermentation (muscle cells during heavy exercise, some "
  "bacteria) pyruvate is reduced to lactic acid and no CO₂ is released. In both, NADH is reoxidized to NAD⁺ so glycolysis can continue."),
 ("4.4", "hard", "What is the link reaction (pyruvate oxidation)? Where does it occur?",
  "In the matrix of mitochondria each pyruvate (3C) from glycolysis loses one CO₂ (decarboxylation) and is oxidized, "
  "reducing NAD⁺ to NADH. The remaining two-carbon acetyl group joins coenzyme A to form acetyl CoA, which enters the "
  "Krebs cycle. Per glucose, 2 pyruvate give 2 acetyl CoA, 2 CO₂ and 2 NADH."),
], LONG=[
 ("4.3", "medium", "b", "What is photorespiration? Why is it considered a wasteful process?",
  "Photorespiration is the light-dependent uptake of O₂ and release of CO₂ in photosynthesizing cells, caused by the "
  "oxygenase activity of RuBisCO. When O₂ concentration is high and CO₂ low (e.g. hot, dry days with closed stomata), "
  "RuBisCO combines RuBP with O₂ instead of CO₂, forming one 3-phosphoglycerate and one two-carbon phosphoglycolate. "
  "Glycolate passes to peroxisomes and then mitochondria, where it is converted to glycine; two glycines form serine and "
  "release CO₂ (and NH₃). Wasteful because: it releases previously fixed carbon as CO₂, consumes ATP and NADPH, produces "
  "no ATP or sugar, and can reduce the photosynthetic output of C₃ plants by about 25%. C₄ plants largely avoid it."),
 ("4.4", "medium", "b", "Describe the Krebs cycle.",
  "The Krebs (citric acid) cycle occurs in the mitochondrial matrix. 1. Acetyl CoA (2C) combines with oxaloacetate (4C) "
  "to form citrate (6C). 2. Citrate is rearranged to isocitrate. 3. Isocitrate is oxidized and decarboxylated to "
  "α-ketoglutarate (5C), releasing CO₂ and forming NADH. 4. α-Ketoglutarate is oxidized and decarboxylated to succinyl CoA "
  "(4C), releasing CO₂ and NADH. 5. Succinyl CoA forms succinate, producing one ATP (GTP). 6. Succinate is oxidized to "
  "fumarate, forming FADH₂. 7. Fumarate takes up water to form malate. 8. Malate is oxidized to oxaloacetate, forming "
  "NADH; oxaloacetate is regenerated. Per turn: 2 CO₂, 3 NADH, 1 FADH₂, 1 ATP; per glucose the cycle turns twice."),
 ("4.2", "easy", "b", "Describe the photosynthetic pigments and their role in photosynthesis.",
  "1. Chlorophyll a: blue-green; the primary pigment, present in the reaction centres (P680 of PS II, P700 of PS I); "
  "absorbs mainly blue-violet and red light. 2. Chlorophyll b: yellow-green; accessory pigment differing from "
  "chlorophyll a by a –CHO group in place of –CH₃; widens the range of light absorbed. 3. Carotenoids: carotenes (orange) "
  "and xanthophylls (yellow); absorb blue-violet light, pass energy to chlorophyll a and protect chlorophyll from damage "
  "by strong light. Pigments are grouped in antenna complexes of photosystems in thylakoid membranes, which funnel "
  "absorbed energy to the reaction centre chlorophyll a. The absorption spectrum of pigments matches the action spectrum "
  "of photosynthesis, showing these wavelengths drive the process."),
 ("4.3", "hard", "a", "Describe the light-independent reactions (Calvin cycle) of photosynthesis.",
  "The Calvin cycle occurs in the stroma of chloroplasts and uses ATP and NADPH from the light reactions. It has three "
  "phases (for 3 CO₂): 1. Carbon fixation: RuBisCO combines 3 CO₂ with 3 RuBP (5C); the unstable 6C compounds split into "
  "6 molecules of 3-phosphoglycerate (PGA). 2. Reduction: 6 PGA are phosphorylated by 6 ATP to 1,3-bisphosphoglycerate, "
  "which is reduced by 6 NADPH to 6 glyceraldehyde-3-phosphate (G3P/PGAL). One G3P leaves the cycle as net product and is "
  "used to make glucose, sucrose, starch and other compounds. 3. Regeneration of RuBP: the remaining 5 G3P are rearranged, "
  "using 3 ATP, into 3 RuBP so the cycle continues. Total for one G3P: 3 CO₂, 9 ATP and 6 NADPH; for one glucose "
  "(two G3P): 6 CO₂, 18 ATP and 12 NADPH."),
])

# ---------------------------------------------------------------- 5 Acellular Life
U[5] = dict(MCQ=[
 ("5.1", "easy", "Viruses were first discovered by Ivanowsky while studying a disease of:",
  ["tobacco", "potato", "wheat", "tomato"],
  "In 1892 Ivanowsky showed that the agent of tobacco mosaic disease passed through bacterial filters."),
 ("5.1", "easy", "The protein coat of a virus is called the:",
  ["capsid", "envelope", "capsule", "cell wall"],
  "The capsid is made of protein subunits called capsomeres."),
 ("5.1", "medium", "The genetic material of bacteriophage T4 is:",
  ["double-stranded DNA", "single-stranded RNA", "double-stranded RNA", "single-stranded DNA"],
  "T-even phages contain linear double-stranded DNA in the head."),
 ("5.2", "medium", "In the lysogenic cycle, viral DNA integrated into the bacterial chromosome is called a:",
  ["prophage", "capsomere", "plasmid", "virion"],
  "Phage DNA inserted in the host chromosome is a prophage, copied with the host DNA."),
 ("5.3", "medium", "The enzyme that HIV uses to make DNA from its RNA is:",
  ["reverse transcriptase", "DNA ligase", "RNA polymerase", "lysozyme"],
  "HIV is a retrovirus; reverse transcriptase copies RNA into DNA."),
 ("5.3", "hard", "Viroids differ from viruses because they lack:",
  ["a protein coat", "nucleic acid", "the ability to infect cells", "the ability to replicate"],
  "Viroids are naked, small circular RNA molecules without a capsid."),
], SHORT=[
 ("5.1", "easy", "Why are viruses regarded as being on the borderline between living and non-living?",
  "Living characters: they contain nucleic acid (DNA or RNA), reproduce inside host cells, mutate and show heredity. "
  "Non-living characters: outside a host they are inert particles that can be crystallized, have no cytoplasm, ribosomes "
  "or enzymes for metabolism, and do not grow or respire. Hence they are called obligate intracellular parasites at the boundary of life."),
 ("5.2", "medium", "Differentiate between lytic and lysogenic cycles of a bacteriophage.",
  "In the lytic cycle the phage DNA takes over the host, many new phages are made and the host cell bursts (lysis) to "
  "release them; such phages are virulent. In the lysogenic cycle the phage DNA becomes integrated into the host "
  "chromosome as a prophage and is copied along with host DNA without killing the cell; such phages are temperate. "
  "Later the prophage may come out and enter the lytic cycle."),
 ("5.3", "medium", "What are prions? Name one disease caused by them.",
  "Prions are infectious particles made only of protein, without nucleic acid. They are misfolded forms of a normal brain "
  "protein which convert normal protein molecules into the abnormal shape, causing degeneration of nerve tissue. Diseases: "
  "mad cow disease (bovine spongiform encephalopathy), scrapie in sheep, Creutzfeldt-Jakob disease and kuru in humans."),
 ("5.3", "easy", "How is hepatitis B transmitted? Give two preventive measures.",
  "Hepatitis B virus spreads through infected blood and body fluids: transfusion of unscreened blood, shared or reused "
  "syringes and razors, unsterilized surgical and dental instruments, sexual contact and from mother to baby at birth. "
  "Prevention: vaccination against hepatitis B; screening of blood before transfusion; use of disposable syringes and "
  "sterilized instruments; not sharing razors or toothbrushes."),
], LONG=[
 ("5.2", "medium", "a", "Describe the structure of bacteriophage T4 and its lytic cycle.",
  "Structure: a tadpole-shaped virus. The head is a polyhedral (icosahedral) protein capsid containing double-stranded "
  "DNA. A collar joins the head to a tail, which has a hollow core surrounded by a contractile sheath. The tail ends in a "
  "base plate bearing tail pins and six long tail fibres. Lytic cycle: 1. Attachment: tail fibres bind to specific "
  "receptor sites on the bacterial cell wall. 2. Penetration: an enzyme (lysozyme) of the tail weakens the wall, the sheath "
  "contracts and the core injects the DNA into the cell; the empty capsid stays outside. 3. Replication: phage DNA takes "
  "control, host DNA is broken down, and the host machinery makes copies of phage DNA and phage proteins. 4. Assembly: "
  "heads, tails and DNA are assembled into new phages. 5. Release: phage lysozyme breaks the cell wall, the cell bursts and "
  "about 100–200 new phages are released to infect other bacteria. The whole cycle takes about 20–30 minutes."),
 ("5.3", "hard", "b", "Describe how HIV multiplies inside a human helper T cell.",
  "1. Attachment: glycoprotein (gp120) on the HIV envelope binds to CD4 receptors on the helper T cell. 2. Entry: the "
  "envelope fuses with the cell membrane and the capsid enters; the RNA and enzymes are released. 3. Reverse "
  "transcription: reverse transcriptase makes a DNA copy of the viral RNA, then double-stranded DNA. 4. Integration: "
  "integrase inserts the viral DNA into the host chromosome as a provirus. 5. Synthesis: the provirus is transcribed into "
  "viral RNA and mRNA; viral proteins are made and cut by protease. 6. Assembly and budding: new viruses assemble and bud "
  "out, taking an envelope from the host membrane. Destruction of helper T cells weakens immunity, leading to AIDS."),
])

# ---------------------------------------------------------------- 6 Prokaryotes
U[6] = dict(MCQ=[
 ("6.1", "easy", "The cell wall of bacteria is mainly made of:",
  ["peptidoglycan", "cellulose", "chitin", "pectin"],
  "Bacterial cell walls contain peptidoglycan (murein)."),
 ("6.1", "medium", "After Gram staining, Gram-positive bacteria appear:",
  ["purple", "pink", "green", "colourless"],
  "Their thick peptidoglycan wall retains the crystal violet-iodine complex."),
 ("6.1", "easy", "Spherical bacteria arranged in chains are called:",
  ["streptococci", "staphylococci", "diplococci", "bacilli"],
  "Strepto- means chain; staphylo- means grape-like cluster."),
 ("6.2", "medium", "Endospore formation in bacteria is mainly a means of:",
  ["surviving unfavourable conditions", "sexual reproduction", "increasing number rapidly", "obtaining food"],
  "One cell forms one endospore, so it is for survival, not multiplication."),
 ("6.2", "medium", "Transfer of DNA from one bacterium to another through a sex pilus is called:",
  ["conjugation", "transformation", "transduction", "binary fission"],
  "Conjugation needs direct contact through a pilus."),
 ("6.3", "easy", "The bacterium that fixes nitrogen in the root nodules of leguminous plants is:",
  ["Rhizobium", "Escherichia coli", "Streptococcus", "Clostridium tetani"],
  "Rhizobium lives symbiotically in legume root nodules and fixes atmospheric nitrogen."),
 ("6.4", "hard", "In cyanobacteria such as Nostoc, heterocysts are specialized for:",
  ["nitrogen fixation", "photosynthesis", "sexual reproduction", "storage of starch"],
  "Thick-walled heterocysts provide an oxygen-poor site for the nitrogenase enzyme."),
], SHORT=[
 ("6.1", "medium", "What is a bacterial capsule? Give its functions.",
  "A capsule is a thick, sticky layer of polysaccharide (sometimes polypeptide) outside the cell wall of some bacteria; a "
  "loose, thin layer is called a slime layer. Functions: protects the bacterium from drying, from phagocytosis by white "
  "blood cells and from antibiotics; helps the bacterium stick to surfaces and host tissues; makes pathogenic bacteria more virulent."),
 ("6.2", "easy", "Define binary fission and generation time in bacteria.",
  "Binary fission is the asexual reproduction of a bacterium in which the circular DNA replicates and the cell divides "
  "into two identical daughter cells. Generation time is the time taken by a bacterial population to double in number "
  "(i.e. for one cell to divide into two); under ideal conditions it can be about 20 minutes, e.g. in E. coli."),
 ("6.3", "easy", "Give two useful and two harmful roles of bacteria.",
  "Useful: decomposers recycle nutrients by breaking down dead matter; nitrogen-fixing bacteria (Rhizobium) increase soil "
  "fertility; Lactobacillus converts milk into yoghurt; bacteria are used to make antibiotics, vitamins and insulin "
  "(genetic engineering). Harmful: cause diseases such as typhoid, cholera, tuberculosis and pneumonia in humans and "
  "citrus canker in plants; spoil food; denitrifying bacteria reduce soil nitrogen."),
 ("6.4", "medium", "Write four characteristics of cyanobacteria.",
  "1. They are prokaryotic, unicellular, colonial or filamentous organisms (e.g. Nostoc, Anabaena). 2. They carry out "
  "oxygen-releasing photosynthesis with chlorophyll a and phycobilin pigments (phycocyanin gives the blue-green colour), "
  "without chloroplasts. 3. Many fix atmospheric nitrogen in heterocysts. 4. They have a gelatinous sheath, lack flagella "
  "and reproduce asexually by fission, fragmentation (hormogonia) and akinetes."),
], LONG=[
 ("6.1", "easy", "a", "Describe the structure of a typical bacterial cell with the help of a labelled diagram.",
  "(Diagram: rod-shaped cell showing capsule, cell wall, plasma membrane, cytoplasm, ribosomes, nucleoid, plasmid, "
  "flagellum, pili.) 1. Capsule or slime layer: outer protective sticky layer in some bacteria. 2. Cell wall: rigid, made "
  "of peptidoglycan; thick in Gram-positive, thin with an outer membrane in Gram-negative bacteria; gives shape. "
  "3. Plasma membrane: phospholipid bilayer with proteins; carries respiratory enzymes; infoldings called mesosomes may "
  "help in respiration and cell division. 4. Cytoplasm: contains 70S ribosomes and food reserves (glycogen, volutin "
  "granules, lipid droplets); no membrane-bound organelles. 5. Nucleoid: single circular DNA molecule without nuclear "
  "membrane. 6. Plasmids: small circular extra-chromosomal DNA carrying genes such as antibiotic resistance. "
  "7. Flagella: made of flagellin; used for movement. 8. Pili/fimbriae: short hair-like structures for attachment; sex "
  "pili transfer DNA in conjugation. 9. Some bacteria form resistant endospores."),
 ("6.3", "medium", "a", "Describe two bacterial diseases of plants with their cause, symptoms and control.",
  "1. Citrus canker: caused by Xanthomonas citri (Xanthomonas axonopodis pv. citri). Symptoms: raised, corky, brown "
  "lesions surrounded by a yellow (water-soaked) halo on leaves, twigs and fruits; leaves fall early and fruit quality is "
  "lowered. Spread by rain splash, wind, insects and infected nursery plants. Control: use disease-free plants, prune and "
  "burn infected parts, spray copper-based bactericides, control leaf miner. 2. Fire blight of apple and pear: caused by "
  "Erwinia amylovora. Symptoms: flowers, shoots and leaves wilt and turn black as if scorched by fire; shoot tips bend "
  "like a shepherd's crook; cankers with oozing on branches. Spread by insects (bees), rain and pruning tools. Control: "
  "cut infected branches well below the infection, sterilize tools, spray copper compounds or streptomycin at blossom time. "
  "(Crown gall caused by Agrobacterium tumefaciens may also be described.)"),
 ("6.2", "hard", "a", "Describe the modes of nutrition in bacteria with examples.",
  "1. Autotrophic bacteria make their own food from CO₂. (a) Photoautotrophs use light energy: purple and green sulphur "
  "bacteria use H₂S instead of water as electron donor, so they release sulphur and not oxygen; cyanobacteria release O₂. "
  "(b) Chemoautotrophs obtain energy by oxidizing inorganic substances: nitrifying bacteria Nitrosomonas (NH₃ → NO₂⁻) "
  "and Nitrobacter (NO₂⁻ → NO₃⁻), iron bacteria and sulphur bacteria. 2. Heterotrophic bacteria obtain ready-made organic "
  "food. (a) Saprotrophs feed on dead organic matter and cause decay, recycling nutrients. (b) Parasites live on or in a "
  "host and many cause disease, e.g. Mycobacterium tuberculosis, Salmonella typhi. (c) Symbionts live in mutual benefit, "
  "e.g. Rhizobium in legume root nodules and E. coli in the human colon, which makes vitamin K."),
 ("6.1", "medium", "b", "Describe the Gram staining technique and differentiate between Gram-positive and Gram-negative bacteria.",
  "Developed by Christian Gram (1884). Steps: a heat-fixed smear is stained with crystal violet, treated with iodine "
  "(mordant), washed with alcohol (decolourizer) and counterstained with safranin. Gram-positive bacteria have a thick "
  "peptidoglycan wall that retains the crystal violet-iodine complex, so they appear purple, e.g. Staphylococcus, "
  "Bacillus. Gram-negative bacteria have a thin peptidoglycan layer with an outer membrane of lipopolysaccharide; alcohol "
  "removes the violet, they take up safranin and appear pink/red, e.g. Escherichia coli, Salmonella. Gram-negative "
  "bacteria are generally more resistant to antibiotics such as penicillin."),
])

# ---------------------------------------------------------------- 7 Protists and Fungi
U[7] = dict(MCQ=[
 ("7.1", "easy", "Amoeba moves and captures food by means of:",
  ["pseudopodia", "cilia", "flagella", "setae"],
  "Pseudopodia are temporary projections of cytoplasm."),
 ("7.2", "easy", "The malaria parasite Plasmodium is transmitted to humans by the:",
  ["female Anopheles mosquito", "male Anopheles mosquito", "female Culex mosquito", "housefly"],
  "Only the female Anopheles sucks blood and carries Plasmodium."),
 ("7.3", "easy", "The cell wall of most fungi is made of:",
  ["chitin", "cellulose", "peptidoglycan", "silica"],
  "Fungal walls contain chitin, a nitrogen-containing polysaccharide."),
 ("7.3", "medium", "Mushrooms belong to the group:",
  ["Basidiomycota", "Zygomycota", "Ascomycota", "Deuteromycota"],
  "Mushrooms produce basidiospores on club-shaped basidia."),
 ("7.4", "medium", "A mutualistic association between fungi and the roots of plants is called:",
  ["mycorrhiza", "lichen", "rhizoid", "haustorium"],
  "In mycorrhizae the fungus supplies minerals and water and receives sugars."),
 ("7.3", "hard", "Fungal hyphae that lack cross walls and contain many nuclei in a continuous cytoplasm are called:",
  ["coenocytic", "septate", "monokaryotic", "dikaryotic"],
  "Aseptate multinucleate hyphae, as in Rhizopus, are coenocytic."),
], SHORT=[
 ("7.1", "medium", "Why is the kingdom Protista called a heterogeneous (polyphyletic) group?",
  "Protists include very different eukaryotes that do not fit in plants, animals or fungi: animal-like protozoa (Amoeba, "
  "Paramecium), plant-like algae (Euglena, diatoms, seaweeds) and fungus-like protists (slime moulds, water moulds). They "
  "differ in nutrition, structure, movement and life cycles and have evolved from different ancestors, so they do not "
  "form a single natural group."),
 ("7.2", "easy", "Give the economic importance of algae.",
  "Algae produce a large part of the world's oxygen and form the base of aquatic food chains. Seaweeds such as kelps "
  "give iodine and alginates; red algae give agar used in culture media and food, and carrageenan. Diatom remains form "
  "diatomaceous earth used in filters, polishes and insulation. Some algae are eaten as food; however, algal blooms can "
  "poison water and kill fish."),
 ("7.3", "easy", "What are lichens? Give their importance.",
  "A lichen is a mutualistic association of a fungus (usually an ascomycete) with a green alga or a cyanobacterium. The "
  "alga makes food by photosynthesis, while the fungus provides water, minerals, shelter and attachment. Lichens are "
  "pioneers on bare rocks, helping soil formation; they are indicators of air pollution (sensitive to SO₂); some give dyes "
  "(litmus) and serve as food for reindeer."),
 ("7.4", "medium", "Name two fungal diseases of plants with their causative fungi.",
  "1. Rust of wheat — caused by Puccinia (a basidiomycete); rust-coloured pustules form on leaves and stems, reducing "
  "yield. 2. Smut of wheat or corn — caused by Ustilago; grains are replaced by black masses of spores. Other examples: "
  "powdery mildew (Erysiphe) and red rot of sugarcane."),
], LONG=[
 ("7.3", "medium", "a", "Describe the general characteristics of fungi and their classification into major groups.",
  "Characteristics: 1. Eukaryotic, mostly multicellular (yeast is unicellular). 2. Body (mycelium) is a network of "
  "thread-like hyphae, which may be septate or aseptate (coenocytic). 3. Cell wall of chitin. 4. Heterotrophic, feeding "
  "by absorption after external digestion: saprotrophs, parasites or mutualists (lichens, mycorrhizae). 5. Store food as "
  "glycogen and oil, not starch. 6. Non-motile; reproduce asexually by spores, budding or fragmentation and sexually by "
  "spores formed after fusion of nuclei. Classification: (a) Zygomycota: aseptate hyphae, sexual zygospores, e.g. "
  "Rhizopus (bread mould). (b) Ascomycota (sac fungi): septate hyphae, sexual ascospores formed in sacs called asci, "
  "e.g. yeast, Penicillium, morels. (c) Basidiomycota (club fungi): septate hyphae, basidiospores on basidia, e.g. "
  "mushrooms, puffballs, rusts and smuts. (d) Deuteromycota (imperfect fungi): no known sexual stage, e.g. Aspergillus "
  "species, Candida."),
 ("7.2", "hard", "b", "Describe the life cycle of the malaria parasite Plasmodium.",
  "In humans (asexual phase): an infected female Anopheles bites and injects sporozoites into the blood. They enter liver "
  "cells and multiply by schizogony, forming many merozoites. Merozoites enter red blood cells, grow into trophozoites and "
  "schizonts, and divide to form more merozoites; the RBCs burst together, releasing merozoites and toxins, which cause "
  "chills and fever every 48 hours (P. vivax). Some merozoites form male and female gametocytes. In the mosquito (sexual "
  "phase): gametocytes taken with blood form gametes in the gut, which fuse to form a zygote. The zygote becomes a motile "
  "ookinete, then an oocyst on the stomach wall, which produces many sporozoites. These move to the salivary glands, "
  "ready to infect another person."),
])

# ---------------------------------------------------------------- 8 Diversity among Plants
U[8] = dict(MCQ=[
 ("8.1", "easy", "In the life cycle of a moss, the dominant generation is the:",
  ["gametophyte", "sporophyte", "protonema only", "embryo"],
  "In bryophytes the independent green plant is the haploid gametophyte."),
 ("8.1", "easy", "Bryophytes are called amphibians of the plant kingdom because they:",
  ["need water for fertilization", "live only in water", "have vascular tissues", "produce seeds in water"],
  "They live on land but their sperms swim through water to the egg."),
 ("8.2", "medium", "The most primitive group of vascular plants is:",
  ["Psilopsida", "Lycopsida", "Sphenopsida", "Pteropsida"],
  "Psilopsids such as Rhynia and Psilotum have simple stems without true leaves or roots."),
 ("8.3", "hard", "The first step towards the evolution of the seed habit was:",
  ["heterospory", "homospory", "formation of integuments", "development of fruit"],
  "Production of two kinds of spores (micro- and megaspores) led to retention of the megaspore and ovule formation."),
 ("8.4", "medium", "Gymnosperms are so called because they have:",
  ["naked seeds", "seeds enclosed in fruits", "no seeds", "naked flowers"],
  "Their ovules and seeds lie exposed on cone scales, not inside an ovary."),
 ("8.4", "medium", "Double fertilization is a characteristic feature of:",
  ["angiosperms", "gymnosperms", "ferns", "mosses"],
  "In angiosperms one sperm fuses with the egg and the other with the polar nuclei."),
], SHORT=[
 ("8.1", "medium", "Describe briefly the alternation of generations in a moss.",
  "The haploid gametophyte (leafy moss plant) bears antheridia and archegonia. Sperms swim in water to the egg; the "
  "diploid zygote grows into the sporophyte (foot, seta and capsule) which remains attached to and dependent on the "
  "gametophyte. Spore mother cells in the capsule divide by meiosis to form haploid spores, which germinate into a "
  "protonema that gives rise to new gametophytes. Thus haploid and diploid generations alternate."),
 ("8.3", "hard", "Differentiate between microphylls and megaphylls.",
  "Microphylls are small leaves with a single unbranched vein; their leaf trace leaves no gap in the stem's vascular "
  "cylinder; they probably evolved as outgrowths (enations) of the stem, e.g. Lycopodium, Selaginella. Megaphylls are "
  "large leaves with a branched network of veins; they leave leaf gaps; they evolved from branch systems by overtopping, "
  "planation and webbing, e.g. ferns and seed plants."),
 ("8.4", "easy", "Give four differences between monocots and dicots.",
  "1. Monocot seeds have one cotyledon; dicot seeds have two. 2. Monocot leaves have parallel venation; dicot leaves have "
  "reticulate venation. 3. Monocot floral parts are usually in threes; dicot floral parts are in fours or fives. "
  "4. Monocot stems have scattered vascular bundles and a fibrous root system; dicot stems have bundles in a ring and a tap root system."),
 ("8.2", "medium", "Write four characteristics of tracheophytes.",
  "1. They have vascular tissues: xylem for water and phloem for food. 2. The sporophyte is the dominant, independent "
  "generation with true roots, stems and (in most) leaves. 3. Lignified xylem gives support so plants can grow tall. "
  "4. A cuticle and stomata reduce water loss and allow gas exchange. Examples: ferns, horsetails, gymnosperms and angiosperms."),
], LONG=[
 ("8.3", "hard", "a", "Describe the steps in the evolution of the seed habit.",
  "A seed is a fertilized, mature ovule with an embryo, food and a protective coat. Steps: 1. Heterospory: production of "
  "two kinds of spores — small microspores (male) in microsporangia and large megaspores (female) in megasporangia "
  "(as in Selaginella). 2. Reduction in the number of megaspores to one functional megaspore in each megasporangium. "
  "3. Retention of the megaspore inside the megasporangium, which is no longer shed. 4. Development of the female "
  "gametophyte within the megaspore, inside the megasporangium, and dependent on the sporophyte for food. "
  "5. Formation of protective integuments around the megasporangium (nucellus), leaving a micropyle — the structure is "
  "now an ovule. 6. Microspores develop into pollen grains (male gametophytes) that reach the ovule by pollination, so "
  "external water is not needed for fertilization. 7. After fertilization the zygote develops into an embryo inside the "
  "ovule, which matures into a seed. Advantages: protection and food for the embryo, dormancy and dispersal."),
 ("8.2", "medium", "b", "Describe the life cycle of a fern.",
  "The fern plant (e.g. Dryopteris) is the diploid sporophyte with rhizome, roots and pinnate leaves (fronds). On the "
  "underside of leaflets are sori containing sporangia, covered by an indusium. Spore mother cells divide by meiosis to "
  "form haploid spores (homosporous), which are dispersed. A spore germinates into a small, heart-shaped, green prothallus "
  "(gametophyte) bearing rhizoids, antheridia and archegonia on its lower surface. Sperms swim through water to the "
  "archegonium and fertilize the egg. The diploid zygote grows into a young sporophyte, at first dependent on the "
  "prothallus, which later dies. Both generations are independent at maturity, but the sporophyte is dominant."),
])

# ---------------------------------------------------------------- 9 Diversity among Animals
U[9] = dict(MCQ=[
 ("9.2", "easy", "Animals that show cellular level of organization and have no true tissues belong to phylum:",
  ["Porifera", "Cnidaria", "Annelida", "Mollusca"],
  "Sponges are loose aggregates of cells without true tissues."),
 ("9.3", "easy", "The earthworm belongs to phylum:",
  ["Annelida", "Nematoda", "Platyhelminthes", "Arthropoda"],
  "Earthworms are segmented worms (annelids)."),
 ("9.2", "medium", "Diploblastic animals with radial symmetry and cnidocytes belong to phylum:",
  ["Cnidaria", "Porifera", "Platyhelminthes", "Echinodermata"],
  "Cnidarians have two germ layers and stinging cells."),
 ("9.2", "medium", "Flatworms (Platyhelminthes) are:",
  ["acoelomates", "pseudocoelomates", "eucoelomates", "diploblastic"],
  "Flatworms are triploblastic but have no body cavity."),
 ("9.3", "medium", "A water vascular system with tube feet is found in phylum:",
  ["Echinodermata", "Mollusca", "Arthropoda", "Cnidaria"],
  "Starfish and sea urchins move by tube feet of the water vascular system."),
 ("9.1", "hard", "In protostomes, the blastopore of the embryo develops into the:",
  ["mouth", "anus", "notochord", "coelom"],
  "Protostome means 'first mouth'; in deuterostomes the blastopore becomes the anus."),
], SHORT=[
 ("9.1", "medium", "Differentiate between acoelomates, pseudocoelomates and coelomates with one example each.",
  "Acoelomates have no body cavity; the space between gut and body wall is filled with mesoderm cells (parenchyma), e.g. "
  "planaria (flatworms). Pseudocoelomates have a body cavity not completely lined by mesoderm, lying between mesoderm and "
  "endoderm, e.g. Ascaris (roundworms). Coelomates have a true coelom completely lined by mesoderm, e.g. earthworm, insects, humans."),
 ("9.1", "easy", "Differentiate between radial and bilateral symmetry.",
  "In radial symmetry the body can be divided into two similar halves by any plane passing through the central axis, as "
  "in Hydra and jellyfish; such animals are usually sessile or slow and meet the environment from all sides. In bilateral "
  "symmetry only one plane divides the body into right and left mirror halves; such animals have distinct anterior and "
  "posterior ends and usually show cephalization, e.g. flatworms, insects, vertebrates."),
 ("9.3", "medium", "Why are arthropods regarded as the most successful group of animals?",
  "Arthropods make up more than three-quarters of all known animal species and live in almost every habitat. Reasons: "
  "a chitinous exoskeleton protects them and prevents drying; jointed appendages are specialized for walking, feeding, "
  "swimming and sensing; many insects can fly; efficient tracheal breathing; well-developed sense organs such as compound "
  "eyes; high reproductive rate and metamorphosis that reduces competition between young and adults."),
 ("9.4", "easy", "Write four fundamental characteristics of chordates.",
  "At some stage of life all chordates have: 1. a notochord — a flexible rod along the back for support; 2. a dorsal "
  "hollow nerve cord above the notochord; 3. pharyngeal slits (gill slits) in the wall of the pharynx; 4. a post-anal tail "
  "extending beyond the anus. In vertebrates the notochord is replaced by the vertebral column."),
], LONG=[
 ("9.3", "medium", "a", "Describe the general characteristics of phylum Arthropoda. Name its main classes with examples.",
  "Characteristics: 1. Triploblastic, bilaterally symmetrical, segmented animals. 2. Body divided into head, thorax and "
  "abdomen, or cephalothorax and abdomen. 3. Jointed appendages (arthro = joint, poda = foot). 4. Chitinous exoskeleton "
  "shed periodically for growth (moulting/ecdysis). 5. Coelom reduced; body cavity is a haemocoel filled with blood; "
  "open circulatory system with a dorsal tubular heart. 6. Respiration by gills (aquatic), tracheae (insects) or book "
  "lungs (spiders). 7. Excretion by Malpighian tubules or green glands. 8. Nervous system of a dorsal brain and ventral "
  "nerve cord with ganglia; compound and simple eyes, antennae. 9. Sexes usually separate; fertilization mostly internal; "
  "many show metamorphosis. Classes: Crustacea (prawn, crab), Insecta (cockroach, housefly, butterfly), Arachnida "
  "(spider, scorpion), Myriapoda — Chilopoda (centipede) and Diplopoda (millipede)."),
 ("9.3", "easy", "a", "Describe the general characteristics of phylum Mollusca with examples of its classes.",
  "Characteristics: 1. Soft-bodied, unsegmented, triploblastic, bilaterally symmetrical animals (some, like snails, "
  "become asymmetrical by torsion). 2. Body has a head, a muscular ventral foot for movement, and a visceral mass "
  "containing organs. 3. A fold of body wall, the mantle, covers the visceral mass and usually secretes a calcareous shell. "
  "4. The mantle cavity contains gills (ctenidia); land snails breathe by a lung. 5. Many have a rasping tongue-like "
  "radula for feeding. 6. Coelom is reduced to the pericardial cavity; circulatory system is open, except closed in "
  "cephalopods. 7. Excretion by kidneys (nephridia). Classes: Gastropoda (snail, slug), Bivalvia/Pelecypoda (mussel, "
  "oyster), Cephalopoda (octopus, squid, cuttlefish), Polyplacophora (chiton)."),
 ("9.1", "hard", "a", "Describe the criteria used for the classification of animals.",
  "1. Level of organization: cellular (Porifera), tissue (Cnidaria) and organ-system level (other phyla). 2. Symmetry: "
  "asymmetrical (most sponges), radial (cnidarians, adult echinoderms) and bilateral (most animals). 3. Germ layers: "
  "diploblastic with ectoderm and endoderm (cnidarians) and triploblastic with mesoderm also (flatworms onwards). "
  "4. Body cavity: acoelomates (flatworms), pseudocoelomates (roundworms) and coelomates (annelids, molluscs, arthropods, "
  "echinoderms, chordates). 5. Embryonic development of coelomates: protostomes — blastopore forms the mouth, spiral and "
  "determinate cleavage, coelom formed by splitting of mesoderm (schizocoelous), e.g. annelids, molluscs, arthropods; "
  "deuterostomes — blastopore forms the anus, radial and indeterminate cleavage, coelom formed from pouches of the gut "
  "(enterocoelous), e.g. echinoderms, chordates. 6. Segmentation (metamerism): repetition of body segments, as in "
  "annelids, arthropods and chordates. 7. Presence or absence of notochord: non-chordates and chordates."),
 ("9.2", "medium", "b", "Describe the characteristics of phylum Cnidaria.",
  "1. Aquatic, mostly marine animals with tissue level of organization and radial symmetry. 2. Diploblastic: ectoderm and "
  "endoderm separated by a jelly-like mesoglea. 3. A single opening, the mouth, surrounded by tentacles, leads into the "
  "gastrovascular cavity (coelenteron) where digestion occurs. 4. Stinging cells (cnidocytes) containing nematocysts are "
  "used for capturing prey and defence. 5. Two body forms: sessile polyp and free-swimming medusa; some (e.g. Obelia) "
  "alternate between them (metagenesis). 6. A simple nerve net; no special respiratory, circulatory or excretory organs. "
  "Examples: Hydra, jellyfish (Aurelia), sea anemone, corals."),
])

# ---------------------------------------------------------------- 10 Form and Functions in Plants
U[10] = dict(MCQ=[
 ("10.1", "easy", "Water rises to the top of tall trees mainly because of:",
  ["transpiration pull", "root pressure", "capillarity", "imbibition"],
  "Evaporation from leaves creates tension that pulls a cohesive water column up the xylem."),
 ("10.3", "easy", "Food prepared in leaves is translocated to other parts of the plant through:",
  ["phloem", "xylem", "cortex", "epidermis"],
  "Sieve tubes of phloem carry sucrose and other organic solutes."),
 ("10.2", "medium", "Stomata open when the guard cells:",
  ["take up K⁺ ions and become turgid", "lose K⁺ ions and become flaccid",
   "lose water by osmosis", "convert sugar into starch"],
  "K⁺ entry lowers the water potential, water enters and the turgid guard cells bow apart."),
 ("10.1", "medium", "The Casparian strip, which blocks the apoplast pathway, is found in the:",
  ["endodermis", "epidermis", "pericycle", "cortex"],
  "Suberin bands in endodermal cell walls force water into the symplast."),
 ("10.5", "medium", "Apical dominance in plants is caused by:",
  ["auxin", "cytokinin", "abscisic acid", "ethylene"],
  "Auxin from the apical bud inhibits the growth of lateral buds."),
 ("10.5", "medium", "The pigment that detects day length in photoperiodism is:",
  ["phytochrome", "chlorophyll", "carotene", "xanthophyll"],
  "Phytochrome changes between red-absorbing and far-red-absorbing forms."),
 ("10.5", "hard", "Short-day plants flower when:",
  ["the night is longer than a critical length", "the day is longer than a critical length",
   "the night is interrupted by a flash of red light", "they receive continuous light"],
  "Short-day plants are really long-night plants; a red flash in the night prevents their flowering."),
], SHORT=[
 ("10.1", "medium", "What is root pressure? How can it be demonstrated?",
  "Root pressure is the positive hydrostatic pressure developed in the xylem of roots. Root cells actively pump mineral "
  "ions into the xylem, lowering its water potential, so water enters by osmosis and is pushed upward. It is shown by "
  "exudation of sap from a freshly cut stem stump and by guttation (drops of water at leaf margins through hydathodes) in "
  "early morning. It is too small to lift water to the top of tall trees."),
 ("10.2", "easy", "Name four environmental factors that affect the rate of transpiration and state how each acts.",
  "1. Light: opens stomata, so transpiration increases. 2. Temperature: higher temperature increases evaporation and "
  "diffusion, increasing transpiration. 3. Humidity: humid air lowers the diffusion gradient, decreasing transpiration. "
  "4. Wind: removes water vapour near the leaf surface, increasing transpiration. Soil water availability also matters."),
 ("10.4", "medium", "Differentiate between collenchyma and sclerenchyma.",
  "Collenchyma consists of living, elongated cells with walls unevenly thickened with cellulose and pectin, especially at "
  "the corners; it gives flexible support to young stems and petioles. Sclerenchyma consists of mostly dead cells with "
  "thick, lignified walls; it occurs as long fibres or short sclereids (stone cells) and gives rigid mechanical strength "
  "to mature parts, e.g. fibres of jute and the hard shell of nuts."),
 ("10.5", "hard", "Give the functions of gibberellins and abscisic acid in plants.",
  "Gibberellins: cause stem elongation (especially in dwarf varieties), break seed and bud dormancy by stimulating "
  "amylase production in cereal grains, promote flowering in some long-day plants and produce seedless fruits. Abscisic "
  "acid (stress hormone): closes stomata during water shortage, induces dormancy of buds and seeds, inhibits growth and "
  "promotes ageing and abscission of leaves and fruits."),
], LONG=[
 ("10.2", "medium", "a", "Describe the structure of stomata and the mechanism of their opening and closing.",
  "Structure: a stoma is a pore in the epidermis, mostly on the lower surface of leaves, bounded by two kidney-shaped "
  "guard cells (dumbbell-shaped in grasses), often with subsidiary cells around them. Guard cells contain chloroplasts; "
  "their inner walls (towards the pore) are thick and inelastic and their outer walls thin and elastic, with cellulose "
  "microfibrils arranged radially. Opening (potassium ion theory): in light, blue-light receptors activate proton pumps "
  "which pump H⁺ out of guard cells; K⁺ ions enter (with Cl⁻ and malate formed from starch). The solute concentration "
  "rises and water potential falls, so water enters from neighbouring cells by osmosis. Guard cells become turgid; the "
  "thin outer walls stretch more, the cells bow outward and the pore opens. Closing: in darkness or water stress, "
  "abscisic acid causes K⁺ (and Cl⁻) to leave the guard cells; water follows by osmosis, the guard cells become flaccid "
  "and the pore closes. (The older starch-sugar hypothesis explained opening by conversion of starch to sugar.)"),
 ("10.1", "hard", "a", "Explain the cohesion-tension theory of the ascent of sap.",
  "Proposed by Dixon and Joly. 1. Transpiration: water evaporates from the walls of mesophyll cells into air spaces and "
  "diffuses out through stomata. 2. Tension: the loss lowers the water potential of mesophyll cells, which draw water from "
  "neighbouring cells and finally from leaf xylem; this creates a negative pressure (tension) in the xylem. 3. Cohesion: "
  "water molecules attract one another by hydrogen bonds, so the water in xylem vessels and tracheids forms a continuous "
  "unbroken column from leaves through stem to roots. 4. Adhesion: water molecules also stick to the hydrophilic "
  "lignocellulose walls of narrow xylem, preventing the column from breaking or slipping. 5. The pull is passed down the "
  "column, so water is drawn up the stem and absorbed from the soil by the roots. Lignified walls stop xylem from "
  "collapsing under tension. Evidence: the trunk diameter decreases slightly during the day when transpiration is high; "
  "a cut stem sucks in water or dye. Root pressure and capillarity alone cannot lift water to the top of tall trees."),
 ("10.5", "medium", "a", "What is photoperiodism? Describe the classes of plants on the basis of photoperiod and the role of phytochrome.",
  "Photoperiodism is the response of plants (especially flowering) to the relative lengths of day and night; first "
  "studied by Garner and Allard (1920) in Maryland Mammoth tobacco. Classes: 1. Short-day plants (long-night plants) "
  "flower when the night is longer than a critical length, e.g. chrysanthemum, soybean, cocklebur (Xanthium), Maryland "
  "Mammoth tobacco. 2. Long-day plants (short-night plants) flower when the night is shorter than a critical length, e.g. "
  "spinach, wheat, radish, lettuce. 3. Day-neutral plants flower regardless of photoperiod, e.g. tomato, cucumber, "
  "sunflower. The length of the uninterrupted night is the critical factor: a brief flash of red light in the middle of "
  "the night prevents flowering in short-day plants and induces it in long-day plants. Phytochrome exists in two forms: "
  "Pr absorbs red light (660 nm) and changes into Pfr; Pfr absorbs far-red light (730 nm) and changes back to Pr, and also "
  "slowly reverts to Pr in darkness. The amount of Pfr at the end of the night tells the plant the night length. Leaves "
  "detect the photoperiod and a flowering signal (florigen) moves to the buds."),
 ("10.3", "medium", "b", "Explain the pressure flow (mass flow) hypothesis of translocation of food in phloem.",
  "Proposed by Ernst Münch (1930). 1. At the source (e.g. leaf), sucrose is actively loaded by companion cells into "
  "sieve tubes, using ATP. 2. This lowers the water potential of the sieve tubes, so water enters from nearby xylem by "
  "osmosis, building up a high hydrostatic (turgor) pressure. 3. At the sink (roots, fruits, growing points), sucrose is "
  "unloaded and used or stored as starch; water leaves the sieve tubes by osmosis, so pressure falls. 4. The pressure "
  "difference between source and sink pushes the sap in bulk through the sieve tubes and sieve plates from source to "
  "sink. Water returns to xylem and recirculates. Evidence: sap exudes under pressure from aphid stylets cut into phloem."),
])

# ---------------------------------------------------------------- 11 Digestion
U[11] = dict(MCQ=[
 ("11.1", "easy", "Salivary amylase converts starch into:",
  ["maltose", "glucose", "sucrose", "lactose"],
  "Salivary amylase (ptyalin) breaks starch into maltose."),
 ("11.1", "medium", "Hydrochloric acid in the stomach is secreted by:",
  ["parietal (oxyntic) cells", "chief (zymogen) cells", "mucous cells", "goblet cells of the colon"],
  "Parietal cells secrete HCl; chief cells secrete pepsinogen."),
 ("11.1", "medium", "Pepsin is secreted in an inactive form called:",
  ["pepsinogen", "trypsinogen", "prorennin", "enterokinase"],
  "HCl converts pepsinogen into active pepsin."),
 ("11.2", "easy", "Bile is produced by the:",
  ["liver", "gallbladder", "pancreas", "duodenum"],
  "Bile is made in the liver and stored in the gallbladder."),
 ("11.2", "easy", "Villi in the small intestine are mainly adapted to:",
  ["increase the surface area for absorption", "secrete hydrochloric acid",
   "store bile", "churn food"],
  "Millions of villi and microvilli greatly increase the absorbing surface."),
 ("11.2", "hard", "The hormone that stimulates the pancreas to secrete bicarbonate-rich juice is:",
  ["secretin", "gastrin", "insulin", "glucagon"],
  "Secretin from the duodenum responds to acid chyme and causes bicarbonate release."),
], SHORT=[
 ("11.1", "easy", "What is peristalsis? Where does it occur?",
  "Peristalsis is a wave of contraction and relaxation of the circular and longitudinal muscles of the gut wall that "
  "pushes food along. It occurs throughout the alimentary canal from the oesophagus to the rectum; in the oesophagus it "
  "moves a bolus to the stomach. The reverse movement occurs during vomiting (antiperistalsis)."),
 ("11.2", "medium", "What is the role of bile in digestion?",
  "Bile contains no enzymes. Its bile salts emulsify fats, breaking large fat droplets into tiny droplets, which "
  "increases the surface area for lipase action; they also help absorption of fatty acids and fat-soluble vitamins. Being "
  "alkaline, bile helps neutralize acidic chyme from the stomach. It also carries waste such as bile pigments "
  "(bilirubin) out of the body."),
 ("11.2", "medium", "Describe the structure of a villus and how it is adapted for absorption.",
  "A villus is a finger-like projection of the inner wall of the small intestine. It is covered by a single layer of "
  "columnar epithelial cells bearing microvilli, which increase surface area. Inside it is a network of blood capillaries "
  "that absorb glucose and amino acids and a central lacteal (lymph vessel) that absorbs fats. Thin walls, a rich blood "
  "supply and a large surface make absorption rapid."),
 ("11.3", "medium", "What is a peptic ulcer? Give its causes.",
  "A peptic ulcer is an open sore in the lining of the stomach (gastric ulcer) or duodenum (duodenal ulcer), where acid "
  "and pepsin digest the wall. Causes: infection by the bacterium Helicobacter pylori (the main cause), long use of "
  "pain-killers such as aspirin (NSAIDs), excess acid secretion, smoking, alcohol and stress. Symptoms include burning "
  "pain in the upper abdomen."),
], LONG=[
 ("11.2", "medium", "a", "Describe the digestion and absorption of food in the small intestine.",
  "Digestion: 1. In the duodenum, chyme mixes with bile (emulsifies fats) and pancreatic juice, whose bicarbonate "
  "neutralizes acid. Pancreatic enzymes: trypsin (activated from trypsinogen by enterokinase) and chymotrypsin digest "
  "proteins into peptides; pancreatic amylase digests starch into maltose; lipase digests fats into fatty acids and "
  "glycerol; nucleases digest nucleic acids. 2. Intestinal (brush-border) enzymes complete digestion: peptidases "
  "(aminopeptidase, dipeptidase) form amino acids; maltase, sucrase and lactase form monosaccharides (glucose, fructose, "
  "galactose). Absorption: occurs mainly in the ileum through villi and microvilli. Glucose and amino acids are absorbed "
  "by diffusion and active transport into blood capillaries and carried by the hepatic portal vein to the liver. Fatty "
  "acids and glycerol enter epithelial cells, recombine into fats, are coated with protein as chylomicrons and enter the "
  "lacteals, reaching the blood through the lymphatic system. Water, minerals and vitamins are also absorbed."),
 ("11.1", "easy", "b", "Describe digestion in the human stomach.",
  "Food enters the stomach as a bolus and is churned by its muscular wall. Gastric glands secrete gastric juice, "
  "controlled by the hormone gastrin: 1. Parietal cells secrete HCl, which kills microorganisms, gives an acidic pH "
  "(about 2) and converts pepsinogen to pepsin. 2. Chief cells secrete pepsinogen; active pepsin breaks proteins into "
  "polypeptides. In infants rennin coagulates milk protein. 3. Mucous cells secrete mucus which protects the stomach "
  "wall from acid and pepsin. Food is converted to semi-liquid chyme, which passes in small amounts into the duodenum "
  "through the pyloric sphincter."),
])

# ---------------------------------------------------------------- 12 Circulation
U[12] = dict(MCQ=[
 ("12.2", "easy", "The pacemaker of the human heart is the:",
  ["sinoatrial (SA) node", "atrioventricular (AV) node", "bundle of His", "Purkinje fibres"],
  "The SA node in the right atrium starts each heartbeat."),
 ("12.2", "easy", "The valve between the left atrium and the left ventricle is the:",
  ["bicuspid (mitral) valve", "tricuspid valve", "pulmonary semilunar valve", "aortic semilunar valve"],
  "The mitral valve has two cusps and guards the left atrioventricular opening."),
 ("12.3", "easy", "Blood vessels that have valves to prevent backflow of blood are:",
  ["veins", "arteries", "capillaries", "arterioles"],
  "Low-pressure veins have pocket valves that keep blood flowing to the heart."),
 ("12.2", "medium", "The chamber of the heart with the thickest muscular wall is the:",
  ["left ventricle", "right ventricle", "left atrium", "right atrium"],
  "The left ventricle pumps blood to the whole body through the aorta."),
 ("12.2", "medium", "The first heart sound 'lub' is produced by the closure of the:",
  ["atrioventricular valves", "semilunar valves", "venae cavae", "SA node"],
  "'Lub' is from closure of tricuspid and bicuspid valves at the start of ventricular systole."),
 ("12.2", "hard", "If the heart beats 75 times per minute, the duration of one cardiac cycle is:",
  ["0.8 s", "1.25 s", "0.75 s", "0.6 s"],
  "60 s ÷ 75 beats = 0.8 s per cycle."),
], SHORT=[
 ("12.1", "easy", "Name the formed elements of blood and give one function of each.",
  "1. Red blood cells (erythrocytes): contain haemoglobin and carry oxygen (and some CO₂). 2. White blood cells "
  "(leucocytes): defend the body against infection by phagocytosis and producing antibodies. 3. Platelets "
  "(thrombocytes): cell fragments that help in clotting of blood at wounds."),
 ("12.2", "medium", "How is the heartbeat initiated and conducted in the human heart?",
  "The heartbeat is myogenic. The SA node (pacemaker) in the wall of the right atrium generates impulses which spread "
  "over both atria, causing them to contract. The impulse reaches the AV node, where it is delayed about 0.1 s so the "
  "atria empty completely. It then passes through the bundle of His and its branches in the septum to the Purkinje "
  "fibres, which make both ventricles contract from the apex upward. The rate is adjusted by autonomic nerves and adrenaline."),
 ("12.3", "easy", "Differentiate between arteries and veins.",
  "Arteries carry blood away from the heart; veins carry blood towards the heart. Arteries have thick, muscular and "
  "elastic walls and narrow lumens; veins have thinner walls and wide lumens. Arteries carry blood under high pressure "
  "and have no valves (except at their bases); veins carry blood under low pressure and have valves. Arteries carry "
  "oxygenated blood except the pulmonary artery; veins carry deoxygenated blood except the pulmonary veins."),
 ("12.4", "medium", "What is hypertension? Give its causes.",
  "Hypertension (high blood pressure) is a condition in which the arterial blood pressure stays persistently above "
  "normal, about 140/90 mmHg or higher (normal about 120/80 mmHg). Causes: narrowing and hardening of arteries "
  "(atherosclerosis), high salt and fat diet, obesity, smoking, lack of exercise, stress, kidney disease and heredity. It "
  "increases the risk of heart attack, stroke and kidney damage."),
], LONG=[
 ("12.4", "medium", "b", "What is atherosclerosis? Describe its causes and effects.",
  "Atherosclerosis is the narrowing and hardening of arteries due to deposition of fatty plaques (atheromas) of "
  "cholesterol, fat, calcium and fibrous tissue in the inner lining (tunica intima). The lumen narrows, the wall loses "
  "elasticity and the rough surface can cause clots. Causes/risk factors: high blood cholesterol (LDL) from a diet rich "
  "in saturated fats, smoking, hypertension, diabetes, obesity, lack of exercise, stress and heredity. Effects: reduced "
  "blood flow; chest pain (angina) when coronary arteries narrow; a clot (thrombus) blocking a coronary artery causes "
  "heart attack (myocardial infarction); blockage in brain arteries causes stroke; it also raises blood pressure. "
  "Prevention: balanced low-fat diet, exercise, no smoking and control of weight and blood pressure."),
 ("12.3", "medium", "b", "Describe the lymphatic system and give its functions.",
  "Structure: 1. Lymph capillaries: blind-ended, thin-walled tubes among tissues which collect excess tissue fluid "
  "(lymph). 2. Lymph vessels: larger vessels with valves, which join to form the thoracic duct and the right lymphatic "
  "duct; these empty lymph into the subclavian veins. Lymph moves by contraction of skeletal muscles and breathing "
  "movements. 3. Lymph nodes: swellings along the vessels containing lymphocytes and macrophages that filter lymph. "
  "4. Lymphoid organs: spleen, thymus, tonsils. Functions: returns tissue fluid and leaked proteins to blood; absorbs "
  "fats from the intestine through lacteals; produces lymphocytes and destroys microbes, so defends the body. Blockage of "
  "lymph vessels causes swelling (oedema)."),
 ("12.2", "hard", "b", "Describe the events of the cardiac cycle.",
  "The cardiac cycle is the sequence of events in one heartbeat, about 0.8 s at 75 beats per minute. 1. Atrial systole "
  "(about 0.1 s): both atria contract and push the remaining blood into the ventricles through the open AV valves. "
  "2. Ventricular systole (about 0.3 s): ventricles contract; pressure rises, AV valves close (first sound 'lub'); "
  "semilunar valves open and blood is pumped into the pulmonary artery and aorta. 3. Diastole (about 0.4 s): ventricles "
  "relax; pressure falls below that in the arteries, semilunar valves close (second sound 'dub'); atria and ventricles "
  "fill with blood from the veins as the AV valves open. Atria are also relaxed during ventricular systole, so atrial "
  "diastole lasts about 0.7 s."),
 ("12.2", "medium", "a", "Describe the structure of the human heart and the course of blood through it.",
  "The heart is a hollow, muscular, cone-shaped organ between the lungs, enclosed in a double pericardium with "
  "pericardial fluid. Its wall is made of cardiac muscle (myocardium) supplied by coronary arteries. It has four "
  "chambers: two thin-walled atria above and two thick-walled ventricles below; the left ventricle wall is the thickest. "
  "A septum separates the right and left sides. Valves: tricuspid valve between right atrium and right ventricle; "
  "bicuspid (mitral) valve between left atrium and left ventricle; both are held by chordae tendineae attached to "
  "papillary muscles. Semilunar valves guard the openings of the pulmonary artery and aorta. Course of blood: "
  "deoxygenated blood from the body enters the right atrium through the superior and inferior venae cavae → tricuspid "
  "valve → right ventricle → pulmonary artery → lungs, where it is oxygenated → pulmonary veins → left atrium → "
  "bicuspid valve → left ventricle → aorta → whole body. Blood passes through the heart twice in one complete circuit "
  "(double circulation: pulmonary and systemic)."),
])

# ---------------------------------------------------------------- 13 Immunity
U[13] = dict(MCQ=[
 ("13.1", "easy", "The first line of defence of the body against pathogens is formed by:",
  ["skin and mucous membranes", "antibodies", "T lymphocytes", "memory cells"],
  "Physical and chemical barriers stop most microbes from entering."),
 ("13.3", "easy", "Antibodies are produced by:",
  ["plasma cells", "red blood cells", "platelets", "cytotoxic T cells"],
  "Activated B lymphocytes form plasma cells that secrete antibodies."),
 ("13.3", "medium", "A typical antibody molecule consists of:",
  ["two heavy and two light polypeptide chains", "one heavy and one light chain",
   "four heavy chains", "four light chains"],
  "The Y-shaped antibody has four chains joined by disulphide bonds."),
 ("13.4", "medium", "Immunity developed after receiving a vaccine is:",
  ["artificially acquired active immunity", "naturally acquired active immunity",
   "artificially acquired passive immunity", "naturally acquired passive immunity"],
  "The body makes its own antibodies and memory cells in response to the vaccine."),
 ("13.2", "medium", "T lymphocytes mature in the:",
  ["thymus", "bone marrow", "spleen", "liver"],
  "T cells are formed in bone marrow but mature in the thymus."),
 ("13.2", "hard", "Body cells infected with viruses are directly destroyed by:",
  ["cytotoxic (killer) T cells", "helper T cells", "plasma cells", "memory B cells"],
  "Cytotoxic T cells recognize infected cells and kill them; helper T cells only activate others."),
], SHORT=[
 ("13.1", "medium", "What is inflammation? How does it help in defence?",
  "Inflammation is a non-specific response to injury or infection, showing redness, heat, swelling and pain. Damaged "
  "cells and mast cells release histamine, which widens blood vessels and makes capillaries leaky. More blood, fluid and "
  "phagocytes (neutrophils, macrophages) reach the site, where phagocytes engulf microbes and debris, and clotting "
  "proteins wall off the area, preventing the spread of infection."),
 ("13.3", "hard", "Name the five classes of antibodies and give the role of any two.",
  "The classes are IgG, IgA, IgM, IgD and IgE. IgG: most abundant in blood; crosses the placenta, giving passive immunity "
  "to the foetus. IgA: found in secretions such as saliva, tears and milk; protects mucous surfaces. IgM: first antibody "
  "made in a primary response; a pentamer, good at agglutination. IgE: involved in allergic reactions (binds mast cells). "
  "IgD: acts as a receptor on B cells."),
 ("13.4", "easy", "Differentiate between active and passive immunity.",
  "In active immunity the body's own lymphocytes produce antibodies after exposure to an antigen, either by infection "
  "(natural) or vaccination (artificial); it develops slowly but is long-lasting because memory cells form. In passive "
  "immunity ready-made antibodies are received from outside, from mother through placenta or milk (natural) or by "
  "injection of antiserum (artificial); it acts immediately but is short-lived."),
 ("13.4", "medium", "What is an autoimmune disease? Give two examples.",
  "An autoimmune disease occurs when the immune system fails to recognize the body's own cells as 'self' and produces "
  "antibodies or T cells that attack its own tissues. Examples: rheumatoid arthritis (joints), type 1 diabetes (insulin-"
  "producing β cells of the pancreas), multiple sclerosis (myelin of nerves) and myasthenia gravis (nerve-muscle junctions)."),
], LONG=[
 ("13.3", "medium", "a", "Describe the structure of an antibody and the ways in which antibodies act against antigens.",
  "Structure: antibodies (immunoglobulins) are Y-shaped glycoproteins made of four polypeptide chains — two identical "
  "heavy chains and two identical light chains — held together by disulphide bonds. Each chain has a constant region and "
  "a variable region. The variable regions at the tips of the two arms form two identical antigen-binding sites, specific "
  "for one antigen. A flexible hinge allows the arms to move; the stem (constant region) binds to phagocytes and "
  "complement. Actions: 1. Neutralization: antibodies cover toxins or viruses so they cannot bind to cells. "
  "2. Agglutination: clumping of bacteria or cells, making them easy to engulf. 3. Precipitation: soluble antigens are "
  "made insoluble. 4. Opsonization: coating microbes so phagocytes recognize and engulf them. 5. Activation of "
  "complement proteins, which make holes in and lyse the bacterial membrane."),
 ("13.4", "medium", "b", "What is a vaccine? Explain how vaccination gives long-term protection against a disease.",
  "A vaccine is a preparation of killed or weakened (attenuated) microorganisms, their inactivated toxins (toxoids) or "
  "their antigenic parts, given by injection or by mouth to produce immunity without causing the disease; Edward Jenner "
  "made the first vaccine against smallpox in 1796. After vaccination, B and T lymphocytes specific to the antigen are "
  "activated and multiply (clonal selection) in a primary immune response. Plasma cells make antibodies, and long-lived "
  "memory B and T cells remain. When the real pathogen enters later, the memory cells cause a secondary response that "
  "is quicker, stronger and longer-lasting, destroying the pathogen before disease develops. Booster doses keep immunity "
  "high. Examples: polio, measles, BCG, hepatitis B vaccines."),
])
