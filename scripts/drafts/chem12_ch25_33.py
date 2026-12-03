# Class 12 Chemistry (Punjab, PECTAA 2026, English medium; 2027 exam) - draft questions, chapters 25-33.
# Written in our own words following the textbook. Sections and pages are resolved from topic keys (see build script).
# ALP 2026-27 (Notification 1258) removals avoided: 25.2 retrosynthesis and synthesis of some compounds, 25.3 pharmaceutical
# products, 25.4 AI in drug design; 26.2 nylon, 26.3 identifying polymers/repeat units, 26.5 non-degradable polymers,
# 26.6 artificial organs; 27.1.1, 27.2.2, 27.3 enzymes, 27.4.4, 27.5 nucleic acids, 27.6 minerals; 28.4 gas chromatography;
# 29.1 index of hydrogen deficiency, 29.2 atomic spectrum, 29.6 mass spectrometry; 30.7 ¹³C NMR; 31.2 toxicity and recycling,
# 31.7 energy density, 31.8 solar cells; 32.1 therapeutic index, 32.3.2 opiates, 32.4 viral infections, 32.8 climate change and
# crops, 32.9 genetic engineering, 32.13, 32.14; 33.4, 33.5 water pollution by human activities and its effects, 33.7, 33.8.

def M(ch, key, diff, q, o, a, why): return dict(ch=ch, key=key, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, key, diff, q, ans): return dict(ch=ch, key=key, diff=diff, q=q, ans=ans)
def L(ch, key, diff, q, ans): return dict(ch=ch, key=key, diff=diff, q=q, ans=ans)

MCQ = [
 # ---- 25 Organic synthesis
 M(25, "routes", "medium", "To increase the carbon chain of a halogenoalkane by one carbon, it is treated with:", ["aqueous NaOH", "ethanolic KCN", "alcoholic KOH", "NH₃"], 1, "Forms a nitrile."),
 M(25, "routes", "medium", "Which reagent converts a primary alcohol directly to a carboxylic acid?", ["NaBH₄", "excess acidified K₂Cr₂O₇ under reflux", "PCl₅", "conc. H₂SO₄ at 170 °C"], 1, "Complete oxidation."),
 M(25, "routes", "medium", "Ethene can be converted to ethanol by:", ["steam with H₃PO₄ catalyst", "KMnO₄", "HCN", "Br₂"], 0, "Hydration."),
 M(25, "routes", "medium", "Which conversion is a reduction?", ["ethanol → ethanal", "ethanal → ethanol", "ethanol → ethene", "ethanoic acid → ethyl ethanoate"], 1, "Addition of hydrogen."),
 M(25, "routes", "easy", "A planned sequence of reactions to make a target compound from starting materials is called:", ["analysis", "synthesis", "hydrolysis", "polymerization"], 1, "Organic synthesis."),

 # ---- 26 Polymers
 M(26, "types", "easy", "Which pair of monomers reacts to form a polyester?", ["diamine and dicarboxylic acid", "diol and dicarboxylic acid", "ethene and chloroethene", "amino acid only"], 1, "Ester links –COO–."),
 M(26, "types", "easy", "Polythene is an example of:", ["condensation polymer", "addition polymer", "natural polymer", "copolymer of amides"], 1, "Formed from ethene by addition."),
 M(26, "types", "medium", "In condensation polymerization, each linkage formed releases a small molecule such as:", ["H₂", "H₂O or HCl", "O₂", "CO₂"], 1, "Elimination of a small molecule."),
 M(26, "types", "easy", "The monomer of PVC is:", ["ethene", "chloroethene", "propene", "styrene"], 1, "CH₂=CHCl."),
 M(26, "types", "medium", "Proteins are natural polymers of:", ["glucose", "amino acids", "nucleotides", "fatty acids"], 1, "Polyamides."),
 M(26, "uses", "medium", "Which polymer is commonly used for water pipes and electrical insulation?", ["PVC", "polystyrene", "starch", "terylene"], 0, "Rigid, insulating, chemically resistant."),

 # ---- 27 Biochemistry
 M(27, "carbs", "easy", "Glucose is a building block for all, except:", ["cellulose", "glycogen", "insulin", "starch"], 2, "Insulin is a protein."),
 M(27, "carbs", "easy", "Sucrose on hydrolysis gives:", ["glucose only", "glucose and fructose", "glucose and galactose", "fructose only"], 1, "Disaccharide."),
 M(27, "carbs", "medium", "The bond joining monosaccharide units is the:", ["peptide bond", "glycosidic bond", "ester bond", "hydrogen bond"], 1, "C–O–C link."),
 M(27, "proteins", "medium", "The sequence of amino acids in a protein is its:", ["primary structure", "secondary structure", "tertiary structure", "quaternary structure"], 0, "Order of residues."),
 M(27, "proteins", "medium", "α-helix and β-pleated sheet are examples of protein:", ["primary structure", "secondary structure", "tertiary structure", "quaternary structure"], 1, "Held by H-bonds between backbone groups."),
 M(27, "lipids", "medium", "Fats and oils are esters of glycerol with:", ["amino acids", "fatty acids", "glucose", "phosphoric acid only"], 1, "Triglycerides."),
 M(27, "lipids", "medium", "Oils are liquid at room temperature mainly because they contain more:", ["saturated fatty acids", "unsaturated fatty acids", "glycerol", "proteins"], 1, "C=C kinks prevent close packing."),

 # ---- 28 Chromatography
 M(28, "principle", "easy", "A substance has a very low Rf value. This indicates that it:", ["is insoluble in the solvent", "is highly soluble in the solvent", "strongly sticks to the paper (stationary phase)", "has a high density"], 2, "It moves very little."),
 M(28, "principle", "easy", "Rf value is defined as:", ["distance moved by solvent/distance moved by spot", "distance moved by spot/distance moved by solvent front", "time taken by spot", "spot area/paper area"], 1, "Always ≤ 1."),
 M(28, "paper", "medium", "In paper chromatography the stationary phase is:", ["the solvent", "water held in the cellulose fibres", "the glass plate", "silica gel"], 1, "Partition chromatography."),
 M(28, "tlc", "medium", "In thin layer chromatography the stationary phase is commonly:", ["cellulose", "silica gel or alumina on a plate", "a liquid", "a gas"], 1, "Adsorption."),
 M(28, "tlc", "medium", "Colourless spots on a TLC plate can be located by:", ["UV light or iodine vapour", "heating to 1000 °C", "adding water", "a magnet"], 0, "Visualizing agents."),

 # ---- 29 Spectroscopy I
 M(29, "basics", "easy", "Spectroscopy deals with the interaction of matter with:", ["heat only", "electromagnetic radiation", "electric current", "sound"], 1, "Definition."),
 M(29, "basics", "medium", "Which radiation has the highest energy?", ["infrared", "visible", "ultraviolet", "radio waves"], 2, "Shortest wavelength of these."),
 M(29, "uv", "medium", "The transition possible in the UV region for C₂H₄ is:", ["n → π*", "n → σ*", "σ → π*", "π → π*"], 3, "C=C π electrons; no lone pairs."),
 M(29, "uv", "medium", "A group responsible for absorption in the UV-visible region is called a:", ["auxochrome", "chromophore", "ligand", "fingerprint"], 1, "E.g. C=C, C=O, N=N."),
 M(29, "ir", "medium", "In IR spectroscopy a strong band near 1700 cm⁻¹ indicates:", ["O–H", "C=O", "C–H", "N–H"], 1, "Carbonyl stretch."),
 M(29, "ir", "medium", "A broad IR absorption at 2500–3300 cm⁻¹ is characteristic of:", ["alcohol O–H", "carboxylic acid O–H", "C≡N", "C=C"], 1, "Strong hydrogen bonding."),
 M(29, "ir", "medium", "IR radiation causes molecules to undergo:", ["electronic transitions", "bond vibrations", "nuclear spin flips", "ionization"], 1, "Stretching and bending."),

 # ---- 30 NMR
 M(30, "principle", "easy", "NMR relies on the magnetic property of nuclei known as:", ["chemical shift", "nuclear density", "nuclear spin", "signal intensity"], 2, "Spin ½ nuclei like ¹H."),
 M(30, "tms", "easy", "The reference compound in ¹H NMR is:", ["CDCl₃", "tetramethylsilane", "benzene", "water"], 1, "δ = 0 ppm."),
 M(30, "shift", "medium", "Chemical shift is measured in:", ["Hz", "ppm", "tesla", "cm⁻¹"], 1, "Field-independent units."),
 M(30, "split", "medium", "By the n + 1 rule, a CH₃ group next to a CH₂ group appears as a:", ["singlet", "doublet", "triplet", "quartet"], 2, "Two neighbouring H: 2 + 1 = 3."),
 M(30, "split", "medium", "The number of ¹H NMR signals for ethanol (CH₃CH₂OH) is:", ["1", "2", "3", "6"], 2, "Three environments."),
 M(30, "tms", "medium", "Deuterium does not appear in a ¹H NMR spectrum because:", ["it has no protons", "it resonates at a very different frequency", "it is radioactive", "it has no mass"], 1, "Different nucleus, different frequency."),

 # ---- 31 Materials and energy
 M(31, "ceramics", "easy", "Which property makes ceramics suitable for furnace bricks?", ["conductivity", "low density", "high melting point", "flexibility"], 2, "Refractory."),
 M(31, "xray", "medium", "X-ray crystallography is based on:", ["absorption of IR", "diffraction of X-rays by atoms in a crystal", "emission of electrons", "nuclear spin"], 1, "Diffraction pattern gives atomic positions."),

 # ---- 32 Medicine, agriculture and industry
 M(32, "fert", "easy", "Which N-P-K nutrient promotes protein synthesis and chlorophyll formation?", ["nitrogen", "phosphorus", "potassium", "sulphur"], 0, "N is part of amino acids and chlorophyll."),
 M(32, "fert", "medium", "Urea contains about what percentage of nitrogen?", ["21%", "35%", "46%", "82%"], 2, "CO(NH₂)₂: 28/60."),
 M(32, "fert", "medium", "Phosphorus in fertilizers mainly helps in:", ["root development and energy transfer", "leaf colour only", "water uptake only", "nitrogen fixation"], 0, "ATP, root growth."),
 M(32, "drugs", "medium", "Penicillin acts by inhibiting the enzyme:", ["amylase", "transpeptidase", "pepsin", "lipase"], 1, "Blocks bacterial cell-wall cross-linking."),
 M(32, "drugs", "medium", "The key reactive feature of penicillin is its:", ["benzene ring", "β-lactam ring", "ester group", "long chain"], 1, "Strained four-membered ring."),
 M(32, "pest", "medium", "Pesticides used to kill weeds are called:", ["insecticides", "herbicides", "fungicides", "rodenticides"], 1, "Herb = plant."),

 # ---- 33 Water
 M(33, "pollutants", "medium", "Which condition results from cadmium replacing calcium in the skeleton?", ["Minamata disease", "blue baby syndrome", "itai-itai disease", "chloracne"], 2, "Brittle bones."),
 M(33, "pollutants", "medium", "Minamata disease is caused by:", ["lead", "mercury", "cadmium", "arsenic"], 1, "Methylmercury in fish."),
 M(33, "treat", "medium", "Chlorine is added during water treatment to:", ["remove hardness", "kill microorganisms", "remove colour only", "add minerals"], 1, "Disinfection."),
 M(33, "treat", "medium", "Alum is added in water treatment for:", ["disinfection", "coagulation of suspended particles", "softening", "aeration"], 1, "Flocculation."),
 M(33, "treat", "medium", "Reverse osmosis removes dissolved salts by forcing water through a:", ["sand bed", "semipermeable membrane", "charcoal filter", "ion exchanger"], 1, "Pressure greater than osmotic pressure."),
 M(33, "quality", "medium", "A high BOD value of water indicates:", ["pure water", "high organic pollution", "high dissolved oxygen", "low temperature"], 1, "Microbes use much oxygen."),
 M(25, "routes", "medium", "Which reagent converts an aldehyde into a primary alcohol?", ["K₂Cr₂O₇/H⁺", "NaBH₄", "PCl₅", "conc. H₂SO₄"], 1, "Reduction."),
 M(25, "routes", "medium", "Hydrolysis of a nitrile with dilute acid gives a:", ["primary amine", "carboxylic acid", "alcohol", "ketone"], 1, "RCN → RCOOH."),
 M(25, "routes", "medium", "Which conversion requires two steps?", ["ethene → ethanol", "ethanol → ethanoic acid", "ethene → ethanoic acid", "ethanal → ethanol"], 2, "Hydration then oxidation."),
 M(26, "types", "medium", "Which polymer is formed by condensation?", ["polythene", "PVC", "polyester", "polystyrene"], 2, "Water eliminated."),
 M(28, "paper", "easy", "Amino acid spots on a paper chromatogram are made visible with:", ["iodine solution", "ninhydrin", "litmus", "starch"], 1, "Purple spots."),
 M(28, "principle", "medium", "Chromatography separates components on the basis of their different:", ["colours only", "distribution between stationary and mobile phases", "densities", "boiling points only"], 1, "Partition/adsorption."),
 M(29, "ir", "medium", "The IR region of most use in organic analysis is:", ["4000–400 cm⁻¹", "200–400 nm", "1–100 MHz", "0.1–1 nm"], 0, "Mid-infrared."),
 M(30, "split", "medium", "The ¹H NMR spectrum of propanone shows:", ["one singlet", "two singlets", "a triplet and a quartet", "a doublet"], 0, "Six equivalent protons."),
 M(30, "shift", "medium", "A proton next to an electronegative atom has a:", ["lower δ (upfield)", "higher δ (downfield)", "zero δ", "negative δ"], 1, "Deshielded."),
 M(31, "semi", "medium", "Which element is most widely used in computer chips?", ["copper", "silicon", "carbon", "iron"], 1, "Semiconductor."),
 M(31, "alloys", "medium", "Steel is an alloy of iron with:", ["copper", "carbon", "zinc", "tin"], 1, "Small % of carbon."),
 M(32, "pest", "medium", "Pesticide resistance in pests develops mainly by:", ["mutation caused by the pesticide in every pest", "natural selection of resistant individuals", "learning", "migration"], 1, "Survivors breed."),
 M(33, "treat", "medium", "The disinfectant that leaves no residual protection in water mains is:", ["chlorine", "chloramine", "ozone", "bleaching powder"], 2, "Ozone decomposes quickly."),
 M(26, "types", "medium", "A monomer containing a C=C double bond usually forms a(n):", ["condensation polymer", "addition polymer", "protein", "polyester"], 1, "Predicting polymer type from monomer."),
 M(27, "lipids", "medium", "Phospholipids are classified as:", ["simple lipids", "compound lipids", "derived lipids", "carbohydrates"], 1, "Lipid + phosphate group."),
 M(28, "tlc", "medium", "In TLC the slurry spread on the glass slide is made of:", ["cellulose", "alumina or silica", "starch", "charcoal"], 1, "Dried in an oven."),
 M(31, "fuels", "easy", "The major component of natural gas is:", ["ethane", "methane", "propane", "butane"], 1, "CH₄."),
 M(31, "fuels", "medium", "Crude oil is separated into fractions by:", ["cracking", "fractional distillation", "filtration", "electrolysis"], 1, "Different boiling ranges."),
 M(31, "fuels", "medium", "Breaking large hydrocarbon molecules into smaller, more useful ones is called:", ["polymerization", "cracking", "reforming", "distillation"], 1, "Thermal or catalytic."),
 M(31, "nuclear", "medium", "In nuclear fission a heavy nucleus such as U-235:", ["combines with another nucleus", "splits into lighter nuclei releasing energy", "emits only light", "becomes stable without change"], 1, "Neutron-induced splitting."),
 M(31, "alloys", "medium", "In fibreglass, the matrix mainly:", ["provides strength", "conducts electricity", "holds the reinforcement", "increases weight"], 2, "Reinforcement gives strength."),
 M(32, "ph", "medium", "The normal pH of the stomach is about:", ["1.5–3.5", "5–6", "7", "8–9"], 0, "Highly acidic."),
 M(32, "acidrain", "medium", "Rain water is called acid rain when its pH is below:", ["7.0", "6.5", "5.6", "4.0"], 2, "Normal rain has pH ≈ 5.6 due to carbonic acid."),
 M(32, "industry", "medium", "Caustic soda is heavily used in Pakistan's textile industry for:", ["dyeing only", "mercerizing cotton", "bleaching wool", "making fertilizer"], 1, "Strengthens and adds lustre to cotton."),
 M(33, "pollutants", "medium", "Plastic particles smaller than 5 mm in water are called:", ["nanoparticles", "microplastics", "colloids", "sediments"], 1, "Persistent pollutants."),
]

SHORT = [
 # ---- 25
 S(25, "routes", "medium", "What is meant by organic synthesis? Why is planning a route important?", "Making a target molecule from simpler starting materials through a series of reactions; planning chooses the fewest, highest-yield and safest steps with available reagents."),
 S(25, "routes", "medium", "Differentiate between synthesis and retrosynthesis.", "Synthesis works forward from starting materials to the target; retrosynthesis works backward from the target, breaking it into simpler precursors to plan the route."),
 S(25, "routes", "medium", "How will you convert ethene into ethanoic acid?", "CH₂=CH₂ + H₂O (H₃PO₄, 300 °C) → C₂H₅OH; then reflux with excess acidified K₂Cr₂O₇ → CH₃COOH."),
 S(25, "routes", "medium", "How can bromoethane be converted into propanoic acid?", "C₂H₅Br + KCN (ethanolic) → C₂H₅CN; acid hydrolysis: C₂H₅CN + 2H₂O + H⁺ → C₂H₅COOH + NH₄⁺."),
 S(25, "routes", "medium", "How is ethanol converted into ethylamine?", "C₂H₅OH + PCl₅ → C₂H₅Cl; heat with excess NH₃ in a sealed tube → C₂H₅NH₂."),
 S(25, "routes", "medium", "Give the reagents for converting propan-2-ol into propene and into propanone.", "Propene: conc. H₂SO₄ or Al₂O₃, heat (dehydration). Propanone: acidified K₂Cr₂O₇ (oxidation)."),
 # ---- 26
 S(26, "types", "easy", "Distinguish between addition and condensation polymerization.", "Addition: unsaturated monomers join without loss of any atoms (polythene, PVC). Condensation: monomers with two functional groups join with loss of a small molecule such as H₂O or HCl (polyesters, polyamides)."),
 S(26, "types", "medium", "Write the equation for the formation of PVC and give two applications.", "n CH₂=CHCl → –[CH₂–CHCl]ₙ–. Uses: water and drainage pipes, insulation of electric cables, flooring, raincoats."),
 S(26, "types", "medium", "How is a polyester formed? Give an example.", "A diol condenses with a dicarboxylic acid eliminating water, e.g. ethane-1,2-diol + benzene-1,4-dicarboxylic acid → Terylene (PET)."),
 S(26, "types", "medium", "Define monomer and polymer with an example.", "Monomer: small molecule that joins repeatedly (ethene). Polymer: large molecule of many repeat units (polythene)."),
 S(26, "uses", "medium", "Give two uses each of polythene and polyester.", "Polythene: carrier bags, packaging film, bottles. Polyester: textile fibres, PET bottles."),
 # ---- 27
 S(27, "carbs", "easy", "Classify carbohydrates with examples.", "Monosaccharides (glucose, fructose), disaccharides (sucrose, maltose, lactose), polysaccharides (starch, cellulose, glycogen)."),
 S(27, "carbs", "medium", "How do starch and cellulose differ structurally?", "Both are glucose polymers: starch has α-1,4 (and 1,6 branches in amylopectin) links giving helical coils; cellulose has β-1,4 links giving straight chains held by H-bonds into fibres."),
 S(27, "proteins", "easy", "How is the tertiary structure of a protein formed?", "The polypeptide chain folds into a 3-D shape held by interactions between R groups: hydrogen bonds, ionic bonds, disulphide bridges and hydrophobic interactions."),
 S(27, "proteins", "medium", "What is meant by primary and secondary structure of proteins?", "Primary: sequence of amino acids joined by peptide bonds. Secondary: regular folding (α-helix, β-sheet) held by H-bonds between C=O and N–H of the backbone."),
 S(27, "proteins", "medium", "What is denaturation of proteins?", "Loss of the natural 3-D shape (secondary/tertiary structure) by heat, pH change or heavy metals, without breaking peptide bonds; e.g. boiling egg white."),
 S(27, "lipids", "easy", "In what ways are fats and oils different?", "Fats are solid at room temperature, mostly saturated fatty acids, from animals; oils are liquid, mostly unsaturated fatty acids, from plants."),
 S(27, "lipids", "medium", "What is a triglyceride?", "An ester formed from one glycerol molecule and three fatty acid molecules."),
 # ---- 28
 S(28, "principle", "easy", "What is the principle of paper chromatography?", "Partition: components distribute between stationary water held on paper and the moving solvent; those more soluble in the solvent move farther."),
 S(28, "principle", "medium", "What information does a chromatogram provide?", "Number of components (spots), their identity by Rf comparison with standards, and purity of a sample."),
 S(28, "principle", "medium", "A spot moves 3.0 cm while the solvent front moves 7.5 cm. Calculate Rf.", "Rf = 3.0/7.5 = 0.40."),
 S(28, "tlc", "medium", "Why is TLC not suitable for large-scale separation?", "The thin adsorbent layer can hold only microgram–milligram amounts, so TLC is an analytical technique for identifying components, not for collecting them in bulk."),
 S(28, "tlc", "medium", "Give two advantages of TLC over paper chromatography.", "It is faster and gives sharper, more compact spots; different adsorbents can be used and corrosive locating agents can be applied."),
 S(28, "principle", "medium", "Distinguish between stationary phase and mobile phase.", "Stationary phase stays fixed (paper water, silica gel); mobile phase moves through it carrying the components (solvent or gas)."),
 # ---- 29
 S(29, "basics", "easy", "What is spectroscopy?", "The study of the interaction of electromagnetic radiation with matter, used to identify substances and determine their structures."),
 S(29, "basics", "medium", "Arrange UV, IR, visible and radio waves in order of increasing energy.", "Radio < IR < visible < UV."),
 S(29, "uv", "medium", "Will CH₃CH(OH)CH₃ show significant absorption in the UV-visible region? Justify.", "No. It has no π bonds or conjugated chromophore; only σ → σ* and n → σ* transitions, which occur below 200 nm."),
 S(29, "uv", "medium", "What is a chromophore? Give two examples.", "A group of atoms responsible for absorption of UV-visible light, e.g. C=C, C=O, –N=N–, –NO₂."),
 S(29, "ir", "medium", "How can ethanol and ethanoic acid be distinguished by IR spectroscopy?", "Both show O–H, but the acid shows a very broad band at 2500–3300 cm⁻¹ and a strong C=O band near 1710 cm⁻¹; ethanol shows a broad O–H at 3200–3600 cm⁻¹ and no C=O."),
 S(29, "ir", "medium", "How can propanal and propan-1-ol be distinguished using IR spectroscopy?", "Propanal shows a strong C=O band at about 1730 cm⁻¹ and no O–H; propan-1-ol shows a broad O–H band at 3200–3600 cm⁻¹ and no C=O."),
 # ---- 30
 S(30, "tms", "easy", "State two reasons why TMS is used as a standard in ¹H NMR.", "All 12 protons are equivalent giving one sharp signal; it is inert, volatile, and absorbs upfield of most organic protons (δ = 0)."),
 S(30, "tms", "medium", "Why does deuterium (D) not appear in the ¹H NMR spectrum?", "²H has a different magnetic moment and resonates at a very different frequency from ¹H, so it is not detected; hence CDCl₃ is used as solvent."),
 S(30, "shift", "medium", "What is chemical shift?", "The position of an NMR signal relative to TMS, in ppm; it depends on the electronic environment (shielding) of the proton."),
 S(30, "split", "medium", "State the n + 1 rule.", "A proton signal is split into n + 1 peaks by n equivalent protons on neighbouring carbon atoms."),
 S(30, "split", "medium", "Predict the ¹H NMR signals of ethanal (CH₃CHO).", "Two signals: CH₃ doublet (δ ≈ 2.2) and CHO quartet (δ ≈ 9.8), area ratio 3 : 1."),
 S(30, "principle", "medium", "Which nuclei are NMR active? Give examples.", "Nuclei with non-zero spin (odd mass or atomic number), e.g. ¹H, ¹³C, ¹⁹F, ³¹P; ¹²C and ¹⁶O are inactive."),
 S(30, "split", "medium", "Why does the OH proton of ethanol often appear as a singlet that disappears with D₂O?", "Rapid proton exchange removes coupling; shaking with D₂O replaces OH by OD, which does not appear in ¹H NMR."),
 # ---- 31
 S(31, "ceramics", "easy", "Give two properties and uses of ceramics.", "Hard, high melting, chemically inert, electrical and thermal insulators; used for furnace linings, crockery, spark plugs, tiles."),
 S(31, "semi", "medium", "Name two semiconductors and their modern applications.", "Silicon — computer chips, solar cells; gallium arsenide — LEDs, lasers, mobile phone circuits."),
 S(31, "xray", "easy", "State two applications of X-ray crystallography.", "Determining crystal and molecular structures (e.g. proteins, DNA, drugs) and identifying minerals/phases and their purity in industry."),
 S(31, "alloys", "medium", "Why are alloys harder than pure metals?", "Different-sized atoms distort the regular lattice so layers cannot slide easily."),
 # ---- 32
 S(32, "drugs", "medium", "How does the structure of penicillin allow it to inhibit transpeptidase?", "Its strained β-lactam ring resembles the D-Ala–D-Ala end of the peptidoglycan; the enzyme's serine attacks and opens the ring, becoming permanently acylated and unable to cross-link the bacterial cell wall."),
 S(32, "drugs", "medium", "What is antibiotic resistance?", "Bacteria survive an antibiotic, e.g. by producing β-lactamase that destroys penicillin; caused by overuse and incomplete courses."),
 S(32, "fert", "easy", "What is meant by N-P-K fertilizer?", "A fertilizer supplying nitrogen, phosphorus and potassium; the numbers give the percentage of N, P₂O₅ and K₂O."),
 S(32, "fert", "medium", "Give the role of nitrogen, phosphorus and potassium in plant growth.", "N: proteins and chlorophyll, leafy growth; P: root development, ATP, flowering; K: enzyme activation, water regulation, disease resistance."),
 S(32, "pest", "medium", "What is pesticide resistance? Link it to natural selection.", "Repeated use of a pesticide kills susceptible pests while a few with resistant genes survive and reproduce; over generations the population becomes mostly resistant."),
 S(32, "pest", "medium", "Give two harmful effects of excessive use of pesticides.", "They kill beneficial organisms such as pollinators, leave residues in food, and contaminate soil and water."),
 # ---- 33
 S(33, "pollutants", "medium", "Why are microplastics called a growing environmental crisis?", "Tiny plastic particles (< 5 mm) do not degrade, spread through water bodies, absorb toxins, are eaten by aquatic life and enter the human food chain."),
 S(33, "pollutants", "medium", "Identify two types of chemical pollutants commonly found in urban storm water run-off.", "Heavy metals (lead, zinc, copper from vehicles and roofs) and hydrocarbons/oil and grease; also fertilizers and pesticides."),
 S(33, "pollutants", "medium", "What is itai-itai disease?", "Cadmium poisoning from contaminated water and rice; Cd replaces Ca in bones, making them soft and painful."),
 S(33, "treat", "easy", "Why is chlorine added to drinking water?", "To kill disease-causing microorganisms (disinfection); a small residual protects the water in pipes."),
 S(33, "treat", "medium", "What is the role of coagulation and filtration in water treatment?", "Alum forms Al(OH)₃ flocs that trap fine suspended particles (coagulation/flocculation); they settle and the water is passed through sand beds to remove remaining particles."),
 S(33, "quality", "medium", "Define BOD and COD.", "BOD: oxygen used by microorganisms to decompose organic matter in water (5 days, 20 °C). COD: oxygen needed to oxidize all organic matter chemically with K₂Cr₂O₇."),
 S(25, "routes", "medium", "How can ethanal be converted into 2-hydroxypropanoic acid?", "Add HCN (with KCN) → CH₃CH(OH)CN; hydrolyse with dilute acid → CH₃CH(OH)COOH."),
 S(25, "routes", "medium", "Give the reagents for converting benzene into phenylamine.", "Conc. HNO₃ + conc. H₂SO₄ at 50 °C → nitrobenzene; Sn + conc. HCl then NaOH → phenylamine."),
 S(29, "uv", "medium", "What is the effect of conjugation on λmax in UV-visible spectroscopy?", "Conjugation lowers the energy gap between π and π* orbitals, so λmax moves to longer wavelength (red shift); extended conjugation can give colour."),
 S(30, "shift", "medium", "Why do aldehydic protons appear at high δ (about 9–10 ppm)?", "The CHO proton is strongly deshielded by the electronegative oxygen and the magnetic anisotropy of the C=O group."),
 S(31, "alloys", "medium", "What are composites? Give one example.", "Materials made of two or more components with different properties combined to give better properties, e.g. reinforced concrete, fibreglass."),
 S(32, "drugs", "medium", "What is an antibiotic? Give one example.", "A chemical (often from microorganisms) that kills or inhibits bacteria, e.g. penicillin, streptomycin."),
 S(33, "treat", "medium", "What is meant by hard water? Name the ions responsible.", "Water that does not lather easily with soap because of dissolved Ca²⁺ and Mg²⁺ salts (bicarbonates, sulphates, chlorides)."),
 S(26, "types", "medium", "How can you predict whether a monomer will give an addition or a condensation polymer?", "A monomer with a C=C double bond gives an addition polymer; monomers with two reactive functional groups (e.g. –OH and –COOH, –NH₂ and –COOH) give condensation polymers with loss of a small molecule."),
 S(26, "types", "medium", "Name the steps of free radical addition polymerization.", "Initiation (radicals formed from an initiator such as a peroxide), propagation (radical adds monomers repeatedly), termination (two radicals combine)."),
 S(26, "types", "medium", "Write the monomers of Terylene (PET).", "Ethane-1,2-diol (HOCH₂CH₂OH) and benzene-1,4-dicarboxylic acid (terephthalic acid)."),
 S(27, "lipids", "medium", "Classify lipids with one example of each class.", "Simple lipids (fats, oils, waxes), compound lipids (phospholipids, glycolipids), derived lipids (steroids such as cholesterol)."),
 S(28, "tlc", "medium", "Give two applications of TLC.", "Identifying components of unknown mixtures (e.g. in forensic analysis of inks and drugs) and checking the purity of compounds or the progress of a reaction."),
 S(28, "paper", "medium", "How are colourless spots located on a paper chromatogram?", "By spraying a locating agent, e.g. ninhydrin for amino acids, which gives coloured spots."),
 S(31, "fuels", "medium", "What is cracking? Distinguish between thermal and catalytic cracking.", "Breaking large hydrocarbons into smaller useful molecules (e.g. C₁₀H₂₂ → C₈H₁₈ + C₂H₄). Thermal cracking uses high temperature and pressure; catalytic cracking uses a catalyst (zeolite) at lower temperature and is more efficient."),
 S(31, "nuclear", "medium", "Distinguish between nuclear fission and fusion.", "Fission: a heavy nucleus (U-235) splits into lighter nuclei after absorbing a neutron, releasing energy and more neutrons. Fusion: light nuclei (hydrogen isotopes) combine to form a heavier nucleus, releasing even more energy (as in the Sun)."),
 S(31, "alloys", "medium", "Explain the role of matrix and reinforcement in fibreglass.", "In fibreglass the polymer matrix holds the glass fibres together and shapes the part, while the fibres (reinforcement) give strength; the composite is light, strong and corrosion resistant (boat hulls, car bodies)."),
 S(32, "ph", "medium", "Why is the stomach highly acidic? How do antacids work?", "Parietal cells pump H⁺ to make HCl (pH 1.5–3.5) which kills microbes and helps digestion (pepsin). Antacids are weak bases (e.g. Mg(OH)₂, NaHCO₃) that neutralize excess acid."),
 S(32, "acidrain", "medium", "What is acid rain? Name the acids responsible.", "Rain with pH below 5.6 containing nitric and sulphuric acids formed from NOₓ and SO₂ released by industries and vehicles."),
 S(33, "pollutants", "medium", "Name two heavy metals that pollute water and a disease caused by each.", "Mercury — Minamata disease; cadmium — itai-itai disease (lead also causes nerve and kidney damage)."),
 S(29, "uv", "medium", "Name the electronic transitions possible in organic molecules in UV-visible spectroscopy.", "σ → σ*, π → π*, n → σ* and n → π*."),
]

LONG_A = [
 # (a) crossovers so chapter tests of these chapters can pair parts
 L(25, "routes", "medium", "Show how the following conversions are carried out: (i) ethene → ethanoic acid (ii) bromoethane → propanoic acid (iii) ethanol → ethyl ethanoate (iv) propan-1-ol → propene.", "(i) Hydration (steam, H₃PO₄) then oxidation (excess K₂Cr₂O₇/H⁺, reflux). (ii) KCN (ethanolic) → C₂H₅CN; acid hydrolysis → C₂H₅COOH. (iii) Oxidize part of the ethanol to ethanoic acid, then esterify with ethanol (conc. H₂SO₄). (iv) Conc. H₂SO₄ or Al₂O₃, heat."),
 L(25, "routes", "medium", "Explain the importance of functional group interconversions in organic synthesis with examples of increasing and decreasing the carbon chain.", "Interconversions let a starting material be turned into the target. Chain increase: R–X + CN⁻ → R–CN (hydrolysis to RCOOH, reduction to RCH₂NH₂); Grignard/HCN addition to carbonyls (CH₃CHO + HCN → CH₃CH(OH)CN). Chain decrease: decarboxylation of sodium salts with soda lime (CH₃COONa + NaOH → CH₄ + Na₂CO₃)."),
 L(26, "types", "medium", "Explain addition polymerization with the formation of polythene and PVC.", "Monomers with C=C join without loss of atoms through a free-radical chain mechanism (initiation by peroxide, propagation, termination). n CH₂=CH₂ → –[CH₂–CH₂]ₙ– (high/low density polythene); n CH₂=CHCl → –[CH₂–CHCl]ₙ– (PVC: pipes, cable insulation)."),
 L(27, "proteins", "medium", "Describe the primary, secondary, tertiary and quaternary structures of proteins.", "Primary: amino acid sequence linked by peptide bonds. Secondary: α-helix and β-pleated sheet held by H-bonds between backbone C=O and N–H. Tertiary: overall 3-D folding through R-group interactions (H-bonds, ionic, disulphide bridges, hydrophobic). Quaternary: association of two or more polypeptide chains, e.g. haemoglobin (four chains)."),
 L(27, "carbs", "medium", "Classify carbohydrates and describe the structures of glucose, sucrose, starch and cellulose.", "Monosaccharides: glucose C₆H₁₂O₆ (aldohexose, ring form α and β). Disaccharides: sucrose = glucose + fructose joined by a glycosidic link (non-reducing). Polysaccharides: starch (amylose α-1,4 unbranched helix, amylopectin with α-1,6 branches), cellulose (β-1,4 straight chains, H-bonded fibres); glycogen highly branched."),
 L(28, "principle", "medium", "Explain the principle and procedure of paper chromatography and the use of Rf values.", "Partition between water held by cellulose (stationary) and solvent (mobile). Spot the mixture on a base line, dip the paper in solvent below the line in a closed jar, let the solvent rise, mark the front, dry and locate spots (ninhydrin for amino acids). Rf = distance of spot/distance of solvent front; compared with standards to identify components."),
 L(28, "tlc", "medium", "Describe thin layer chromatography and compare it with paper chromatography.", "A slurry of alumina or silica is spread on a glass slide and dried (stationary phase). The sample is spotted on the base line and the slide is developed in a solvent in a closed jar; spots are located (iodine or a locating agent) and Rf values compared with standards. Compared with paper chromatography, TLC is faster, gives sharper spots and works with a wider range of solvents and locating agents; both use tiny amounts and are used in forensic and quality analysis."),
 L(29, "ir", "medium", "Explain the principle of IR spectroscopy and how it identifies functional groups, with characteristic absorptions.", "IR (4000–400 cm⁻¹) makes bonds vibrate (stretch/bend) only when the dipole moment changes; each bond absorbs at a characteristic wavenumber: O–H (alcohol) 3200–3600 broad, O–H (acid) 2500–3300 very broad, N–H 3300–3500, C–H 2850–3000, C≡N ~2250, C=O 1680–1750, C=C 1620–1680."),
 L(29, "uv", "medium", "Explain the electronic transitions in UV-visible spectroscopy and the effect of conjugation.", "Absorbed UV-visible energy promotes electrons: σ → σ* (high energy, < 150 nm), n → σ* (~180 nm), π → π* (C=C, C=O, ~170–200 nm for isolated groups), n → π* (C=O, ~280 nm, weak). Conjugation lowers the HOMO–LUMO gap so λmax shifts to longer wavelength; extended conjugation (β-carotene) absorbs visible light and is coloured."),
 L(30, "split", "medium", "Explain the principle of ¹H NMR and interpret the spectrum of ethanol.", "Spin-½ protons in a magnetic field align with or against it; radio-frequency energy flips them (resonance). Electron shielding changes the resonance position (chemical shift, δ, vs TMS). Ethanol: CH₃ triplet δ ≈ 1.2 (3H), CH₂ quartet δ ≈ 3.7 (2H), OH singlet δ ≈ 2.6 (1H), ratio 3:2:1; OH disappears with D₂O."),
 L(31, "xray", "medium", "Explain how X-rays interact with crystals to produce diffraction patterns and how these patterns help to determine atomic positions.", "X-ray wavelengths (~0.1 nm) are similar to interatomic spacings. Electrons of atoms scatter X-rays; waves reflected from parallel planes interfere constructively only when nλ = 2d sin θ (Bragg's law), giving spots at specific angles. Measuring angles gives d-spacings and unit-cell dimensions; intensities depend on electron density, so an electron-density map is computed and atomic positions, bond lengths and angles are found."),
 L(32, "drugs", "medium", "Describe the structure and mechanism of action of penicillin.", "Penicillin has a four-membered β-lactam ring fused to a thiazolidine ring with a variable acyl side chain (R–CO–NH–). Bacteria build cell walls by cross-linking peptidoglycan with transpeptidase. The strained β-lactam resembles D-Ala–D-Ala; the enzyme's serine OH attacks it, opening the ring and forming a stable acyl-enzyme, so cross-linking stops; the weakened wall bursts by osmotic pressure. Human cells lack cell walls, so penicillin is selective."),
 L(33, "treat", "medium", "Explain the various technologies used in water treatment.", "Screening and sedimentation remove large solids; coagulation/flocculation with alum (Al³⁺ → Al(OH)₃ flocs) traps fine particles; sand filtration; disinfection by chlorination, ozone or UV; softening by lime-soda or ion exchange; activated carbon removes organics and odour; reverse osmosis and distillation remove dissolved salts (desalination)."),
 L(26, "types", "medium", "Compare addition and condensation polymers with examples, monomers and uses.", "Addition: unsaturated monomers, no by-product, polymer mass = sum of monomers, C–C backbone, e.g. polythene (bags), PVC (pipes), polystyrene (packaging). Condensation: bifunctional monomers, small molecule eliminated, ester/amide links, e.g. polyester (fibres, bottles), polyamides, proteins; condensation polymers can be hydrolysed and are more biodegradable."),
 L(31, "ceramics", "medium", "What are ceramics? Describe their types, properties and applications.", "Inorganic non-metallic solids made by heating (firing) clays and oxides. Traditional (pottery, bricks, porcelain) and advanced (alumina, silicon carbide, zirconia). Properties: hard, brittle, high m.p., inert, insulators, low thermal expansion. Uses: furnace linings, spark plugs, cutting tools, tiles, dental implants, heat shields."),
 L(32, "pest", "medium", "What are pesticides? Describe their types, benefits and the problem of pesticide resistance.", "Chemicals that kill pests: insecticides, herbicides, fungicides, rodenticides. Benefits: higher crop yield, control of disease vectors. Problems: toxicity to non-target species, biomagnification, residues in food. Resistance: repeated use selects naturally resistant individuals that survive and breed; managed by rotating pesticides, integrated pest management and correct doses."),
 L(33, "pollutants", "medium", "Describe heavy metal pollution of water by mercury, cadmium and lead and their effects on health.", "Sources: industrial effluents, batteries, mining, paints, pesticides. Mercury → methylmercury in fish, Minamata disease (nerve damage). Cadmium → itai-itai disease (Cd replaces Ca in bones, kidney damage). Lead → anaemia, brain and kidney damage, especially in children. They are non-biodegradable and bioaccumulate."),
]

LONG_A += [
 L(30, "split", "medium", "Predict and explain the ¹H NMR spectra of ethanal and propanone.", "Ethanal CH₃CHO: two signals — CH₃ doublet (δ ≈ 2.2, 3H, split by one CHO proton) and CHO quartet (δ ≈ 9.8, 1H, split by three CH₃ protons). Propanone CH₃COCH₃: one singlet (δ ≈ 2.1, 6H) because both CH₃ groups are equivalent and have no neighbouring protons."),
 L(31, "fuels", "medium", "Describe the fractional distillation of petroleum and name its major fractions with uses.", "Crude oil is heated (~400 °C) and its vapours enter a fractionating tower; fractions condense at different heights according to boiling range. Refinery gas (fuel, LPG), gasoline/petrol (vehicles), naphtha (petrochemicals), kerosene (jet fuel), diesel (engines), lubricating oil, and residue bitumen (roads)."),
]

LONG_B = [
 # ---- 26 (Q6 b)
 L(26, "types", "medium", "Illustrate the formation of two condensation polymers.", "Polyester (Terylene/PET): n HO–CH₂CH₂–OH + n HOOC–C₆H₄–COOH → –[O–CH₂CH₂–O–CO–C₆H₄–CO]ₙ– + 2n H₂O. Polyamide (from a diamine and a dicarboxylic acid or acid chloride): n H₂N–R–NH₂ + n HOOC–R′–COOH → –[NH–R–NH–CO–R′–CO]ₙ– + 2n H₂O. Proteins are natural polyamides formed from amino acids."),
 L(26, "uses", "medium", "Give the preparation, properties and uses of PVC and polyester.", "PVC: addition polymerization of chloroethene; rigid, insulating, flame and chemical resistant (plasticizers make it flexible); pipes, cables, flooring. Polyester: condensation of ethane-1,2-diol and benzene-1,4-dicarboxylic acid; strong, crease-resistant fibre, transparent PET; clothing, bottles, films."),
 L(26, "types", "medium", "What is polymerization? Explain the free radical mechanism of addition polymerization of ethene.", "Joining of many monomers to form a polymer. Initiation: peroxide → 2R•; R• + CH₂=CH₂ → RCH₂CH₂•. Propagation: RCH₂CH₂• + n CH₂=CH₂ → R(CH₂CH₂)ₙCH₂CH₂•. Termination: two radicals combine. Conditions: high pressure (~1500 atm), 200 °C, trace O₂ (LDPE); Ziegler–Natta catalysts give HDPE."),
 # ---- 31 (Q7 b)
 # ---- 32 (Q8 b)
 L(32, "fert", "medium", "Discuss the role of N, P and K in plant nutrition and name fertilizers supplying them.", "N: proteins, nucleic acids, chlorophyll; deficiency causes yellow leaves. Fertilizers: urea (46% N), ammonium nitrate, ammonium sulphate. P: ATP, roots, flowering and seeds; superphosphate, DAP. K: enzyme activation, stomata and water balance, disease resistance; potassium chloride (muriate of potash), K₂SO₄. NPK mixtures supply all three."),
 L(32, "drugs", "medium", "What are antibiotics? Explain how penicillin works and why bacteria become resistant.", "Antibiotics kill or inhibit bacteria. Penicillin's β-lactam ring irreversibly acylates transpeptidase so the peptidoglycan wall cannot be cross-linked and bacteria lyse. Resistance: some bacteria make β-lactamase that hydrolyses the β-lactam ring; overuse and incomplete courses select resistant strains; modified penicillins and β-lactamase inhibitors are used."),
 # ---- 33 (Q9 b)
 L(33, "quality", "medium", "Explain the parameters used to assess water quality: pH, dissolved oxygen, BOD and COD.", "pH about 6.5–8.5 for drinking water. DO: oxygen dissolved in water, a key indicator of aquatic health (fish need several mg/L). BOD: oxygen consumed by microbes decomposing organic matter (5 days, 20 °C); high BOD means heavy organic pollution. COD: oxygen equivalent of a strong oxidant (K₂Cr₂O₇) needed to oxidize all organic matter; always ≥ BOD."),
 L(33, "pollutants", "medium", "Discuss microplastics and urban storm water run-off as sources of water pollution.", "Microplastics (< 5 mm) come from breakdown of plastic waste, synthetic fibres and cosmetics; they persist, adsorb toxins, are eaten by plankton and fish and enter the food chain. Storm water run-off washes oil, heavy metals (Pb, Zn, Cu), tyre particles, fertilizers, pesticides and litter from roads and roofs into rivers; managed by green infrastructure, filters and retention ponds."),
 L(33, "treat", "medium", "Explain chlorination, ozonization and reverse osmosis in water purification.", "Chlorination (Cl₂ or NaOCl): Cl₂ + H₂O → HOCl + HCl; HOCl kills microbes, residual chlorine protects supply. Ozone: strong oxidant, kills microbes and removes taste/odour without residue but no lasting protection. Reverse osmosis: pressure greater than osmotic pressure forces water through a semipermeable membrane, leaving salts behind (desalination)."),
]
LONG_B += [
 # (b) crossovers for chapters not in the (b) column
 L(25, "routes", "medium", "Outline a synthetic route, with reagents and conditions, for (i) ethanol → ethylamine (ii) propan-2-ol → 2-hydroxy-2-methylpropanenitrile.", "(i) C₂H₅OH + PCl₅ → C₂H₅Cl; heat with excess ethanolic NH₃ in a sealed tube → C₂H₅NH₂. (ii) Oxidize with K₂Cr₂O₇/H⁺ to propanone; add HCN (with KCN catalyst) → (CH₃)₂C(OH)CN."),
 L(27, "carbs", "medium", "Compare starch, glycogen and cellulose in structure and function.", "All glucose polymers. Starch: amylose (α-1,4 helix) and amylopectin (branched α-1,6), energy store in plants. Glycogen: highly branched, energy store in animals (liver, muscle). Cellulose: β-1,4 straight chains H-bonded into microfibrils, structural in plant cell walls; humans cannot digest it."),
 L(29, "basics", "medium", "Describe the electromagnetic spectrum and the kind of molecular change caused by each region used in spectroscopy.", "In order of increasing energy: radio waves (nuclear spin flips — NMR), microwaves (rotation), infrared (bond vibrations — IR), visible and ultraviolet (electronic transitions — UV-vis), X-rays (inner electrons, diffraction). E = hν = hc/λ."),
 L(30, "shift", "medium", "Explain chemical shift, integration and spin–spin splitting in ¹H NMR with the spectrum of ethyl ethanoate.", "Shielded protons resonate upfield (low δ), deshielded ones (near O, C=O) downfield. Integration gives the ratio of protons. Splitting by n neighbours gives n + 1 peaks. CH₃COOCH₂CH₃: CH₃CO singlet δ ≈ 2.0 (3H), OCH₂ quartet δ ≈ 4.1 (2H), CH₃ triplet δ ≈ 1.2 (3H)."),
 L(25, "routes", "medium", "Explain the terms synthesis and retrosynthesis and show how propanoic acid can be made from ethanol in three steps.", "Synthesis: forward sequence of reactions from available starting materials to the target. Retrosynthesis: working backwards from the target by breaking it into simpler precursors. Route: C₂H₅OH + PCl₅ → C₂H₅Cl; C₂H₅Cl + KCN (ethanolic) → C₂H₅CN; acid hydrolysis → C₂H₅COOH (one carbon added via the nitrile)."),
 L(29, "ir", "medium", "How can IR spectroscopy distinguish between an alcohol, an aldehyde and a carboxylic acid? Give the characteristic absorptions.", "Alcohol: broad O–H 3200–3600 cm⁻¹, no C=O. Aldehyde: strong C=O ~1720–1740 cm⁻¹, aldehydic C–H ~2720 and 2820 cm⁻¹, no O–H. Carboxylic acid: very broad O–H 2500–3300 cm⁻¹ overlapping C–H, plus C=O ~1700–1725 cm⁻¹."),
 L(30, "principle", "medium", "Describe the principle of NMR, the role of TMS and deuterated solvents, and why ¹H NMR is useful for structure determination.", "Nuclei with spin (¹H) align with or against an applied field; absorption of radio waves flips them at a frequency depending on the field felt (shielding). TMS gives one sharp signal at δ 0, is inert and volatile; CDCl₃ is used because ²H does not appear. The number of signals (environments), chemical shifts (type of proton), integration (number of H) and splitting (neighbours) reveal the structure."),
]

LONG_B += [

 L(31, "fuels", "medium", "What are petrochemicals? Explain thermal and catalytic cracking with equations.", "Chemicals obtained from petroleum or natural gas (ethene, propene, benzene) used to make plastics, rubber, solvents and fibres. Thermal cracking: high temperature and pressure break C–C bonds, e.g. C₁₀H₂₂ → C₈H₁₈ + C₂H₄. Catalytic cracking uses zeolite catalysts at lower temperature, is more efficient and gives more branched alkanes and alkenes."),
 L(31, "nuclear", "medium", "Explain nuclear fission and fusion as sources of energy and give their advantages and problems.", "Fission: ²³⁵U + n → lighter nuclei + 3n + energy; a chain reaction is controlled in reactors to generate electricity without CO₂, but produces long-lived radioactive waste and accident risk. Fusion: light nuclei (²H, ³H) join to form helium with huge energy release and little waste, but needs extremely high temperatures and is not yet commercial."),
 L(28, "tlc", "medium", "Explain the terms stationary phase, mobile phase, base line, solvent front and Rf value, and describe how TLC is used in forensic analysis.", "Stationary phase: fixed layer (silica/alumina) that holds components; mobile phase: solvent moving through it; base line: line where samples are spotted; solvent front: highest point reached by the solvent; Rf = distance moved by spot / distance moved by solvent front. In forensics, inks, drugs or dyes from a crime scene are run beside standards; matching Rf values identify them."),
 L(32, "industry", "medium", "Describe the major raw materials of Pakistan and the chemical industries based on them.", "Raw materials: natural gas (fertilizer industry — urea via ammonia), rock salt (caustic soda, chlorine, soda ash), limestone and clay (cement), cotton (textiles, which use caustic soda, dyes and H₂O₂), crude oil (petrochemicals). Industries contribute to exports and employment; textiles are over half of exports."),
]

LONG_B += [

 L(27, "proteins", "medium", "What are proteins? Explain the peptide bond and the forces that hold the secondary and tertiary structures, and what happens on denaturation.", "Polymers of α-amino acids joined by peptide bonds (–CO–NH–) formed by condensation. Secondary structure (α-helix, β-pleated sheet) is held by H-bonds between backbone C=O and N–H; tertiary by R-group interactions (H-bonds, ionic, disulphide bridges, hydrophobic). Heat, pH change or heavy metals break these, so the protein loses its shape and activity (denaturation) while peptide bonds remain."),
 L(28, "paper", "medium", "Describe the procedure of paper chromatography for separating the dyes in an ink and the calculation of Rf values.", "Draw a pencil base line on chromatography paper, spot the ink, hang the paper in a closed jar with solvent below the line. The solvent rises by capillary action, carrying dyes different distances; mark the solvent front, dry the paper and locate the spots. Rf = distance of spot from base line / distance of solvent front; comparison with standards identifies each dye."),
]

exec(open("scripts/drafts/chem12_sec.py").read())
for _l in (MCQ, SHORT, LONG_A, LONG_B): resolve(_l)
