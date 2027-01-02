# -*- coding: utf-8 -*-
"""Class 11 Chemistry (Punjab) - the book's END-OF-CHAPTER EXERCISE, chapters 13-16. See chemistry11_exercise_helpers.py.
Exercise pages (printed): ch13 294-296, ch14 311-313, ch15 324-325, ch16 338-339. Chapters 15 and 16 are deleted whole by
the ALP (rem is automatic); their only topic secs are 15.1 and 16.1.
Misprints fixed: MCQ 13.5 the book letters the options a, b, b, d. MCQ 13.4 says "thermal stability of the halogens"; the
topic (13.6) and the options are about the hydrogen halides, so it reads "hydrogen halides". Short 13(o) says "each reaction in
question l)"; the two reactions are in question n), so it reads n). Short 13(m) is printed as a bare statement (the lead-in to
n); it is kept as a short item asking to explain it. MCQ 14.9 options are in a shifted font (decoded: CO₂ and CH₄ / SO₂ and
NOₓ / CFCs and halons / O₃ and CO). Descriptive 13.3 "halogen hydrides" = hydrogen halides. Short 15(j) "Why water is not"
-> "Why is water not".
Duplicates (the site's bank already has the same question, marked with X): MCQ 13.1, 13.3, 14.6, 14.7, 14.9, 14.10, 14.11;
Short 13(a)-(j), 14(a), (b), (c), (f), (g), (j); Descriptive 13.4, 14.3, 14.5.
Answer notes: MCQ 13.8 taken as the weak F-F bond (low bond dissociation energy), the usual reason given for fluorine's
reactivity. MCQ 14.3 the book's answer is PM2.5 (the standard "most harmful" size class), although PM1.0 is finer still.
MCQ 15.8 the book (15.3.1) gives "around 25°C". MCQ 16.1 option c ("lower meniscus does not exist for colored
liquids") taken as the answer: the lower meniscus of a dark solution cannot be seen; parallax is about eye level, not
which meniscus.
Nothing left out."""
exec(open("scripts/drafts/chemistry11_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 13: Halogens (exercise p. 294-296)
 X("MCQ", 13, 1, "13.3", "Which halogen molecule has the strongest bond?"),
 M(13, 2, 294, "13.2", "The volatility of the halogens (Group 17) generally _________ as you move down the group (from Fluorine to Iodine).",
   ["Increases", "Decreases", "Remains the same", "Fluctuates unpredictably"], 1,
   "London forces grow with the number of electrons, so boiling points rise and volatility falls from F₂ to I₂."),
 X("MCQ", 13, 3, "13.4", "The strongest oxidizing agent among halogens is:"),
 M(13, 4, 294, "13.6", "The decreasing thermal stability of the hydrogen halides down the group is primarily due to the:",
   ["Increasing electronegativity of the atoms.", "Decreasing bond length between the halogen atoms.",
    "Increasing atomic radius, leading to a weaker covalent bond.", "Increasing strength of van der Waals forces"], 2,
   "Bigger halogen atoms give longer, weaker H-X bonds (H-F strongest, H-I weakest), so stability falls."),
 M(13, 5, 295, "13.7", "Which one of the following halides has strongest reducing power?",
   ["F⁻", "Cl⁻", "Br⁻", "I⁻"], 3,
   "I⁻ is the largest ion; its outer electron is held least firmly, so it is lost most easily."),
 M(13, 6, 295, "13.5", "Which statement about the reaction between halogens and hydrogen is correct?",
   ["Iodine reacts most vigorously with hydrogen.", "Chlorine and hydrogen explode in darkness.",
    "Fluorine combines explosively with hydrogen even in cold and dark conditions.", "Bromine and hydrogen do not react at all."], 2,
   "H₂ + F₂ → 2HF explodes even in the dark and cold; Cl₂ needs sunlight, Br₂ heat, and I₂ reacts slowly and reversibly."),
 M(13, 7, 295, "13.5", "How does the acidic strength of hydrogen halides change as you move down the group?",
   ["It remains constant.", "It decreases from HF to HI.", "It increases from HF to HI.", "It fluctuates erratically."], 2,
   "The H-X bond gets weaker down the group, so it ionizes more easily in water: HF < HCl < HBr < HI."),
 M(13, 8, 295, "13.4", "Why is fluorine the most reactive halogen?",
   ["Bond length in the halogen molecule", "Bond strength in the halogen molecule", "Electronegativity of the halogen",
    "Number of electrons in the halogen molecule"], 1,
   "The F-F bond is very weak (about 158 kJ mol⁻¹, lone-pair repulsion in the small molecule), so F₂ splits into atoms easily."),
 M(13, 9, 295, "13.8", "When aqueous silver nitrate is added to a solution containing bromide ions, a cream precipitate forms. What is the solubility of this precipitate in aqueous ammonia solution?",
   ["Soluble in dilute ammonia solution", "Partially soluble in dilute ammonia solution", "Insoluble in dilute ammonia solution",
    "Soluble only upon heating with ammonia"], 1,
   "AgBr is only sparingly (partly) soluble in dilute NH₃ and dissolves in concentrated NH₃; AgCl dissolves in dilute, AgI in neither."),
 M(13, 10, 295, "13.9", "Concentrated sulfuric acid is added to solid sodium chloride. What is the initial observation?",
   ["Reddish-brown fumes are evolved.", "A purple vapor is evolved.", "Steamy white fumes of hydrogen chloride are evolved.",
    "A black solid is formed."], 2,
   "NaCl + H₂SO₄ → NaHSO₄ + HCl; Cl⁻ is too weak a reducing agent to reduce H₂SO₄, so only HCl fumes form."),
 X("Short", 13, "a", "13.4", "Which halogen is the least reactive and which the most reactive? Give a reason."),
 X("Short", 13, "b", "13.4", "In Br₂ + 2I⁻ → 2Br⁻ + I₂, which species is oxidized and why?"),
 X("Short", 13, "c", "13.2", "What is the role of London dispersion forces in the volatility trend of halogens?"),
 X("Short", 13, "d", "13.5", "How does the reactivity of halogens with hydrogen vary?"),
 X("Short", 13, "e", "13.11", "Which halogen is used as an antiseptic? How does it work?"),
 X("Short", 13, "f", "13.4", "What is the colour change when chlorine displaces bromine?"),
 X("Short", 13, "g", "13.5", "How are halogen acids ionized in water?"),
 X("Short", 13, "h", "13.5", "Why is HF a weaker acid than HCl?"),
 X("Short", 13, "i", "13.4", "Describe a chemical test to distinguish KBr and KI solutions."),
 X("Short", 13, "j", "13.11", "Explain the chemical principle behind the use of chlorine in water purification."),
 S(13, "k", 296, "13.11", "Describe one significant disadvantage associated with the use of chlorine in water purification.",
   "Chlorine reacts with organic matter in the water to form harmful disinfection by-products such as trihalomethanes (e.g. CHCl₃), which are suspected carcinogens; excess chlorine also gives the water an unpleasant taste and smell."),
 S(13, "l", 296, "13.10", "What is disproportionation reaction? Give an example.",
   "A reaction in which the same element is both oxidized and reduced. Example: Cl₂ + 2NaOH(cold, dilute) → NaCl + NaOCl + H₂O, chlorine goes from 0 to −1 (in NaCl) and +1 (in NaOCl)."),
 S(13, "m", 296, "13.10", "Chlorine gas reacts differently with sodium hydroxide solution depending on the temperature and concentration. Explain.",
   "With cold, dilute NaOH it gives chloride and hypochlorite (chlorate(I)): Cl₂ + 2NaOH → NaCl + NaOCl + H₂O. With hot, concentrated NaOH the OCl⁻ disproportionates further, giving chloride and chlorate(V): 3Cl₂ + 6NaOH → 5NaCl + NaClO₃ + 3H₂O."),
 S(13, "n", 296, "13.10", "Write balanced chemical equations for the reaction of chlorine (Cl₂) with: (i) Cold, dilute sodium hydroxide (NaOH). (ii) Hot, concentrated sodium hydroxide (NaOH).",
   "(i) Cl₂ + 2NaOH → NaCl + NaOCl + H₂O (ii) 3Cl₂ + 6NaOH → 5NaCl + NaClO₃ + 3H₂O"),
 S(13, "o", 296, "13.10", "For each reaction in question n), identify the oxidation states of chlorine in the reactant (Cl₂) and in each of the chlorine-containing products. Use these oxidation states to explain why both reactions are classified as disproportionation reactions.",
   "(i) Cl₂ (0) → NaCl (−1) + NaOCl (+1). (ii) Cl₂ (0) → NaCl (−1) + NaClO₃ (+5). In both, chlorine in one substance (oxidation state 0) is partly reduced (to −1) and partly oxidized (to +1 or +5), so each is a disproportionation.",
   diff="medium"),
 L(13, 3, 296, "13.6", "Describe and explain the relative thermal stabilities of the hydrogen halides in terms of bond strength.",
   "• Thermal stability: HF > HCl > HBr > HI. HF and HCl are not decomposed by ordinary heating; HBr decomposes slightly on strong heating; HI decomposes easily (a hot wire in HI gives violet iodine vapour): 2HI ⇌ H₂ + I₂.\n"
   "• Bond energies (kJ mol⁻¹, approx.): H-F 562, H-Cl 431, H-Br 366, H-I 299.\n"
   "• Reason: down the group the halogen atom gets larger, so the H-X bond gets longer; the overlap of the H 1s orbital with the larger, more diffuse p orbital of the halogen is poorer, so the bond gets weaker and breaks more easily on heating.\n"
   "• Electronegativity difference also falls from HF to HI, so the bond is less polar and gets less extra (ionic) strength.\n"
   "• Hence the strongest bond (H-F) gives the most stable halide and the weakest (H-I) the least stable."),
 X("Descriptive", 13, 4, "13.4", "Discuss the relative reactivity of the halogens as oxidizing agents. Arrange F₂, Cl₂, Br₂, I₂ in increasing order of oxidizing power."),
 L(13, 5, 296, "13.7", "Discuss the reducing power of halide ions with relevant reactions. Also explain the factors affecting it.",
   "• Reducing power: F⁻ < Cl⁻ < Br⁻ < I⁻ (a halide ion acts as a reducing agent by losing an electron: 2X⁻ → X₂ + 2e⁻).\n"
   "• With concentrated H₂SO₄: NaCl + H₂SO₄ → NaHSO₄ + HCl (no reduction, steamy fumes only).\n"
   "  NaBr + H₂SO₄ → NaHSO₄ + HBr; then 2HBr + H₂SO₄ → Br₂ + SO₂ + 2H₂O (S: +6 → +4; red-brown Br₂ fumes).\n"
   "  NaI + H₂SO₄ → NaHSO₄ + HI; then 8HI + H₂SO₄ → 4I₂ + H₂S + 4H₂O (S: +6 → −2; violet I₂, smell of H₂S). I⁻ reduces sulfur furthest.\n"
   "• Displacement: Cl₂ + 2Br⁻ → 2Cl⁻ + Br₂ and Cl₂ + 2I⁻ → 2Cl⁻ + I₂; I⁻ gives up its electron most readily.\n"
   "• Factors: (i) ionic size - I⁻ is largest, its outer electron is far from the nucleus and better shielded, so it is lost easily; (ii) electronegativity / electron affinity of the halogen - F has the greatest attraction for the electron, so F⁻ holds it most tightly; (iii) hydration energy - small F⁻ is strongly hydrated, which makes its electron even harder to remove; (iv) the weak X-X bond formed is less important than these."),

 # ---- Chapter 14: Atmosphere (exercise p. 311-313)
 M(14, 1, 311, "14.6", "Which gas causes yellow color in photochemical smog?",
   ["CO", "SO₃", "NO₂", "SO₂"], 2, "NO₂ is a brown-yellow gas; it gives photochemical smog its yellowish-brown haze."),
 M(14, 2, 311, "14.5", "The depletion of ozone in stratosphere region is mainly due to the reaction of O₃ with:",
   ["CO₂", "SO₂", "O₂", "CFCs"], 3,
   "UV light breaks CFCs to release Cl atoms, which destroy O₃ in a chain: Cl + O₃ → ClO + O₂."),
 M(14, 3, 311, "14.4", "Which particulate matter size is considered the most harmful to human health?",
   ["PM 10.0", "PM 5.0", "PM 2.5", "PM 1.0"], 2,
   "Fine particles of 2.5 µm or less pass deep into the lungs and the bloodstream."),
 M(14, 4, 312, "14.8", "Which of the following is a natural factor that can improve air quality?",
   ["Wildfire", "Urbanization", "Rainfall", "Industrial emission"], 2,
   "Rain washes particles and soluble gases out of the air."),
 M(14, 5, 312, "14.4", "What is a common human activity that led to increased level of carbon monoxide in the atmosphere?",
   ["Tree planting", "Gasoline driven vehicles", "Using electric appliances", "Solar panel installation"], 1,
   "Incomplete combustion of petrol in vehicle engines releases CO."),
 X("MCQ", 14, 6, "14.4", "CFCs have mainly been used in:"),
 X("MCQ", 14, 7, "14.7", "The main process that removes CO₂ from the atmosphere is:"),
 M(14, 8, 312, "14.8", "An AQI value between 51 and 100 typically indicates which level of air quality?",
   ["Good", "Moderate", "Unhealthy", "Fatal"], 1, "AQI 0-50 is good, 51-100 moderate, above 150 unhealthy."),
 X("MCQ", 14, 9, "14.5", "Acid rain is mainly caused by:"),
 X("MCQ", 14, 10, "14.6", "In sunlight, NOx and VOCs form:"),
 X("MCQ", 14, 11, "14.2", "A pollutant formed in the atmosphere by reactions of primary pollutants is a:"),
 X("Short", 14, "a", "14.3", "Identify and briefly explain three major natural sources of air pollutants."),
 X("Short", 14, "b", "14.5", "How can deforestation affect air quality?"),
 X("Short", 14, "c", "14.1", "Explain the temperature trends in the troposphere and stratosphere."),
 S(14, "d", 313, "14.3", "Describe four significant anthropogenic (human-caused) activities that contribute to the deterioration of air quality. For each activity, name at least one major pollutant released.",
   "(1) Burning fossil fuels in power plants and industry - SO₂, NOₓ, CO₂, soot. (2) Road transport (petrol/diesel vehicles) - CO, NOₓ, unburnt hydrocarbons (VOCs), PM. (3) Industrial processes such as smelting and cement making - heavy metals (Pb, Hg, Cd), dust (PM). (4) Agriculture and burning of crop residue / waste - NH₃, CH₄, smoke and PM. (Deforestation and use of CFC products also harm air quality.)",
   diff="medium"),
 S(14, "e", 313, "14.4", "What are the environmental impacts of persistent organic pollutants (POPs)?",
   "POPs (e.g. DDT, PCBs, dioxins) resist breakdown, so they stay for years, travel long distances in air and water, and accumulate in fatty tissues. They biomagnify up food chains, harming wildlife (thin egg shells, reproductive and immune damage) and humans (cancer, hormone disruption)."),
 X("Short", 14, "f", "14.4", "How do polycyclic aromatic hydrocarbons (PAHs) affect human health?"),
 X("Short", 14, "g", "14.6", "What is photochemical smog? Under what conditions does it form?"),
 S(14, "h", 313, "14.8", "What type of data do air quality index (AQI) system provide?",
   "The AQI turns measured concentrations of the main pollutants (PM2.5, PM10, O₃, NO₂, SO₂, CO) into one number on a 0-500 scale with colour bands (good, moderate, unhealthy ...), telling the public how polluted the air is and what health risk it carries."),
 S(14, "i", 313, "14.4", "Distinguish between PM10 and PM2.5, specifying the size ranges and describing why PM2.5 is generally considered more harmful to human health.",
   "PM10 are inhalable particles with diameter 10 µm or less (coarse, e.g. dust, pollen); PM2.5 are fine particles 2.5 µm or less (e.g. smoke, vehicle exhaust). PM10 is mostly trapped in the nose and upper airways, but PM2.5 reaches the alveoli and even the bloodstream, causing lung and heart disease, so it is more harmful.",
   diff="medium"),
 X("Short", 14, "j", "14.5", "What are the main chemical processes in the formation of acid rain?"),
 S(14, "k", 313, "14.6", "What are the specific measures to control smog?",
   "Reduce emissions of NOₓ, VOCs, SO₂ and particles: fit catalytic converters and use cleaner fuels (low-sulfur, unleaded, CNG), improve public transport and limit traffic, control industrial emissions with scrubbers and filters, ban crop-residue and waste burning, and plant trees."),
 S(14, "l", 313, "14.8", "How does a catalytic converter reduce harmful vehicle emissions?",
   "The exhaust passes over a honeycomb coated with Pt, Pd and Rh, which converts harmful gases into harmless ones: 2CO + O₂ → 2CO₂; hydrocarbons + O₂ → CO₂ + H₂O; 2NO + 2CO → N₂ + 2CO₂."),
 S(14, "m", 313, "14.4", "Describe the sources of lead and mercury pollution.",
   "Lead: leaded petrol (in the past), lead-acid battery making and recycling, smelting, lead paints and pipes. Mercury: burning coal, gold mining, chlor-alkali plants, waste incineration, and broken thermometers, fluorescent lamps and batteries."),
 X("Descriptive", 14, 3, "14.4", "Discuss the sources and effects of heavy metals, VOCs, PAHs and POPs on the environment."),
 L(14, 4, 313, "14.5", "Write short notes on the following: (i) CFCs and ozone layer depletion (ii) Greenhouse effect and global warming",
   "(i) CFCs and ozone depletion\n"
   "• CFCs (e.g. CCl₂F₂, CCl₃F) were used as refrigerants, aerosol propellants and foaming agents; they are unreactive and drift to the stratosphere.\n"
   "• UV light breaks them: CCl₂F₂ → CClF₂ + Cl. The Cl atom destroys ozone in a chain: Cl + O₃ → ClO + O₂; ClO + O → Cl + O₂. One Cl atom can destroy thousands of O₃ molecules.\n"
   "• Effects: thinning of the ozone layer (ozone hole over Antarctica) lets more UV-B reach the earth - skin cancer, cataracts, weaker immunity, damage to crops and plankton. The Montreal Protocol (1987) phased out CFCs.\n"
   "(ii) Greenhouse effect and global warming\n"
   "• The earth absorbs sunlight and emits infrared radiation; greenhouse gases (CO₂, CH₄, N₂O, H₂O vapour, CFCs) absorb this IR and re-emit it, keeping the earth warm (natural greenhouse effect).\n"
   "• Burning fossil fuels, deforestation and agriculture raise the levels of these gases, trapping more heat: global warming.\n"
   "• Effects: melting glaciers and ice caps, rising sea level, floods, droughts, heat waves, changing rainfall and crop yields. Remedies: less fossil fuel, renewable energy, afforestation."),
 X("Descriptive", 14, 5, "14.5", "How does the burning of fossil fuels cause acid rain? Discuss with chemical reactions."),
 L(14, 6, 313, "14.8", "What is meant by air quality AQI? Describe the factors affecting the air quality.",
   "• Air Quality Index (AQI): a number (0-500) that converts the measured concentrations of the main pollutants (PM2.5, PM10, O₃, NO₂, SO₂, CO) into one value with colour bands: 0-50 good, 51-100 moderate, 101-150 unhealthy for sensitive groups, 151-200 unhealthy, 201-300 very unhealthy, above 300 hazardous. It tells people the health risk of the air.\n"
   "• Factors affecting air quality:\n"
   "  - Emission sources: vehicles, industry, power plants, burning of crop residue and waste, construction dust.\n"
   "  - Weather: wind disperses pollutants; rain washes them out; temperature inversion and calm air trap them near the ground (smog); sunlight drives photochemical smog.\n"
   "  - Geography: valleys and basins trap polluted air; coastal breezes clean it.\n"
   "  - Natural events: volcanic eruptions, forest fires, dust storms, pollen.\n"
   "  - Vegetation and land use: trees absorb CO₂ and trap dust; deforestation and urbanization worsen air quality.\n"
   "  - Population density and control measures (laws, catalytic converters, cleaner fuels)."),

 # ---- Chapter 15: Basic Separation Techniques (exercise p. 324-325; chapter deleted by the ALP)
 M(15, 1, 324, "15.1", "After the crystals are formed, they are typically separated from the mother liquor by:",
   ["Evaporation", "Decantation or filtration", "Sublimation", "Distillation"], 1,
   "The crystals are filtered off (or the liquid poured off) from the mother liquor."),
 M(15, 2, 324, "15.1", "The comparative rates at which the solutes move in paper chromatography depend on:",
   ["Size of filter paper", "Rf values of solutes", "Temperature", "Size of the chromatographic jar"], 1,
   "Each solute moves at its own rate, expressed by its Rf value (distance moved by solute ÷ distance moved by solvent)."),
 M(15, 3, 324, "15.1", "The method that can be used to separate two solid compounds with different solubilities in a solvent is:",
   ["Distillation", "Isolation", "Crystallization", "Filtration"], 2,
   "Fractional crystallization: the less soluble solid crystallizes first."),
 M(15, 4, 324, "15.1", "It is suspected that a hand-written legal document has been changed by over writing some crucial figures. Which technique you will use to check the inks used at suspected places?",
   ["Distillation", "Chromatography", "Solvent Extraction", "Crystallization"], 1,
   "Different inks give different spot patterns on a chromatogram."),
 M(15, 5, 324, "15.1", "In chromatography, the components of the mixture are separated based on:",
   ["Their molecular masses", "The interaction of the components with stationary as well as mobile phases",
    "The type of solvent used", "The filter paper used"], 1,
   "Components are distributed differently between the stationary and mobile phases, so they move at different rates."),
 M(15, 6, 324, "15.1", "The porous material used to separate the solid from the liquid during filtration is called the:",
   ["Filtrate", "Residue", "Filter medium", "Solvent"], 2, "The filter medium (filter paper, sintered glass, asbestos mat) holds back the solid."),
 M(15, 7, 324, "15.1", "The key difference between simple distillation and fractional distillation is the presence of a:",
   ["Condenser with a larger surface area", "More powerful heat source", "Fractionating column", "Vacuum pump"], 2,
   "A fractionating column between flask and condenser gives repeated vaporization-condensation."),
 M(15, 8, 325, "15.1", "The essential requirement for separating two liquids by simple distillation is that their boiling points should differ by at least:",
   ["5 °C", "10 °C", "25 °C", "50 °C"], 2,
   "Simple distillation separates liquids well only when their boiling points differ by about 25 °C or more; closer ones need fractional distillation."),
 S(15, "a", 325, "15.1", "Why is there a need to crystallize a crude product?",
   "A crude product contains impurities (unreacted reagents, by-products, coloured matter). Crystallization from a suitable hot solvent leaves the impurities in the mother liquor and gives the pure compound as crystals."),
 S(15, "b", 325, "15.1", "What is the function of fluted filter paper?",
   "Folding the paper into flutes gives a larger filtering surface and leaves air gaps between the paper and the funnel, so filtration is much faster (useful for hot filtration, before crystals form)."),
 S(15, "c", 325, "15.1", "What is the difference between a Gooch crucible and Sintered glass crucible?",
   "A Gooch crucible is a porcelain crucible with a perforated bottom covered by an asbestos (or filter paper) mat as filter medium. A sintered glass crucible is made of glass with a porous sintered-glass disc as its bottom, so no separate mat is needed."),
 S(15, "d", 325, "15.1", "What type of mixtures are filtered through a Gooch crucible?",
   "Mixtures containing strongly acidic, alkaline or oxidizing liquids (which attack filter paper), and precipitates that must be dried or ignited and weighed in quantitative analysis."),
 S(15, "e", 325, "15.1", "What is function of fractionating column during fractional distillation?",
   "It gives a large surface for repeated vaporization and condensation of the rising vapour, so the vapour becomes richer in the more volatile component at each stage and liquids with close boiling points are separated."),
 S(15, "f", 325, "15.1", "What is the stationary phase in the paper chromatography?",
   "Water held (adsorbed) in the cellulose fibres of the chromatography paper is the stationary phase; the solvent moving up the paper is the mobile phase."),
 S(15, "g", 325, "15.1", "What will happen during paper chromatography if the components of the mixture have a comparable attraction for the stationary phase?",
   "They will move at almost the same rate, have nearly the same Rf values and appear as one spot (overlapping spots), so they will not be separated; a different solvent must be used."),
 S(15, "h", 325, "15.1", "What is meant by the term \u201cdeveloping the chromatogram\u201d in paper chromatography?",
   "Letting the solvent rise up the spotted paper in a closed jar so the components of the mixture separate into distinct spots; for colourless substances it also includes spraying a locating reagent to make the spots visible."),
 S(15, "i", 325, "15.1", "What is the basic principle of paper chromatography?",
   "Partition: the components of a mixture distribute themselves differently between the stationary phase (water in the paper) and the mobile phase (solvent), so they move up the paper at different rates and separate."),
 S(15, "j", 325, "15.1", "Why is water not generally used as a solvent in paper chromatography?",
   "Water is itself the stationary phase held by the paper, so as the mobile phase it cannot set up a partition between two different phases; most organic components are also poorly soluble in it, so they would not separate well."),
 S(15, "k", 325, "15.1", "Differentiate between adsorption and partition chromatography.",
   "Adsorption chromatography: the stationary phase is a solid (e.g. silica, alumina) and components separate by different adsorption on its surface. Partition chromatography: the stationary phase is a liquid held on a support (water in paper) and components separate by different distribution between the two liquids."),
 S(15, "l", 325, "15.1", "How can you check the purity of a compound with the help of paper chromatography?",
   "Run the sample beside a pure sample of the compound. A pure compound gives a single spot with the same Rf value as the standard; extra spots show impurities."),
 S(15, "m", 325, "15.1", "You have prepared a solid sample of glucosazone in the laboratory. How will you proceed to check the purity of the sample?",
   "Determine its melting point: a pure sample melts sharply at the literature value (a mixed melting point with a pure sample shows no depression). Also run a paper chromatogram beside a pure sample: a single spot with the same Rf shows it is pure.",
   diff="medium"),
 L(15, 3, 325, "15.1", "Differentiate simple distillation and fractional distillation in construction and applications.",
   "Construction:\n"
   "• Simple distillation: distillation flask, thermometer at the side arm, a water condenser (Liebig), receiver; vapour goes straight from flask to condenser.\n"
   "• Fractional distillation: the same set-up with a fractionating column (packed with glass beads or with indentations) fitted between the flask and the condenser, giving many vaporization-condensation cycles.\n"
   "Principle: simple distillation - one vaporization and condensation; fractional - repeated cycles, so the vapour reaching the top is almost pure lower-boiling liquid.\n"
   "Applications:\n"
   "• Simple: to separate a liquid from a non-volatile solid (pure water from salt water) or two liquids whose boiling points differ widely (about 25 °C or more); purifying solvents.\n"
   "• Fractional: to separate liquids with close boiling points, e.g. ethanol-water, fractions of petroleum, components of liquid air (O₂, N₂, Ar)."),
 L(15, 4, 325, "15.1", "Describe the criterion to choose the suitable solvent in the process of crystallization.",
   "A suitable solvent should:\n"
   "• dissolve the substance sparingly (little) at room temperature but readily when hot, so that it crystallizes on cooling;\n"
   "• dissolve the impurities very well (so they stay in the mother liquor) or not at all (so they are filtered off hot);\n"
   "• not react chemically with the substance;\n"
   "• have a fairly low boiling point so it is easily removed from the crystals, yet not so low that it evaporates during filtration;\n"
   "• give well-formed crystals; be cheap, safe (non-inflammable, non-toxic) and easily available.\n"
   "• Choice is by trial: small amounts of the substance are tested with water, ethanol, acetone, etc. 'Like dissolves like' - polar solvents for polar compounds (aspirin from water), non-polar for non-polar. If no single solvent works, a mixture of two miscible solvents is used."),
 L(15, 5, 325, "15.1", "What is the basic principle of paper chromatography? Give its three practical life applications.",
   "Principle:\n"
   "• Paper chromatography is partition chromatography: water adsorbed on the cellulose of the paper is the stationary phase and an organic solvent (or solvent mixture) is the mobile phase.\n"
   "• The mixture is spotted near the bottom of the paper, which is dipped in the solvent in a closed jar. As the solvent rises, each component partitions between the two phases; components more soluble in the mobile phase move faster.\n"
   "• So the components separate into spots; each has a characteristic Rf = distance moved by the component ÷ distance moved by the solvent front. Colourless spots are located with a spraying reagent or UV light.\n"
   "Applications:\n"
   "• Forensic science - checking inks on forged documents, detecting drugs or poisons.\n"
   "• Checking purity of compounds and identifying components by comparing Rf with standards (e.g. pharmaceuticals, amino acids, sugars).\n"
   "• Food industry - detecting artificial colours and additives in food; separating plant pigments (chlorophylls, carotenes)."),
 # ---- Chapter 16: Lab Safety and Practical Skills (exercise p. 338-339; chapter deleted by the ALP)
 M(16, 1, 338, "16.1", "While taking a reading with a burette, why it is always advisable to read the lower meniscus for the colorless liquids and the upper meniscus for the coloured liquids?",
   ["because it is more convenient", "because colorless liquids have more surface tension than colored liquids",
    "because lower meniscus does not exist for colored liquids", "because of the parallax effect"], 2,
   "In a dark coloured solution (e.g. KMnO₄) the lower meniscus cannot be seen, so the upper one is read."),
 M(16, 2, 338, "16.1", "Why phenolphthalein indicator is more appropriate to use during the titrations which involve a strong acid and a strong base?",
   ["because it is itself weakly acidic",
    "because the pH at the equivalence point as well as the pH over where the colour of phenolphthalein changes match each-other.",
    "because the solution at the end of titration is acidic.", "because the solution at the end of titration is basic."], 1,
   "Its colour-change range (pH 8.2-10) lies on the steep vertical part of the strong acid-strong base titration curve."),
 M(16, 3, 338, "16.1", "Which cation gives a white gelatinous precipitate upon the addition of aqueous ammonia?",
   ["Cr³⁺", "Cr²⁺", "Zn²⁺", "Al³⁺"], 3,
   "Al³⁺ + 3OH⁻ → Al(OH)₃, a white gelatinous precipitate insoluble in excess NH₃ (Zn(OH)₂ dissolves in excess)."),
 M(16, 4, 338, "16.1", "Addition of NH₄OH to an aqueous solution of a cation gives a green precipitate which turns brown upon standing. Which basic radical is indicated?",
   ["Cu²⁺", "Cr³⁺", "Fe²⁺", "Fe³⁺"], 2,
   "Green Fe(OH)₂ is oxidized by air to brown Fe(OH)₃."),
 M(16, 5, 338, "16.1", "On dry heating test for salt analysis, the evolution of a colorless, odorless gas that turns lime water milky suggests the presence of:",
   ["Chloride ion (Cl⁻)", "Sulfate ion (SO₄²⁻)", "Carbonate ion (CO₃²⁻)", "Nitrate ion (NO₃⁻)"], 2,
   "Carbonates give CO₂ on heating; CO₂ + Ca(OH)₂ → CaCO₃ (milky) + H₂O."),
 M(16, 6, 338, "16.1", "The chromyl chloride test is a specific confirmatory test for:",
   ["Bromide ions (Br⁻)", "Iodide ions (I⁻)", "Chloride ions (Cl⁻)", "Sulfate ions (SO₄²⁻)"], 2,
   "A chloride heated with K₂Cr₂O₇ and conc. H₂SO₄ gives red-brown CrO₂Cl₂ vapours."),
 M(16, 7, 339, "16.1", "The brown ring test is a confirmatory test for which acid radical?",
   ["Chloride (Cl⁻)", "Nitrate (NO₃⁻)", "Sulfate (SO₄²⁻)", "Carbonate (CO₃²⁻)"], 1,
   "NO₃⁻ with FeSO₄ and conc. H₂SO₄ gives a brown ring of [Fe(H₂O)₅NO]²⁺."),
 S(16, "a", 339, "16.1", "For which type of titration, methyl orange is used as an indicator?",
   "For titrations of a strong acid with a weak base (e.g. HCl against Na₂CO₃ or NH₄OH), where the equivalence point lies in the acidic range; methyl orange changes colour at pH 3.1-4.4."),
 S(16, "b", 339, "16.1", "Explain why phenolphthalein is a suitable indicator for the titration of a weak acid with a strong base but not for the titration of a strong acid with a weak base.",
   "A weak acid-strong base titration has its equivalence point and steep pH jump in the basic range (pH about 8-10), which matches phenolphthalein's range (8.2-10). A strong acid-weak base titration has its equivalence point in the acidic range (pH about 4-6), where phenolphthalein stays colourless, so it gives no sharp end point.",
   diff="medium"),
 S(16, "c", 339, "16.1", "Explain why different indicators change color over different pH ranges.",
   "An indicator is a weak acid (HIn) whose molecule and ion have different colours: HIn ⇌ H⁺ + In⁻. Its colour changes over about pH = pKₐ ± 1; since indicators have different Kₐ values, each changes colour over a different pH range."),
 S(16, "d", 339, "16.1", "It is always advisable to use dilute solutions while performing experiments in volumetric analysis? Give a reason.",
   "Dilute solutions give larger titre volumes, so the relative error in reading the burette is smaller and the end point is sharper; they are also safer to handle and save chemicals."),
 S(16, "e", 339, "16.1", "White precipitates are formed when Ca²⁺, Al³⁺ and Zn²⁺ all react separately with NaOH solution. How will you detect which basic radical is present?",
   "Add excess NaOH: Ca(OH)₂ does not dissolve, but Al(OH)₃ and Zn(OH)₂ dissolve. Then add aqueous NH₃ to fresh solutions: Ca²⁺ gives no precipitate, Al³⁺ gives a white gelatinous precipitate insoluble in excess, Zn²⁺ gives a white precipitate that dissolves in excess NH₃.",
   diff="medium"),
 S(16, "f", 339, "16.1", "How Fe²⁺ can be distinguished from Fe³⁺ chemically?",
   "With NaOH or NH₃ solution, Fe²⁺ gives a dirty-green precipitate of Fe(OH)₂ (turning brown in air) while Fe³⁺ gives a reddish-brown precipitate of Fe(OH)₃. (Also K₄[Fe(CN)₆] gives Prussian blue with Fe³⁺ and KSCN a blood-red colour with Fe³⁺.)"),
 S(16, "g", 339, "16.1", "Why does Ca²⁺ not give precipitate with aqueous ammonia?",
   "Aqueous ammonia is a weak base and gives only a low OH⁻ concentration; Ca(OH)₂ is fairly soluble, so its solubility product is not exceeded and no precipitate forms."),
 S(16, "h", 339, "16.1", "How will you find out the concentration of acetic acid in vinegar solution?",
   "Dilute a known volume of vinegar and titrate it against standard NaOH solution using phenolphthalein. From CH₃COOH + NaOH → CH₃COONa + H₂O, M₁V₁ = M₂V₂ gives the molarity of acetic acid (× 60 g mol⁻¹ gives g dm⁻³)."),
 S(16, "i", 339, "16.1", "What precautions you need to observe while diluting a concentrated acid?",
   "Always add the acid slowly to water (never water to acid) with constant stirring, in a heat-resistant beaker, wearing goggles and gloves, preferably in a fume cupboard, because the mixing releases much heat and can cause spurting."),
 S(16, "j", 339, "16.1", "Why does an aqueous solution of Na₂CO₃ behave like a base?",
   "Na₂CO₃ is a salt of a weak acid (H₂CO₃) and a strong base; the CO₃²⁻ ion hydrolyses: CO₃²⁻ + H₂O ⇌ HCO₃⁻ + OH⁻, so the solution contains excess OH⁻ and is basic."),
 S(16, "k", 339, "16.1", "If an aqueous solution of NaOH is kept in an open container, what changes do you expect to take place with the passage of time?",
   "It absorbs CO₂ from the air: 2NaOH + CO₂ → Na₂CO₃ + H₂O, so its strength (molarity) as NaOH falls and a white crust of carbonate forms; water may also evaporate. Hence NaOH solutions must be kept stoppered and standardized before use."),
 L(16, 3, 339, "16.1", "Describe common types of the Chemistry lab hazards with two examples in each case.",
   "• Chemical hazards - toxic, corrosive or reactive chemicals: e.g. concentrated H₂SO₄ / NaOH (burns), mercury or benzene (toxic), Na metal with water.\n"
   "• Fire hazards - flammable liquids and gases near flames: e.g. ether, alcohol, acetone vapours; leaking LPG / Bunsen gas.\n"
   "• Physical hazards - hot apparatus and broken glass: e.g. burns from hot plates or tripods, cuts from broken test tubes or burettes.\n"
   "• Electrical hazards - faulty wiring, wet hands on switches: e.g. shocks from hot plates or ovens, short circuits.\n"
   "• Biological hazards - microbes and biological samples: e.g. bacterial cultures, blood samples.\n"
   "• Safety measures: read labels and hazard symbols, wear goggles, gloves and lab coat, use a fume cupboard, keep flammables away from flames, dispose of waste properly."),
 L(16, 4, 339, "16.1", "What are common accidents in the Chemistry lab? How they are managed in first aid treatment.",
   "• Acid burns on skin: wash with plenty of running water, then with dilute NaHCO₃ solution.\n"
   "• Alkali burns: wash with plenty of water, then with dilute acetic acid (or boric acid).\n"
   "• Chemicals in the eye: wash at once with plenty of water (eye-wash) for 10-15 minutes; get medical help.\n"
   "• Heat burns: cool under cold running water; cover with a clean dressing; do not burst blisters.\n"
   "• Cuts from glass: remove glass pieces, wash, press to stop bleeding, apply antiseptic and bandage.\n"
   "• Swallowing chemicals: rinse the mouth with water, do not induce vomiting, seek medical help.\n"
   "• Inhaling toxic gases (Cl₂, H₂S, NO₂): move to fresh air, loosen clothing, give oxygen if needed.\n"
   "• Fire: switch off gas; smother small fires with a fire blanket or sand; use the right extinguisher (CO₂ for electrical / oil fires); stop-drop-roll for burning clothes.\n"
   "• Report every accident to the teacher; keep a first aid box in the lab."),
 L(16, 5, 339, "16.1", "How the following acid radicals are indicated and confirmed in salt analysis: (i) CO₃²⁻ (ii) Cl⁻ (iii) NO₃⁻ (iv) SO₄²⁻",
   "(i) CO₃²⁻: with dil. HCl, brisk effervescence of colourless, odourless CO₂ that turns lime water milky: CO₃²⁻ + 2H⁺ → CO₂ + H₂O; CO₂ + Ca(OH)₂ → CaCO₃ + H₂O. Confirm: MgSO₄ solution gives a white precipitate of MgCO₃.\n"
   "(ii) Cl⁻: with conc. H₂SO₄, steamy fumes of HCl that give dense white fumes (NH₄Cl) with a rod dipped in NH₃. Confirm: AgNO₃ (with dil. HNO₃) gives a white precipitate of AgCl soluble in NH₃: Ag⁺ + Cl⁻ → AgCl; chromyl chloride test (red-brown CrO₂Cl₂ vapours with K₂Cr₂O₇ + conc. H₂SO₄).\n"
   "(iii) NO₃⁻: with conc. H₂SO₄ and copper turnings, brown fumes of NO₂. Confirm: brown ring test - add freshly made FeSO₄ solution and pour conc. H₂SO₄ down the side; a brown ring of [Fe(H₂O)₅NO]²⁺ forms at the junction.\n"
   "(iv) SO₄²⁻: no gas with dil. HCl or conc. H₂SO₄. Confirm: BaCl₂ solution gives a white precipitate of BaSO₄ insoluble in dil. HCl: Ba²⁺ + SO₄²⁻ → BaSO₄; lead acetate gives white PbSO₄."),
 L(16, 6, 339, "16.1", "How the following basic radicals are indicated and confirmed in salt analysis: (i) Cu²⁺ (ii) Al³⁺ (iii) Fe³⁺ (iv) Zn²⁺",
   "(i) Cu²⁺: blue solution; NaOH gives a pale blue precipitate of Cu(OH)₂. Confirm: aqueous NH₃ gives a blue precipitate that dissolves in excess to a deep blue solution of [Cu(NH₃)₄]²⁺; K₄[Fe(CN)₆] gives a chocolate-brown precipitate.\n"
   "(ii) Al³⁺: NaOH gives a white gelatinous precipitate of Al(OH)₃ soluble in excess (NaAlO₂); NH₃ gives a white gelatinous precipitate insoluble in excess. Confirm: lake test - a blue lake forms with litmus/blue colouring on the Al(OH)₃ precipitate.\n"
   "(iii) Fe³⁺: yellow-brown solution; NaOH or NH₃ gives a reddish (orange) brown precipitate of Fe(OH)₃: Fe³⁺ + 3OH⁻ → Fe(OH)₃. Confirm: K₄[Fe(CN)₆] gives a Prussian blue colour; KSCN gives a blood-red colour.\n"
   "(iv) Zn²⁺: NaOH gives a white precipitate of Zn(OH)₂ soluble in excess (Na₂ZnO₂); NH₃ gives a white precipitate soluble in excess ([Zn(NH₃)₄]²⁺). Confirm: K₄[Fe(CN)₆] gives a white (bluish-white) precipitate; H₂S in alkaline solution gives white ZnS."),
]

globals().update(split(ITEMS))
