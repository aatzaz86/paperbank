"""Federal Board Chemistry 12 (HSSC-II, NCP 2022-23), FBISE Assessment Framework content areas.
Units: 1 Electrochemistry, 2 Chemical Equilibrium, 3 Acid-Base Chemistry (B Physical); 4 Group 2, 5 Transition Elements (C Inorganic);
6 Stereoisomerism, 7 Hydrocarbons (Arenes), 8 Halogenoalkanes, 9 Hydroxy Compounds, 10 Carbonyl Compounds and Carboxylic Acids,
11 Nitrogen Compounds, 12 Polymers, 13 Biochemistry (E Organic); 14 Analytical Techniques, 15 Chemistry in Materials, Medicine,
Agriculture and Industry (F Empirical data).
MCQ: (slo, diff, q, [correct, w, w, w], why); SRQ / ERQ: (slo, diff, q, ans). Questions are original, written to the FBISE SLOs."""

U = {}

U[1] = dict(MCQ=[
("B-03", "medium", "Which metal can displace zinc from aqueous zinc sulphate?", ["Magnesium", "Copper", "Silver", "Gold"], "Mg is above Zn in the electrochemical series."),
("B-02", "medium", "The oxidation number of nitrogen in HNO₃ is:", ["+5", "+3", "−3", "+4"], "1 + x − 6 = 0."),
("B-08", "easy", "In an electrochemical cell, oxidation occurs at the:", ["Anode", "Cathode", "Salt bridge", "Voltmeter"], "Definition."),
("B-10", "medium", "The standard electrode potential of the standard hydrogen electrode is taken as:", ["0.00 V", "1.00 V", "−0.76 V", "+0.34 V"], "Reference electrode."),
("B-15", "medium", "One faraday of charge is approximately:", ["96 500 C mol⁻¹", "6.02 × 10²³ C", "1.6 × 10⁻¹⁹ C", "8.31 C"], "F = Le."),
("B-12", "medium", "A cell reaction is feasible when E°cell is:", ["Positive", "Negative", "Zero", "Equal to the anode potential"], "ΔG° = −nFE°."),
], SRQ=[
("B-11", "medium", "Calculate E°cell for a Daniell cell. E°(Cu²⁺/Cu) = +0.34 V, E°(Zn²⁺/Zn) = −0.76 V. Write the cell reaction.", "E°cell = E°(cathode) − E°(anode) = 0.34 − (−0.76) = +1.10 V; Zn + Cu²⁺ → Zn²⁺ + Cu."),
("B-02", "medium", "Balance by the oxidation number method: Zn + HNO₃ → Zn(NO₃)₂ + N₂O + H₂O.", "Zn: 0 → +2 (+2 each); N: +5 → +1 (−4 each, 2 N in N₂O = −8). 4Zn + 10HNO₃ → 4Zn(NO₃)₂ + N₂O + 5H₂O."),
("B-17", "medium", "Predict the products at the anode and cathode in the electrolysis of aqueous CuSO₄ with inert electrodes.", "Cathode: Cu²⁺ + 2e⁻ → Cu (copper deposited). Anode: 2H₂O → O₂ + 4H⁺ + 4e⁻ (oxygen evolved); solution becomes acidic and loses its blue colour."),
("B-16", "medium", "Find the mass of copper deposited when 2.0 A is passed through CuSO₄ solution for 30 minutes (Cu = 63.5, F = 96 500 C mol⁻¹).", "Q = It = 2.0 × 1800 = 3600 C; mol e⁻ = 3600/96 500 = 0.0373; mol Cu = 0.0187; mass = 0.0187 × 63.5 ≈ 1.18 g."),
("B-14", "hard", "Use the Nernst equation to find the electrode potential of Cu²⁺/Cu when [Cu²⁺] = 0.010 mol dm⁻³ (E° = +0.34 V, 298 K).", "E = E° + (0.059/2) log[Cu²⁺] = 0.34 + 0.0295 × (−2) = 0.28 V."),
("B-12", "medium", "Explain how E° values are used to predict whether a redox reaction is feasible.", "Write both half-equations; the half-cell with the more positive E° is reduced, the other oxidised; if E°cell = E°(red) − E°(ox) is positive the reaction is feasible (though it may be slow)."),
], ERQ=[
("B-13", "medium", "Using E° values Fe³⁺/Fe²⁺ = +0.77 V, Cl₂/Cl⁻ = +1.36 V, I₂/I⁻ = +0.54 V and Cr³⁺/Cr²⁺ = −0.41 V, predict whether a reaction occurs between (i) Fe³⁺ and Cl⁻ (ii) Fe³⁺ and I⁻ (iii) Cr²⁺ and I₂. Give equations and E°cell where feasible.", "(i) E°cell = 0.77 − 1.36 = −0.59 V: no reaction. (ii) 2Fe³⁺ + 2I⁻ → 2Fe²⁺ + I₂, E°cell = 0.77 − 0.54 = +0.23 V: feasible. (iii) 2Cr²⁺ + I₂ → 2Cr³⁺ + 2I⁻, E°cell = 0.54 − (−0.41) = +0.95 V: feasible."),
("B-09", "medium", "(a) Describe the standard hydrogen electrode with a labelled diagram. (b) How is the standard electrode potential of Zn²⁺/Zn measured with it?", "(a) Platinised Pt electrode in 1.0 mol dm⁻³ H⁺, H₂ at 1 atm (100 kPa), 298 K; E° = 0.00 V. (b) Connect Zn in 1.0 mol dm⁻³ Zn²⁺ to SHE via salt bridge and high-resistance voltmeter; reading −0.76 V, zinc is the negative electrode."),
])

U[2] = dict(MCQ=[
("B-24", "medium", "For H₂(g) + I₂(g) ⇌ 2HI(g), increasing the pressure:", ["Does not change the position of equilibrium", "Shifts it to the right", "Shifts it to the left", "Increases Kc"], "Equal gas moles."),
("B-23", "medium", "The equilibrium constant Kc changes only with:", ["Temperature", "Pressure", "Concentration", "A catalyst"], "Le Chatelier."),
("B-27", "medium", "The partition coefficient of a solute between two immiscible solvents depends on:", ["Temperature and the nature of the solvents", "Volume of the solvents only", "Mass of the solute only", "Shape of the separating funnel"], "Kpc constant at fixed T."),
("B-26", "medium", "A catalyst affects an equilibrium by:", ["Helping it to be reached faster", "Increasing the yield", "Changing Kc", "Shifting it to the right"], "Speeds both directions."),
("B-25", "medium", "The solubility product of a sparingly soluble salt MX is written as:", ["Ksp = [M⁺][X⁻]", "Ksp = [MX]", "Ksp = [M⁺] + [X⁻]", "Ksp = [M⁺]/[X⁻]"], "Definition."),
], SRQ=[
("B-27", "medium", "1.00 g of solute is dissolved in 100 cm³ water. Shaking with 50 cm³ ether extracts 0.80 g into ether. Calculate the partition coefficient (ether/water).", "Ether: 0.80/50 = 0.016 g cm⁻³; water: 0.20/100 = 0.0020 g cm⁻³; Kpc = 0.016/0.0020 = 8."),
("B-22", "medium", "At equilibrium, [H₂] = 0.10, [I₂] = 0.10 and [HI] = 0.70 mol dm⁻³. Find Kc for H₂ + I₂ ⇌ 2HI.", "Kc = [HI]²/([H₂][I₂]) = 0.49/0.010 = 49 (no units)."),
("B-25", "medium", "Ksp of AgCl is 1.8 × 10⁻¹⁰ mol² dm⁻⁶ at 298 K. Calculate its solubility in mol dm⁻³.", "Ksp = s²; s = √(1.8 × 10⁻¹⁰) ≈ 1.34 × 10⁻⁵ mol dm⁻³."),
("B-26", "medium", "Explain the common ion effect with one example.", "Adding a common ion shifts a solubility equilibrium to the left and lowers solubility; e.g. adding NaCl to saturated AgCl precipitates more AgCl (also used to purify NaCl by passing HCl gas)."),
("B-24", "medium", "State Le Chatelier's principle. How does increasing temperature affect N₂ + 3H₂ ⇌ 2NH₃, ΔH = −92 kJ mol⁻¹?", "If a condition of a system at equilibrium is changed, the position shifts to oppose the change. The forward reaction is exothermic, so raising T shifts equilibrium left, lowering the yield of NH₃ and Kc."),
], ERQ=[])

U[3] = dict(MCQ=[
("B-30", "medium", "Which base is strongest? Kb values: W 1.2 × 10⁻⁴, X 3.5 × 10⁻², Y 6.8 × 10⁻⁶, Z 2.1 × 10⁻³", ["X", "W", "Y", "Z"], "Largest Kb."),
("B-31", "easy", "The pH of 0.010 mol dm⁻³ HCl is:", ["2", "1", "12", "0.01"], "−log 0.010."),
("B-32", "medium", "A buffer solution can be made from:", ["Ethanoic acid and sodium ethanoate", "HCl and NaCl", "NaOH and NaCl", "HNO₃ and KNO₃"], "Weak acid and its salt."),
("B-33", "medium", "A suitable indicator for titrating a weak acid with a strong base is:", ["Phenolphthalein", "Methyl orange", "Starch", "Litmus paper only"], "End point pH ≈ 9."),
("B-30", "easy", "According to Brønsted-Lowry theory, an acid is a:", ["Proton donor", "Proton acceptor", "Electron pair donor", "Hydroxide donor"], "Definition."),
], SRQ=[
("B-31", "medium", "Calculate the pH of 0.10 mol dm⁻³ ethanoic acid (Ka = 1.8 × 10⁻⁵ mol dm⁻³).", "[H⁺] = √(Ka c) = √(1.8 × 10⁻⁶) = 1.34 × 10⁻³; pH = 2.87."),
("B-32", "medium", "Calculate the pH of a buffer containing 0.10 mol dm⁻³ ethanoic acid and 0.20 mol dm⁻³ sodium ethanoate (pKa = 4.76).", "pH = pKa + log([salt]/[acid]) = 4.76 + log 2 = 5.06."),
("B-33", "medium", "Sketch the pH curve when 0.100 mol dm⁻³ HCl is added to 20.0 cm³ of 0.200 mol dm⁻³ NH₃. Mark the end point.", "Starts near pH 11; slow fall (buffer region); steep drop around pH 7 to 3 at 40.0 cm³ (n HCl = n NH₃ = 0.004 mol); end point ≈ pH 5; levels near pH 1-2. Methyl orange suitable."),
("B-31", "medium", "Calculate the pH of 0.0010 mol dm⁻³ NaOH at 298 K (Kw = 1.0 × 10⁻¹⁴).", "[OH⁻] = 1.0 × 10⁻³; pOH = 3; pH = 14 − 3 = 11."),
("B-30", "easy", "Identify the conjugate acid-base pairs in NH₃ + H₂O ⇌ NH₄⁺ + OH⁻.", "NH₄⁺/NH₃ and H₂O/OH⁻; NH₃ is a base (accepts H⁺), H₂O acts as an acid."),
], ERQ=[
("B-32", "medium", "(a) Define a buffer solution. (b) Write equations to show how a mixture of ethanoic acid and sodium ethanoate resists the addition of small amounts of acid and alkali. (c) How is the pH of blood controlled?", "(a) A solution that resists change in pH on adding small amounts of acid or alkali. (b) Added H⁺: CH₃COO⁻ + H⁺ → CH₃COOH; added OH⁻: CH₃COOH + OH⁻ → CH₃COO⁻ + H₂O; large reservoirs of both keep the ratio nearly constant. (c) Mainly the H₂CO₃/HCO₃⁻ buffer: H⁺ + HCO₃⁻ ⇌ H₂CO₃ ⇌ CO₂ + H₂O; pH kept at about 7.4, CO₂ removed by lungs."),
("B-33", "hard", "(a) Sketch and explain pH curves for (i) strong acid-strong base (ii) weak acid-strong base titrations. (b) Explain the choice of indicator for each.", "(a) (i) vertical section pH ≈ 3-11, equivalence pH 7; (ii) starts higher (~3), buffer region, vertical section ≈ 7-11, equivalence pH ≈ 9. (b) Indicator must change colour within the vertical section: (i) methyl orange or phenolphthalein; (ii) phenolphthalein only."),
])

U[4] = dict(MCQ=[
("C-08", "easy", "Which Group 2 compound is used as a 'barium meal' to diagnose stomach and intestinal disorders?", ["Barium sulphate", "Magnesium sulphate", "Calcium carbonate", "Strontium nitrate"], "Insoluble, X-ray opaque."),
("C-05", "medium", "Down Group 2, the thermal stability of the carbonates:", ["Increases", "Decreases", "Stays the same", "First increases then decreases"], "Larger cations polarise less."),
("C-06", "medium", "Down Group 2, the solubility of the sulphates:", ["Decreases", "Increases", "Stays the same", "Is zero for all"], "BaSO₄ least soluble."),
("C-02", "medium", "The reaction of strontium with water gives:", ["Sr(OH)₂ and H₂", "SrO and O₂", "SrH₂ only", "No reaction"], "Group 2 metal + water."),
("C-09", "easy", "Slaked lime is:", ["Calcium hydroxide", "Calcium oxide", "Calcium carbonate", "Calcium sulphate"], "Ca(OH)₂."),
], SRQ=[
("C-05", "medium", "Explain the trend in the thermal stability of Group 2 nitrates down the group. Write the equation for one decomposition.", "Stability increases down the group: cation radius increases, charge density and polarising power decrease, so the nitrate ion is distorted less. 2Mg(NO₃)₂ → 2MgO + 4NO₂ + O₂."),
("C-06", "medium", "State and explain the trend in solubility of Group 2 sulphates.", "Solubility decreases down the group: lattice energy falls only slightly (large SO₄²⁻), but hydration energy of the cation falls considerably, so the enthalpy of solution becomes less exothermic."),
("C-09", "medium", "Explain the use of calcium hydroxide in agriculture.", "Slaked lime neutralises acidic soil: Ca(OH)₂ + 2H⁺ → Ca²⁺ + 2H₂O; raises pH so nutrients become available and crops grow better; also supplies calcium."),
("C-02", "medium", "Write equations for (a) strontium with oxygen (b) strontium oxide with dilute HCl (c) calcium with water.", "(a) 2Sr + O₂ → 2SrO; (b) SrO + 2HCl → SrCl₂ + H₂O; (c) Ca + 2H₂O → Ca(OH)₂ + H₂."),
("C-03", "medium", "How does the reactivity of Group 2 elements with water change down the group? Why?", "Increases: atomic radius increases and shielding increases, so ionisation energies fall and the outer electrons are lost more easily (Mg reacts with steam, Ba vigorously with cold water)."),
], ERQ=[
("C-02", "medium", "(a) Write equations for the reactions of strontium with oxygen and of strontium oxide with hydrochloric acid. (b) Explain why the hydroxides become more soluble and more alkaline down Group 2.", "(a) 2Sr + O₂ → 2SrO; SrO + 2HCl → SrCl₂ + H₂O. (b) Down the group hydration energy and lattice energy both fall, but lattice energy falls faster, so solubility increases; more OH⁻ in solution, so pH of saturated solutions increases (Mg(OH)₂ ~ 10, Ba(OH)₂ ~ 13)."),
("C-05", "hard", "(a) Explain, in terms of charge density and polarisation, why thermal stability of Group 2 carbonates increases down the group. (b) Write equations for the decomposition of calcium carbonate and magnesium nitrate.", "(a) Small Mg²⁺ has high charge density, distorts the electron cloud of CO₃²⁻, weakening C-O bonds and making CO₂ easier to release; larger ions polarise less. (b) CaCO₃ → CaO + CO₂; 2Mg(NO₃)₂ → 2MgO + 4NO₂ + O₂."),
])

U[5] = dict(MCQ=[
("C-30", "medium", "How many ions are produced in solution by one formula unit of [Co(NH₃)₆]Cl₃?", ["4", "3", "5", "6"], "[Co(NH₃)₆]³⁺ + 3Cl⁻."),
("C-28", "medium", "A four-coordinate complex of a d⁸ metal ion such as Pt²⁺ is usually:", ["Square planar", "Linear", "Octahedral", "Trigonal"], "cis-platin."),
("C-25", "medium", "Which of these is NOT a bidentate ligand?", ["Thiocyanate ion", "Ethanedioate ion", "1,2-diaminoethane", "Oxalate ion"], "SCN⁻ is monodentate."),
("C-20", "easy", "Transition elements show variable oxidation states because:", ["3d and 4s electrons have similar energies", "They are metals", "They have full d orbitals", "They are radioactive"], "Similar energies."),
("C-35", "medium", "Cu(I) compounds are usually colourless because Cu⁺ has:", ["A full 3d¹⁰ subshell", "An empty 3d subshell", "Unpaired electrons", "A 4s² configuration"], "No d-d transitions."),
("C-22", "medium", "The catalyst used in the Contact process for SO₂ → SO₃ is:", ["V₂O₅", "Fe", "Ni", "Pt only"], "Vanadium(V) oxide."),
("C-38", "medium", "A large stability constant Kstab means the complex is:", ["Very stable", "Very unstable", "Colourless", "Square planar"], "Equilibrium lies to the right."),
], SRQ=[
("C-30", "medium", "Define coordination number. Give the coordination number and shape of [Cu(H₂O)₆]²⁺ and [CuCl₄]²⁻.", "Number of dative bonds formed to the central metal ion. [Cu(H₂O)₆]²⁺: 6, octahedral; [CuCl₄]²⁻: 4, tetrahedral."),
("C-35", "medium", "Explain why transition metal complexes are coloured but Cu(I) and Ag(I) compounds are usually colourless.", "Ligands split the d orbitals into two levels; an electron absorbs visible light to jump to the higher level and the complementary colour is seen. Cu⁺ and Ag⁺ are d¹⁰, so no d-d transition is possible."),
("C-22", "medium", "Explain how V₂O₅ acts as a catalyst in the conversion of SO₂ to SO₃.", "Variable oxidation states: V₂O₅ + SO₂ → V₂O₄ + SO₃ (V +5 → +4); then 2V₂O₄ + O₂ → 2V₂O₅ (regenerated). Overall 2SO₂ + O₂ → 2SO₃."),
("C-32", "medium", "What is ligand exchange? Give one example with a colour change.", "Replacement of one ligand by another; [Cu(H₂O)₆]²⁺ (pale blue) + 4NH₃ → [Cu(NH₃)₄(H₂O)₂]²⁺ (deep blue) + 4H₂O; or with conc. HCl to [CuCl₄]²⁻ (yellow-green)."),
("C-29", "medium", "Draw the cis and trans isomers of [Pt(NH₃)₂Cl₂] and name one use of the cis isomer.", "Square planar: cis has like ligands adjacent, trans opposite; cis-platin is an anticancer drug that binds to DNA."),
("C-18", "easy", "Write the electronic configurations of Fe, Fe²⁺ and Fe³⁺.", "Fe [Ar]3d⁶4s²; Fe²⁺ [Ar]3d⁶; Fe³⁺ [Ar]3d⁵ (4s electrons lost first)."),
], ERQ=[
("C-38", "hard", "(a) Write the expression for the stability constant of [Cd(EDTA)]²⁻ and state its units. (b) At 298 K, Kstab = 2.5 × 10¹⁶ dm³ mol⁻¹, [Cd²⁺] = 2.0 × 10⁻¹⁰ and [EDTA⁴⁻] = 5.0 × 10⁻⁸ mol dm⁻³. Calculate [Cd(EDTA)²⁻].", "(a) Kstab = [Cd(EDTA)²⁻]/([Cd²⁺][EDTA⁴⁻]); units dm³ mol⁻¹. (b) [Cd(EDTA)²⁻] = 2.5 × 10¹⁶ × 2.0 × 10⁻¹⁰ × 5.0 × 10⁻⁸ = 0.25 mol dm⁻³."),
("C-33", "medium", "(a) Explain the splitting of d orbitals in an octahedral complex. (b) Why is [Cu(H₂O)₆]²⁺ blue? (c) How does changing the ligand change the colour?", "(a) Ligand lone pairs repel the d orbitals pointing at them (dx²−y², dz²) more, raising them above the other three; energy gap ΔE. (b) Absorbs red/orange light for a d-d transition and transmits blue. (c) Different ligands give different ΔE, so different wavelength absorbed (NH₃ larger split, deep blue)."),
("C-20", "medium", "Describe four characteristic properties of transition elements with examples.", "Variable oxidation states (Fe²⁺/Fe³⁺, Mn +2 to +7); coloured compounds ([Cu(H₂O)₆]²⁺ blue); catalytic activity (Fe in Haber, V₂O₅ in Contact); complex formation ([Ag(NH₃)₂]⁺); paramagnetism from unpaired electrons."),
])

U[6] = dict(MCQ=[
("E-04", "hard", "The smallest number of carbon atoms in a non-cyclic alkane that has a chiral centre is:", ["7", "5", "8", "10"], "3-methylhexane."),
("E-01", "easy", "Isomers with the same structural formula but different arrangement in space are:", ["Stereoisomers", "Chain isomers", "Position isomers", "Functional group isomers"], "Definition."),
("E-02", "medium", "Cis-trans isomerism in alkenes arises due to:", ["Restricted rotation about the C=C bond", "Free rotation about the C-C bond", "A chiral centre", "Different molecular formulae"], "π bond."),
("E-05", "medium", "Optical isomers differ in their:", ["Effect on plane-polarised light", "Boiling points", "Molecular formulae", "Chemical reactions with all reagents"], "Rotation."),
("E-06", "medium", "A mixture of equal amounts of two enantiomers is called a:", ["Racemic mixture", "Meso compound", "Diastereomer", "Conformer"], "Optically inactive."),
], SRQ=[
("E-02", "medium", "What type of isomerism does hex-2-ene show? Draw displayed formulae of both isomers.", "Geometrical (cis-trans/E-Z): cis has CH₃ and C₃H₇ on the same side of C=C, trans on opposite sides."),
("E-04", "medium", "Define a chiral centre. Draw the two optical isomers of lactic acid, CH₃CH(OH)COOH.", "A carbon atom attached to four different groups. Mirror-image 3-D structures with H, OH, CH₃ and COOH around the central carbon; non-superimposable."),
("E-06", "medium", "Why is a racemic mixture optically inactive?", "It contains equal amounts of two enantiomers which rotate plane-polarised light equally in opposite directions, so the effects cancel."),
("E-07", "medium", "Why is it important for drug molecules to be made as a single optical isomer?", "Only one isomer fits the receptor/active site; the other may be inactive or harmful (e.g. thalidomide); a single isomer allows smaller doses and fewer side effects."),
("E-03", "easy", "Which of these show cis-trans isomerism: but-1-ene, but-2-ene, 2-methylpropene? Explain.", "Only but-2-ene; each C of C=C carries two different groups. But-1-ene and 2-methylpropene have one carbon with two identical groups (H, H or CH₃, CH₃)."),
], ERQ=[])

U[7] = dict(MCQ=[
("E-12", "medium", "The electrophile in the nitration of benzene is:", ["NO₂⁺", "NO₂⁻", "NO₂", "NO⁺"], "From HNO₃ + H₂SO₄."),
("E-14", "medium", "Which group is electron-withdrawing and meta-directing?", ["–NO₂", "–OH", "–CH₃", "–NH₂"], "Deactivating."),
("E-10", "easy", "Benzene prefers substitution to addition because:", ["Substitution keeps the stable delocalised ring", "It has no π electrons", "It is saturated", "It is very polar"], "Delocalisation energy."),
("E-15", "medium", "Which compound does NOT give benzoic acid when heated with alkaline KMnO₄?", ["Benzene", "Methylbenzene", "Ethylbenzene", "Isopropylbenzene"], "No side chain."),
("E-13", "medium", "In Friedel-Crafts alkylation the catalyst is:", ["AlCl₃", "Ni", "Pt", "NaOH"], "Lewis acid."),
], SRQ=[
("E-10", "medium", "Describe the molecular orbital structure of benzene and explain its stability.", "Six sp² carbons in a planar ring with σ bonds; each has one p orbital; these overlap sideways forming a delocalised π system above and below the ring; delocalisation lowers energy (about 150 kJ mol⁻¹), so benzene is unusually stable."),
("E-13", "hard", "Give the mechanism of Friedel-Crafts acylation of benzene to form phenylethanone.", "CH₃COCl + AlCl₃ → CH₃CO⁺ + AlCl₄⁻; CH₃CO⁺ attacks the ring forming an intermediate cation; loss of H⁺ restores aromaticity: C₆H₅COCH₃; H⁺ + AlCl₄⁻ → HCl + AlCl₃."),
("E-12", "medium", "Write the mechanism of nitration of benzene, including formation of the electrophile.", "HNO₃ + 2H₂SO₄ → NO₂⁺ + H₃O⁺ + 2HSO₄⁻; NO₂⁺ attacks the ring to form arenium ion; HSO₄⁻ removes H⁺ to give nitrobenzene (conditions ≤ 55 °C)."),
("E-15", "medium", "What happens when methylbenzene is (a) heated with alkaline KMnO₄ (b) treated with Cl₂ in UV light?", "(a) Side chain oxidised to benzoic acid, C₆H₅COOH. (b) Free-radical substitution in the side chain: C₆H₅CH₂Cl (and further)."),
("E-14", "medium", "Why does methylbenzene undergo nitration faster than benzene, and at which positions?", "CH₃ donates electrons (inductive), increasing ring electron density, activating it; directs to 2- and 4- positions."),
], ERQ=[])

U[8] = dict(MCQ=[
("E-20", "easy", "Which halogenoalkane most readily undergoes an SN1 reaction?", ["2-bromo-2-methylpropane", "Bromomethane", "Bromoethane", "1-bromopropane"], "Tertiary carbocation."),
("E-21", "medium", "The order of reactivity of C-X bonds in hydrolysis is:", ["C-I > C-Br > C-Cl", "C-Cl > C-Br > C-I", "C-Br > C-I > C-Cl", "All equal"], "Bond strength."),
("E-22", "medium", "Heating bromoethane with ethanolic KOH gives mainly:", ["Ethene", "Ethanol", "Ethane", "Ethanoic acid"], "Elimination."),
("E-19", "medium", "An SN2 reaction proceeds through:", ["A single step with a transition state", "A carbocation intermediate", "A free radical", "Two separate steps"], "Bimolecular."),
], SRQ=[
("E-24", "medium", "Compare the ease of hydrolysis of ethanoyl chloride, chloroethane and chlorobenzene. Explain.", "Ethanoyl chloride (fast, cold water) > chloroethane (heat with NaOH) > chlorobenzene (very difficult). C of COCl is very δ+ (O and Cl both withdraw); in chlorobenzene the C-Cl bond is strengthened by overlap of Cl lone pair with the ring."),
("E-22", "medium", "Give the conditions under which bromoethane gives (a) ethanol (b) ethene (c) propanenitrile.", "(a) Aqueous NaOH, heat under reflux (substitution). (b) Ethanolic KOH, heat (elimination). (c) KCN in ethanol, heat (nucleophilic substitution)."),
("E-20", "medium", "Why do tertiary halogenoalkanes react by SN1 but primary ones by SN2?", "Tertiary carbocations are stabilised by three electron-donating alkyl groups, and bulky groups hinder backside attack; primary carbocations are unstable but the carbon is easily approached."),
("E-23", "easy", "Give two uses of halogenoalkanes and one environmental problem of CFCs.", "Uses: solvents, refrigerants, anaesthetics (halothane), making polymers (PVC). CFCs release Cl radicals in the stratosphere which destroy ozone."),
], ERQ=[
("E-19", "hard", "Describe the SN1 and SN2 mechanisms of hydrolysis of halogenoalkanes with examples, curly arrows and rate equations.", "SN2 (bromoethane): OH⁻ attacks δ+ C from the side opposite Br, five-coordinate transition state, Br⁻ leaves; rate = k[RX][OH⁻]; inversion. SN1 (2-bromo-2-methylpropane): slow C-Br heterolysis to tertiary carbocation, then fast attack by OH⁻; rate = k[RX]."),
("E-21", "medium", "(a) Explain why the rate of hydrolysis of halogenoalkanes increases from chloro to iodo compounds. (b) Describe a test using aqueous silver nitrate to compare these rates.", "(a) C-X bond enthalpy decreases C-Cl > C-Br > C-I; weaker bond breaks faster (bond strength more important than polarity). (b) Warm equal amounts with ethanolic AgNO₃ at the same T; precipitate times: AgI (yellow) fastest, AgBr (cream), AgCl (white) slowest."),
])

U[9] = dict(MCQ=[
("E-29", "medium", "Phenol is more acidic than alcohols because:", ["The phenoxide ion is stabilised by delocalisation", "It has a higher molar mass", "It contains an –OH group", "It does not react with sodium"], "Resonance."),
("E-26", "medium", "Primary alcohols are oxidised by acidified K₂Cr₂O₇ on distillation to:", ["Aldehydes", "Ketones", "Alkenes", "Ethers"], "Then acids on reflux."),
("E-31", "medium", "Phenol reacts with bromine water to give:", ["A white precipitate of 2,4,6-tribromophenol", "No reaction", "Bromobenzene", "A purple colour"], "Activated ring."),
("E-28", "easy", "The triiodomethane (iodoform) test is positive for:", ["Ethanol", "Methanol", "Propan-1-ol", "2-methylpropan-2-ol"], "CH₃CH(OH)– group."),
], SRQ=[
("E-29", "medium", "Explain why phenol is more acidic than ethanol but less acidic than ethanoic acid.", "Phenoxide's negative charge is delocalised into the ring, so it is stabilised; ethoxide is destabilised by the electron-donating ethyl group. In ethanoate the charge is shared equally over two electronegative O atoms, so it is even more stable."),
("E-26", "medium", "How can you distinguish between primary, secondary and tertiary alcohols using acidified potassium dichromate?", "Warm: primary and secondary turn orange → green (oxidised to aldehyde/acid and ketone); tertiary no change. Then test the distillate (aldehyde gives silver mirror with Tollens', ketone does not)."),
("E-31", "medium", "Write equations for phenol with (a) NaOH (b) Na (c) bromine water.", "(a) C₆H₅OH + NaOH → C₆H₅O⁻Na⁺ + H₂O; (b) 2C₆H₅OH + 2Na → 2C₆H₅ONa + H₂; (c) C₆H₅OH + 3Br₂ → C₆H₂Br₃OH + 3HBr (white ppt)."),
("E-28", "medium", "Which alcohols give a positive triiodomethane test? Give the observation.", "Ethanol and secondary alcohols with CH₃CH(OH)– (e.g. propan-2-ol); warm with I₂ and NaOH; pale yellow precipitate of CHI₃ with antiseptic smell."),
], ERQ=[
("E-31", "medium", "Write equations and name the products for the reactions of phenol with (a) aqueous NaOH (b) sodium metal (c) benzenediazonium chloride in alkaline solution (d) dilute nitric acid.", "(a) Sodium phenoxide + water. (b) Sodium phenoxide + H₂. (c) Coupling to 4-hydroxyazobenzene (orange-yellow dye) + HCl. (d) Mixture of 2-nitrophenol and 4-nitrophenol + water (ring activated, no H₂SO₄ needed)."),
("E-26", "medium", "Describe the oxidation reactions of primary, secondary and tertiary alcohols with acidified potassium dichromate, giving conditions, equations and colour changes.", "Primary: distil immediately to aldehyde (CH₃CH₂OH + [O] → CH₃CHO + H₂O), reflux to acid (CH₃COOH). Secondary: reflux to ketone (propan-2-ol → propanone). Tertiary: not oxidised. Dichromate orange → Cr³⁺ green when oxidation occurs."),
])

U[10] = dict(MCQ=[
("E-36", "medium", "Aldehydes and ketones react with HCN by:", ["Nucleophilic addition", "Electrophilic addition", "Free-radical substitution", "Elimination"], "CN⁻ attacks C=O."),
("E-35", "medium", "Tollens' reagent gives a silver mirror with:", ["Ethanal", "Propanone", "Ethanoic acid", "Ethanol"], "Aldehydes reduce Ag⁺."),
("E-39", "medium", "Chloroethanoic acid is stronger than ethanoic acid because:", ["Cl withdraws electrons and stabilises the anion", "Cl donates electrons", "It has a higher molar mass", "It is more soluble"], "Inductive effect."),
("E-40", "medium", "Acyl chlorides can be prepared from carboxylic acids using:", ["PCl₅", "NaOH", "H₂SO₄", "KMnO₄"], "Or PCl₃, SOCl₂."),
("E-37", "easy", "2,4-DNPH gives an orange precipitate with:", ["Aldehydes and ketones", "Alcohols only", "Carboxylic acids", "Alkanes"], "Carbonyl test."),
], SRQ=[
("E-36", "hard", "Give the mechanism of the reaction of propanone with HCN in the presence of KCN.", "CN⁻ attacks δ+ carbonyl carbon, π electrons move to O forming an alkoxide intermediate; O⁻ takes H⁺ from HCN, regenerating CN⁻; product 2-hydroxy-2-methylpropanenitrile."),
("E-40", "medium", "How are acyl chlorides prepared from carboxylic acids using PCl₃, PCl₅ and SOCl₂? Give equations.", "3CH₃COOH + PCl₃ → 3CH₃COCl + H₃PO₃ (warm); CH₃COOH + PCl₅ → CH₃COCl + POCl₃ + HCl (room T); CH₃COOH + SOCl₂ → CH₃COCl + SO₂ + HCl."),
("E-41", "medium", "Prepare (a) propyl ethanoate and (b) phenyl benzoate from acyl chlorides. Give equations.", "(a) CH₃COCl + CH₃CH₂CH₂OH → CH₃COOCH₂CH₂CH₃ + HCl (room T). (b) C₆H₅COCl + C₆H₅OH → C₆H₅COOC₆H₅ + HCl (phenol first converted to phenoxide with NaOH)."),
("E-39", "medium", "Explain why chloroethanoic acid is a stronger acid than ethanoic acid.", "Electronegative Cl withdraws electron density, spreading the negative charge of ClCH₂COO⁻ and stabilising it; O-H bond weakened, H⁺ released more easily (Ka larger)."),
("E-35", "medium", "Describe two tests to distinguish ethanal from propanone.", "Tollens' reagent, warm: ethanal gives silver mirror, propanone none. Fehling's solution: ethanal gives brick-red Cu₂O, propanone none."),
], ERQ=[])

U[11] = dict(MCQ=[
("E-48", "medium", "Diazotisation of phenylamine before coupling with phenol is carried out with:", ["HNO₂ (NaNO₂ + HCl) below 5 °C", "NaOH and heat", "HNO₃ at room temperature", "Br₂ and FeBr₃"], "Diazonium salt unstable."),
("E-44", "medium", "Ethylamine is more basic than ammonia because:", ["The ethyl group donates electrons to N", "N has no lone pair", "It is more soluble", "It forms hydrogen bonds"], "Lone pair more available."),
("E-46", "medium", "Phenylamine is a weaker base than ammonia because:", ["The N lone pair is delocalised into the ring", "It has a higher molar mass", "It is insoluble", "It has two lone pairs"], "Delocalisation."),
("E-52", "easy", "The functional group in amides is:", ["–CONH₂", "–NH₂", "–CN", "–NO₂"], "Amide."),
], SRQ=[
("E-46", "medium", "Arrange ammonia, ethylamine and phenylamine in order of basic strength. Explain.", "Ethylamine > ammonia > phenylamine. Ethyl pushes electrons onto N (lone pair more available); in phenylamine the lone pair is delocalised into the benzene ring, less available to accept H⁺."),
("E-48", "medium", "How is an azo dye made from phenylamine? Give conditions and equations.", "Phenylamine + NaNO₂ + HCl below 5 °C → benzenediazonium chloride; then couple with phenol in NaOH(aq) → 4-hydroxyazobenzene (orange dye)."),
("E-45", "medium", "How are primary amines prepared from (a) halogenoalkanes (b) nitriles?", "(a) Heat with excess ethanolic ammonia in a sealed tube: CH₃CH₂Br + 2NH₃ → CH₃CH₂NH₂ + NH₄Br. (b) Reduce with LiAlH₄ in dry ether or H₂/Ni: CH₃CN + 4[H] → CH₃CH₂NH₂."),
("E-53", "medium", "How is ethanamide hydrolysed in acidic and alkaline conditions?", "Acid: CH₃CONH₂ + H₂O + HCl → CH₃COOH + NH₄Cl. Alkali: CH₃CONH₂ + NaOH → CH₃COONa + NH₃ (ammonia gas detected)."),
], ERQ=[
("E-45", "medium", "Give the reagents and conditions to prepare primary and secondary amines from (a) chloroethane (b) ethanamide (c) methyl cyanide (ethanenitrile).", "(a) Heat with excess ethanolic NH₃ in a sealed tube → ethylamine; with excess chloroethane → diethylamine (secondary). (b) Reduce with LiAlH₄ in dry ether → ethylamine. (c) Reduce with LiAlH₄ or H₂/Ni → ethylamine; ethylamine + chloroethane → diethylamine."),
("E-48", "hard", "(a) Describe the preparation of benzenediazonium chloride and explain the need for low temperature. (b) Describe its coupling reaction with phenol and explain why azo compounds are coloured.", "(a) Phenylamine + NaNO₂ + dilute HCl at 0-5 °C; above 10 °C it decomposes to phenol + N₂. (b) In alkaline phenol, couples at the 4-position to form an azo compound; the -N=N- links two rings to give an extended delocalised system that absorbs visible light, so it is coloured (dyes)."),
])

U[12] = dict(MCQ=[
("E-60", "easy", "Nylon-6,6 is a:", ["Polyamide", "Polyester", "Polyalkene", "Polysaccharide"], "Amide links."),
("E-59", "medium", "Condensation polymerisation differs from addition polymerisation because it:", ["Eliminates a small molecule such as water", "Uses only alkenes", "Has no repeating unit", "Gives no by-product"], "Definition."),
("E-61", "medium", "Terylene (PET) is made from benzene-1,4-dicarboxylic acid and:", ["Ethane-1,2-diol", "Hexane-1,6-diamine", "Ethene", "Chloroethene"], "Polyester."),
("E-65", "medium", "Poly(alkenes) are non-biodegradable because:", ["Their C-C and C-H bonds are non-polar and strong", "They contain ester links", "They are soluble in water", "They absorb light"], "Chemically inert."),
], SRQ=[
("E-60", "medium", "Write the equation for the formation of nylon-6,6 from hexanedioic acid and hexane-1,6-diamine. Name the type of polymerisation.", "n HOOC(CH₂)₄COOH + n H₂N(CH₂)₆NH₂ → [–CO(CH₂)₄CONH(CH₂)₆NH–]n + 2n H₂O; condensation polymerisation (polyamide)."),
("E-58", "easy", "Draw the repeating unit of the polymer formed from chloroethene. Is it addition or condensation?", "[–CH₂–CHCl–]n (PVC); addition polymerisation."),
("E-66", "medium", "Why are polyesters and polyamides biodegradable while polyalkenes are not?", "Ester and amide links can be hydrolysed by acids, bases or enzymes; polyalkenes have only strong non-polar C-C and C-H bonds."),
("E-62", "medium", "How can you identify the monomers from a section of a polymer chain?", "Addition polymer: the repeat unit of two main-chain carbons gives the alkene. Condensation: split at the ester or amide link and add back H₂O (–OH to the C=O side, H to the O or N)."),
], ERQ=[])

U[13] = dict(MCQ=[
("E-85", "easy", "A key structural difference between RNA and DNA is that RNA contains:", ["Ribose and uracil", "Deoxyribose and thymine", "Two strands", "No phosphate"], "Sugar and base."),
("E-74", "medium", "In a zwitterion, an amino acid has:", ["Both –NH₃⁺ and –COO⁻ groups", "Only –NH₂", "Only –COOH", "No charge separation"], "Internal salt."),
("E-79", "medium", "A competitive inhibitor:", ["Binds to the active site", "Binds elsewhere and changes the shape", "Increases Vmax", "Is a substrate"], "Competes with substrate."),
("E-76", "medium", "The bonds that hold the α-helix of a protein are:", ["Hydrogen bonds", "Peptide bonds only", "Ionic bonds only", "Disulphide bonds only"], "Secondary structure."),
], SRQ=[
("E-75", "medium", "Using glycine as an example, explain why electrophoresis of amino acids depends on pH.", "In acid, glycine is H₃N⁺CH₂COOH (positive, moves to cathode); in alkali, H₂NCH₂COO⁻ (negative, moves to anode); at its isoelectric point it is a zwitterion and does not move."),
("E-79", "medium", "Distinguish between competitive and non-competitive enzyme inhibitors with examples.", "Competitive: similar shape to substrate, binds active site; overcome by more substrate (malonate for succinate dehydrogenase). Non-competitive: binds elsewhere, changes active site shape; not overcome by substrate (heavy metal ions, cyanide)."),
("E-77", "medium", "What are the primary, secondary and tertiary structures of a protein?", "Primary: sequence of amino acids (peptide bonds). Secondary: α-helix and β-pleated sheet (H-bonds between C=O and N-H). Tertiary: 3-D folding held by ionic, disulphide, hydrogen bonds and van der Waals forces."),
("E-86", "medium", "Describe the role of hydrogen bonding in the structure of DNA.", "Two strands held by H-bonds between complementary bases: A-T (two) and G-C (three); allows strands to separate for replication."),
], ERQ=[])

U[14] = dict(MCQ=[
("F-35", "medium", "Colourless spots on a TLC plate can be located by:", ["UV light or a chemical stain such as iodine", "Natural colour", "Weighing the plate", "Dissolving the plate"], "Visualisation."),
("F-15", "medium", "A strong IR absorption near 1700 cm⁻¹ indicates a:", ["C=O group", "O-H group", "C-H bond", "N-H group"], "Carbonyl stretch."),
("F-10", "medium", "Peaks at M and M+2 of equal height in a mass spectrum show the presence of:", ["Bromine", "Chlorine", "Nitrogen", "Oxygen"], "⁷⁹Br and ⁸¹Br."),
("F-22", "medium", "The solvent used in ¹H NMR spectroscopy is usually:", ["CDCl₃", "CHCl₃", "Water", "Ethanol"], "No ¹H signal."),
("F-33", "easy", "The Rf value of a spot that moves 3.0 cm when the solvent front moves 7.5 cm is:", ["0.40", "2.5", "0.25", "4.5"], "3.0/7.5."),
], SRQ=[
("F-23", "medium", "What does the number of signals in a ¹H NMR spectrum tell you? Illustrate with ethanol.", "Number of different proton environments; ethanol CH₃CH₂OH has three (CH₃, CH₂, OH), with area ratio 3:2:1."),
("F-15", "medium", "Which functional group gives an IR absorption near 1700 cm⁻¹? Suggest two possible structures for C₃H₆O.", "C=O. Propanal CH₃CH₂CHO and propanone CH₃COCH₃."),
("F-09", "medium", "The M+1 peak of a compound is 6.6% of the M peak. How many carbon atoms does it contain?", "n = (M+1)/M × 100/1.1 = 6.6/1.1 = 6 carbon atoms."),
("F-26", "medium", "How many ¹³C NMR peaks does butanone give? Explain.", "Four: CH₃ attached to C=O, C=O, CH₂, and terminal CH₃ are all in different environments."),
("F-33", "medium", "Explain partition chromatography and define Rf value.", "Components distribute between a stationary liquid phase and a mobile phase; those more soluble in the mobile phase travel further. Rf = distance moved by spot / distance moved by solvent front."),
], ERQ=[
("F-12", "hard", "The mass spectrum of compound X shows a molecular ion at m/z 122 (100%) with M+1 at 3.3% and an equal peak at m/z 124. Fragments appear at m/z 43, 79 and 81. (a) Find the number of carbon atoms. (b) Identify the halogen. (c) Suggest a structure for X.", "(a) 3.3/1.1 = 3 carbons. (b) Equal M and M+2 peaks: bromine (⁷⁹Br, ⁸¹Br). (c) C₃H₇Br: 36 + 7 + 79 = 122; m/z 43 = C₃H₇⁺, 79/81 = Br⁺; e.g. 1-bromopropane or 2-bromopropane (¹H NMR would distinguish)."),
("F-25", "medium", "(a) Explain chemical shift and splitting (n + 1 rule) in ¹H NMR. (b) Predict the spectrum of ethyl ethanoate CH₃COOCH₂CH₃.", "(a) Shift (δ, ppm from TMS) depends on electron density near the proton; a signal splits into n + 1 peaks by n protons on adjacent carbons. (b) CH₃CO singlet δ ≈ 2.0 (3H); OCH₂ quartet δ ≈ 4.1 (2H); CH₃ triplet δ ≈ 1.2 (3H)."),
])

U[15] = dict(MCQ=[
("F-47", "medium", "Acid rain reacting with limestone in soil:", ["Neutralises acid and releases CO₂", "Makes soil more acidic", "Produces SO₂", "Has no effect"], "CaCO₃ + acid."),
("F-37", "easy", "Kevlar is valued because it is:", ["Very strong and light", "Biodegradable", "A good conductor", "Water soluble"], "Polyamide fibre."),
("F-42", "medium", "Aspirin is made by reacting 2-hydroxybenzoic acid with:", ["Ethanoic anhydride", "Ethanol", "Benzene", "Ammonia"], "Esterification."),
("F-51", "medium", "Fertilisers like ammonium nitrate are made in industry from ammonia produced by the:", ["Haber process", "Contact process", "Solvay process", "Cracking"], "N₂ + 3H₂."),
], SRQ=[
("F-47", "medium", "Write a balanced equation for acid rain (H₂SO₄) reacting with CaCO₃ in soil. How does this affect soil pH and crop growth?", "CaCO₃ + H₂SO₄ → CaSO₄ + H₂O + CO₂; neutralises acid so pH rises towards neutral, protecting crops; but continued acid rain leaches nutrients (Ca²⁺, Mg²⁺) and lowers yields when limestone is used up."),
("F-42", "medium", "Explain how drug design uses the shape of molecules, with one example.", "Drugs are designed to fit the active site or receptor (lock and key); chiral drugs made as single isomers; e.g. ibuprofen, cis-platin binding to DNA, penicillin inhibiting bacterial enzyme."),
("F-52", "medium", "Give two advantages of using catalysts in the chemical industry, with examples.", "Lower temperature and energy cost; faster production and higher selectivity: Fe in the Haber process, V₂O₅ in the Contact process, Ni in hydrogenation of oils."),
("F-38", "easy", "Name two modern materials and one property that makes each useful.", "Kevlar: high tensile strength (bullet-proof vests); conducting polymers (polyethyne): electrical conductivity; carbon nanotubes: strength and conductivity."),
], ERQ=[])
