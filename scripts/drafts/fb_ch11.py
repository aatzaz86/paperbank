"""Federal Board Chemistry 11 (HSSC-I, NCP 2022-23, 50% MCQ pattern 2026), FBISE Assessment Framework content areas.
Units: 1 Atomic Structure, 2 Chemical Bonding, 3 Stoichiometry, 4 States of Matter, 5 Electrochemistry, 6 Energetics,
7 Chemical Kinetics, 8 Chemical Equilibrium, 9 Acids, Bases and Salts (B Physical); 10 Periodic Table and Periodicity,
11 Halogens, Nitrogen and Sulphur (C Inorganic); 12 Environmental Chemistry (D); 13 Hydrocarbons, 14 Halogenoalkanes and
Hydroxy Compounds, 15 Carbonyl and Nitrogen Compounds (E Organic); 16 Energy Resources (F).
MCQ / MCQS (situation-based): (slo, diff, q, [correct, w, w, w], why); SRQ / ERQ: (slo, diff, q, ans)."""

U = {}

U[1] = dict(MCQ=[
("B-01", "easy", "The number of neutrons in ²³Na (Z = 11) is:", ["12", "11", "23", "34"], "23 − 11."),
("B-03", "easy", "The maximum number of electrons in the 3rd shell is:", ["18", "8", "32", "6"], "2n²."),
("B-05", "medium", "The electronic configuration of Cr (Z = 24) is:", ["[Ar] 3d⁵ 4s¹", "[Ar] 3d⁴ 4s²", "[Ar] 3d⁶", "[Ar] 4s² 4p⁴"], "Half-filled stability."),
("B-04", "easy", "An s-orbital has the shape of a:", ["Sphere", "Dumb-bell", "Double dumb-bell", "Ring"], "Spherical."),
("B-06", "medium", "Isotopes of an element differ in the number of:", ["Neutrons", "Protons", "Electrons", "Orbitals"], "Same Z."),
("B-07", "medium", "The first ionisation energy generally increases across a period because:", ["Nuclear charge increases with little extra shielding", "Atomic radius increases", "Shielding increases greatly", "Electrons are added to new shells"], "Effective nuclear charge."),
("B-04", "medium", "Hund's rule states that electrons:", ["Occupy degenerate orbitals singly before pairing", "Fill higher energy orbitals first", "Must have the same spin in one orbital", "Never pair"], "Maximum multiplicity."),
], SRQ=[
("B-05", "medium", "Write the electronic configurations of Fe (Z = 26), Fe²⁺ and Cu (Z = 29). Explain the anomaly in Cu.", "Fe [Ar]3d⁶4s²; Fe²⁺ [Ar]3d⁶; Cu [Ar]3d¹⁰4s¹ (not 3d⁹4s²) because a completely filled d-subshell is more stable."),
("B-07", "medium", "Why is the first ionisation energy of oxygen lower than that of nitrogen?", "N (2p³) has a stable half-filled p-subshell; in O (2p⁴) one 2p orbital has a pair of electrons whose mutual repulsion makes one easier to remove."),
("B-06", "medium", "Calculate the relative atomic mass of chlorine from ³⁵Cl (75%) and ³⁷Cl (25%).", "Ar = (35 × 75 + 37 × 25)/100 = 35.5."),
], ERQ=[])

U[2] = dict(MCQ=[
("B-35", "easy", "The shape of a methane molecule is:", ["Tetrahedral", "Trigonal planar", "Linear", "Bent"], "Four bond pairs."),
("B-37", "medium", "The hybridisation of carbon in ethene is:", ["sp²", "sp³", "sp", "dsp²"], "Three σ bonds."),
("B-42", "easy", "The bond formed by sharing a pair of electrons is:", ["Covalent bond", "Ionic bond", "Metallic bond", "Hydrogen bond"], "Shared pair."),
("B-44", "medium", "Water has a higher boiling point than H₂S mainly because of:", ["Hydrogen bonding", "Higher molar mass", "Ionic bonds", "Metallic bonding"], "Strong intermolecular force."),
("B-40", "medium", "A dative (coordinate) bond is present in:", ["NH₄⁺", "CH₄", "NaCl", "H₂"], "N lone pair to H⁺."),
("B-36", "medium", "The bond angle in water is about:", ["104.5°", "109.5°", "120°", "180°"], "Two lone pairs."),
("B-43", "medium", "Which molecule is polar?", ["HCl", "CO₂", "CH₄", "BF₃"], "Unsymmetrical."),
], MCQS=[
("B-46", "medium", "BF₃, NF₃ and NH₃ all have polar bonds. BF₃ has zero dipole moment because:", ["Its trigonal planar shape makes the bond dipoles cancel", "B-F bonds are non-polar", "B has a lone pair", "It is ionic"], "Symmetry."),
("B-35", "medium", "In NH₃ (from the set BF₃, NF₃, NH₃), the shape and approximate bond angle are:", ["Trigonal pyramidal, 107°", "Trigonal planar, 120°", "Tetrahedral, 109.5°", "Bent, 104.5°"], "One lone pair."),
("B-37", "medium", "The N-H bonds in NH₃ are formed by overlap of:", ["sp³ orbitals of N with 1s orbitals of H", "sp² orbitals of N with 1s of H", "p orbitals of N with p of H", "s orbitals only"], "sp³ hybridised N."),
("B-44", "medium", "NH₃ has a much higher boiling point than NF₃ mainly because of:", ["Hydrogen bonding between NH₃ molecules", "Its higher molar mass", "Ionic bonding", "Its planar shape"], "N-H…N."),
("B-36", "medium", "The bond angle in BF₃ is:", ["120°", "107°", "109.5°", "90°"], "Trigonal planar."),
], SRQ=[
("B-46", "medium", "Explain why CO₂ is non-polar but H₂O is polar, although both have polar bonds.", "CO₂ is linear, so the two C=O dipoles cancel; H₂O is bent (104.5°), so the O-H dipoles do not cancel and give a net dipole."),
("B-44", "medium", "What is hydrogen bonding? Give two effects on the properties of water.", "Attraction between H bonded to N, O or F and a lone pair on another such atom. Effects: high boiling point; ice is less dense than water (open structure); high surface tension."),
("B-40", "easy", "Differentiate between ionic and covalent bonds with one example each.", "Ionic: transfer of electrons, electrostatic attraction (NaCl). Covalent: sharing of electron pairs (Cl₂, CH₄)."),
], ERQ=[
("B-37", "medium", "Using VSEPR theory and hybridisation, explain the shapes and bond angles of CH₄, NH₃ and H₂O.", "All have sp³ central atoms with four electron pairs. CH₄: four bond pairs, tetrahedral, 109.5°. NH₃: three bond pairs + one lone pair, trigonal pyramidal, ~107°. H₂O: two bond pairs + two lone pairs, bent, ~104.5°. Lone pairs repel more than bond pairs, reducing the angle."),
("B-46", "medium", "Explain dipole moment and how molecular shape decides polarity. Compare BF₃ and NF₃.", "Dipole moment = charge × distance, a vector. Polar bonds give a polar molecule only if dipoles do not cancel. BF₃: trigonal planar, dipoles cancel, μ = 0. NF₃: pyramidal with lone pair, dipoles do not cancel, polar (small μ)."),
])

U[3] = dict(MCQ=[
("B-51", "easy", "The number of molecules in 1 mol of a substance is:", ["6.02 × 10²³", "3.01 × 10²³", "22.4", "1.66 × 10⁻²⁴"], "Avogadro constant."),
("B-52", "easy", "The mass of 0.5 mol of CO₂ (M = 44 g/mol) is:", ["22 g", "44 g", "88 g", "11 g"], "n × M."),
("B-58", "medium", "The volume of 2 mol of a gas at STP is:", ["44.8 dm³", "22.4 dm³", "11.2 dm³", "24 dm³"], "22.4 × 2."),
("B-55", "medium", "The empirical formula of a compound with molecular formula C₆H₁₂O₆ is:", ["CH₂O", "C₂H₄O₂", "C₆H₁₂O₆", "CHO"], "Simplest ratio."),
("B-53", "easy", "Percentage yield is:", ["(actual yield/theoretical yield) × 100", "(theoretical/actual) × 100", "actual − theoretical", "moles × 100"], "Definition."),
], MCQS=[
("B-51", "medium", "8.0 g of NH₄NO₃ (M = 80) reacts with 8.0 g of NaOH (M = 40): NH₄NO₃ + NaOH → NaNO₃ + NH₃ + H₂O. The limiting reagent is:", ["NH₄NO₃", "NaOH", "Both equally", "Water"], "0.1 mol vs 0.2 mol."),
("B-52", "medium", "In the same reaction (0.10 mol NH₄NO₃ limiting), the maximum mass of NaNO₃ (M = 85) formed is:", ["8.5 g", "17 g", "4.25 g", "85 g"], "0.1 × 85."),
("B-58", "medium", "The volume of NH₃ produced at STP from 0.10 mol NH₄NO₃ is:", ["2.24 dm³", "22.4 dm³", "4.48 dm³", "1.12 dm³"], "0.1 × 22.4."),
("B-53", "medium", "If only 6.8 g of NaNO₃ is obtained instead of 8.5 g, the percentage yield is:", ["80%", "68%", "85%", "125%"], "6.8/8.5 × 100."),
("B-51", "medium", "In the NH₄NO₃ + NaOH reaction with 0.20 mol NaOH and 0.10 mol NH₄NO₃, the amount of NaOH left over is:", ["0.10 mol", "0.20 mol", "0 mol", "0.05 mol"], "1:1 ratio."),
], SRQ=[
("B-58", "medium", "2.4 g of Mg reacts with 0.10 mol HCl: Mg + 2HCl → MgCl₂ + H₂. Identify the limiting reagent and find the maximum volume of H₂ at room conditions (24 dm³/mol).", "Mg = 2.4/24 = 0.10 mol needs 0.20 mol HCl; only 0.10 mol HCl, so HCl is limiting (Mg in excess). H₂ = 0.05 mol × 24 = 1.2 dm³."),
("B-55", "medium", "A compound contains 40% C, 6.7% H and 53.3% O by mass. Find its empirical formula.", "C 40/12 = 3.33, H 6.7/1 = 6.7, O 53.3/16 = 3.33; ratio 1 : 2 : 1 ⇒ CH₂O."),
("B-52", "easy", "How many molecules are present in 9 g of water?", "n = 9/18 = 0.5 mol; molecules = 0.5 × 6.02 × 10²³ = 3.01 × 10²³."),
], ERQ=[])

U[4] = dict(MCQ=[
("B-60", "easy", "According to Boyle's law, at constant temperature the volume of a gas is:", ["Inversely proportional to pressure", "Directly proportional to pressure", "Independent of pressure", "Proportional to temperature only"], "PV = k."),
("B-62", "medium", "Real gases deviate most from ideal behaviour at:", ["High pressure and low temperature", "Low pressure and high temperature", "Room conditions only", "Zero pressure"], "Molecules close and slow."),
("B-64", "easy", "The value of the gas constant R is:", ["8.314 J K⁻¹ mol⁻¹", "6.02 × 10²³", "0.082 J", "22.4 J"], "SI value."),
("B-66", "medium", "Diamond is hard because it has a:", ["Giant covalent structure", "Metallic structure", "Molecular structure with weak forces", "Ionic lattice"], "Strong network."),
("B-65", "medium", "The boiling point of a liquid is the temperature at which its vapour pressure equals the:", ["External pressure", "Critical pressure", "Room temperature", "Melting point"], "Definition."),
], SRQ=[
("B-64", "medium", "Find the volume of 0.5 mol of an ideal gas at 300 K and 100 kPa.", "V = nRT/P = 0.5 × 8.314 × 300/100 000 ≈ 0.0125 m³ = 12.5 dm³."),
("B-62", "medium", "State two postulates of the kinetic theory that fail for real gases, and give the conditions under which gases behave ideally.", "Molecules have negligible volume; there are no intermolecular forces. Real gases approach ideal behaviour at low pressure and high temperature."),
("B-66", "easy", "Compare the structures of diamond and graphite and relate them to one property each.", "Diamond: each C bonded to 4 others in a 3-D network, very hard. Graphite: layers of C (3 bonds each) with delocalised electrons, soft/slippery and conducts electricity."),
], ERQ=[])

U[5] = dict(MCQ=[
("B-70", "easy", "Oxidation is:", ["Loss of electrons", "Gain of electrons", "Gain of hydrogen", "Loss of oxygen"], "OIL RIG."),
("B-72", "medium", "The oxidation number of Mn in KMnO₄ is:", ["+7", "+5", "+4", "+2"], "1 + x − 8 = 0."),
("B-74", "medium", "In electrolysis of molten NaCl, sodium is formed at the:", ["Cathode", "Anode", "Salt bridge", "Electrolyte surface"], "Reduction."),
], SRQ=[
("B-72", "medium", "Find the oxidation numbers of Cr in K₂Cr₂O₇ and S in H₂SO₄.", "K₂Cr₂O₇: 2 + 2x − 14 = 0 ⇒ +6. H₂SO₄: 2 + x − 8 = 0 ⇒ +6."),
("B-74", "medium", "What are the products of electrolysis of concentrated aqueous NaCl with inert electrodes?", "Cathode: H₂ (water reduced, NaOH left in solution). Anode: Cl₂. Solution becomes NaOH."),
], ERQ=[])

U[6] = dict(MCQ=[
("B-82", "medium", "The enthalpy change that equals the standard enthalpy of formation of propane is for:", ["3C(s) + 4H₂(g) → C₃H₈(g)", "C₃H₈ + 5O₂ → 3CO₂ + 4H₂O", "3C(g) + 8H(g) → C₃H₈(g)", "C₃H₈ → 3C + 4H₂"], "From elements in standard states."),
("B-80", "easy", "A reaction that releases heat to the surroundings is:", ["Exothermic", "Endothermic", "Isothermal", "Adiabatic"], "ΔH negative."),
("B-84", "medium", "Lattice energy is greater for ions that are:", ["Small and highly charged", "Large and singly charged", "Neutral", "Covalent"], "Stronger attraction."),
("B-86", "medium", "Hess's law is based on the law of conservation of:", ["Energy", "Mass", "Charge", "Momentum"], "Path independence."),
("B-82", "medium", "First electron affinity of chlorine is:", ["Negative (energy released)", "Positive (energy absorbed)", "Zero", "Equal to ionisation energy"], "Exothermic."),
], SRQ=[
("B-82", "medium", "Define first electron affinity and lattice energy. Why is the electron affinity of Cl more negative than that of F?", "First EA: energy change when 1 mol of gaseous atoms each gain one electron. Lattice energy: energy released when 1 mol of ionic solid forms from its gaseous ions. F is very small, so the added electron faces strong repulsion from the crowded 2p electrons; Cl's larger 3p subshell accommodates it more easily."),
("B-86", "medium", "Using Hess's law, find ΔH for C(s) + ½O₂(g) → CO(g) given ΔH(C → CO₂) = −394 kJ/mol and ΔH(CO + ½O₂ → CO₂) = −283 kJ/mol.", "ΔH = −394 − (−283) = −111 kJ/mol."),
("B-80", "easy", "Differentiate exothermic and endothermic reactions with an example each.", "Exothermic: releases heat, ΔH negative (combustion of methane). Endothermic: absorbs heat, ΔH positive (decomposition of CaCO₃, photosynthesis)."),
], ERQ=[
("B-85", "hard", "Draw and explain a Born-Haber cycle for KF. Explain how ionic size affects lattice energy.", "Steps: atomisation of K (ΔHat), ionisation of K, atomisation of ½F₂, electron affinity of F, then lattice formation; ΔHf = sum of all steps, so lattice energy = ΔHf − (other steps). Smaller ions (e.g. LiF vs KF) come closer together, giving stronger attraction and more exothermic lattice energy; higher charges increase it further."),
("B-86", "medium", "State Hess's law. Calculate ΔHf of CH₄ from: ΔHc(C) = −394, ΔHc(H₂) = −286, ΔHc(CH₄) = −890 kJ/mol.", "The total enthalpy change is independent of the route. ΔHf(CH₄) = ΔHc(C) + 2ΔHc(H₂) − ΔHc(CH₄) = −394 − 572 + 890 = −76 kJ/mol."),
])

U[7] = dict(MCQ=[
("B-108", "medium", "Increasing temperature increases the rate of reaction mainly because:", ["More molecules have energy ≥ activation energy", "Activation energy increases", "Collisions become less frequent", "Concentration decreases"], "Boltzmann distribution."),
("B-109", "easy", "A catalyst increases the rate by:", ["Providing a route with lower activation energy", "Increasing the temperature", "Changing ΔH", "Being used up"], "Alternative path."),
("B-105", "easy", "The unit of rate of reaction is:", ["mol dm⁻³ s⁻¹", "mol dm⁻³", "s⁻¹ only", "J mol⁻¹"], "Concentration per time."),
], SRQ=[
("B-108", "medium", "Sketch the Boltzmann distribution curve and explain the effect of raising temperature. How does a catalyst increase the rate?", "Curve: number of molecules vs energy, Ea marked. At higher T the curve flattens and shifts right, so more molecules exceed Ea. A catalyst lowers Ea, so a larger fraction of molecules have enough energy."),
("B-106", "easy", "State three factors that affect the rate of a reaction.", "Concentration (or pressure), temperature, surface area, catalyst, nature of reactants, light."),
], ERQ=[])

U[8] = dict(MCQ=[
("B-117", "easy", "In a dynamic equilibrium:", ["Forward and backward rates are equal", "All reactions stop", "Only products are present", "Concentrations keep changing"], "Equal rates."),
("B-122", "medium", "The value of Kc changes only with:", ["Temperature", "Pressure", "Concentration", "Catalyst"], "Le Chatelier."),
("B-125", "medium", "For an exothermic reaction at equilibrium, increasing temperature:", ["Shifts equilibrium to the left", "Shifts it to the right", "Has no effect", "Increases Kc"], "Favours endothermic."),
], MCQS=[
("B-126", "medium", "In the Haber process, N₂ + 3H₂ ⇌ 2NH₃, ΔH = −92 kJ/mol. To increase the yield of ammonia the pressure should be:", ["Increased", "Decreased", "Kept at zero", "It has no effect"], "Fewer gas moles on the right."),
("B-125", "medium", "In the Haber process, lowering the temperature:", ["Increases the yield but slows the rate", "Decreases the yield", "Has no effect on yield", "Speeds up the reaction"], "Exothermic forward."),
("B-122", "medium", "For the Haber equilibrium, Kc depends on:", ["Temperature only", "Pressure", "Concentration of N₂", "The iron catalyst"], "K changes with T."),
("B-126", "medium", "The iron catalyst in the Haber process:", ["Helps equilibrium be reached faster without changing the yield", "Increases the yield", "Shifts equilibrium to the right", "Changes ΔH"], "Speeds both ways."),
("B-126", "medium", "Removing ammonia as it forms in the Haber process:", ["Shifts equilibrium to the right", "Shifts equilibrium to the left", "Stops the reaction", "Changes Kc"], "Le Chatelier."),
], SRQ=[
("B-118", "easy", "What is dynamic equilibrium? Why is no change observed at equilibrium?", "A state in a closed system where forward and backward reactions continue at equal rates; concentrations stay constant, so no macroscopic change is seen."),
("B-124", "medium", "Write Kc for 2SO₂ + O₂ ⇌ 2SO₃ and give its units.", "Kc = [SO₃]²/([SO₂]²[O₂]); units dm³ mol⁻¹."),
], ERQ=[
("B-127", "medium", "State Le Chatelier's principle and apply it to choose conditions for the Haber process and the Contact process.", "If a condition is changed, the equilibrium shifts to oppose it. Haber (N₂ + 3H₂ ⇌ 2NH₃, exothermic): high pressure (~200 atm) favours fewer moles; moderate temperature (~450 °C) balances yield and rate; Fe catalyst; NH₃ removed. Contact (2SO₂ + O₂ ⇌ 2SO₃, exothermic): ~450 °C, slightly above 1 atm (high conversion already), V₂O₅ catalyst, excess air."),
("B-124", "medium", "For H₂ + I₂ ⇌ 2HI, 1.0 mol H₂ and 1.0 mol I₂ are heated in a 1 dm³ flask; at equilibrium 1.6 mol HI is present. Calculate Kc and predict the effect of pressure.", "Equilibrium: H₂ 0.2, I₂ 0.2, HI 1.6 mol dm⁻³. Kc = 1.6²/(0.2 × 0.2) = 64. Equal moles of gas on both sides, so pressure has no effect on the position."),
])

U[9] = dict(MCQ=[
("B-131", "easy", "The conjugate base of CH₃COOH is:", ["CH₃COO⁻", "CH₃COOH₂⁺", "OH⁻", "H₃O⁺"], "Loses H⁺."),
("B-134", "medium", "The pH of 0.001 mol dm⁻³ HCl is:", ["3", "1", "11", "0.001"], "−log 10⁻³."),
("B-135", "medium", "A Lewis base is a(n):", ["Electron pair donor", "Electron pair acceptor", "Proton donor", "Hydroxide donor"], "Definition."),
("B-140", "medium", "The solubility of AgCl decreases in NaCl solution because of the:", ["Common ion effect", "Buffer action", "Hydrolysis", "Catalysis"], "Extra Cl⁻."),
("B-129", "medium", "An aqueous solution of NH₄Cl is:", ["Acidic", "Basic", "Neutral", "Amphoteric"], "NH₄⁺ hydrolysis."),
], MCQS=[
("B-131", "medium", "Solutions of HCl, NH₄Cl and CH₃COOH are tested. The conjugate base of acetic acid is:", ["Acetate ion, CH₃COO⁻", "H₃O⁺", "Cl⁻", "NH₄⁺"], "CH₃COOH → H⁺ + CH₃COO⁻."),
("B-134", "medium", "The HCl solution in this test is 0.001 mol dm⁻³. Its pH is:", ["3", "1", "2", "11"], "Strong acid."),
("B-129", "medium", "The NH₄Cl solution is found to be acidic because:", ["NH₄⁺ ions react with water to release H₃O⁺", "Cl⁻ ions release H⁺", "It contains HCl gas", "NH₄Cl is a strong base"], "Salt hydrolysis."),
("B-135", "medium", "When NH₃ accepts H⁺ to form NH₄⁺, NH₃ acts as a:", ["Lewis base (lone-pair donor)", "Lewis acid", "Bronsted acid", "Oxidising agent"], "Donates lone pair."),
("B-133", "medium", "CH₃COOH at the same concentration as HCl has a higher pH because it is a:", ["Weak acid, only partly ionised", "Strong acid", "Base", "Salt"], "Partial ionisation."),
], SRQ=[
("B-129", "medium", "Predict whether solutions of NH₄Cl, Na₂CO₃ and NaCl are acidic, basic or neutral. Explain with equations.", "NH₄Cl acidic: NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺. Na₂CO₃ basic: CO₃²⁻ + H₂O ⇌ HCO₃⁻ + OH⁻. NaCl neutral: neither ion hydrolyses."),
("B-134", "medium", "Calculate the pH of (a) 0.01 mol dm⁻³ HCl (b) 0.001 mol dm⁻³ NaOH.", "(a) pH = 2. (b) pOH = 3, pH = 11."),
("B-130", "easy", "Define Bronsted-Lowry acids and bases with one example of a conjugate pair.", "Acid: proton donor; base: proton acceptor. HCl + H₂O → H₃O⁺ + Cl⁻: HCl/Cl⁻ and H₃O⁺/H₂O are conjugate pairs."),
], ERQ=[
("B-140", "hard", "Ksp of Ag₂CrO₄ is 1.1 × 10⁻¹² mol³ dm⁻⁹. (a) Write the Ksp expression. (b) Calculate its solubility in water. (c) Calculate its solubility in 0.10 mol dm⁻³ AgNO₃ and explain the difference.", "(a) Ksp = [Ag⁺]²[CrO₄²⁻]. (b) (2s)²s = 4s³ = 1.1 × 10⁻¹² ⇒ s ≈ 6.5 × 10⁻⁵ mol dm⁻³. (c) [Ag⁺] ≈ 0.10: 0.01s = 1.1 × 10⁻¹² ⇒ s = 1.1 × 10⁻¹⁰ mol dm⁻³; much lower because of the common ion effect (Ag⁺ shifts equilibrium to the solid)."),
("B-134", "medium", "Explain the Bronsted-Lowry and Lewis theories of acids and bases with examples. Calculate the pH of 0.05 mol dm⁻³ H₂SO₄ (assume complete ionisation).", "Bronsted: proton donor/acceptor (HCl, NH₃). Lewis: electron-pair acceptor/donor (BF₃, NH₃), wider as it needs no proton. [H⁺] = 0.10 ⇒ pH = 1."),
])

U[10] = dict(MCQ=[
("C-02", "easy", "Elements of the same group have the same:", ["Number of valence electrons", "Number of shells", "Atomic mass", "Number of neutrons"], "Group property."),
("C-05", "medium", "Silicon is classified as a:", ["Metalloid", "Metal", "Non-metal gas", "Noble gas"], "Intermediate properties."),
("C-18", "medium", "Atomic radius decreases across a period because:", ["Nuclear charge increases", "Shells increase", "Shielding increases sharply", "Mass increases"], "Stronger pull."),
], MCQS=[
("C-02", "medium", "An element has the configuration 1s² 2s² 2p⁶ 3s² 3p³. It belongs to the:", ["p-block", "s-block", "d-block", "f-block"], "Last electron in p."),
("C-03", "medium", "The element with configuration [Ar] 4s¹ is in period:", ["4", "3", "1", "2"], "Outer shell n = 4."),
("C-05", "medium", "Of B, Al, Si and P, the metalloids shown on a periodic table diagram are:", ["B and Si", "Al and P", "Al only", "P only"], "Staircase line."),
("C-18", "medium", "Of Na, Mg, Cl and Ar in period 3, the highest first ionisation energy belongs to:", ["Ar", "Na", "Mg", "Cl"], "Noble gas."),
("C-03", "medium", "An element with configuration 1s² 2s² 2p⁶ 3s¹ is in:", ["Group 1, period 3, s-block", "Group 3, period 1, p-block", "Group 1, period 1, s-block", "Group 2, period 3, s-block"], "One 3s electron."),
], SRQ=[
("C-04", "medium", "An element has the configuration 1s² 2s² 2p⁶ 3s¹. Give its group, period and block, and two of its chemical properties.", "Group 1, period 3, s-block (sodium). Reacts vigorously with water giving NaOH and H₂; forms an ionic oxide/chloride; strong reducing agent."),
("C-18", "medium", "Explain the trend in atomic radius and electronegativity across period 3.", "Radius decreases and electronegativity increases because nuclear charge increases while shielding stays almost the same, pulling electrons closer."),
], ERQ=[])

U[11] = dict(MCQ=[
("C-25", "medium", "The reducing power of halide ions increases in the order:", ["F⁻ < Cl⁻ < Br⁻ < I⁻", "I⁻ < Br⁻ < Cl⁻ < F⁻", "Cl⁻ < F⁻ < I⁻ < Br⁻", "All equal"], "Larger ions lose electrons easily."),
("C-26", "medium", "AgBr precipitate is soluble in:", ["Concentrated ammonia", "Dilute ammonia only", "Water", "Dilute nitric acid"], "Distinguishes from AgI."),
("C-30", "easy", "Nitrogen gas is unreactive because of its:", ["Strong triple bond", "Small size only", "Ionic nature", "Low mass"], "N≡N."),
("C-33", "medium", "SO₂ in the air mainly comes from:", ["Burning fossil fuels containing sulphur", "Photosynthesis", "Volcanic water only", "Nitrogen fixation"], "Combustion."),
], SRQ=[
("C-25", "medium", "Explain the trend in reducing power of halide ions down Group 17. How are silver halides and aqueous ammonia used to distinguish Br⁻ and I⁻?", "Reducing power increases down the group as ions get larger and lose electrons more easily (I⁻ strongest). AgBr (cream) dissolves in concentrated NH₃; AgI (yellow) does not dissolve even in concentrated NH₃."),
("C-31", "medium", "Why is ammonia basic? Write its reaction with HCl.", "N has a lone pair that accepts H⁺: NH₃ + HCl → NH₄Cl (white fumes)."),
], ERQ=[])

U[12] = dict(MCQ=[
("D-06", "medium", "Photochemical smog requires:", ["Sunlight, nitrogen oxides and hydrocarbons", "Only SO₂", "Rain and CO₂", "Low temperature only"], "Light-driven."),
("D-02", "easy", "The main gas responsible for acid rain is:", ["SO₂", "CO₂", "O₂", "N₂"], "Forms H₂SO₄."),
("D-04", "medium", "Ozone in the stratosphere is depleted mainly by:", ["Chlorofluorocarbons", "Nitrogen gas", "Water vapour", "Argon"], "Cl radicals."),
], SRQ=[
("D-06", "medium", "Explain how photochemical smog forms. Give its effects on living organisms.", "Sunlight splits NO₂ into NO and O; O + O₂ → O₃; ozone, NOₓ and hydrocarbons form PAN and other irritants. Effects: eye irritation, breathing problems, damage to plants and crops."),
("D-03", "easy", "Give three methods to reduce air pollution from vehicles.", "Catalytic converters; cleaner fuels (low-sulphur, CNG); public transport; regular engine tuning; electric vehicles."),
], ERQ=[])

U[13] = dict(MCQ=[
("E-18", "medium", "In the free-radical chlorination of methane, a propagation step is:", ["Cl• + CH₄ → HCl + CH₃•", "Cl₂ → 2Cl•", "CH₃• + Cl• → CH₃Cl", "2CH₃• → C₂H₆"], "Radical in, radical out."),
("E-05", "easy", "The IUPAC name of CH₃CH₂CH₃ is:", ["Propane", "Ethane", "Butane", "Propene"], "Three carbons."),
("E-29", "medium", "Addition of HBr to propene gives mainly 2-bromopropane according to:", ["Markovnikov's rule", "Hund's rule", "Hess's law", "Boyle's law"], "Secondary carbocation."),
("E-20", "easy", "Alkenes decolourise bromine water because they undergo:", ["Addition", "Substitution", "Elimination", "Hydrolysis"], "C=C."),
], SRQ=[
("E-29", "medium", "Explain the addition of HBr to propene. Why is the secondary carbocation more stable, and what is the major product?", "H⁺ adds to C1 giving the secondary carbocation CH₃C⁺HCH₃, stabilised by two electron-donating alkyl groups (more stable than primary). Br⁻ attacks it: major product 2-bromopropane (Markovnikov's rule)."),
("E-05", "medium", "Give IUPAC names: (a) CH₃CH(CH₃)CH₃ (b) CH₂=CHCH₂CH₃ (c) CH₃C≡CH (d) CH₃CH₂CH(CH₃)CH₂CH₃.", "(a) 2-methylpropane (b) but-1-ene (c) propyne (d) 3-methylpentane."),
("E-18", "medium", "Write the three stages of the free-radical chlorination of methane.", "Initiation: Cl₂ → 2Cl• (UV light). Propagation: Cl• + CH₄ → HCl + CH₃•; CH₃• + Cl₂ → CH₃Cl + Cl•. Termination: two radicals combine, e.g. CH₃• + Cl• → CH₃Cl."),
("E-34", "medium", "Give reagents and conditions to convert an alkene to a diol, and for acid- and alkali-catalysed hydrolysis of an ester.", "Alkene → diol: cold dilute acidified (or alkaline) KMnO₄. Ester hydrolysis: heat under reflux with dilute H₂SO₄ (reversible) or with NaOH(aq) (complete, gives carboxylate salt + alcohol)."),
], ERQ=[])

U[14] = dict(MCQ=[
("E-30", "easy", "In a secondary halogenoalkane, the carbon bearing the halogen is attached to:", ["Two other carbon atoms", "One carbon atom", "Three carbon atoms", "No carbon atoms"], "Definition."),
("E-41", "medium", "Tertiary alcohols are not oxidised by acidified dichromate because:", ["The C-OH carbon has no hydrogen atom", "They are too acidic", "They have no oxygen", "They are gases"], "No α-H."),
("E-42", "medium", "A positive iodoform test indicates the presence of:", ["CH₃CH(OH)– group", "Tertiary alcohol", "Phenol only", "Carboxylic acid"], "Methyl carbinol."),
], MCQS=[
("E-40", "medium", "Propane-1,2-diol, CH₂(OH)CH(OH)CH₃, contains:", ["One primary and one secondary OH group", "Two primary OH groups", "Two tertiary OH groups", "One tertiary OH group"], "C1 primary, C2 secondary."),
("E-41", "medium", "Sample B turns acidified dichromate from orange to green. Sample B CANNOT be:", ["2-methylpropan-2-ol", "Ethanol", "Propan-2-ol", "Butan-1-ol"], "Tertiary alcohol not oxidised."),
("E-42", "medium", "The structural feature giving a positive iodoform test in an alcohol is:", ["CH₃CH(OH)– group", "–CH₂OH at the end of a long chain", "A tertiary carbon", "A benzene ring"], "Triiodomethane test."),
("E-41", "medium", "An alcohol C₄H₁₀O turns dichromate green and gives a positive iodoform test. It is:", ["Butan-2-ol", "Butan-1-ol", "2-methylpropan-2-ol", "2-methylpropan-1-ol"], "Secondary with CH₃CH(OH)."),
("E-41", "medium", "A primary alcohol heated with acidified dichromate under reflux gives a:", ["Carboxylic acid", "Ketone", "Alkene only", "No reaction"], "Full oxidation."),
], SRQ=[
("E-30", "easy", "Define halogenoalkanes and classify them as primary, secondary and tertiary with an example each.", "Alkanes in which H is replaced by a halogen. Primary: CH₃CH₂Cl; secondary: (CH₃)₂CHBr; tertiary: (CH₃)₃CCl, depending on how many carbons are attached to the C-X carbon."),
("E-41", "medium", "How can acidified potassium dichromate distinguish primary, secondary and tertiary alcohols?", "Primary and secondary are oxidised (orange → green): primary to aldehyde/acid, secondary to ketone; tertiary give no change. Test the product with Tollens' to tell aldehyde from ketone."),
], ERQ=[])

U[15] = dict(MCQ=[
("E-50", "medium", "Hydrolysis of a nitrile (RCN) with dilute acid gives a:", ["Carboxylic acid", "Primary amine", "Alcohol", "Alkene"], "RCN → RCOOH."),
("E-56", "medium", "Nitrobenzene is reduced to phenylamine using:", ["Sn and concentrated HCl", "NaOH", "KMnO₄", "Cl₂ in light"], "Reduction."),
("E-48", "easy", "Aldehydes give a silver mirror with:", ["Tollens' reagent", "Bromine water", "Litmus", "Iodine"], "Oxidised to acid."),
], SRQ=[
("E-56", "medium", "How are amines prepared by reducing nitro compounds? Give the reagents, conditions and equation for nitrobenzene.", "Heat with tin and concentrated HCl under reflux, then add NaOH: C₆H₅NO₂ + 6[H] → C₆H₅NH₂ + 2H₂O (phenylamine)."),
("E-50", "medium", "Show how ethanoic acid can be obtained from (a) ethanenitrile (b) ethyl ethanoate.", "(a) Reflux CH₃CN with dilute HCl: CH₃CN + 2H₂O + HCl → CH₃COOH + NH₄Cl. (b) Reflux CH₃COOC₂H₅ with dilute acid: → CH₃COOH + C₂H₅OH."),
], ERQ=[])

U[16] = dict(MCQ=[
("F-01", "easy", "Fractional distillation of crude oil separates components by their:", ["Boiling points", "Colours", "Densities only", "Melting points"], "Fractions."),
("F-03", "medium", "Cracking of large hydrocarbons produces:", ["Smaller alkanes and alkenes", "Only methane", "Crude oil", "Coal"], "Thermal/catalytic."),
("F-05", "easy", "A renewable source of energy is:", ["Solar energy", "Coal", "Natural gas", "Petroleum"], "Never runs out."),
], SRQ=[
("F-03", "medium", "What is cracking? Why is it important in petroleum industry?", "Breaking large hydrocarbon molecules into smaller ones by heat/catalyst; produces more petrol (high demand) and alkenes for plastics."),
("F-05", "easy", "Give two advantages and one disadvantage of nuclear energy.", "Advantages: large energy from little fuel; no CO₂ while generating. Disadvantage: radioactive waste and risk of accidents."),
], ERQ=[])
