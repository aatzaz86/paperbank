# -*- coding: utf-8 -*-
"""Class 11 Biology (Punjab) - the book's END-OF-CHAPTER EXERCISE, chapters 4-6. See biology11_exercise_helpers.py.
Exercise pages (printed): chapter 4 p. 125-126 (PDF 128-129), chapter 5 p. 138-139 (PDF 141-142),
chapter 6 p. 164-166 (PDF 167-169).
Left out: nothing (every MCQ has exactly one correct option as printed; no figure-only item).
Misprints fixed: MCQ 5.2 "placed in group;" -> "placed in the
group:"; MCQ 5.5 "Zn'+" -> "Zn²⁺"; MCQ 6.3 "CO2 and H₂O" -> "CO₂ and H₂O"; MCQ 6.4 "CO2" -> "CO₂"; MCQ 6.5 trailing ";" -> ":";
MCQ 6.7 "FADH:H" -> "FADH₂"; MCQ 6.8 "Ribulose biphosphate" -> "Ribulose bisphosphate";
MCQ 6.10 "NADPH:H⁺" -> "NADPH + H⁺"; Short 6.3 "Water or carbon dioxide!" -> "Water or carbon dioxide?".
Duplicates (X): most chapter 4-6 exercise items are already in the bank (bio11_ch1_6.py was written from the same book);
MCQ 4.8 matches the bank's "Haemoglobin has:" (the bank adds "only" to three options; same question and answer).
Not duplicates: Long 5.13 (the bank's long asks about naming by substrates AND reactions, broader); MCQs 5.2, 5.5, 5.8
(the bank's similar MCQs have other option sets)."""
exec(open("scripts/drafts/biology11_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 4: Biomolecules (exercise p. 125-126)
 M(4, 1, 125, "4.4", "Which characteristic of water molecules is responsible for most of the unique properties of water?",
   ["Small in size", "Held together by covalent bonds", "Can easily separate from one another", "Stick together"], 3,
   "Water molecules stick together by hydrogen bonds (cohesion), which explains most of water's special properties."),
 X("MCQ", 4, 2, "4.7", "Human sex hormones belong to:"),
 X("MCQ", 4, 3, "4.6", "Which of the following is NOT a protein?"),
 X("MCQ", 4, 4, "4.5", "Which one is the largest carbohydrate?"),
 X("MCQ", 4, 5, "4.8", "What compound would be made with difficulty when soil is short of phosphorus?"),
 X("MCQ", 4, 6, "4.5", "A compound whose composition is most closely related to maltose is:"),
 X("MCQ", 4, 7, "4.7", "Which group is found in all fatty acids?"),
 X("MCQ", 4, 8, "4.6", "Haemoglobin has:"),
 X("MCQ", 4, 9, "4.6", "Peptide bonds are formed by:"),
 S(4, 1, 125, "4.3", "Draw a sketch of hydrolysis reactions.",
   "Hydrolysis breaks a bond by adding water: A–B + H₂O → A–OH + H–B. For example, maltose + H₂O → glucose + glucose "
   "(the glycosidic bond is split; –H goes to one unit and –OH to the other)."),
 X("Short", 4, 2, "4.5", "Draw the ring structure of glucose and fructose."),
 X("Short", 4, 3, "4.5", "Define isomers and stereoisomers."),
 X("Short", 4, 4, "4.6", "Draw the general structure of an amino acid."),
 X("Short", 4, 5, "4.6", "Outline the synthesis of a peptide linkage."),
 X("Short", 4, 6, "4.7", "Sketch acylglycerol, phospholipid and terpene."),
 X("Short", 4, 7, "4.8", "Differentiate between nucleoside and nucleotide."),
 X("Short", 4, 8, "4.8", "Illustrate the formation of a phosphodiester bond."),
 X("Short", 4, 9, "4.8", "State the central dogma of gene expression."),
 L(4, 1, 126, "4.1", "Distinguish carbohydrates, proteins, lipids and nucleic acids as the four fundamental biological molecules.",
   "Carbohydrates: made of C, H, O (Cₙ(H₂O)ₙ); monomers are monosaccharides (e.g. glucose) joined by glycosidic bonds; "
   "roles: quick energy source (glucose), storage (starch, glycogen), structure (cellulose, chitin).\n"
   "Proteins: made of C, H, O, N (often S); monomers are about 20 amino acids joined by peptide bonds; four levels of "
   "structure; roles: enzymes, hormones, antibodies, transport (haemoglobin), structure (keratin, collagen).\n"
   "Lipids: made of C, H, O with little oxygen; not true polymers (e.g. triglyceride = glycerol + 3 fatty acids by ester "
   "bonds); insoluble in water; roles: long-term energy store, membranes (phospholipids), hormones (steroids), insulation.\n"
   "Nucleic acids: made of C, H, O, N, P; monomers are nucleotides (base + pentose + phosphate) joined by phosphodiester "
   "bonds; DNA and RNA; roles: store and transfer genetic information and direct protein synthesis."),
 L(4, 2, 126, "4.3", "Describe and draw sketches of dehydration synthesis reactions.",
   "Dehydration synthesis (condensation) joins two monomers into a larger molecule by removing a molecule of water: "
   "A–OH + H–B → A–B + H₂O. It needs energy and enzymes, and is the reverse of hydrolysis.\n"
   "Examples (sketch in words): (1) glucose + glucose → maltose + H₂O (α-1,4 glycosidic bond); (2) amino acid + amino acid → "
   "dipeptide + H₂O: –COOH of one joins –NH₂ of the next to form the peptide bond –CO–NH–; (3) glycerol + 3 fatty acids → "
   "triglyceride + 3H₂O (ester bonds); (4) nucleotide + nucleotide → dinucleotide + H₂O (phosphodiester bond).\n"
   "Repeated condensation builds polymers such as starch, proteins and nucleic acids."),
 X("Long", 4, 3, "4.4", "Explain how the properties of water make it the medium of life."),
 X("Long", 4, 4, "4.5", "Distinguish the properties and roles of monosaccharides and classify them."),
 X("Long", 4, 5, "4.5", "Compare the structural isomers and stereoisomers of glucose."),
 X("Long", 4, 6, "4.5", "Distinguish the properties and roles of disaccharides."),
 X("Long", 4, 7, "4.6", "Define proteins and amino acids. Outline the synthesis and breakage of peptide linkages."),
 X("Long", 4, 8, "4.6", "Justify the significance of the amino acid sequence through the example of sickle cell haemoglobin."),
 X("Long", 4, 9, "4.7", "Describe the properties and roles of acylglycerols, phospholipids, terpenes and waxes."),
 X("Long", 4, 10, "4.8", "Describe the molecular structure of a nucleotide."),
 X("Long", 4, 11, "4.8", "Explain the double-helical structure of DNA as proposed by Watson and Crick."),
 X("Long", 4, 12, "4.8", "Explain the general structure of RNA and differentiate between the three types of RNA."),
 X("Long", 4, 13, "4.9", "Define conjugated molecules and describe the roles of common conjugated molecules."),
 I(4, 1, 126, "4.6", "What happens if even one amino acid is substituted for another in a polypeptide chain? Provide a specific example.",
   "The sequence of amino acids (primary structure) decides how the chain folds, so one substitution can change the shape "
   "and therefore the function of the protein. In sickle cell anaemia, glutamic acid (polar) at position 6 of the β-chain of "
   "haemoglobin is replaced by valine (non-polar). The abnormal haemoglobin molecules stick together at low oxygen and form "
   "long fibres, making red blood cells sickle-shaped; these cells carry less oxygen, block capillaries and break easily. "
   "Some substitutions with similar amino acids, however, have little effect."),
 I(4, 2, 126, "4.6", "How does the three-dimensional structure of a protein relate to its function?",
   "A protein works only when it has its correct 3D shape. Folding (secondary, tertiary and quaternary structure, held by "
   "hydrogen, ionic, disulphide bonds and hydrophobic interactions) creates specific surfaces such as the active site of an "
   "enzyme, the antigen-binding site of an antibody or the haem pockets of haemoglobin. Fibrous proteins (keratin, collagen) "
   "form long strong strands suited to structure, while globular proteins are compact and soluble, suited to enzymes and "
   "transport. If heat or pH breaks these bonds (denaturation), the shape is lost and the protein stops working."),
 I(4, 3, 126, "4.8", "How do nucleic acids encode genetic information, and how is this information translated into proteins?",
   "Genetic information is stored in the sequence of the four bases (A, T, G, C) along DNA; each group of three bases "
   "(codon) stands for one amino acid. In transcription, a gene is copied into mRNA (with U in place of T) by base pairing. "
   "In translation, the mRNA is read on ribosomes (rRNA); tRNA molecules with matching anticodons bring the right amino "
   "acids, which are joined by peptide bonds in the order of the codons. So DNA → RNA → protein (central dogma), and the "
   "protein's sequence then decides its structure and function."),

 # ---- Chapter 5: Enzymes (exercise p. 138-139)
 M(5, 1, 138, "5.2", "What roles does nicotinamide adenine dinucleotide play in oxidative pathways?",
   ["Enzyme", "Coenzyme", "Prosthetic group", "Inhibitor"], 1,
   "NAD is a coenzyme (made from vitamin niacin) that carries hydrogen/electrons in oxidation reactions."),
 M(5, 2, 138, "5.6", "The enzymes that catalyse the reactions in which two molecules are joined together by synthesis of new bonds, using energy from ATP, are placed in the group:",
   ["Hydrolase", "Ligase", "Lyase", "Transferase"], 1,
   "Ligases join two molecules by forming new bonds, using energy from ATP."),
 M(5, 3, 138, "5.6", "Which of the following is an example of hydrolases?",
   ["Lipase", "Glycogen phosphorylase", "Pyruvate decarboxylase", "Cytochrome oxidase"], 0,
   "Lipase breaks lipids into fatty acids and glycerol by adding water, so it is a hydrolase."),
 M(5, 4, 138, "5.1", "Which of the following statements about enzymes is correct?",
   ["They increase the activation energy of a reaction.", "They are consumed during the reaction.",
    "They are specific in terms of the reactions they catalyse.", "They always work optimally at high temperatures."], 2,
   "Enzymes are specific; they lower (not raise) activation energy, are not used up and work best at an optimum temperature."),
 M(5, 5, 138, "5.2", "Enzyme B requires Zn²⁺ to catalyse the conversion of substrate X. The zinc is best identified as a(n):",
   ["Coenzyme", "Activator", "Substrate", "Product"], 1,
   "Metal ions such as Zn²⁺ that help an enzyme work are inorganic cofactors called activators."),
 M(5, 6, 138, "5.4", "If an enzyme solution is saturated with substrate, the most effective way to obtain an even faster yield of products would be",
   ["Add more of the enzymes", "Add more substrate", "Add an allosteric inhibitor", "Add a non-competitive inhibitor"], 0,
   "At saturation all active sites are busy, so only more enzyme molecules can raise the rate."),
 M(5, 7, 138, "5.5", "How does a non-competitive inhibitor decrease the rate of an enzyme-catalysed reaction?",
   ["By binding the active site of the enzyme", "By changing the shape of the enzyme",
    "By changing the free energy change of the reaction", "By acting as a coenzyme for the reaction"], 1,
   "It binds a site other than the active site and changes the enzyme's shape, so the substrate no longer fits."),
 M(5, 8, 138, "5.6", "Which enzyme class is responsible for catalysing the addition of water to a substrate molecule?",
   ["Ligase", "Lyase", "Hydrolase", "Isomerase"], 2,
   "Hydrolases break bonds by adding water (hydrolysis)."),
 X("Short", 5, 1, "5.2", "Define enzyme and cofactor."),
 X("Short", 5, 2, "5.2", "Differentiate between coenzyme and prosthetic group."),
 X("Short", 5, 3, "5.6", "What are hydrolases? Give two examples."),
 X("Short", 5, 4, "5.3", "What is meant by activation energy?"),
 X("Short", 5, 5, "5.5", "Define feedback inhibition."),
 X("Short", 5, 6, "5.5", "Give examples of competitive and non-competitive inhibitors."),
 S(5, 7, 139, "5.4", "What is optimum pH? Give optimum pH of three human enzymes.",
   "Optimum pH is the pH at which an enzyme works at its maximum rate. Pepsin about pH 2, salivary amylase about pH 6.8, "
   "trypsin about pH 8 (papain, a plant enzyme, about pH 6-7)."),
 X("Long", 5, 1, "5.1", "Describe the structure of an enzyme, explaining the role and parts of the active site."),
 X("Long", 5, 2, "5.2", "Differentiate among the three types of cofactors with examples."),
 X("Long", 5, 3, "5.3", "Explain the mechanism of enzyme action through the induced fit model, comparing it with the lock-and-key model."),
 X("Long", 5, 4, "5.3", "Define activation energy. Explain through a graph how an enzyme speeds up a reaction."),
 L(5, 5, 139, "5.4", "Describe the effect of temperature on the rate of enzyme action.",
   "Rising temperature increases the kinetic energy of enzyme and substrate molecules, so they collide more often and the "
   "rate rises (roughly doubling for every 10 °C rise) up to the optimum temperature, where the rate is maximum (about "
   "37 °C for most human enzymes).\n"
   "Above the optimum, heat breaks the hydrogen and ionic bonds that hold the enzyme's 3D shape; the active site changes "
   "(denaturation), substrates no longer fit and the rate falls sharply, reaching zero. Denaturation is usually permanent.\n"
   "At low temperature enzymes are inactive but not destroyed; activity returns on warming.\n"
   "Graph: rate rises gradually to a peak at the optimum, then falls steeply."),
 L(5, 6, 139, "5.4", "Compare the optimum temperatures of enzymes of human and thermophilic bacteria.",
   "Human enzymes: optimum about 37 °C (body temperature); most denature above about 45 °C.\n"
   "Thermophilic bacteria (living in hot springs, e.g. Thermus aquaticus): enzymes have optimum temperatures of about "
   "70-80 °C or more; Taq DNA polymerase works at about 72 °C and survives 95 °C.\n"
   "Reason: thermophile enzymes have extra stabilising bonds (more ionic bonds, disulphide bonds, hydrophobic cores) that "
   "keep their shape at high temperature; at 37 °C they work only slowly.\n"
   "Use: heat-stable enzymes are used in PCR and industry."),
 L(5, 7, 139, "5.4", "Describe how the concentration of enzyme affects the rate of enzyme action.",
   "When substrate is present in excess, the rate of reaction is directly proportional to enzyme concentration: doubling "
   "the enzyme doubles the number of active sites available, so more enzyme-substrate complexes form per unit time.\n"
   "Graph: a straight line rising with enzyme concentration.\n"
   "If substrate is limited, adding more enzyme raises the rate only until all substrate molecules are being used; the "
   "line then levels off because substrate becomes the limiting factor.\n"
   "Cells control the amount of enzyme (by gene expression) to regulate metabolism."),
 L(5, 8, 139, "5.4", "Explain the effect of substrate concentration on the rate of enzyme action.",
   "At a fixed enzyme concentration, increasing substrate concentration increases the rate, because more substrate "
   "molecules collide with free active sites and more enzyme-substrate complexes form.\n"
   "As substrate increases further, more and more active sites are occupied and the rise in rate slows down.\n"
   "When all active sites are busy (saturation), the rate reaches its maximum (Vmax) and stays constant; more substrate "
   "has no effect — only more enzyme can raise the rate.\n"
   "Graph: rate rises steeply at first, then curves and levels off (plateau)."),
 X("Long", 5, 9, "5.5", "Describe enzyme inhibition, its types and its significance."),
 L(5, 10, 139, "5.5", "Categorize inhibitors into competitive and non-competitive inhibitors.",
   "Inhibitors are substances that slow down or stop enzyme action.\n"
   "Competitive inhibitors: resemble the substrate in shape, bind the active site and compete with the substrate; the "
   "effect is reversible and can be overcome by adding more substrate. Example: malonic acid inhibits succinic "
   "dehydrogenase (it resembles succinate); sulpha drugs compete with PABA in bacteria.\n"
   "Non-competitive inhibitors: do not resemble the substrate; they bind another (allosteric) site and change the shape of "
   "the enzyme and active site, so the substrate cannot fit or react; adding more substrate does not remove the effect. "
   "Examples: heavy metal ions (Hg²⁺, Ag⁺, Pb²⁺), cyanide (on cytochrome oxidase).\n"
   "Inhibitors may also be reversible or irreversible (irreversible ones bind permanently, e.g. nerve gases)."),
 X("Long", 5, 11, "5.5", "Explain feedback inhibition with an example."),
 X("Long", 5, 12, "5.6", "Classify enzymes on the basis of the reactions they catalyse."),
 L(5, 13, 139, "5.6", "Give examples of enzymes' naming according to substrates.",
   "Many enzymes are named by adding the suffix '-ase' to the name of their substrate:\n"
   "Proteases (pepsin, trypsin) act on proteins; lipases act on lipids; carbohydrases act on carbohydrates: amylase on "
   "starch (amylum), cellulase on cellulose, maltase on maltose, sucrase on sucrose, lactase on lactose; nucleases act on "
   "nucleic acids: RNAase on RNA, DNAase on DNA; ATPase acts on ATP; urease acts on urea.\n"
   "This naming tells at once which substance the enzyme acts on; some old names (pepsin, trypsin) do not follow it."),
 I(5, 1, 139, "5.1", "Does physical exercise involve anabolic processes, catabolic processes, or both? Give evidence for your answer.",
   "Both. During exercise, catabolic processes dominate: glucose, glycogen and fats are broken down by respiration to "
   "release energy as ATP for muscle contraction; in heavy exercise glucose is broken to lactic acid, and breathing and "
   "heart rate rise to supply O₂ and remove CO₂. Anabolic processes also occur: ATP is re-made from ADP and phosphate, "
   "and after exercise glycogen is re-synthesised, lactic acid is converted back to glucose in the liver and muscle "
   "proteins are built up (muscles grow with training). All these steps are catalysed by specific enzymes."),
 I(5, 2, 139, "5.3", "If a chemical reaction could occur without an enzyme, why is it important to have one?",
   "Without an enzyme most cell reactions are far too slow at body temperature because of their high activation energy. "
   "An enzyme lowers the activation energy, making the reaction millions of times faster without high temperature that "
   "would damage cells. Enzymes are specific, so the cell can choose which reactions happen, and they can be switched on "
   "or off (inhibitors, feedback inhibition, gene expression) to control metabolism. So enzymes make life's reactions fast "
   "enough, safe and regulated."),
 I(5, 3, 139, "5.4", "Construct and interpret graphs based on data about the effect of temperature, enzyme concentration and substrate concentration on the rate of enzyme action.",
   "Temperature: rate (y-axis) against temperature (x-axis) rises gradually to a peak at the optimum (about 37 °C for "
   "human enzymes), then falls steeply to zero as the enzyme denatures. Enzyme concentration (substrate in excess): a "
   "straight line through the origin — rate is proportional to the number of active sites. Substrate concentration (fixed "
   "enzyme): rate rises steeply, then curves and levels off at Vmax when all active sites are saturated; beyond this only "
   "more enzyme raises the rate. Reading such graphs shows the limiting factor at each point."),
 I(5, 4, 139, "5.5", "Identify the competitive and non-competitive inhibitors from a list of chemicals used in daily life.",
   "Competitive inhibitors resemble a substrate and block the active site: e.g. ethanol competes with methanol for alcohol "
   "dehydrogenase (used to treat methanol poisoning), sulpha drugs compete with PABA in bacteria, statins compete at the "
   "cholesterol-making enzyme, and methotrexate competes with folic acid. Non-competitive inhibitors bind elsewhere and "
   "change the enzyme's shape: e.g. heavy metals such as mercury, lead and silver (in some pesticides and old paints), "
   "cyanide, and many pesticides and nerve agents (which often act irreversibly). Aspirin permanently blocks the "
   "cyclo-oxygenase enzyme (irreversible inhibition)."),

 # ---- Chapter 6: Bioenergetics (exercise p. 164-166)
 M(6, 1, 164, "6.1", "What main process occurs during the dark reaction of photosynthesis?",
   ["Release of oxygen", "Energy absorption by chlorophyll", "Adding of hydrogen to CO₂", "Formation of ATP"], 2,
   "In the Calvin cycle CO₂ is reduced: hydrogen from NADPH is added using ATP to make sugar."),
 M(6, 2, 164, "6.2", "What is TRUE about glycolysis?",
   ["It produces no ATP", "It takes place only in aerobic respiration", "It takes place in the mitochondrion",
    "It reduces 2 molecules of NAD⁺ for every glucose molecule processed"], 3,
   "Glycolysis (in the cytoplasm, aerobic and anaerobic) forms 2 NADH and a net 2 ATP per glucose."),
 M(6, 3, 164, "6.1", "Which of the following are produced by the reactions that occur in the thylakoid and consumed by the reactions that occur in the stroma?",
   ["CO₂ and H₂O", "Glucose and O₂", "NADP⁺ and ADP", "ATP and NADPH"], 3,
   "Light reactions in the thylakoids make ATP and NADPH, which the Calvin cycle in the stroma uses."),
 M(6, 4, 164, "6.2", "When deprived of oxygen, yeast cells obtain energy by fermentation, producing CO₂, ATP and:",
   ["Acetyl CoA", "Ethyl alcohol", "Lactic acid", "Pyruvic acid"], 1,
   "Yeast carries out alcoholic fermentation: pyruvic acid → ethyl alcohol + CO₂."),
 M(6, 5, 164, "6.2", "Conversion of Glucose 6-phosphate into Fructose 6-phosphate is:",
   ["Isomerization", "Polymerization", "Condensation", "Phosphorylation"], 0,
   "Glucose 6-phosphate and fructose 6-phosphate are isomers; the step is catalysed by an isomerase."),
 M(6, 6, 164, "6.2", "In which of the following conversions, ATP is produced?",
   ["Alpha ketoglutaric acid into succinyl CoA", "Succinyl CoA into succinic acid", "Succinic acid into fumaric acid",
    "Fumaric acid into malic acid"], 1,
   "Succinyl CoA → succinic acid gives ATP (GTP) by substrate-level phosphorylation in the Krebs cycle."),
 M(6, 7, 165, "6.2", "In electron transport chain, FADH₂ produces how many ATPs?",
   ["One", "Two", "Three", "Four"], 1,
   "FADH₂ enters the chain after the first ATP-making site, so it gives about 2 ATP (NADH gives 3)."),
 M(6, 8, 165, "6.1", "Which of these is CO₂ acceptor during photosynthesis?",
   ["Malic acid", "Ribulose bisphosphate", "Oxaloacetic acid", "Phosphoglyceric acid"], 1,
   "In the Calvin cycle, Rubisco fixes CO₂ onto ribulose bisphosphate (RuBP)."),
 M(6, 9, 165, "6.1", "Which of the following takes the electrons lost by Photosystem I on absorption of light energy?",
   ["Ferredoxin", "Cytochrome", "Cytochrome a-3", "Plastocyanin"], 0,
   "Excited electrons from P700 pass to ferredoxin, which passes them to NADP⁺."),
 M(6, 10, 165, "6.1", "Photosystem-II makes up the electrons lost due to light excitation by taking up the electrons released from,",
   ["Ferredoxin", "NADPH + H⁺", "Plastocyanin", "Photolysis of water"], 3,
   "Splitting of water (photolysis) gives electrons that replace those lost by P680."),
 X("Short", 6, 1, "6.1", "Differentiate between action spectrum and absorption spectrum."),
 X("Short", 6, 2, "6.1", "How is photosynthesis a redox reaction?"),
 X("Short", 6, 3, "6.1", "Which molecule contributes oxygen in glucose, water or CO₂?"),
 X("Short", 6, 4, "6.1", "State the role of CO₂ in photosynthesis."),
 X("Short", 6, 5, "6.1", "Define the electron transport chain."),
 X("Short", 6, 6, "6.2", "What do you mean by glycolysis?"),
 S(6, 7, 165, "6.1", "What is the main structural difference between chlorophyll-a and chlorophyll-b?",
   "Both have a porphyrin head with Mg and a phytol tail. At carbon 3 of the porphyrin ring, chlorophyll-a has a methyl "
   "group (–CH₃) while chlorophyll-b has an aldehyde group (–CHO) (C₅₅H₇₂O₅N₄Mg vs C₅₅H₇₀O₆N₄Mg)."),
 X("Short", 6, 8, "6.2", "How can a cell synthesize ATP through substrate-level phosphorylation?"),
 X("Short", 6, 9, "6.2", "Can pyruvic acid enter the Krebs cycle as such? If not, what changes are made?"),
 S(6, 10, 165, "6.3", "Differentiate between C-3 and C-4 photosynthesis.",
   "In C-3 plants CO₂ is fixed directly by Rubisco onto RuBP and the first stable product is 3-carbon PGA; they suffer "
   "photorespiration. In C-4 plants CO₂ is first fixed in mesophyll cells onto PEP (by PEP carboxylase) to form 4-carbon "
   "oxaloacetic acid, which carries CO₂ to bundle-sheath cells for the Calvin cycle, so photorespiration is reduced "
   "(e.g. maize, sugarcane)."),
 L(6, 1, 165, "6.1", "What are photosynthetic pigments and what role they play in the absorption and conversion of light energy?",
   "Photosynthetic pigments are coloured molecules in the thylakoid membranes that absorb light of particular wavelengths.\n"
   "Types: chlorophylls (a and b) absorb mainly blue-violet and red light and reflect green; carotenoids (carotenes - "
   "orange, xanthophylls - yellow) absorb blue-green light.\n"
   "Chlorophyll-a is the main pigment; chlorophyll-b and carotenoids are accessory pigments that widen the range of light "
   "used and pass the absorbed energy to chlorophyll-a; carotenoids also protect chlorophyll from strong light.\n"
   "Pigments are grouped into photosystems: light-harvesting (antenna) pigments pass energy by resonance to the "
   "reaction-centre chlorophyll-a (P680 in PS-II, P700 in PS-I), which loses an excited electron to the primary electron "
   "acceptor. This electron flow through the electron transport chain converts light energy into chemical energy as ATP "
   "and NADPH."),
 L(6, 2, 165, "6.1", "How are the absorption spectra of chlorophyll 'a' and 'b' different?",
   "An absorption spectrum is a graph of the amount of light a pigment absorbs at each wavelength.\n"
   "Both chlorophylls absorb mainly in the blue-violet (400-500 nm) and red (600-700 nm) regions and absorb very little "
   "green light (so leaves look green).\n"
   "Chlorophyll-a has its peaks at about 430 nm (blue-violet) and 662 nm (red).\n"
   "Chlorophyll-b has peaks shifted: about 453 nm (towards blue) and 642 nm (slightly shorter red); it absorbs more blue "
   "and less far-red light than chlorophyll-a.\n"
   "Because the two spectra differ (due to –CH₃ in a versus –CHO in b), together they absorb a wider range of wavelengths; "
   "chlorophyll-b passes its absorbed energy to chlorophyll-a."),
 X("Long", 6, 3, "6.1", "Describe and illustrate how photosynthetic pigments are organized in the thylakoid membrane."),
 X("Long", 6, 4, "6.1", "Describe how the role of water in photosynthesis can be explained through experiments."),
 X("Long", 6, 5, "6.1", "What are the events that capture light and convert it into chemical energy during the light-dependent reactions?"),
 X("Long", 6, 6, "6.1", "Illustrate cyclic photophosphorylation."),
 X("Long", 6, 7, "6.1", "Describe the light-independent reactions of photosynthesis (Calvin cycle)."),
 X("Long", 6, 8, "6.2", "What happens to glucose in anaerobic respiration? How do different organisms modify the end products?"),
 X("Long", 6, 9, "6.2", "How is glucose broken down to pyruvic acid in glycolysis?"),
 X("Long", 6, 10, "6.2", "Describe how the Krebs cycle completes the oxidation of glycolytic products."),
 X("Long", 6, 11, "6.2", "Explain the passage of electrons through the respiratory electron transport chain."),
 X("Long", 6, 12, "6.1", "Define chemiosmosis. How is it related to the electron transport chain?"),
 L(6, 13, 166, "6.2", "Through which ways proteins and fats enter cellular respiration?",
   "Fats: lipases hydrolyse fats into glycerol and fatty acids. Glycerol is converted to PGAL (glyceraldehyde phosphate) "
   "and enters glycolysis. Fatty acids are broken by β-oxidation in the mitochondria into 2-carbon units of acetyl CoA, "
   "which enter the Krebs cycle; this also yields NADH and FADH₂, so fats give about twice as much energy per gram as "
   "carbohydrates.\n"
   "Proteins: proteases hydrolyse proteins into amino acids. Amino acids are deaminated (the –NH₂ group is removed and "
   "converted to urea). The remaining carbon skeletons enter respiration at different points: as pyruvic acid, acetyl CoA "
   "or Krebs cycle intermediates (e.g. α-ketoglutarate, oxaloacetate, fumarate).\n"
   "Thus glycolysis and the Krebs cycle act as a common pathway for all fuels."),
 L(6, 14, 166, "6.3", "Define photorespiration and present it in proving that \"photosynthesis is not perfect\".",
   "Photorespiration is the light-dependent uptake of O₂ and release of CO₂ that occurs when Rubisco combines RuBP with O₂ "
   "instead of CO₂ (oxygenase activity), mainly in hot, dry conditions when stomata close and CO₂ falls.\n"
   "RuBP + O₂ → one PGA + one 2-carbon phosphoglycolate; the glycolate is processed in peroxisomes and mitochondria, "
   "releasing CO₂.\n"
   "Why photosynthesis is not perfect: (1) Rubisco cannot fully tell CO₂ from O₂; (2) photorespiration produces no sugar "
   "and no ATP, instead it uses ATP and NADPH; (3) it releases already-fixed carbon as CO₂, and in hot climates can waste "
   "up to half of the carbon fixed by C-3 plants, lowering yield. C-4 and CAM plants evolved ways to reduce it."),
 L(6, 15, 166, "6.3", "What are the effects of temperature on the oxidative activity of Rubisco?",
   "Rubisco can act as a carboxylase (fixes CO₂) or an oxygenase (fixes O₂, starting photorespiration).\n"
   "As temperature rises: (1) the solubility of CO₂ in water falls faster than that of O₂, so the O₂/CO₂ ratio in leaf "
   "cells rises; (2) Rubisco's affinity for CO₂ decreases relative to O₂; (3) hot, dry weather makes stomata close, so CO₂ "
   "inside the leaf falls and O₂ from photosynthesis builds up.\n"
   "Hence the oxygenase (oxidative) activity of Rubisco and photorespiration increase with temperature, reducing net "
   "photosynthesis in C-3 plants; at lower temperatures carboxylation is favoured."),
 L(6, 16, 166, "6.3", "How is the process of C4 photosynthesis an adaptation to deal with the problem of photorespiration?",
   "In C-4 plants (maize, sugarcane) the leaf has Kranz anatomy: mesophyll cells surround bundle-sheath cells.\n"
   "In mesophyll cells CO₂ is fixed by PEP carboxylase, which has a high affinity for CO₂ and does not react with O₂, onto "
   "phosphoenol pyruvic acid (3-C) to form oxaloacetic acid (4-C), which becomes malic acid.\n"
   "Malic acid moves to the bundle-sheath cells, where it is broken down to pyruvic acid and CO₂; this builds up a high CO₂ "
   "concentration around Rubisco, so Rubisco fixes CO₂ in the Calvin cycle instead of O₂.\n"
   "Pyruvic acid returns to the mesophyll and is changed back to PEP using ATP.\n"
   "The extra ATP cost is worthwhile in hot climates because photorespiration is almost eliminated."),
 I(6, 1, 166, "6.2", "Why does cellular respiration release energy more efficiently than fermentation?",
   "In fermentation glucose is broken only to lactic acid or ethanol, which still contain most of the energy, and only "
   "the 2 ATP of glycolysis are formed. In aerobic respiration pyruvic acid is completely oxidised to CO₂ and H₂O in the "
   "Krebs cycle, and NADH and FADH₂ pass electrons down the electron transport chain to oxygen, the final acceptor; "
   "chemiosmosis then makes about 34 more ATP. So aerobic respiration gives about 36-38 ATP per glucose (about 19 times "
   "more), because oxygen allows the complete release of the energy in glucose."),
 I(6, 2, 166, "6.2", "Why is the conversion of glucose into ATP during cellular respiration considered a more efficient use of energy than burning glucose directly?",
   "Burning glucose releases all its energy at once as heat and light, which cells cannot use and which would damage them. "
   "In respiration, glucose is oxidised in many small enzyme-controlled steps at body temperature, and the energy is "
   "released gradually and trapped in a usable form, ATP, through substrate-level and oxidative phosphorylation. About "
   "40% of the energy of glucose is conserved in ATP, much better than most machines; ATP can then be spent in small "
   "amounts wherever it is needed."),
 I(6, 3, 166, "6.1", "Why might a disruption in either photosynthesis or respiration processes affect global carbon and oxygen cycles?",
   "Photosynthesis and respiration are opposite, linked processes: photosynthesis removes CO₂ from the air and releases "
   "O₂, while respiration (and decomposition) uses O₂ and returns CO₂. Their balance keeps atmospheric CO₂ and O₂ levels "
   "fairly steady. If photosynthesis is reduced (deforestation, pollution, death of phytoplankton), CO₂ builds up, adding to "
   "global warming, and less O₂ and food are produced. If respiration and decomposition were disrupted, carbon would stay "
   "locked in dead matter and less CO₂ would be available for photosynthesis. So a change in either upsets the whole "
   "carbon and oxygen cycle."),
]

globals().update(split(ITEMS))
