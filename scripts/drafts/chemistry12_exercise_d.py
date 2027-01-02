# -*- coding: utf-8 -*-
"""Class 12 Chemistry (Punjab) - the book's END-OF-CHAPTER EXERCISE, chapters 30-33. See chemistry12_exercise_helpers.py.
Exercise pages (printed): ch30 p. 211-213, ch31 p. 227-228, ch32 p. 241-243, ch33 p. 257-258.
Left out: nothing. Every printed item of the four exercises is here (ch30: 10 MCQ, 6 short, 4 CRQ, Q4-Q5; ch31: 8 MCQ, 8 short,
5 CRQ, Q4-Q6; ch32: 10 MCQ, 10 short, 3 CRQ, Q4-Q8; ch33: 8 MCQ, 11 short, 4 CRQ, Q4-Q7).
Figures put into words: CRQ 30(c) and 30(d) print ¹H NMR spectra; their peaks are given in the question text (30(c): quartet near
δ 3.6 and triplet near δ 1.3 ppm, no integrals printed; 30(d): quartet 2H near δ 2.5, singlet 3H near δ 2.1, triplet 3H near δ 1.0 ppm).
Misprints / wording fixed: MCQ 30.3 "(CDCl )" -> "(CDCl₃)"; CRQ 30(b) "1-butanoic acid" -> "butanoic acid"; MCQ 31.2 "he extraction"
-> "The extraction" ("and not by calcination" kept as printed); Short 31(h) equation "C + O2 → CO" -> "2C + O₂ → 2CO"; CRQ 31(b)
"Based on the chemical equations provided" -> "Using chemical equations" (no equations are printed with it); MCQ 32.9 is printed
with the numeral "XI" between VIII and X (kept as IX); CRQ 32(a) Drug B MEC "5 mg/L" written 5 mg/dm³ like its MTC; MCQ 33 drops the
stray instruction line "1. Four choices are given for each questions"; Short 33(h) "How do ... contributes" -> "How does ... contribute".
ALP vs book: the ALP lists ch30 descriptive Q6 and ch31 descriptive Q7, but the book prints only Q4-Q5 (ch30) and Q4-Q6 (ch31);
Descriptive 30.5 (¹³C NMR peaks, topic 30.7) is removed anyway through its removed topic.
Topic-vs-ALP mismatches (honest sec used, so rem differs from the ALP list): MCQ 32.9 (products of the petrochemical industry) and
Short 32(i) (petrochemical products other than fuels) are about 32.13 Applications of industrial chemistry, a removed topic, but the
ALP does not name them; Short 33(h) (decomposing organic matter and global warming) is about 33.5 Effects of water pollution on the
environment, a removed topic, not named by the ALP. Items the ALP names although their topic is live (rem comes from the list):
MCQ 30.10, Short 30(c), MCQ 31.8, Short 31(a), 31(g), 31(h), Descriptive 32.6, CRQ 32(c), Short 33(g), CRQ 33(c), Descriptive 33.7.
Book sections 32.11-32.12 (role of chemical industry in Pakistan, industrial chemical processes) have no own sec in the topics
file; their items use 32.10. Book 33.2 (point / non-point sources) items use 33.3.
Duplicates of the site bank are listed with X(...)."""
exec(open("scripts/drafts/chemistry12_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 30: Spectroscopy-2 NMR (exercise p. 211-213)
 X("MCQ", 30, 1, "30.1", "NMR relies on the magnetic property of nuclei known as:"),
 M(30, 2, 211, "30.3", "Chemical shift (δ) in ¹H NMR spectroscopy is measured relative to TMS and is expressed in:",
   ["Tesla (T)", "Hertz (Hz)", "Parts per million (ppm)", "Degrees Celsius (°C)"], 2,
   "δ = (frequency shift from TMS ÷ spectrometer frequency) × 10⁶, a field-independent value in ppm."),
 M(30, 3, 212, "30.2", "Deuterated solvents (CDCl₃) are used in ¹H NMR to:",
   ["Increase magnet strength", "Split the signals", "Provide a reference signal", "Avoid solvent signal interference"], 3,
   "Deuterium does not absorb in the ¹H region, so the solvent gives no large peak that would hide the sample's signals."),
 M(30, 4, 212, "30.4", "The primary purpose of measuring the peak area in ¹H NMR is to find the:",
   ["Chemical shift", "Number of neighbouring protons", "Total carbon atoms", "Relative number of protons"], 3,
   "The area (integration) under a signal is proportional to the number of protons giving it."),
 M(30, 5, 212, "30.4", "Splitting is typically not observed for O-H or N-H protons because of:",
   ["NMR-inactivity", "Longer bond", "Deuterated solvent", "Rapid chemical exchange"], 3,
   "O-H / N-H protons exchange rapidly between molecules, so neighbouring protons see an average and no coupling shows."),
 M(30, 6, 212, "30.4", "In the n + 1 splitting rule, 'n' represents the number of protons on:",
   ["the entire molecule", "the carbon being analysed", "adjacent carbon atoms", "the signal's total area"], 2,
   "A signal is split by the n equivalent protons on the neighbouring (adjacent) carbon atoms into n + 1 peaks."),
 M(30, 7, 212, "30.7", "The chemical shift (δ) of a ¹³C peak identifies the:",
   ["Number of adjacent carbons", "Functional group environment (C=C, C=O, etc.)", "Molecule's symmetry", "Number of protons"], 1,
   "Each range of ¹³C shifts belongs to a type of carbon, e.g. C=O 160-220 ppm, C=C 110-160 ppm, C-C 5-40 ppm."),
 M(30, 8, 212, "30.7", "The number of peaks in a ¹³C NMR spectrum equals the number of:",
   ["Total carbon atoms", "Chemically non-equivalent carbons", "Adjacent hydrogen atoms", "¹²C atoms"], 1,
   "Each different carbon environment gives one peak; equivalent carbons share a peak."),
 M(30, 9, 212, "30.7", "How many ¹³C peaks does propane (CH₃CH₂CH₃) show?", ["1", "2", "3", "4"], 1,
   "The two terminal CH₃ carbons are equivalent and the CH₂ carbon is different: two environments."),
 M(30, 10, 212, "30.4", "What is the splitting pattern for a proton with 2 neighbouring protons (n = 2)?",
   ["Singlet", "Doublet", "Triplet", "Quartet"], 2, "n + 1 = 2 + 1 = 3 peaks, a triplet."),
 X("Short", 30, "a", "30.2", "State two reasons why TMS is used as a standard in ¹H NMR."),
 X("Short", 30, "b", "30.2", "Why does deuterium (D) not appear in the ¹H NMR spectrum?"),
 S(30, "c", 212, "30.4", "A compound (C₄H₁₀O) has a ¹H NMR peak area ratio of 1 : 3 : 6. How many protons does each signal represent?",
   "The formula has 10 H and 1 + 3 + 6 = 10, so the signals represent 1 H, 3 H and 6 H. (This fits 2-methoxypropane, (CH₃)₂CH-O-CH₃: "
   "1 H of CH, 3 H of OCH₃ and 6 H of the two equivalent CH₃ groups.)", diff="medium"),
 S(30, "d", 212, "30.4", "What is the purpose of the D₂O shake test in ¹H NMR?",
   "It identifies O-H (or N-H) protons. After shaking the sample with D₂O, the OH/NH protons exchange with deuterium "
   "(R-OH + D₂O ⇌ R-OD + HOD); deuterium gives no ¹H signal, so the OH/NH peak disappears from the spectrum."),
 S(30, "e", 212, "30.4", "List the key features used to interpret a ¹H NMR spectrum.",
   "(1) Number of signals = number of different proton environments; (2) chemical shift δ of each signal = type of environment "
   "(nearby electronegative atoms, C=O, benzene ring); (3) peak area (integration) = relative number of protons; (4) splitting "
   "pattern by the n + 1 rule = number of protons on adjacent carbons."),
 S(30, "f", 213, "30.7", "What does the number of peaks in a ¹³C NMR spectrum represent?",
   "The number of different (chemically non-equivalent) carbon environments in the molecule; equivalent carbons give one peak."),
 C(30, "a", 213, "30.4", "A -CH₂- group is lying between a -CH₃ and a -CH< group. What is the splitting pattern for the -CH₂- signal? "
   "Show your calculation.",
   "Protons on adjacent carbons: n = 3 (CH₃) + 1 (CH) = 4. By the n + 1 rule the -CH₂- signal splits into 4 + 1 = 5 peaks, a quintet "
   "(pentet), assuming similar coupling to both neighbours.", diff="medium"),
 C(30, "b", 213, "30.4", "Predict the ¹H NMR spectrum of butanoic acid.",
   "CH₃CH₂CH₂COOH has 4 proton environments: CH₃ δ ≈ 0.9-1.0, triplet, 3H (next to CH₂); middle CH₂ δ ≈ 1.6-1.7, sextet, 2H "
   "(5 neighbours); CH₂ next to C=O δ ≈ 2.3, triplet, 2H; COOH δ ≈ 10-12, broad singlet, 1H (disappears with D₂O). Area ratio "
   "3 : 2 : 2 : 1.", diff="medium"),
 C(30, "c", 213, "30.4", "An organic compound has a molecular formula C₂H₅Cl. Its ¹H NMR spectrum shows two signals: a quartet at "
   "δ ≈ 3.6 ppm and a triplet at δ ≈ 1.3 ppm. Deduce the structure of the compound by using its spectrum. Explain your working in detail.",
   "Two signals mean two proton environments. The quartet (n + 1 = 4) belongs to protons with 3 neighbouring H, i.e. a CH₂ next to "
   "CH₃; its high δ (≈ 3.6) shows it is bonded to the electronegative Cl. The triplet (n + 1 = 3) belongs to a CH₃ next to a CH₂, at "
   "low δ (≈ 1.3) because it is far from Cl. Area ratio 2 : 3 fits 5 H. Structure: chloroethane, CH₃-CH₂-Cl.", diff="medium"),
 C(30, "d", 213, "30.4", "An organic compound has a formula C₄H₈O. In laboratory, the compound gives 2,4-DNPH and iodoform tests "
   "positive but Fehling's test shows a negative result. Its ¹H NMR spectrum shows a quartet (2H) at δ ≈ 2.5 ppm, a singlet (3H) at "
   "δ ≈ 2.1 ppm and a triplet (3H) at δ ≈ 1.0 ppm. Deduce the structure of the compound and justify your answer.",
   "2,4-DNPH positive: a carbonyl compound; Fehling's negative: not an aldehyde, so a ketone; iodoform positive: it has a CH₃CO- group. "
   "NMR: singlet 3H at 2.1 = CH₃ on C=O with no neighbouring H; quartet 2H at 2.5 = CH₂ next to C=O and a CH₃; triplet 3H at 1.0 = "
   "CH₃ next to CH₂. Structure: butanone, CH₃COCH₂CH₃.", diff="medium"),
 L(30, 4, 213, "30.4", "A chemist suspects a sample contains an O-H group. (a) Describe the \"D₂O shake\" procedure. (b) What is the "
   "expected observation in the ¹H spectrum after the shake? (c) Write the equilibrium equation for the exchange and explain why it "
   "causes this observation.",
   "(a) First record the ¹H NMR spectrum of the sample in a deuterated solvent (e.g. CDCl₃). Then add a few drops of D₂O (heavy water) "
   "to the NMR tube, shake it well so that the two mix, and record the spectrum again; compare the two spectra. "
   "(b) The signal due to the O-H proton (often a broad singlet, commonly δ ≈ 1-5 ppm for alcohols) disappears or becomes very small "
   "in the second spectrum, while all C-H signals stay unchanged. This confirms that the signal was an O-H. "
   "(c) R-O-H + D₂O ⇌ R-O-D + H-O-D. The O-H proton is labile (acidic) and exchanges rapidly with the large excess of deuterium, so the "
   "OH group becomes OD. Deuterium nuclei resonate at a very different frequency from ¹H, so they give no peak in the ¹H spectrum; "
   "hence the O-H signal vanishes. C-H protons do not exchange, so their signals remain."),
 L(30, 5, 213, "30.7", "Predict the number of ¹³C NMR peaks for the following two isomers: (a) pentane (b) 2,2-dimethylpropane. "
   "Justify each answer by identifying the sets of equivalent carbons.",
   "Both are C₅H₁₂, but their symmetry differs. "
   "(a) Pentane, CH₃-CH₂-CH₂-CH₂-CH₃ (C1-C5): the molecule is symmetrical about C3. C1 and C5 (terminal CH₃) are equivalent; C2 and C4 "
   "(CH₂ next to CH₃) are equivalent; C3 (central CH₂) is unique. Three sets of equivalent carbons, so 3 peaks (roughly δ 14, 22 and "
   "34 ppm, all in the alkane region). "
   "(b) 2,2-Dimethylpropane, C(CH₃)₄: the four CH₃ carbons are all attached to the same central carbon and are equivalent; the central "
   "quaternary carbon is a second environment. Two sets, so 2 peaks (≈ δ 31 ppm for CH₃ and ≈ 28 ppm for the quaternary C). "
   "So ¹³C NMR can distinguish these isomers: 3 peaks versus 2 peaks."),

 # ---- Chapter 31: Materials and Energy (exercise p. 227-228)
 M(31, 1, 227, "31.1", "A mining engineer discovers a new deposit of a metal that occurs primarily as a carbonate. Which sequence is "
   "most efficient for the extraction of metals?",
   ["Mining, Concentration, Roasting, Reduction with Carbon", "Mining, Concentration, Calcination, Reduction",
    "Mining, Concentration, Electrolysis", "Mining, Roasting, Refining"], 1,
   "Carbonate ores are calcined (heated without air) to the oxide, which is then reduced; roasting is for sulphide ores."),
 M(31, 2, 227, "31.1", "The extraction of aluminium from its oxide is done by electrolysis and not by calcination because:",
   ["Carbon forms alloy", "Low melting point", "Aluminium is more reactive than carbon", "Removes gangue"], 2,
   "Al is above carbon in the reactivity series, so carbon cannot reduce Al₂O₃; electrolysis is needed."),
 X("MCQ", 31, 3, "31.1.2", "Which property makes ceramics suitable for furnace bricks?"),
 X("MCQ", 31, 4, "31.1", "In fibreglass, the matrix mainly:"),
 M(31, 5, 227, "31.2", "Major limitation of mechanical recycling is:",
   ["High energy use", "Polymer degradation", "Monomer formation", "Use of Na₂CO₃"], 1,
   "Repeated melting and reprocessing shortens polymer chains, so recycled plastic loses strength and quality."),
 M(31, 6, 227, "31.2", "Mobile phone recycling is difficult because of:",
   ["Non-recyclable material", "Mixed materials", "No heat sensitivity of materials", "High melting glass"], 1,
   "A phone combines many metals, plastics, glass and composites bonded together, which are hard to separate."),
 M(31, 7, 228, "31.4", "Chemicals from coal used in dyes are:",
   ["Methane series", "Benzene, toluene, xylene", "Alkenes", "CO₂ and H₂"], 1,
   "Coal tar gives aromatic compounds (benzene, toluene, xylene), the starting materials for dyes."),
 M(31, 8, 228, "31.8", "Nuclear fission involves:", ["Combining nuclei", "Splitting nuclei", "Breaking bonds", "Molecules"], 1,
   "In fission a heavy nucleus (e.g. U-235) splits into lighter nuclei, releasing energy and neutrons."),
 S(31, "a", 228, "31.8", "What is a chain reaction in nuclear fission?",
   "When a U-235 nucleus absorbs a neutron it splits, releasing energy and 2-3 new neutrons; these neutrons split further U-235 nuclei, "
   "which release more neutrons, so the reaction becomes self-sustaining: a chain reaction (controlled in a reactor, uncontrolled in a bomb)."),
 S(31, "b", 228, "31.2", "State the economic challenge associated with reprocessing waste materials.",
   "Collecting, sorting, cleaning and separating mixed waste is costly and energy-consuming, and the recycled product is often of lower "
   "quality, so reprocessing can cost more than making the material from fresh raw materials."),
 S(31, "c", 228, "31.1", "Keeping in view the concept of microstructure, explain why adding zinc to copper (to form brass) results in a "
   "material that is stronger than pure copper.",
   "In pure copper the atoms are identical and arranged in regular layers that slide easily over one another. Zinc atoms have a "
   "different size; they distort the lattice and block the movement of these layers (dislocations), so brass resists deformation and "
   "is harder and stronger than copper.", diff="medium"),
 S(31, "d", 228, "31.7", "Define energy density and give one example.",
   "Energy density is the amount of energy stored per unit volume of a fuel or energy source (e.g. MJ dm⁻³ or MJ m⁻³). Example: petrol "
   "has a high energy density (about 34 MJ dm⁻³), which is why it is used in vehicles."),
 X("Short", 31, "e", "31.1.5", "Name two semiconductors and their modern applications."),
 X("Short", 31, "f", "31.3", "State two applications of X-ray crystallography."),
 S(31, "g", 228, "31.8", "State two advantages and one disadvantage of nuclear fission.",
   "Advantages: a very large amount of energy from a small mass of fuel; no CO₂ or greenhouse gases during power generation (reliable "
   "base-load electricity). Disadvantage: it produces long-lived radioactive waste that is hard to store safely (and carries a risk "
   "of accidents)."),
 S(31, "h", 228, "31.1", "In the reduction of haematite (Fe₂O₃), carbon is added, but carbon monoxide (CO) is the actual species that "
   "displaces the oxygen. Explain why the gas (CO) is a more efficient reducing agent in a large-scale furnace than solid carbon (C). "
   "2C + O₂ → 2CO; Fe₂O₃ + 3CO → 2Fe + 3CO₂",
   "CO is a gas, so it spreads through the whole charge in the furnace and contacts the surface of every ore particle, giving a fast "
   "gas-solid reaction. Solid carbon touches the ore only at a few points (solid-solid contact), so its reaction is slow and incomplete.",
   diff="medium"),
 C(31, "a", 228, "31.4", "Explain environmental problem, caused by fossil fuels.",
   "Burning fossil fuels releases CO₂, a greenhouse gas that causes global warming and climate change; SO₂ and NOₓ from burning form "
   "acid rain; incomplete combustion gives toxic CO, soot and particulates (smog, lung disease); oil spills and mining also pollute "
   "water and land."),
 C(31, "b", 228, "31.1", "Using chemical equations, explain why roasting sulphide ores poses a greater environmental challenge compared "
   "to the calcination of carbonate ores.",
   "Roasting: 2ZnS + 3O₂ → 2ZnO + 2SO₂. Calcination: ZnCO₃ → ZnO + CO₂. Roasting releases SO₂, a toxic, acidic gas that forms "
   "H₂SO₃/H₂SO₄ in the air (acid rain) and harms lungs and plants, so it must be trapped (e.g. to make H₂SO₄). Calcination releases CO₂, "
   "which is non-toxic (though a greenhouse gas).", diff="medium"),
 C(31, "c", 228, "31.1", "If a sample of copper is 98% pure after reduction, why is the final \"refining\" step still considered crucial "
   "for the manufacturing of electrical wiring?",
   "Even 2% of impurities (e.g. Fe, Ni, As, S) distort the copper lattice and scatter electrons, which greatly increases electrical "
   "resistance. Wiring needs about 99.9% pure copper, obtained by electrolytic refining, to conduct with minimum energy loss."),
 C(31, "d", 228, "31.2", "Explain why chemical recycling (depolymerization) is often superior to mechanical recycling.",
   "Mechanical recycling melts and reshapes plastic, so chains degrade and quality falls with each cycle, and mixed or dirty plastics "
   "cannot be used. Chemical recycling breaks the polymer back into monomers (or feedstock), which are purified and repolymerised into "
   "virgin-quality plastic and can handle mixed plastics."),
 C(31, "e", 228, "31.1", "Gold is often found in its free state, while sodium is only found in the combined state. Use the concept of the "
   "reactivity series to justify why the extraction process for sodium is significantly more energy-intensive than for gold.",
   "Gold is at the bottom of the reactivity series: it does not react with O₂ or water, so it occurs native and only needs physical "
   "separation. Sodium is near the top: it forms very stable compounds (e.g. NaCl), and no cheap chemical reducing agent can reduce Na⁺; "
   "it must be extracted by electrolysis of molten NaCl (Downs cell), which needs a lot of electrical and heat energy.", diff="medium"),
 L(31, 4, 228, "31.1", "Explain composite materials by describing and differentiating the roles of the matrix and the reinforcement "
   "in them.",
   "A composite is a material made by combining two or more materials with different properties, which stay distinct in the final "
   "product, so the composite has properties better than either alone (e.g. strong yet light). "
   "Matrix: the continuous phase (a polymer resin, metal or ceramic) that surrounds and binds the reinforcement, holds it in place and "
   "in shape, transfers the load to the reinforcement and protects it from damage, moisture and chemicals. "
   "Reinforcement: the dispersed phase (fibres or particles, e.g. glass fibre, carbon fibre, steel rods) embedded in the matrix; it "
   "carries most of the load and gives strength, stiffness and hardness. "
   "Difference: the matrix gives shape, toughness and protection; the reinforcement gives strength. Examples: fibreglass (glass fibres "
   "in polyester resin) for boats and car bodies; carbon-fibre reinforced plastic for aircraft and sports goods; reinforced concrete "
   "(steel in concrete)."),
 X("Descriptive", 31, 5, "31.3", "Explain how X-rays interact with crystals to produce diffraction patterns and how these patterns help "
   "to determine atomic positions."),
 L(31, 6, 228, "31.1", "Describe the main steps involved in the extraction of metals from their ores.",
   "1. Mining: the ore is dug out of the earth. "
   "2. Concentration (ore dressing): crushing and grinding, then removal of gangue by gravity separation, magnetic separation or froth "
   "flotation (for sulphide ores). "
   "3. Conversion to oxide: calcination of carbonate ores (heating without air), e.g. ZnCO₃ → ZnO + CO₂; roasting of sulphide ores "
   "(heating in air), e.g. 2ZnS + 3O₂ → 2ZnO + 2SO₂. "
   "4. Reduction to the metal: by carbon/CO for moderately reactive metals, e.g. Fe₂O₃ + 3CO → 2Fe + 3CO₂ (blast furnace); by electrolysis "
   "for very reactive metals, e.g. Al from molten Al₂O₃ in cryolite, Na from molten NaCl; by heating alone for unreactive metals. "
   "5. Refining (purification): e.g. electrolytic refining of copper, distillation of zinc or mercury, to obtain the pure metal; it "
   "may then be alloyed to get the desired properties."),

 # ---- Chapter 32: Medicine, Agriculture and Industry (exercise p. 241-243)
 M(32, 1, 241, "32.1", "What does the TD₅₀ value in the TI formula represent?",
   ["Dose effective for 100% of people.", "Lowest dose that causes harm (MTC).", "Lowest dose that works (MEC).",
    "Dose causing a toxic effect in 50% of people."], 3,
   "TD₅₀ is the median toxic dose; TI = TD₅₀ / ED₅₀."),
 M(32, 2, 241, "32.3", "What is the key structural feature for penicillin's antibiotic activity?",
   ["A carboxylic acid group", "A benzene ring", "A thiazolidine ring", "A four-membered beta-lactam ring"], 3,
   "The strained β-lactam ring opens and binds transpeptidase, blocking bacterial cell-wall synthesis."),
 M(32, 3, 241, "32.3.2", "How do opiates like morphine reduce pain?",
   ["They destroy pain signals.", "They bind to opioid receptors, blocking pain signals.", "They come from the opium poppy.",
    "They build new cell walls in the brain."], 1,
   "Morphine binds opioid receptors in the brain and spinal cord and blocks transmission of pain signals."),
 X("MCQ", 32, 4, "32.5", "Which N-P-K nutrient promotes protein synthesis and chlorophyll formation?"),
 M(32, 5, 241, "32.7", "How does acid rain primarily damage soil?",
   ["It increases soil pH.", "It leaches essential nutrients and releases toxic Al³⁺.", "It adds excess nitrogen.",
    "It directly destroys plant roots."], 1,
   "H⁺ displaces Ca²⁺, Mg²⁺ and K⁺ from soil, which wash away, and dissolves aluminium compounds, releasing toxic Al³⁺."),
 M(32, 6, 241, "32.8", "What is a primary effect of climate change on agriculture?",
   ["Reduced atmospheric CO₂", "Increased crop yields globally", "Reduced yields due to heat stress and erratic rainfall",
    "Fewer extreme weather events"], 2,
   "Higher temperatures and irregular rain (droughts, floods) stress crops and lower yields."),
 M(32, 7, 242, "32.10", "In Pakistan, rock salt (halite) is a key raw material for producing:",
   ["Fertilizers", "Caustic soda and chlorine", "Cement", "Petrochemicals"], 1,
   "Electrolysis of brine made from rock salt (chlor-alkali process) gives NaOH and Cl₂."),
 M(32, 8, 242, "32.10", "Ammonia gas in industry is prepared by:",
   ["Contact process", "Haber-Bosch process", "Solvay process", "Refining process"], 1,
   "N₂ + 3H₂ ⇌ 2NH₃ over an iron catalyst (Haber-Bosch); the Contact process makes H₂SO₄ and Solvay makes Na₂CO₃."),
 M(32, 9, 242, "32.13", "Plastics, synthetic fibres, and synthetic rubber are primary products of the:",
   ["Cement industry", "Petrochemical industry", "Cosmetics industry", "Food production industry"], 1,
   "They are polymers made from monomers obtained by cracking crude oil and natural gas."),
 M(32, 10, 242, "32.14", "What is the primary purpose of ventilation systems in a chemical facility?",
   ["To control storage temperature", "To provide clear emergency exits", "To assist in labelling chemicals",
    "To remove toxic fumes"], 3,
   "Ventilation removes toxic gases, fumes and dust so workers do not inhale them."),
 S(32, "a", 242, "32.1", "Write the significance of Therapeutic Window and how it differs from Therapeutic Index.",
   "Therapeutic window is the range of drug concentration between the minimum effective concentration (MEC) and the minimum toxic "
   "concentration (MTC); the dose must keep the blood level inside it to be effective but safe. Therapeutic index is a single ratio, "
   "TI = TD₅₀/ED₅₀, comparing the toxic and effective doses; a large TI means a safer drug."),
 X("Short", 32, "b", "32.3", "How does the structure of penicillin allow it to inhibit transpeptidase?"),
 S(32, "c", 242, "32.3.2", "What is the primary mechanism of action for opiate drugs, such as morphine, in providing analgesia (pain relief)?",
   "Opiates bind to opioid receptors in the brain and spinal cord (mimicking the body's endorphins); this reduces the release of "
   "pain-transmitting neurotransmitters and blocks pain signals, so pain is not felt."),
 S(32, "d", 242, "32.4", "Why is it significantly more challenging to develop safe and effective antiviral drugs compared to antibacterial "
   "drugs (antibiotics)?",
   "Viruses reproduce inside the host's own cells using the host's machinery, so a drug that stops the virus often harms human cells "
   "too; viruses have few unique targets (no cell wall or own ribosomes like bacteria) and they mutate rapidly, developing resistance.",
   diff="medium"),
 X("Short", 32, "e", "32.6", "What is pesticide resistance? Link it to natural selection."),
 S(32, "f", 242, "32.8", "Define soil salinization. How can it be caused by irrigation practices in regions experiencing higher "
   "temperatures and reduced precipitation?",
   "Soil salinization is the build-up of soluble salts (e.g. Na⁺, Cl⁻, SO₄²⁻) in the soil. Irrigation water contains dissolved salts; "
   "at high temperature the water evaporates quickly and leaves the salts in the topsoil, and with little rain they are not washed "
   "away, so salt accumulates and harms crops.", diff="medium"),
 S(32, "g", 242, "32.10", "How does the chemical industry contribute to both energy production from fossil fuels and the development of "
   "renewable energy technologies?",
   "Fossil fuels: refining, cracking and reforming of crude oil give petrol, diesel and other fuels, and catalysts and additives improve "
   "them. Renewables: it makes high-purity silicon for solar cells, materials for lithium-ion batteries, polymers/composites for wind "
   "turbines, and biofuels and hydrogen."),
 S(32, "h", 242, "32.10", "Name the industrial process used to produce caustic soda (NaOH) and chlorine (Cl₂) from rock salt (NaCl).",
   "The chlor-alkali process: electrolysis of brine (concentrated aqueous NaCl) in a membrane (or diaphragm) cell: "
   "2NaCl + 2H₂O → 2NaOH + Cl₂ + H₂."),
 S(32, "i", 242, "32.13", "State two different types of products (other than fuels) that are derived from the petrochemical industry, "
   "linking them to their use in daily life.",
   "Plastics, e.g. polythene for shopping bags and packaging, PVC for pipes; synthetic fibres, e.g. polyester and nylon for clothes "
   "(also synthetic rubber for tyres, detergents, lubricants)."),
 S(32, "j", 242, "32.14", "Distinguish between a corrosive hazard and a toxic hazard, giving one example of a chemical for each.",
   "A corrosive substance destroys living tissue and materials on contact (burns skin, eats metals), e.g. concentrated H₂SO₄ or NaOH. "
   "A toxic substance is a poison that harms or kills when swallowed, inhaled or absorbed, even in small amounts, e.g. CO, Cl₂ or "
   "mercury compounds."),
 C(32, "a", 242, "32.1", "Drug A has an ED₅₀ of 20 mg and a TD₅₀ of 80 mg. Drug B has a Minimum Effective Concentration (MEC) of "
   "5 mg/dm³ and a Minimum Toxic Concentration (MTC) of 50 mg/dm³. Drug C has a therapeutic window where the effective dose is 10 mg and "
   "the toxic dose is 15 mg. (i) Define Therapeutic Index (TI) and calculate the TI for Drug A. (ii) Define Therapeutic Window (TW) and "
   "identify which drug (B or C) has the wider therapeutic window. Justify your answer. (iii) Compare the relative safety of Drug A and "
   "Drug C.",
   "(i) TI = TD₅₀/ED₅₀, the ratio of the dose toxic to 50% of people to the dose effective in 50%. Drug A: TI = 80/20 = 4. "
   "(ii) TW is the range between MEC and MTC in which the drug works without toxicity. B: 5-50 mg/dm³ (upper limit 10 times the lower); "
   "C: 10-15 mg (only 1.5 times). So B has the much wider window. "
   "(iii) A: toxic dose 4 times the effective dose; C: 15/10 = 1.5 times. Drug A is safer; C has a narrow margin and needs careful "
   "dosing and monitoring.", diff="medium"),
 C(32, "b", 243, "32.5", "(i) Contrast synthetic and organic fertilizers based on their origin. (ii) Identify the three primary "
   "macronutrients (N, P, K) and describe the specific biological function of each in a plant.",
   "(i) Synthetic fertilizers are manufactured chemically from minerals, air and natural gas (e.g. urea, DAP, ammonium nitrate); "
   "organic fertilizers come from living things (animal manure, compost, bone meal) and release nutrients slowly. "
   "(ii) N: protein and chlorophyll synthesis, leaf and stem growth. P: root development, energy transfer (ATP), DNA, flowering and seeds. "
   "K: enzyme activation, water balance (stomata), disease resistance, fruit quality."),
 C(32, "c", 243, "32.5", "Describe the chemical pathway from natural gas (CH₄) to urea fertilizer. Your answer must identify the crucial "
   "intermediate compound that is synthesized from CH₄ and air.",
   "Steam reforming: CH₄ + H₂O → CO + 3H₂, then CO + H₂O → CO₂ + H₂; N₂ comes from air. Haber process: N₂ + 3H₂ ⇌ 2NH₃ (Fe catalyst, "
   "≈ 450 °C, 200 atm); ammonia is the crucial intermediate. Urea synthesis: 2NH₃ + CO₂ → NH₂COONH₄ → NH₂CONH₂ + H₂O (the CO₂ from "
   "reforming is reused).", diff="medium"),
 X("Descriptive", 32, 4, "32.3", "Describe the structure and mechanism of action of penicillin."),
 L(32, 5, 243, "32.9", "What is Genetic Engineering? Give its main benefits and risks.",
   "Genetic engineering is the direct alteration of an organism's DNA using biotechnology: a desired gene is cut out with restriction "
   "enzymes, inserted into a vector (e.g. a plasmid) with ligase, and transferred into another organism, producing a genetically "
   "modified organism (GMO). "
   "Benefits: crops with higher yield, pest resistance (Bt cotton), herbicide and drought tolerance and better nutrition (golden rice); "
   "less pesticide use; production of medicines such as human insulin, growth hormone and vaccines by bacteria; gene therapy and "
   "disease diagnosis; improved livestock. "
   "Risks: possible allergic or unknown health effects; transfer of genes to wild plants (superweeds) and harm to non-target insects; "
   "loss of biodiversity; development of resistant pests; ethical and religious concerns; dependence of farmers on costly patented "
   "seeds of a few companies."),
 L(32, 6, 243, "32.10", "Explain the role of industrial chemistry in the economy of Pakistan. Also account for the main raw materials "
   "available in Pakistan for these industries.",
   "Role: chemical industries turn local raw materials into useful products, reduce imports, earn foreign exchange, provide jobs and "
   "support agriculture, textiles and construction. Fertilizer plants (Engro, FFC) make urea from natural gas and save billions in "
   "imports; the textile sector (over half of exports) uses caustic soda, dyes and H₂O₂; cement plants supply construction and export "
   "to neighbouring countries; other industries make soda ash, sulphuric acid, PVC, glass, paper, sugar and pharmaceuticals. "
   "Raw materials: natural gas (urea, ammonia, fuel); rock salt from Khewra (NaOH, Cl₂, soda ash by Solvay); limestone, clay and "
   "gypsum (cement); crude oil (refining, petrochemicals); coal of Thar (energy); silica sand (glass); sugarcane (sugar, ethanol); "
   "cotton (textiles); rock phosphate (phosphate fertilizers); and minerals such as chromite, copper and iron ore."),
 L(32, 7, 243, "32.10", "Write a note on various industrial chemical processes. Also account for the applications of these chemical "
   "industries in Pakistan.",
   "1. Polymerisation: monomers join into polymers, addition (ethene → polythene) or condensation (polyesters); e.g. PVC by Engro "
   "Polymer and Chemicals. "
   "2. Refining and reforming: fractional distillation of crude oil into petrol, diesel, kerosene; cracking and catalytic reforming "
   "for high-octane petrol and petrochemical feedstock (PARCO, Attock Refinery). "
   "3. Haber-Bosch process: N₂ + 3H₂ ⇌ 2NH₃ (Fe catalyst); ammonia is converted into urea by Engro and FFC. "
   "4. Contact process: 2SO₂ + O₂ ⇌ 2SO₃ (V₂O₅), SO₃ → oleum → H₂SO₄, used for fertilizers, detergents and batteries. "
   "5. Solvay process: brine + NH₃ + CO₂ → NaHCO₃ → Na₂CO₃ (soda ash for glass, soap, detergents). "
   "6. Chlor-alkali process: electrolysis of brine gives NaOH, Cl₂ and H₂ (Sitara, Ittehad Chemicals) for textiles, soap, paper and "
   "water treatment. "
   "Applications in Pakistan: fertilizers for agriculture, caustic soda and dyes for textiles, cement for construction, fuels from "
   "refineries, plastics and PVC pipes, glass, soaps and detergents, water purification (chlorine)."),
 L(32, 8, 243, "32.14", "What are important safety measures which must be followed while working in different chemical industries? "
   "Make a checklist to verify their adoption.",
   "Safety measures: (1) personal protective equipment (gloves, goggles, helmets, lab coats, protective shoes, masks); (2) proper "
   "labelling, handling and storage, with flammable, toxic and corrosive chemicals kept separately in suitable containers; (3) emergency "
   "plans for fires, spills, gas leaks and explosions, with exits, fire extinguishers, first-aid kits and spill kits; (4) good ventilation "
   "to remove toxic gases, fumes and dust; (5) safety training of workers, and regular inspection and maintenance of machines, "
   "pipelines and storage tanks. "
   "Checklist (Yes/No): Are all workers wearing the right PPE? Are all containers labelled and safety data sheets available? Are "
   "incompatible chemicals (oxidisers/flammables) stored apart? Are exits clear and marked? Are fire extinguishers and first-aid kits "
   "in place and checked? Is the ventilation working? Have workers been trained and drills held? Are inspection and maintenance "
   "records up to date? Are leaks and spills reported and cleaned promptly?"),

 # ---- Chapter 33: Water (exercise p. 257-258)
 M(33, 1, 257, "33.1", "Which property of water is primarily responsible for its ability to resist rapid temperature changes in large "
   "aquatic ecosystems?",
   ["Amphoteric nature", "High specific heat capacity", "The permanent dipole", "High redox potential"], 1,
   "Hydrogen bonding gives water a high specific heat capacity, so large water bodies are thermally stable."),
 M(33, 2, 257, "33.1", "A water sample is found to have a very high Biochemical Oxygen Demand (BOD). What does this most likely indicate "
   "about the water body?",
   ["Highly oxygenated and healthy", "High concentration of nitrates and phosphates.", "High organic pollution", "A high pH"], 2,
   "BOD measures the oxygen used by microbes decomposing organic matter; high BOD means much organic waste."),
 M(33, 3, 257, "33.3", "Which of the following best describes the formation of a \"pollution plume\"?",
   ["Agricultural runoff", "Discharge of heavy metal salts", "The mixture of hydrocarbons and road salts",
    "Snowmelt through uncontaminated forest soil."], 1,
   "A plume forms at a point source, e.g. a factory pipe discharging lead or mercury salts; the other options are diffuse sources."),
 M(33, 4, 257, "33.3", "Why is Non-Point Source (NPS) pollution considered \"weather-dependent\" compared to Point Source pollution?",
   ["NPS pollutants are only toxic when the temperature of the water rises.",
    "NPS pollution requires precipitation to wash diffuse surface contaminants into water bodies.",
    "Point sources only discharge waste during specific industrial seasons.",
    "Rainfall neutralizes the localized acute toxicity of point source plumes."], 1,
   "Rainfall or snowmelt runoff carries pollutants from wide areas (farms, roads) into water bodies."),
 M(33, 5, 257, "33.3", "Bacteria in aquatic sediments convert inorganic mercury into methylmercury ([CH₃Hg]⁺). Which statement best "
   "explains why this conversion increases the ecological hazard?",
   ["Methylmercury dissolves more readily in the water", "Methylmercury is biodegradable and enters the nutrient cycle.",
    "Methylmercury is highly fat-soluble", "Methylmercury is a solid that clogs the gills of fish."], 2,
   "Being fat-soluble, it is stored in fatty tissue and bioaccumulates and biomagnifies along food chains."),
 X("MCQ", 33, 6, "33.3", "Which condition results from cadmium replacing calcium in the skeleton?"),
 M(33, 7, 257, "33.6", "What is the primary chemical role of aluminium sulphate (Al₂(SO₄)₃) in the wastewater treatment process?",
   ["To kill pathogenic bacteria.", "To act as a semi-permeable membrane.", "Converting colloidal particles to floc.",
    "To adsorb organic contaminants."], 2,
   "Al³⁺ neutralises the charge on colloidal particles and forms Al(OH)₃, so the particles coagulate into floc that settles."),
 M(33, 8, 258, "33.6", "Ion exchange technology \"softens\" water by replacing calcium (Ca²⁺) and magnesium (Mg²⁺) ions with:",
   ["Chlorine (Cl₂) or ozone (O₃)", "Sodium (Na⁺) or hydrogen (H⁺) ions", "Aluminium (Al³⁺) or iron (Fe³⁺) ions",
    "Carbonate (CO₃²⁻) or phosphate (PO₄³⁻) ions"], 1,
   "Cation-exchange resins hold Na⁺ or H⁺ and release them while taking up Ca²⁺ and Mg²⁺."),
 S(33, "a", 258, "33.3", "Differentiate between Point Source and Non-Point Source pollution in terms of the \"concentration\" of "
   "pollutants at the site of entry.",
   "Point source: pollutants enter from one identifiable place (e.g. a pipe), so their concentration is highest at the outlet and forms "
   "a plume with acute local toxicity. Non-point source: pollutants are carried by runoff from wide areas, so they enter as a mixture "
   "at lower concentrations spread over a large area."),
 S(33, "b", 258, "33.3", "Using an example from the text, explain how an underground storage tank can become a point source of pollution.",
   "A storage tank at a chemical plant (or a fuel tank) that corrodes or cracks leaks its contents into the soil from one definite "
   "location; the chemicals seep down into the groundwater and spread as a plume, so the tank is an identifiable single (point) source."),
 X("Short", 33, "c", "33.3", "Identify two types of chemical pollutants commonly found in urban storm water run-off."),
 S(33, "d", 258, "33.3", "Differentiate between the \"solubility\" of pesticides like DDT and inorganic nutrients like nitrates in the "
   "context of the water cycle.",
   "DDT is non-polar and almost insoluble in water; it sticks to soil and sediment particles and dissolves in fat, so it persists and "
   "bioaccumulates in organisms. Nitrates are ionic and highly soluble; they dissolve in rain and runoff, leach into groundwater and "
   "rivers and cause eutrophication and blue baby syndrome.", diff="medium"),
 X("Short", 33, "e", "33.3", "Why are microplastics called a growing environmental crisis?"),
 S(33, "f", 258, "33.3", "How does an oil spill physically disrupt the chemical balance of a marine ecosystem?",
   "Oil is insoluble and less dense than water, so it spreads as a thin layer on the surface; this layer blocks sunlight (less "
   "photosynthesis) and stops the exchange of oxygen between air and water, lowering dissolved O₂; it also coats the feathers, fur "
   "and gills of animals."),
 S(33, "g", 258, "33.3", "Why are synthetic organic pollutants, like PCBs and pesticides, considered \"persistent\" in the environment?",
   "They have very stable bonds (e.g. strong C-Cl bonds) that bacteria, sunlight and water cannot easily break, so they do not "
   "biodegrade and remain for many years; being fat-soluble, they also bioaccumulate in food chains."),
 S(33, "h", 258, "33.5", "How does the decomposition of organic matter in polluted water contribute to global warming?",
   "Microbes decompose organic waste aerobically to CO₂; when the water's oxygen is used up, anaerobic bacteria decompose it to "
   "methane (CH₄), a very strong greenhouse gas. Release of CO₂ and CH₄ adds to the greenhouse effect and global warming."),
 S(33, "i", 258, "33.7", "Name four methods used for water conservation.",
   "Rainwater harvesting; drip and sprinkler irrigation instead of flooding fields; repairing leaking pipes and taps and using "
   "water-saving fixtures; recycling and reusing treated wastewater (also building small dams and recharging groundwater)."),
 S(33, "j", 258, "33.4", "What is the role of \"industrial discharge\" in water pollution?",
   "Factories (tanneries, textile, chemical plants, refineries) release untreated wastewater containing heavy metals (Cr, Pb, Hg), "
   "acids, dyes, oils and hot water into rivers; these poison aquatic life, raise BOD/COD, lower dissolved oxygen and make water unsafe."),
 S(33, "k", 258, "33.6", "Both reverse osmosis (RO) and ion exchange methods are used to obtain high-purity water. (a) Differentiate "
   "between the processes involved in both these methods. (b) What impurities do these methods target?",
   "(a) RO: pressure greater than osmotic pressure forces water through a semipermeable membrane, leaving dissolved substances behind "
   "(physical separation). Ion exchange: water passes through resins that swap unwanted ions for H⁺/Na⁺ and OH⁻ (chemical exchange). "
   "(b) RO removes almost all dissolved salts, organic molecules and microbes; ion exchange removes dissolved ions, mainly hardness "
   "ions Ca²⁺ and Mg²⁺ (and other cations/anions).", diff="medium"),
 C(33, "a", 258, "33.3", "Explain the relationship between acid rain and the presence of toxic heavy metals in aquatic environments.",
   "Acid rain (H₂SO₄, HNO₃ from SO₂ and NOₓ) lowers the pH of soil and water. At low pH, insoluble metal compounds in rocks, soil and "
   "sediments dissolve, releasing toxic ions such as Al³⁺, Pb²⁺, Cd²⁺ and Hg²⁺ into lakes and rivers, where they harm fish (gills) "
   "and enter food chains."),
 C(33, "b", 258, "33.3", "Analyze the environmental impact of agricultural runoff as a Non-Point Source of pollution. Reference specific "
   "chemicals in your answer.",
   "Rain washes fertilizers (NH₄NO₃, urea, phosphates) from large farm areas into rivers: excess NO₃⁻ and PO₄³⁻ cause eutrophication "
   "(algal blooms, O₂ depletion, fish death) and nitrate in drinking water causes blue baby syndrome. Pesticides (DDT, organophosphates) "
   "are toxic and bioaccumulate; eroded soil adds sediment that clouds the water.", diff="medium"),
 C(33, "c", 258, "33.3", "Evaluate the role of \"agricultural runoff\" in contributing to different types of water pollution.",
   "Agricultural runoff causes nutrient pollution (nitrates and phosphates → eutrophication), chemical pollution (pesticides and "
   "herbicides, some persistent and toxic), microbiological pollution (animal manure with E. coli and other pathogens) and sediment "
   "pollution (eroded soil). Being non-point and diffuse, it is hard to control, so it is one of the largest causes of water pollution."),
 C(33, "d", 258, "33.6", "Evaluate the benefits and the long-term chemical risks involved in the use of chlorine as a disinfectant.",
   "Benefits: cheap and effective; Cl₂ + H₂O → HOCl + HCl, and HOCl kills bacteria and viruses; it leaves a residual that keeps water "
   "safe in pipes. Risks: chlorine reacts with organic matter to form disinfection by-products such as trihalomethanes (CHCl₃), which "
   "are suspected carcinogens; excess chlorine gives bad taste and odour and is toxic to aquatic life."),
 L(33, 4, 258, "33.3", "Describe the effects of heavy metals and pesticides on the human body.",
   "Heavy metals are not biodegradable and bioaccumulate in tissues: "
   "Mercury (as fat-soluble methylmercury in fish) damages the nervous system and brain: Minamata disease (numbness, tremors, loss of "
   "vision and hearing, birth defects). "
   "Lead damages the brain and nerves (lower IQ and learning problems in children), kidneys and blood (anaemia). "
   "Cadmium replaces calcium in bones, making them brittle and painful (itai-itai disease), and damages the kidneys. "
   "Arsenic causes skin lesions, skin and other cancers. Chromium(VI) causes ulcers and cancer. "
   "Pesticides (DDT, organochlorines, organophosphates): being fat-soluble and persistent, they accumulate in fatty tissue and biomagnify; "
   "they cause nervous disorders (organophosphates inhibit the enzyme cholinesterase), headaches, nausea, hormone (endocrine) "
   "disruption, reproductive problems, liver and kidney damage and cancers."),
 L(33, 5, 258, "33.3", "Explain the different sources of heavy metals and organic compounds.",
   "Heavy metals: industrial discharge (tanneries release chromium; battery and paint factories release lead; electroplating releases "
   "Cd, Ni, Cr); mining and smelting wastes and acid mine drainage; burning coal (Hg); leaded fuel and old lead pipes and paints; "
   "e-waste and landfill leachate; some phosphate fertilizers (Cd); natural rocks (arsenic in groundwater), released faster by acid rain. "
   "Organic compounds: domestic sewage and food waste (raising BOD); agricultural runoff of pesticides and herbicides (DDT); industrial "
   "solvents, dyes, PCBs and phenols; oil spills, leaking fuel tanks and runoff from roads (hydrocarbons); detergents; plastics and "
   "microplastics; pharmaceuticals in wastewater."),
 X("Descriptive", 33, 6, "33.6", "Explain the various technologies used in water treatment."),
 L(33, 7, 258, "33.1", "Explain the difference between DO, BOD and COD. How do they relate to water pollution?",
   "DO (dissolved oxygen): the amount of O₂ dissolved in water, in mg dm⁻³ (ppm). Clean water has about 8-10 mg dm⁻³ at room "
   "temperature; fish need more than about 5. "
   "BOD (biochemical oxygen demand): the amount of O₂ used by microorganisms to decompose the organic matter in a water sample, usually "
   "measured over 5 days at 20 °C (BOD₅). It measures only biodegradable organic matter. "
   "COD (chemical oxygen demand): the amount of O₂ needed to oxidise all organic (and some inorganic) matter chemically, using a strong "
   "oxidant (acidified K₂Cr₂O₇); it is quick (about 2-3 h) and always greater than BOD because it includes non-biodegradable matter. "
   "Relation to pollution: organic pollution (sewage, food and industrial waste) raises BOD and COD; as microbes decompose it they use "
   "up O₂, so DO falls, fish die and anaerobic decay produces H₂S, NH₃ and CH₄. High BOD/COD and low DO mean polluted water (e.g. "
   "drinking water BOD < 2, raw sewage 100-400 mg dm⁻³); a large COD/BOD gap shows non-biodegradable (industrial) pollutants."),
]

globals().update(split(ITEMS))
