# -*- coding: utf-8 -*-
"""KP (KPTBB) Chemistry Class 12 — English only. Written by PaperBank in our own words from the KPTBB Chemistry 12.
Format — MCQ: (sec, diff, q, [correct, w, w, w], why); SHORT: (sec, diff, q, ans); LONG: (sec, diff, part, q, ans)."""

SECS = {
 "13.1": "Periodic trends in s- and p-block elements", "13.2": "Alkali and alkaline earth metals (Groups 1 and 2)",
 "13.3": "Elements of Groups 13 and 14", "13.4": "Elements of Groups 15 and 16", "13.5": "Halogens and noble gases (Groups 17 and 18)",
 "14.1": "General characteristics of transition elements", "14.2": "Coordination compounds",
 "14.3": "Important compounds of transition elements", "14.4": "Lanthanides and actinides (f-block)",
 "15.1": "Sources and characteristics of organic compounds", "15.2": "Classification and functional groups",
 "15.3": "Isomerism", "15.4": "IUPAC nomenclature",
 "16.1": "Alkanes and cycloalkanes", "16.2": "Alkenes", "16.3": "Alkynes", "16.4": "Aromatic hydrocarbons (benzene)",
 "17.1": "Alkyl halides: classification, preparation and Grignard reagents", "17.2": "Nucleophilic substitution (SN1 and SN2)",
 "17.3": "Elimination reactions (E1 and E2)", "17.4": "Amines",
 "18.1": "Alcohols", "18.2": "Phenols", "18.3": "Comparison of alcohols and phenols", "18.4": "Ethers",
 "19.1": "Nomenclature, structure and isomerism of carbonyl compounds", "19.2": "Preparation of aldehydes and ketones",
 "19.3": "Reactions of aldehydes and ketones", "19.4": "Tests for aldehydes and ketones",
 "20.1": "Carboxylic acids: nomenclature and preparation", "20.2": "Physical properties, acidity and reactions of carboxylic acids",
 "20.3": "Functional derivatives of carboxylic acids",
 "21.1": "Carbohydrates", "21.2": "Proteins and enzymes", "21.3": "Lipids", "21.4": "Nucleic acids",
 "22.1": "Petrochemicals", "22.2": "Synthetic polymers", "22.3": "Dyes and adhesives", "22.4": "Fertilizers",
 "23.1": "The atmosphere and its layers", "23.2": "Air pollution and smog", "23.3": "Acid rain and ozone depletion",
 "23.4": "Water pollution",
 "24.1": "Combustion analysis", "24.2": "Spectroscopy and UV-visible spectroscopy", "24.3": "Infrared (IR) spectroscopy",
 "24.4": "Mass spectrometry",
}

U = {}

# ---------------------------------------------------------------- 13 s- and p-Block Elements
U[13] = dict(MCQ=[
 ("13.2", "easy", "Which alkali metal combines directly with nitrogen to form a nitride?",
  ["Lithium", "Sodium", "Potassium", "Caesium"], "Lithium, being very small, forms Li₃N, like magnesium (diagonal relationship)."),
 ("13.1", "easy", "Which property increases on moving down Group 1?",
  ["Atomic radius", "First ionization energy", "Electronegativity", "Melting point"], "A new shell is added in each period, so atomic radius increases down the group."),
 ("13.2", "medium", "The formula of plaster of Paris is:",
  ["CaSO₄·½H₂O", "CaSO₄·2H₂O", "CaSO₄", "CaCO₃"], "Gypsum (CaSO₄·2H₂O) heated to about 120 °C loses water to give CaSO₄·½H₂O."),
 ("13.3", "hard", "Boric acid, H₃BO₃, behaves in water as a:",
  ["weak monobasic Lewis acid", "strong tribasic protonic acid", "weak tribasic protonic acid", "weak base"],
  "Boric acid accepts an OH⁻ ion from water, forming [B(OH)₄]⁻ and releasing one H⁺."),
 ("13.4", "easy", "The oxidation state of nitrogen in nitric acid, HNO₃, is:",
  ["+5", "+3", "+4", "−3"], "(+1) + x + 3(−2) = 0 gives x = +5."),
 ("13.5", "easy", "The most electronegative element in the periodic table is:",
  ["fluorine", "chlorine", "oxygen", "nitrogen"], "Fluorine has the highest electronegativity (4.0 on the Pauling scale)."),
 ("13.5", "medium", "The bleaching action of moist chlorine is due to:",
  ["nascent oxygen", "hydrogen chloride", "chloride ions", "dry chlorine molecules"],
  "Cl₂ + H₂O → HCl + HOCl, and HOCl gives nascent oxygen, which oxidizes coloured matter."),
 ("13.5", "hard", "Which hydrogen halide has the highest boiling point?",
  ["HF", "HCl", "HBr", "HI"], "HF molecules are joined by strong hydrogen bonds, so HF boils at the highest temperature."),
], SHORT=[
 ("13.2", "easy", "Why are alkali metals stored under kerosene oil?",
  "Alkali metals are very reactive. In air they quickly react with oxygen, moisture and carbon dioxide, and they react violently with water. Kerosene does not react with them and keeps air and moisture away, so they are kept under kerosene."),
 ("13.1", "medium", "What is meant by diagonal relationship? Explain with the example of lithium and magnesium.",
  "Some elements of the second period resemble the element placed diagonally below and to the right in the third period. Lithium resembles magnesium because their ionic sizes and charge densities (polarizing powers) are similar. Both burn in air to give normal oxides (Li₂O, MgO), both combine directly with nitrogen to form nitrides, and their carbonates decompose on heating to give the oxide and CO₂."),
 ("13.4", "hard", "Why does nitrogen exist as a diatomic gas, N₂, whereas phosphorus exists as P₄ molecules?",
  "Nitrogen atoms are small and can form strong pπ–pπ multiple bonds, so two atoms join by a triple bond (N≡N) to give a stable diatomic gas. Phosphorus atoms are larger, so sideways overlap of p orbitals is weak and multiple bonds are not stable. Each phosphorus atom therefore forms three single bonds, giving tetrahedral P₄ molecules, and phosphorus is a solid."),
 ("13.5", "medium", "Hydrofluoric acid is a weak acid while hydrochloric acid is a strong acid in water. Explain.",
  "The H–F bond is very short and strong (about 567 kJ mol⁻¹), so it is hard to break and release H⁺. In water HF also forms strong hydrogen bonds with F⁻ and water, which holds the proton back. The H–Cl bond is longer and weaker (about 431 kJ mol⁻¹), so HCl ionizes almost completely in water and is a strong acid."),
 ("13.5", "hard", "Fluorine shows only the −1 oxidation state, but chlorine, bromine and iodine also show +1, +3, +5 and +7. Why?",
  "Fluorine is the most electronegative element, so in all its compounds it attracts the shared electrons and has the oxidation state −1. It also has no d orbitals in its valence shell, so its electrons cannot be unpaired to form more bonds. Chlorine, bromine and iodine have vacant d orbitals; on excitation they can have 1, 3, 5 or 7 unpaired electrons, and when bonded to more electronegative oxygen or fluorine they show +1, +3, +5 and +7 (e.g. HOCl, HClO₂, HClO₃, HClO₄)."),
], LONG=[
 ("13.5", "medium", "a", "Discuss the general properties of the halogens. Include electronic configuration, physical state and colour, electronegativity, oxidizing power, oxidation states and the trend in reactivity down the group.",
  "Electronic configuration: halogens (F, Cl, Br, I, At) have ns² np⁵ valence electrons, one electron short of a noble gas, so they readily gain one electron.\n"
  "Physical state and colour: F₂ is a pale yellow gas, Cl₂ a greenish-yellow gas, Br₂ a reddish-brown liquid and I₂ a violet-black solid. Melting and boiling points increase down the group because van der Waals forces increase with molecular size.\n"
  "Electronegativity: very high, decreasing down the group (F 4.0, Cl 3.0, Br 2.8, I 2.5).\n"
  "Oxidizing power: halogens are strong oxidizing agents; oxidizing power decreases down the group (F₂ > Cl₂ > Br₂ > I₂). A halogen displaces a heavier halide from solution, e.g. Cl₂ + 2KBr → 2KCl + Br₂.\n"
  "Oxidation states: F shows only −1; Cl, Br and I show −1, +1, +3, +5 and +7 because they have vacant d orbitals.\n"
  "Reactivity: decreases down the group. Fluorine is the most reactive because of its small size, low F–F bond energy and high electronegativity; it combines with hydrogen explosively even in the dark, while iodine reacts with hydrogen only on heating and reversibly."),
 ("13.2", "medium", "a", "Explain why beryllium differs from the other alkaline earth metals. Describe the diagonal relationship of beryllium with aluminium.",
  "Reasons for the anomalous behaviour of beryllium: (i) very small atomic and ionic size; (ii) high ionization energy and electronegativity; (iii) high polarizing power of Be²⁺ (high charge/size ratio); (iv) absence of d orbitals in its valence shell, so its maximum covalency is 4.\n"
  "Differences: Be compounds are mostly covalent while those of Mg, Ca etc. are ionic; BeO and Be(OH)₂ are amphoteric while other oxides are basic; Be does not react with water even on heating; BeCl₂ is covalent and fumes in moist air.\n"
  "Diagonal relationship with aluminium (similar charge density of Be²⁺ and Al³⁺): (i) both are made passive by concentrated nitric acid because of an oxide layer; (ii) both oxides and hydroxides are amphoteric: Be(OH)₂ + 2NaOH → Na₂BeO₂ + 2H₂O and Al(OH)₃ + NaOH → NaAlO₂ + 2H₂O; (iii) their chlorides (BeCl₂ and AlCl₃) are covalent, Lewis acids, soluble in organic solvents and form bridged structures; (iv) both form carbides that give methane with water (Be₂C, Al₄C₃)."),
 ("13.4", "hard", "a", "Describe the manufacture of sulphuric acid by the contact process. Give the steps, conditions and equations.",
  "Raw materials: sulphur (or sulphide ores), air and water.\n"
  "1. Burning of sulphur: S + O₂ → SO₂.\n"
  "2. Purification: SO₂ and air are freed from dust (dust chamber), moisture (scrubbed with conc. H₂SO₄) and arsenic oxide (which poisons the catalyst) and tested.\n"
  "3. Catalytic oxidation in the contact tower: 2SO₂ + O₂ ⇌ 2SO₃, ΔH = −196 kJ mol⁻¹. Conditions: V₂O₅ catalyst, about 400–450 °C, pressure slightly above 1 atm (about 1–2 atm), excess air. By Le Chatelier's principle low temperature favours SO₃, but 450 °C gives a good rate; conversion is about 98%.\n"
  "4. Absorption: SO₃ is not dissolved directly in water because it forms a mist of acid. It is absorbed in 98% H₂SO₄ to give oleum: SO₃ + H₂SO₄ → H₂S₂O₇.\n"
  "5. Dilution: oleum is diluted with the right amount of water: H₂S₂O₇ + H₂O → 2H₂SO₄."),
 ("13.5", "medium", "b", "How does chlorine react with (i) cold dilute sodium hydroxide and (ii) hot concentrated sodium hydroxide? Give balanced equations and show the oxidation states of chlorine.",
  "(i) Cold dilute NaOH (about 15 °C): Cl₂ + 2NaOH → NaCl + NaOCl + H₂O. Chlorine (0) is changed to chloride (−1) and hypochlorite (+1).\n"
  "(ii) Hot concentrated NaOH (about 70 °C): 3Cl₂ + 6NaOH → 5NaCl + NaClO₃ + 3H₂O. Chlorine (0) is changed to chloride (−1) and chlorate (+5).\n"
  "In both reactions chlorine is oxidized and reduced at the same time, so these are disproportionation reactions. Sodium hypochlorite is used as a bleach and disinfectant."),
])

# ---------------------------------------------------------------- 14 d- and f-Block Elements
U[14] = dict(MCQ=[
 ("14.1", "easy", "Most compounds of transition elements are coloured because of:",
  ["d–d transitions of electrons", "completely filled d orbitals", "transitions of s electrons", "nuclear changes"],
  "Visible light excites electrons between split d orbitals of a partially filled d subshell."),
 ("14.1", "medium", "Which of the following ions is colourless in aqueous solution?",
  ["Zn²⁺", "Cu²⁺", "Fe²⁺", "Cr³⁺"], "Zn²⁺ has a 3d¹⁰ configuration, so no d–d transition is possible."),
 ("14.2", "easy", "The coordination number of iron in K₄[Fe(CN)₆] is:",
  ["6", "4", "2", "3"], "Six cyanide ligands are attached to the central iron ion."),
 ("14.2", "medium", "Ethylenediamine (en) is an example of a:",
  ["bidentate ligand", "monodentate ligand", "tridentate ligand", "hexadentate ligand"],
  "It donates electron pairs from its two nitrogen atoms."),
 ("14.3", "easy", "The oxidation state of manganese in KMnO₄ is:",
  ["+7", "+6", "+4", "+2"], "(+1) + x + 4(−2) = 0 gives x = +7."),
 ("14.4", "hard", "Lanthanide contraction is mainly caused by:",
  ["poor shielding by 4f electrons", "increase in the number of shells", "good shielding by 5d electrons", "decrease in nuclear charge"],
  "4f electrons shield the outer electrons poorly, so the rising nuclear charge pulls them in."),
], SHORT=[
 ("14.1", "easy", "Why do transition elements show variable oxidation states?",
  "In transition elements the (n−1)d and ns orbitals have very similar energies. So, besides the ns electrons, different numbers of (n−1)d electrons can also take part in bonding. This gives a range of oxidation states, e.g. manganese shows +2, +3, +4, +6 and +7."),
 ("14.1", "medium", "Calculate the spin-only magnetic moment of the Fe³⁺ ion (atomic number of Fe = 26).",
  "Fe: [Ar] 3d⁶ 4s²; Fe³⁺: [Ar] 3d⁵, which has 5 unpaired electrons (n = 5).\n"
  "μ = √(n(n + 2)) = √(5 × 7) = √35 = 5.92 BM.\n"
  "Fe³⁺ is therefore strongly paramagnetic."),
 ("14.2", "medium", "Write the IUPAC names of K₃[Fe(CN)₆] and [Cu(NH₃)₄]SO₄.",
  "K₃[Fe(CN)₆]: potassium hexacyanidoferrate(III) (older name: potassium hexacyanoferrate(III)); iron is +3 because 3(+1) + x + 6(−1) = 0.\n"
  "[Cu(NH₃)₄]SO₄: tetraamminecopper(II) sulphate; NH₃ is neutral and sulphate is −2, so copper is +2."),
 ("14.4", "medium", "What is lanthanide contraction? Give one of its consequences.",
  "Lanthanide contraction is the steady decrease in the atomic and ionic radii of the lanthanides from La to Lu with increasing atomic number. It happens because the added 4f electrons shield the outer electrons poorly, so the effective nuclear charge increases. Consequence: the second and third transition series elements have almost the same size, e.g. Zr (160 pm) and Hf (159 pm), so they are very similar in properties and hard to separate."),
], LONG=[
 ("14.2", "hard", "b", "Give the IUPAC names of the following coordination compounds and state the oxidation state of the central metal in each: (i) [Co(NH₃)₆]Cl₃ (ii) K₄[Fe(CN)₆] (iii) [Pt(NH₃)₂Cl₂] (iv) Na₂[Ni(CN)₄]",
  "(i) [Co(NH₃)₆]Cl₃: hexaamminecobalt(III) chloride; x + 0 = +3, so Co is +3.\n"
  "(ii) K₄[Fe(CN)₆]: potassium hexacyanidoferrate(II) (older name hexacyanoferrate(II)); 4(+1) + x + 6(−1) = 0, so Fe is +2.\n"
  "(iii) [Pt(NH₃)₂Cl₂]: diamminedichloridoplatinum(II) (older name diamminedichloroplatinum(II)); x + 0 + 2(−1) = 0, so Pt is +2.\n"
  "(iv) Na₂[Ni(CN)₄]: sodium tetracyanidonickelate(II); 2(+1) + x + 4(−1) = 0, so Ni is +2.\n"
  "Rules used: ligands are named in alphabetical order before the metal; anionic ligands end in -o (cyanido, chlorido); the metal in a complex anion takes the ending -ate (ferrate, nickelate); the oxidation state is shown in Roman numerals."),
 ("14.2", "medium", "b", "Write the formulas of the following complexes and give the coordination number of the central metal in each: (i) tetraamminecopper(II) sulphate (ii) potassium hexacyanidoferrate(III) (iii) pentaamminechloridocobalt(III) chloride (iv) sodium hexafluoridoaluminate(III)",
  "(i) [Cu(NH₃)₄]SO₄; coordination number 4.\n"
  "(ii) K₃[Fe(CN)₆]; coordination number 6 (charge of complex ion = +3 − 6 = −3, balanced by 3K⁺).\n"
  "(iii) [Co(NH₃)₅Cl]Cl₂; coordination number 6 (complex ion charge = +3 − 1 = +2, balanced by 2Cl⁻).\n"
  "(iv) Na₃[AlF₆]; coordination number 6 (complex ion charge = +3 − 6 = −3, balanced by 3Na⁺)."),
 ("14.1", "medium", "b", "Calculate the spin-only magnetic moments of Ti³⁺, Cr³⁺, Mn²⁺ and Cu²⁺ ions. Which of them is the most paramagnetic? (Atomic numbers: Ti 22, Cr 24, Mn 25, Cu 29)",
  "Use μ = √(n(n + 2)) BM, where n = number of unpaired electrons.\n"
  "Ti³⁺: 3d¹, n = 1, μ = √3 = 1.73 BM.\n"
  "Cr³⁺: 3d³, n = 3, μ = √15 = 3.87 BM.\n"
  "Mn²⁺: 3d⁵, n = 5, μ = √35 = 5.92 BM.\n"
  "Cu²⁺: 3d⁹, n = 1, μ = √3 = 1.73 BM.\n"
  "Mn²⁺ has the most unpaired electrons, so it is the most paramagnetic."),
 ("14.3", "medium", "a", "Describe the preparation of potassium dichromate from chromite ore. Explain its oxidizing action in acidic medium with two examples.",
  "Preparation:\n"
  "1. Concentrated chromite ore (FeCr₂O₄) is roasted with sodium carbonate in excess air: 4FeCr₂O₄ + 8Na₂CO₃ + 7O₂ → 8Na₂CrO₄ + 2Fe₂O₃ + 8CO₂. The mass is extracted with water, which dissolves sodium chromate.\n"
  "2. The yellow sodium chromate solution is acidified with sulphuric acid: 2Na₂CrO₄ + H₂SO₄ → Na₂Cr₂O₇ + Na₂SO₄ + H₂O.\n"
  "3. Hot sodium dichromate solution is treated with KCl; the less soluble orange crystals of K₂Cr₂O₇ separate on cooling: Na₂Cr₂O₇ + 2KCl → K₂Cr₂O₇ + 2NaCl.\n"
  "Oxidizing action: in acid, dichromate takes six electrons and Cr changes from +6 to +3 (orange to green): Cr₂O₇²⁻ + 14H⁺ + 6e⁻ → 2Cr³⁺ + 7H₂O.\n"
  "Examples: (i) ferrous ions to ferric ions: Cr₂O₇²⁻ + 14H⁺ + 6Fe²⁺ → 2Cr³⁺ + 6Fe³⁺ + 7H₂O. (ii) iodide to iodine: Cr₂O₇²⁻ + 14H⁺ + 6I⁻ → 2Cr³⁺ + 3I₂ + 7H₂O."),
])

# ---------------------------------------------------------------- 15 Organic Compounds
U[15] = dict(MCQ=[
 ("15.1", "easy", "The vital force theory was disproved when urea was prepared in the laboratory by:",
  ["Wöhler", "Berzelius", "Kolbe", "Lavoisier"], "In 1828 Wöhler made urea by heating ammonium cyanate."),
 ("15.1", "easy", "The ability of carbon atoms to join with one another to form long chains and rings is called:",
  ["catenation", "isomerism", "polymerization", "resonance"], "Strong C–C bonds allow carbon to form chains and rings."),
 ("15.1", "medium", "The hybridization of each carbon atom in ethyne (C₂H₂) is:",
  ["sp", "sp²", "sp³", "dsp²"], "Each carbon forms two σ bonds and two π bonds, so it is sp hybridized and linear."),
 ("15.2", "easy", "The functional group of ketones is:",
  ["a –CO– group joined to two carbon atoms", "–CHO", "–COOH", "–OH"], "In ketones the carbonyl carbon is bonded to two carbon atoms."),
 ("15.2", "medium", "Which of the following is a heterocyclic compound?",
  ["Pyridine", "Benzene", "Cyclohexane", "Naphthalene"], "Pyridine has a nitrogen atom in its six-membered ring."),
 ("15.3", "medium", "But-1-ene and but-2-ene are examples of:",
  ["position isomers", "chain isomers", "functional group isomers", "metamers"], "They differ only in the position of the double bond."),
 ("15.3", "hard", "Which compound shows cis-trans (geometric) isomerism?",
  ["But-2-ene", "But-1-ene", "Propene", "2-Methylpropene"], "Each doubly bonded carbon in but-2-ene carries two different groups (H and CH₃)."),
 ("15.4", "medium", "The IUPAC name of CH₃–CH(CH₃)–CH₂–CH₃ is:",
  ["2-methylbutane", "3-methylbutane", "2-ethylpropane", "1,1-dimethylpropane"], "The longest chain has four carbons, numbered so the methyl group is on C-2."),
], SHORT=[
 ("15.1", "easy", "Why are organic compounds so large in number?",
  "Carbon atoms can link with each other to form long straight chains, branched chains and rings (catenation). Carbon is tetravalent and forms strong single, double and triple bonds with itself and with H, O, N, S and halogens. In addition, the same molecular formula can often represent several isomers. Together these give millions of organic compounds."),
 ("15.2", "easy", "What is a functional group? Name the functional groups present in ethanoic acid and propanone.",
  "A functional group is an atom or group of atoms in a molecule that decides its characteristic chemical properties; all members of a homologous series have the same functional group. Ethanoic acid (CH₃COOH) contains the carboxyl group, –COOH. Propanone (CH₃COCH₃) contains the ketonic carbonyl group, >C=O, joined to two carbon atoms."),
 ("15.3", "medium", "What is cis-trans isomerism? State the conditions needed for a compound to show it.",
  "Cis-trans (geometric) isomerism arises when isomers have the same structural formula but a different arrangement of groups in space around a double bond. In the cis isomer similar groups are on the same side and in the trans isomer on opposite sides, e.g. cis- and trans-but-2-ene. Conditions: (i) there must be restricted rotation, usually a C=C double bond; (ii) each carbon of the double bond must carry two different atoms or groups."),
 ("15.1", "medium", "What is cracking? Why is it important in the petroleum industry?",
  "Cracking is the breaking of large, high-boiling hydrocarbon molecules into smaller, lower-boiling molecules by heat (thermal cracking) or by heat with a catalyst such as alumina–silica (catalytic cracking). For example, C₁₀H₂₂ → C₈H₁₈ + C₂H₄. It increases the yield of petrol from heavy fractions, gives petrol of better quality (higher octane number) and produces alkenes such as ethene and propene used to make plastics and other petrochemicals."),
], LONG=[
 ("15.3", "medium", "a", "Define isomerism. Explain the different types of structural isomerism with one example of each.",
  "Isomerism: compounds having the same molecular formula but different structural formulas or arrangements of atoms are called isomers, and the phenomenon is isomerism.\n"
  "Types of structural isomerism:\n"
  "1. Chain isomerism – different carbon skeletons: butane CH₃CH₂CH₂CH₃ and 2-methylpropane (CH₃)₃CH (C₄H₁₀).\n"
  "2. Position isomerism – same chain, different position of the functional group or multiple bond: propan-1-ol CH₃CH₂CH₂OH and propan-2-ol CH₃CH(OH)CH₃.\n"
  "3. Functional group isomerism – different functional groups: ethanol C₂H₅OH and dimethyl ether CH₃OCH₃ (C₂H₆O).\n"
  "4. Metamerism – different alkyl groups on either side of a polyvalent functional group: diethyl ether C₂H₅OC₂H₅ and methyl propyl ether CH₃OC₃H₇ (C₄H₁₀O).\n"
  "5. Tautomerism – two isomers that exist in dynamic equilibrium by movement of a hydrogen atom: keto and enol forms of acetoacetic ester (CH₃COCH₂COOC₂H₅ ⇌ CH₃C(OH)=CHCOOC₂H₅)."),
 ("15.1", "medium", "b", "Explain sp³, sp² and sp hybridization of carbon using methane, ethene and ethyne as examples. Give the shape and bond angle in each.",
  "Ground state of C: 1s² 2s² 2p²; on excitation one 2s electron moves to 2p, giving four unpaired electrons.\n"
  "sp³ (methane): the 2s and three 2p orbitals mix to give four equivalent sp³ orbitals; each overlaps with a hydrogen 1s orbital to form four σ bonds. Shape tetrahedral, H–C–H angle 109.5°.\n"
  "sp² (ethene): 2s mixes with two 2p orbitals to give three sp² orbitals in a plane at 120°; they form the C–C σ bond and two C–H σ bonds. The unhybridized 2p orbitals on the two carbons overlap sideways to form a π bond. Shape trigonal planar, angle about 120°.\n"
  "sp (ethyne): 2s mixes with one 2p orbital to give two sp orbitals at 180°; they form the C–C σ bond and one C–H σ bond. The two remaining p orbitals on each carbon form two π bonds, giving C≡C. Shape linear, angle 180°."),
])

# ---------------------------------------------------------------- 16 Hydrocarbons
U[16] = dict(MCQ=[
 ("16.1", "easy", "The general formula of cycloalkanes is:",
  ["CₙH₂ₙ", "CₙH₂ₙ₊₂", "CₙH₂ₙ₋₂", "CₙHₙ"], "Forming a ring removes two hydrogen atoms from the corresponding alkane."),
 ("16.1", "medium", "Chlorination of methane in diffused sunlight takes place by:",
  ["a free radical mechanism", "electrophilic addition", "nucleophilic substitution", "electrophilic substitution"],
  "Light splits Cl₂ into chlorine free radicals that start a chain reaction."),
 ("16.2", "medium", "Addition of HBr to propene in the absence of peroxide gives mainly:",
  ["2-bromopropane", "1-bromopropane", "1,2-dibromopropane", "propane"], "By Markovnikov's rule hydrogen adds to the carbon that already has more hydrogens."),
 ("16.2", "easy", "When ethene is passed through cold, dilute alkaline KMnO₄ solution, the product is:",
  ["ethane-1,2-diol", "ethanol", "ethanal", "ethanoic acid"], "Baeyer's reagent adds two OH groups across the double bond and loses its purple colour."),
 ("16.3", "hard", "Which compound gives a white precipitate with ammoniacal silver nitrate solution?",
  ["Ethyne", "Ethene", "Ethane", "But-2-yne"], "Only terminal alkynes have an acidic ≡C–H hydrogen that forms silver acetylide."),
 ("16.4", "medium", "Benzene mainly undergoes:",
  ["electrophilic substitution reactions", "nucleophilic substitution reactions", "electrophilic addition reactions", "free radical addition reactions"],
  "Substitution keeps the stable delocalized π electron system of the ring."),
], SHORT=[
 ("16.1", "easy", "Why are alkanes called paraffins?",
  "The word paraffin means little affinity. Alkanes contain only strong, non-polar C–C and C–H single bonds, so they are unreactive towards acids, bases, oxidizing and reducing agents under ordinary conditions. They react only under special conditions such as high temperature or light, so they are called paraffins."),
 ("16.2", "medium", "What is ozonolysis? Give the products of ozonolysis of propene.",
  "Ozonolysis is the reaction of an alkene with ozone to form an ozonide, which is then broken by zinc and water to give aldehydes and/or ketones. The C=C bond is cleaved and each carbon becomes a C=O group, so it helps locate the double bond. Propene: CH₃CH=CH₂ + O₃ → ozonide; ozonide + Zn/H₂O → CH₃CHO (ethanal) + HCHO (methanal) + ZnO."),
 ("16.3", "hard", "Why are the hydrogen atoms of ethyne acidic while those of ethane are not?",
  "In ethyne each carbon is sp hybridized. An sp orbital has 50% s character, so its electrons are held close to the nucleus and the carbon behaves as more electronegative. The C–H bond electrons are pulled towards carbon, so the hydrogen can be removed as H⁺ by strong bases or metals such as Na (forming sodium acetylide). In ethane the carbon is sp³ (25% s character), so its hydrogens are not acidic."),
 ("16.4", "hard", "Benzene contains three double bonds in its Kekulé structure, yet it does not undergo addition reactions easily. Explain.",
  "The six π electrons of benzene are not fixed in three double bonds; they are delocalized over all six carbon atoms above and below the plane of the ring. All C–C bonds are equal (139 pm). This delocalization (resonance) gives benzene extra stability, its resonance energy being about 150 kJ mol⁻¹. Addition would destroy this delocalized system, so benzene prefers substitution reactions that keep the aromatic ring intact."),
], LONG=[
 ("16.1", "medium", "a", "Draw the structural formulas of all the structural isomers of hexane (C₆H₁₄) and give the IUPAC name of each.",
  "C₆H₁₄ has five structural isomers:\n"
  "1. CH₃–CH₂–CH₂–CH₂–CH₂–CH₃: hexane.\n"
  "2. CH₃–CH(CH₃)–CH₂–CH₂–CH₃: 2-methylpentane.\n"
  "3. CH₃–CH₂–CH(CH₃)–CH₂–CH₃: 3-methylpentane.\n"
  "4. CH₃–C(CH₃)₂–CH₂–CH₃: 2,2-dimethylbutane.\n"
  "5. CH₃–CH(CH₃)–CH(CH₃)–CH₃: 2,3-dimethylbutane.\n"
  "In each name the longest continuous chain is chosen as the parent and numbered from the end nearer the branch, so that substituents get the lowest numbers. These are chain isomers."),
 ("16.1", "medium", "a", "Write the structural formulas and molecular formulas of: (i) 2,2,4-trimethylpentane (ii) 3-ethyl-2-methylhexane (iii) methylcyclopentane (iv) 1,2-dimethylcyclohexane (v) cyclobutane",
  "(i) 2,2,4-trimethylpentane: (CH₃)₃C–CH₂–CH(CH₃)–CH₃; C₈H₁₈.\n"
  "(ii) 3-ethyl-2-methylhexane: CH₃–CH(CH₃)–CH(C₂H₅)–CH₂–CH₂–CH₃; C₉H₂₀.\n"
  "(iii) methylcyclopentane: a five-membered ring of CH₂ groups in which one carbon is CH bearing a –CH₃ group; C₆H₁₂.\n"
  "(iv) 1,2-dimethylcyclohexane: a six-membered carbon ring with –CH₃ groups on two adjacent ring carbons; C₈H₁₆.\n"
  "(v) cyclobutane: four CH₂ groups joined in a square ring; C₄H₈.\n"
  "The alkanes (i) and (ii) fit CₙH₂ₙ₊₂, while the cycloalkanes (iii)–(v) fit CₙH₂ₙ."),
 ("16.4", "hard", "a", "Discuss the structure of benzene. Explain the Kekulé structure, resonance, the orbital picture and the evidence for the stability of benzene.",
  "Molecular formula C₆H₆, a highly unsaturated formula, yet benzene does not behave like an alkene.\n"
  "Kekulé structure (1865): a six-membered ring of carbon atoms with alternate single and double bonds, each carbon bearing one hydrogen. It could not explain why benzene gives only one ortho-disubstituted product or why it resists addition. Kekulé proposed that the double bonds keep shifting.\n"
  "Resonance: benzene is a resonance hybrid of the two Kekulé structures; the real structure lies between them, with all C–C bonds equal (139 pm, between C–C 154 pm and C=C 134 pm).\n"
  "Orbital picture: each carbon is sp² hybridized and forms three σ bonds (two C–C, one C–H) in one plane at 120°, so the ring is a flat regular hexagon. Each carbon has one unhybridized p orbital perpendicular to the plane; these six p orbitals overlap sideways to form a continuous π electron cloud above and below the ring, holding six delocalized electrons.\n"
  "Stability: the measured heat of hydrogenation of benzene (about 208 kJ mol⁻¹) is about 150 kJ mol⁻¹ less than that expected for three C=C bonds (3 × 119.5 ≈ 359 kJ mol⁻¹). This resonance energy explains why benzene prefers electrophilic substitution to addition."),
 ("16.2", "medium", "b", "Describe the preparation of alkenes by (i) dehydration of alcohols and (ii) dehydrohalogenation of alkyl halides. State Saytzeff's rule.",
  "(i) Dehydration of alcohols: an alcohol heated with concentrated H₂SO₄ (about 170 °C for ethanol) or passed over heated Al₂O₃ (about 350 °C) loses water: CH₃CH₂OH → CH₂=CH₂ + H₂O.\n"
  "(ii) Dehydrohalogenation: an alkyl halide heated with alcoholic KOH loses HX: CH₃CH₂Br + KOH(alc) → CH₂=CH₂ + KBr + H₂O.\n"
  "Saytzeff's rule: when more than one alkene can form in an elimination, the main product is the more substituted alkene, i.e. hydrogen is removed from the β-carbon having fewer hydrogens. Example: 2-bromobutane with alcoholic KOH gives mainly but-2-ene (about 80%) and less but-1-ene."),
])

# ---------------------------------------------------------------- 17 Alkyl Halides and Amines
U[17] = dict(MCQ=[
 ("17.1", "easy", "(CH₃)₃C–Br is an example of a:",
  ["tertiary alkyl halide", "primary alkyl halide", "secondary alkyl halide", "aryl halide"],
  "The carbon carrying bromine is attached to three other carbon atoms."),
 ("17.1", "medium", "Grignard reagents are prepared by reacting an alkyl halide with magnesium in:",
  ["dry ether", "water", "ethanol", "aqueous NaOH"], "Water or alcohol would destroy RMgX, so dry ether is used."),
 ("17.2", "medium", "The rate of an SN2 reaction depends on the concentration of:",
  ["both the alkyl halide and the nucleophile", "the alkyl halide only", "the nucleophile only", "the solvent only"],
  "Both species take part in the single slow step, so rate = k[RX][Nu⁻]."),
 ("17.2", "medium", "An SN2 reaction at a chiral carbon atom gives a product with:",
  ["inversion of configuration", "retention of configuration", "complete racemization", "no change in structure"],
  "The nucleophile attacks from the side opposite the leaving group (Walden inversion)."),
 ("17.3", "hard", "Which statement about the E2 mechanism is correct?",
  ["It takes place in a single step", "It forms a carbocation intermediate", "Its rate depends only on the alkyl halide", "It is favoured by weak bases"],
  "In E2 the base removes a β-hydrogen as the halide leaves, all in one step."),
 ("17.4", "medium", "A primary amine heated with chloroform and alcoholic KOH gives a foul-smelling:",
  ["isocyanide", "nitrile", "amide", "nitro compound"], "This is the carbylamine test: RNH₂ + CHCl₃ + 3KOH → RNC + 3KCl + 3H₂O."),
], SHORT=[
 ("17.1", "easy", "How are alkyl halides classified? Give one example of each class.",
  "Alkyl halides are classified by the number of carbon atoms attached to the carbon bearing the halogen. Primary (1°): that carbon is joined to one carbon, e.g. CH₃CH₂Cl (chloroethane). Secondary (2°): joined to two carbons, e.g. CH₃CHBrCH₃ (2-bromopropane). Tertiary (3°): joined to three carbons, e.g. (CH₃)₃CCl (2-chloro-2-methylpropane)."),
 ("17.2", "medium", "Why do tertiary alkyl halides react mainly by the SN1 mechanism while primary alkyl halides react by SN2?",
  "Tertiary alkyl halides ionize to give tertiary carbocations, which are stabilized by the electron-releasing (+I) effect and hyperconjugation of three alkyl groups, and the three bulky groups block backside attack; so SN1 is preferred. Primary alkyl halides would form very unstable primary carbocations, but their carbon is not crowded, so the nucleophile can easily attack from the back side; hence they react by SN2."),
 ("17.3", "medium", "What conditions favour elimination rather than substitution when an alkyl halide reacts with a base?",
  "Elimination is favoured by: (i) a strong and bulky base, e.g. alcoholic KOH or potassium tert-butoxide; (ii) a less polar solvent such as alcohol instead of water; (iii) high temperature; (iv) tertiary or secondary alkyl halides. For example, ethyl bromide with aqueous KOH gives ethanol (substitution), but with alcoholic KOH on heating gives ethene (elimination)."),
 ("17.4", "hard", "Why are aliphatic amines stronger bases than ammonia, whereas aniline is a weaker base than ammonia?",
  "Basicity depends on how freely the lone pair on nitrogen is available to accept a proton. In aliphatic amines (e.g. CH₃NH₂) alkyl groups push electrons towards nitrogen (+I effect), increasing the electron density on nitrogen, so they are stronger bases than NH₃. In aniline the lone pair on nitrogen is delocalized into the benzene ring by resonance, so it is less available, and aniline is a weaker base than ammonia."),
], LONG=[
 ("17.2", "medium", "b", "Explain the SN1 mechanism with a suitable example. Give its rate equation and the stereochemistry of the product.",
  "SN1 means unimolecular nucleophilic substitution. Example: hydrolysis of tert-butyl bromide by aqueous OH⁻.\n"
  "Step 1 (slow, rate-determining): the C–Br bond breaks heterolytically to give a planar carbocation: (CH₃)₃C–Br → (CH₃)₃C⁺ + Br⁻.\n"
  "Step 2 (fast): the nucleophile attacks the carbocation: (CH₃)₃C⁺ + OH⁻ → (CH₃)₃C–OH.\n"
  "Rate = k[(CH₃)₃CBr]; first order, independent of [OH⁻].\n"
  "Stereochemistry: the carbocation is planar (sp²), so the nucleophile can attack from either face. A chiral substrate gives a mixture of retention and inversion products, i.e. racemization.\n"
  "SN1 is favoured by tertiary alkyl halides, weak nucleophiles and polar protic solvents."),
 ("17.2", "hard", "b", "Explain the SN2 mechanism with a suitable example. Describe the transition state and why the configuration is inverted.",
  "SN2 means bimolecular nucleophilic substitution. Example: CH₃Br + OH⁻ → CH₃OH + Br⁻.\n"
  "The OH⁻ ion attacks the carbon from the side opposite to bromine (backside attack). The C–O bond forms as the C–Br bond breaks, in one step.\n"
  "Transition state: HO···CH₃···Br, in which carbon is partly bonded to both OH and Br; the three hydrogens lie in a plane, carbon is pentacoordinate and the negative charge is spread over OH and Br.\n"
  "As Br⁻ leaves, the three hydrogens flip to the other side like an umbrella turning inside out, so the product has the inverted configuration (Walden inversion).\n"
  "Rate = k[CH₃Br][OH⁻]; second order. SN2 is favoured by methyl and primary halides, strong nucleophiles and polar aprotic solvents."),
 ("17.3", "medium", "b", "Describe the E1 and E2 mechanisms of elimination with one example of each.",
  "E2 (bimolecular elimination): one-step reaction. Example: CH₃CH₂Br heated with alcoholic KOH. The base (C₂H₅O⁻ or OH⁻) removes a β-hydrogen while the C–Br bond breaks and the C=C bond forms at the same time: HO⁻ + H–CH₂–CH₂–Br → CH₂=CH₂ + H₂O + Br⁻. Rate = k[RX][base]; second order; favoured by strong bases and primary or secondary halides; H and Br are anti to each other.\n"
  "E1 (unimolecular elimination): two steps. Example: (CH₃)₃CBr in ethanol on heating. Step 1 (slow): (CH₃)₃CBr → (CH₃)₃C⁺ + Br⁻. Step 2 (fast): the base removes a β-hydrogen from the carbocation: (CH₃)₃C⁺ → CH₂=C(CH₃)₂ + H⁺. Rate = k[RX]; first order; favoured by tertiary halides and weak bases; it competes with SN1."),
 ("17.1", "medium", "a", "What are Grignard reagents? How are they prepared? Show with equations how a Grignard reagent is used to prepare a primary alcohol, a secondary alcohol, a tertiary alcohol and a carboxylic acid.",
  "Grignard reagents are alkylmagnesium halides, RMgX, in which the C–Mg bond is highly polar (carbon carries a partial negative charge), so the alkyl group acts as a nucleophile.\n"
  "Preparation: an alkyl halide is treated with magnesium turnings in dry ether: CH₃Br + Mg → CH₃MgBr (dry ether). Moisture must be excluded because RMgX + H₂O → RH + Mg(OH)X.\n"
  "Reactions (adduct then hydrolysis with dilute acid):\n"
  "Primary alcohol (from methanal): HCHO + CH₃MgBr → CH₃CH₂OMgBr; + H₂O/H⁺ → CH₃CH₂OH (ethanol).\n"
  "Secondary alcohol (from another aldehyde): CH₃CHO + CH₃MgBr → (CH₃)₂CHOMgBr; + H₂O/H⁺ → (CH₃)₂CHOH (propan-2-ol).\n"
  "Tertiary alcohol (from a ketone): CH₃COCH₃ + CH₃MgBr → (CH₃)₃COMgBr; + H₂O/H⁺ → (CH₃)₃COH (2-methylpropan-2-ol).\n"
  "Carboxylic acid (from CO₂): CO₂ + CH₃MgBr → CH₃COOMgBr; + H₂O/H⁺ → CH₃COOH (ethanoic acid)."),
])

# ---------------------------------------------------------------- 18 Alcohols, Phenols and Ethers
U[18] = dict(MCQ=[
 ("18.1", "easy", "Ethanol, CH₃CH₂OH, is a:",
  ["primary alcohol", "secondary alcohol", "tertiary alcohol", "dihydric alcohol"], "The carbon carrying –OH is attached to only one other carbon."),
 ("18.1", "medium", "Lucas reagent is a mixture of:",
  ["anhydrous ZnCl₂ and concentrated HCl", "conc. H₂SO₄ and conc. HNO₃", "K₂Cr₂O₇ and dilute H₂SO₄", "ammoniacal AgNO₃ and NaOH"],
  "It converts alcohols to alkyl chlorides, fastest for tertiary alcohols."),
 ("18.1", "medium", "Oxidation of propan-2-ol with acidified potassium dichromate gives:",
  ["propanone", "propanal", "propanoic acid", "propene"], "A secondary alcohol is oxidized to a ketone."),
 ("18.1", "easy", "In the fermentation of glucose to ethanol, the enzyme that acts is:",
  ["zymase", "invertase", "diastase", "pepsin"], "Zymase from yeast converts glucose into ethanol and carbon dioxide."),
 ("18.2", "easy", "Phenol is also known as:",
  ["carbolic acid", "picric acid", "wood spirit", "oil of wintergreen"], "Phenol was first obtained from coal tar and called carbolic acid."),
 ("18.2", "medium", "Phenol reacts with bromine water to give a white precipitate of:",
  ["2,4,6-tribromophenol", "2-bromophenol", "4-bromophenol", "bromobenzene"], "The –OH group strongly activates the ortho and para positions."),
 ("18.3", "hard", "Which of the following reacts with aqueous sodium hydroxide?",
  ["Phenol", "Ethanol", "Methanol", "Propan-2-ol"], "Phenol is acidic enough to form sodium phenoxide; alcohols are not."),
 ("18.4", "medium", "Williamson's synthesis is used to prepare:",
  ["ethers", "esters", "aldehydes", "alkenes"], "A sodium alkoxide reacts with an alkyl halide: RONa + R′X → ROR′ + NaX."),
], SHORT=[
 ("18.1", "medium", "Ethanol and dimethyl ether have the same molecular formula, C₂H₆O, but ethanol boils at 78 °C and dimethyl ether at −24 °C. Explain.",
  "Ethanol has an –OH group, so its molecules are associated through intermolecular hydrogen bonds (O–H···O). Extra energy is needed to break these bonds, so its boiling point is high. Dimethyl ether has no hydrogen bonded to oxygen, so its molecules cannot form hydrogen bonds with each other; only weak dipole–dipole and van der Waals forces act, and it boils at a much lower temperature."),
 ("18.2", "hard", "Why is phenol more acidic than ethanol?",
  "When phenol loses H⁺ it forms the phenoxide ion, whose negative charge is delocalized into the benzene ring by resonance, so the ion is stabilized and phenol ionizes more readily. The ethoxide ion formed from ethanol has no resonance; moreover the ethyl group pushes electrons (+I effect) onto oxygen, making the ion less stable. Hence phenol (Ka ≈ 1 × 10⁻¹⁰) is more acidic than ethanol."),
 ("18.3", "medium", "Give two chemical tests to distinguish between ethanol and phenol.",
  "(i) Ferric chloride test: phenol gives a violet colour with neutral FeCl₃ solution; ethanol gives no colour. (ii) Bromine water test: phenol decolourizes bromine water and gives a white precipitate of 2,4,6-tribromophenol; ethanol does not. (Also, ethanol gives a yellow precipitate of iodoform when warmed with I₂ and NaOH; phenol does not.)"),
 ("18.4", "easy", "Why are ethers commonly used as solvents in organic reactions?",
  "Ethers are fairly unreactive because the C–O–C linkage is not attacked by bases, dilute acids, metals or most oxidizing and reducing agents. They dissolve many organic compounds, are volatile and easy to remove, and the lone pairs on oxygen can stabilize reagents such as Grignard reagents. So diethyl ether is a good solvent for many reactions."),
], LONG=[
 ("18.3", "medium", "a", "Compare alcohols and phenols with respect to acidity and their reactions with sodium metal, sodium hydroxide, ferric chloride and bromine water. Give equations where possible.",
  "Acidity: both are weak acids, but phenol (Ka ≈ 10⁻¹⁰) is much more acidic than ethanol (Ka ≈ 10⁻¹⁶) because the phenoxide ion is stabilized by resonance while the alkoxide ion is destabilized by the +I effect of the alkyl group.\n"
  "Sodium metal: both react and liberate hydrogen: 2C₂H₅OH + 2Na → 2C₂H₅ONa + H₂; 2C₆H₅OH + 2Na → 2C₆H₅ONa + H₂.\n"
  "Sodium hydroxide: phenol reacts to form sodium phenoxide and water: C₆H₅OH + NaOH → C₆H₅ONa + H₂O. Ethanol does not react with NaOH.\n"
  "Ferric chloride: phenol gives a violet colour with neutral FeCl₃ due to a complex; alcohols give no colour.\n"
  "Bromine water: phenol gives a white precipitate at once without a catalyst: C₆H₅OH + 3Br₂ → C₆H₂Br₃OH + 3HBr. Alcohols do not react.\n"
  "Other differences: alcohols are oxidized to aldehydes, ketones or acids, give esters readily with acids and alkyl halides with HX; the C–O bond of phenol is strong (partial double bond character) and is not replaced by halogen."),
 ("18.1", "medium", "a", "Describe the industrial preparation of ethanol by fermentation of molasses. Give the steps, enzymes, conditions and equations.",
  "Raw material: molasses, the dark syrup left after crystallization of sugar, containing about 50–60% sucrose.\n"
  "1. Dilution: molasses is diluted with water to about 8–10% sugar; a little ammonium sulphate or phosphate is added as food for yeast and the solution is made slightly acidic (pH 4–5) with dilute H₂SO₄ to check unwanted bacteria.\n"
  "2. Fermentation: yeast is added and the mixture is kept at about 25–35 °C for 2–3 days. Invertase from yeast hydrolyses sucrose: C₁₂H₂₂O₁₁ + H₂O → C₆H₁₂O₆ (glucose) + C₆H₁₂O₆ (fructose). Zymase then converts these hexoses: C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂. CO₂ is collected as a by-product.\n"
  "3. Distillation: the fermented liquor (wash, about 8–10% ethanol) is fractionally distilled to give rectified spirit (about 95.6% ethanol, an azeotrope with water).\n"
  "4. Absolute alcohol: the remaining water is removed by heating with quicklime and redistilling, or by azeotropic distillation with benzene, giving 100% ethanol."),
 ("18.1", "hard", "a", "How can primary, secondary and tertiary alcohols be distinguished from one another? Explain the Lucas test and the oxidation test with equations.",
  "1. Lucas test: the alcohol is shaken with Lucas reagent (anhydrous ZnCl₂ in conc. HCl) at room temperature. The alkyl chloride formed is insoluble and makes the solution cloudy.\n"
  "Tertiary: cloudiness appears at once: (CH₃)₃COH + HCl → (CH₃)₃CCl + H₂O.\n"
  "Secondary: cloudiness appears in about 5 minutes: (CH₃)₂CHOH + HCl → (CH₃)₂CHCl + H₂O.\n"
  "Primary: no cloudiness at room temperature (only on heating).\n"
  "2. Oxidation with acidified K₂Cr₂O₇ (orange to green when oxidation occurs):\n"
  "Primary alcohol → aldehyde → carboxylic acid: CH₃CH₂OH + [O] → CH₃CHO + H₂O; CH₃CHO + [O] → CH₃COOH. The aldehyde reduces Tollens' reagent.\n"
  "Secondary alcohol → ketone: (CH₃)₂CHOH + [O] → CH₃COCH₃ + H₂O. The ketone does not reduce Tollens' reagent.\n"
  "Tertiary alcohol: not oxidized under these conditions, so the orange colour remains."),
 ("18.2", "medium", "b", "Describe the nitration and bromination of phenol under different conditions. Give equations.",
  "The –OH group activates the benzene ring and directs incoming groups to ortho and para positions.\n"
  "Nitration with dilute HNO₃ at room temperature gives a mixture of o-nitrophenol and p-nitrophenol: C₆H₅OH + HNO₃ → o-O₂NC₆H₄OH + H₂O (and the para isomer). The two are separated by steam distillation (o-isomer is volatile due to intramolecular hydrogen bonding).\n"
  "Nitration with concentrated HNO₃ (with conc. H₂SO₄) gives 2,4,6-trinitrophenol (picric acid): C₆H₅OH + 3HNO₃ → C₆H₂(NO₂)₃OH + 3H₂O.\n"
  "Bromination with bromine water gives a white precipitate of 2,4,6-tribromophenol: C₆H₅OH + 3Br₂ → C₆H₂Br₃OH + 3HBr.\n"
  "Bromination with bromine in a non-polar solvent (CS₂ or CCl₄) at low temperature gives mainly monobromophenols (o- and p-bromophenol)."),
])

# ---------------------------------------------------------------- 19 Carbonyl Compounds I
U[19] = dict(MCQ=[
 ("19.1", "easy", "Formalin is a 40% aqueous solution of:",
  ["methanal", "ethanal", "propanone", "methanol"], "Formalin is used to preserve biological specimens."),
 ("19.3", "medium", "The characteristic reactions of aldehydes and ketones are:",
  ["nucleophilic addition reactions", "electrophilic substitution reactions", "nucleophilic substitution reactions", "free radical substitution reactions"],
  "The electron-poor carbonyl carbon is attacked by nucleophiles."),
 ("19.4", "easy", "Tollens' reagent is:",
  ["ammoniacal silver nitrate solution", "alkaline copper sulphate with tartrate", "acidified potassium dichromate", "2,4-dinitrophenylhydrazine"],
  "Aldehydes reduce it to metallic silver, forming a silver mirror."),
 ("19.4", "medium", "Which of the following gives a positive iodoform test?",
  ["Ethanal", "Methanal", "Propanal", "Benzaldehyde"], "Ethanal contains the CH₃CO– group needed for the iodoform test."),
 ("19.3", "hard", "Which compound undergoes the Cannizzaro reaction?",
  ["Methanal", "Ethanal", "Propanal", "Propanone"], "The Cannizzaro reaction needs an aldehyde with no α-hydrogen."),
 ("19.1", "medium", "Propanal and propanone are:",
  ["functional group isomers", "chain isomers", "position isomers", "geometric isomers"], "Both are C₃H₆O but one is an aldehyde and the other a ketone."),
], SHORT=[
 ("19.1", "easy", "Why is the carbonyl group polar? What are the consequences of this polarity?",
  "Oxygen is more electronegative than carbon, so the electrons of the C=O bond, especially the mobile π electrons, are pulled towards oxygen. Carbon gets a partial positive charge and oxygen a partial negative charge (Cδ⁺=Oδ⁻). As a result the carbonyl carbon is attacked by nucleophiles (nucleophilic addition), and carbonyl compounds have higher boiling points than alkanes of similar mass due to dipole–dipole forces."),
 ("19.3", "medium", "What is aldol condensation? Give an example.",
  "Aldehydes or ketones having at least one α-hydrogen react with each other in the presence of dilute alkali to form a β-hydroxy aldehyde or ketone, called an aldol. Example: 2CH₃CHO → CH₃CH(OH)CH₂CHO (3-hydroxybutanal) with dilute NaOH. On heating, the aldol loses water to give an α,β-unsaturated aldehyde: CH₃CH(OH)CH₂CHO → CH₃CH=CHCHO + H₂O (but-2-enal)."),
 ("19.4", "medium", "How will you distinguish between ethanal and propanone by a chemical test?",
  "Tollens' test: warm each with ammoniacal silver nitrate. Ethanal reduces it and forms a silver mirror: CH₃CHO + 2[Ag(NH₃)₂]⁺ + 3OH⁻ → CH₃COO⁻ + 2Ag + 4NH₃ + 2H₂O. Propanone gives no silver mirror. Similarly, ethanal gives a brick-red precipitate of Cu₂O with Fehling's solution, but propanone does not."),
 ("19.1", "hard", "Why are aldehydes more reactive than ketones towards nucleophilic addition?",
  "(i) Electronic reason: alkyl groups release electrons (+I effect). A ketone has two alkyl groups, which reduce the positive charge on the carbonyl carbon more than the single alkyl group of an aldehyde, so the ketone carbon is less attractive to nucleophiles. (ii) Steric reason: two alkyl groups in a ketone crowd the carbonyl carbon and hinder the approach of the nucleophile, while an aldehyde has a small hydrogen on that carbon."),
], LONG=[
 ("19.1", "hard", "b", "Explain the types of structural isomerism shown by aldehydes and ketones, using the compounds of molecular formulas C₄H₈O and C₅H₁₀O as examples.",
  "1. Chain isomerism: butanal CH₃CH₂CH₂CHO and 2-methylpropanal (CH₃)₂CHCHO (both C₄H₈O).\n"
  "2. Functional group isomerism: aldehydes and ketones with the same formula, e.g. butanal CH₃CH₂CH₂CHO and butanone CH₃COCH₂CH₃ (C₄H₈O).\n"
  "3. Position isomerism (in ketones): pentan-2-one CH₃COCH₂CH₂CH₃ and pentan-3-one CH₃CH₂COCH₂CH₃ (C₅H₁₀O).\n"
  "4. Metamerism (in ketones): different alkyl groups on the two sides of the C=O group; pentan-2-one (methyl and propyl) and pentan-3-one (two ethyl groups) are also metamers.\n"
  "Aldehydes cannot show position isomerism of the –CHO group because it is always at the end of the chain (C-1)."),
 ("19.3", "medium", "b", "Write equations for the reactions of ethanal with (i) HCN (ii) sodium bisulphite (iii) hydrogen in the presence of nickel (iv) 2,4-dinitrophenylhydrazine. Name the products.",
  "(i) CH₃CHO + HCN → CH₃CH(OH)CN; ethanal cyanohydrin (2-hydroxypropanenitrile).\n"
  "(ii) CH₃CHO + NaHSO₃ → CH₃CH(OH)SO₃Na; ethanal sodium bisulphite adduct (white crystalline).\n"
  "(iii) CH₃CHO + H₂ → CH₃CH₂OH (Ni, heat); ethanol.\n"
  "(iv) CH₃CHO + H₂NNHC₆H₃(NO₂)₂ → CH₃CH=NNHC₆H₃(NO₂)₂ + H₂O; ethanal 2,4-dinitrophenylhydrazone, an orange-yellow precipitate used to identify carbonyl compounds.\n"
  "(i), (ii) and (iii) are addition reactions; (iv) is addition followed by loss of water (condensation)."),
 ("19.2", "medium", "b", "How are aldehydes and ketones prepared by (i) oxidation of alcohols (ii) dehydrogenation of alcohols (iii) ozonolysis of alkenes? Give one equation for each.",
  "(i) Oxidation with acidified K₂Cr₂O₇: primary alcohols give aldehydes, which are distilled off at once to stop further oxidation: CH₃CH₂OH + [O] → CH₃CHO + H₂O. Secondary alcohols give ketones: CH₃CH(OH)CH₃ + [O] → CH₃COCH₃ + H₂O.\n"
  "(ii) Dehydrogenation: vapours of the alcohol are passed over heated copper at about 300 °C: CH₃CH₂OH → CH₃CHO + H₂; (CH₃)₂CHOH → CH₃COCH₃ + H₂. (Industrially, methanal is made by passing methanol vapour and air over heated silver or copper.)\n"
  "(iii) Ozonolysis: the alkene is treated with ozone and the ozonide is decomposed with Zn and water: (CH₃)₂C=CHCH₃ + O₃ → ozonide; ozonide + Zn/H₂O → CH₃COCH₃ + CH₃CHO + ZnO."),
 ("19.3", "hard", "a", "Describe the mechanism of nucleophilic addition to the carbonyl group, taking the base-catalysed addition of HCN to ethanal as an example. Why is a little base needed? Explain why the product of addition of HCN to ethanal is useful.",
  "The carbonyl group is polar (Cδ⁺=Oδ⁻), so a nucleophile attacks the carbon.\n"
  "Step 1 (formation of nucleophile): HCN is a weak acid; a little base (e.g. OH⁻ or KCN) produces cyanide ions: HCN + OH⁻ ⇌ CN⁻ + H₂O.\n"
  "Step 2 (slow): CN⁻ attacks the carbonyl carbon; the π electrons move to oxygen, giving a tetrahedral alkoxide ion: CH₃CHO + CN⁻ → CH₃CH(O⁻)CN. The carbon changes from sp² (planar) to sp³ (tetrahedral).\n"
  "Step 3 (fast): the alkoxide ion takes a proton from HCN or water: CH₃CH(O⁻)CN + HCN → CH₃CH(OH)CN + CN⁻, regenerating CN⁻.\n"
  "Role of base: HCN alone gives very few CN⁻ ions and the reaction is very slow; the base increases [CN⁻], the actual nucleophile.\n"
  "Use: cyanohydrins are useful intermediates; on acid hydrolysis CH₃CH(OH)CN gives 2-hydroxypropanoic acid (lactic acid), CH₃CH(OH)COOH, so the reaction adds one carbon atom to the chain."),
])

# ---------------------------------------------------------------- 20 Carbonyl Compounds II
U[20] = dict(MCQ=[
 ("20.1", "easy", "The IUPAC name of formic acid, HCOOH, is:",
  ["methanoic acid", "ethanoic acid", "methanol", "formaldehyde"], "HCOOH has one carbon atom and a carboxyl group."),
 ("20.2", "easy", "Carboxylic acids react with sodium bicarbonate solution to give effervescence of:",
  ["carbon dioxide", "hydrogen", "oxygen", "carbon monoxide"], "RCOOH + NaHCO₃ → RCOONa + H₂O + CO₂."),
 ("20.2", "hard", "Which of the following is the strongest acid?",
  ["CCl₃COOH", "CH₂ClCOOH", "CH₃COOH", "CH₃CH₂COOH"], "Three electron-withdrawing chlorine atoms stabilize the carboxylate ion the most."),
 ("20.3", "easy", "An ester is formed when a carboxylic acid is heated with an alcohol in the presence of:",
  ["concentrated H₂SO₄", "aqueous NaOH", "ammoniacal AgNO₃", "zinc dust"], "Concentrated H₂SO₄ catalyses esterification and removes water."),
 ("20.3", "hard", "The acid derivative most reactive towards nucleophilic acyl substitution is:",
  ["acyl chloride", "acid amide", "ester", "acid anhydride"], "Chloride is the best leaving group among these."),
 ("20.2", "medium", "Reduction of ethanoic acid with LiAlH₄ gives:",
  ["ethanol", "ethanal", "ethane", "methanol"], "LiAlH₄ reduces a carboxylic acid to a primary alcohol."),
], SHORT=[
 ("20.1", "easy", "Why do carboxylic acids have higher boiling points than alcohols of comparable molecular mass?",
  "Carboxylic acid molecules form strong hydrogen bonds between the –OH of one molecule and the C=O of another. Two molecules join by two hydrogen bonds to form a cyclic dimer, which persists even in the vapour state. This doubles the effective molecular mass and needs more energy to separate the molecules, so acids boil higher; e.g. ethanoic acid (118 °C) boils higher than propan-1-ol (97 °C)."),
 ("20.2", "medium", "Why are carboxylic acids more acidic than alcohols?",
  "When a carboxylic acid loses H⁺, it forms a carboxylate ion (RCOO⁻) whose negative charge is delocalized equally over two oxygen atoms by resonance, making the ion stable. The alkoxide ion (RO⁻) from an alcohol has its charge on one oxygen only and is further destabilized by the +I effect of the alkyl group. So carboxylic acids ionize more and are stronger acids."),
 ("20.2", "medium", "What mass of sodium hydroxide is needed to neutralize 6.0 g of ethanoic acid completely? (C = 12, H = 1, O = 16, Na = 23)",
  "CH₃COOH + NaOH → CH₃COONa + H₂O (1 : 1).\n"
  "Molar mass of CH₃COOH = 60 g mol⁻¹, so moles = 6.0 / 60 = 0.10 mol.\n"
  "Moles of NaOH needed = 0.10 mol; molar mass of NaOH = 40 g mol⁻¹.\n"
  "Mass of NaOH = 0.10 × 40 = 4.0 g."),
 ("20.3", "medium", "What is saponification? Give an equation.",
  "Saponification is the hydrolysis of an ester by heating with an aqueous alkali (NaOH or KOH), giving an alcohol and the salt of the carboxylic acid. Example: CH₃COOC₂H₅ + NaOH → CH₃COONa + C₂H₅OH. When fats or oils (glyceryl esters of fatty acids) are saponified, glycerol and soap (sodium salts of fatty acids) are formed, which is how soap is made."),
], LONG=[
 ("20.3", "hard", "a", "What are the functional derivatives of carboxylic acids? Describe the preparation of an acid chloride, an acid anhydride, an ester and an amide from ethanoic acid, with equations.",
  "Functional derivatives are compounds in which the –OH of the carboxyl group is replaced by another group: acyl halides (–Cl), anhydrides (–OCOR), esters (–OR′) and amides (–NH₂). All contain the acyl group RCO–.\n"
  "Acid chloride: CH₃COOH + PCl₅ → CH₃COCl + POCl₃ + HCl (or 3CH₃COOH + PCl₃ → 3CH₃COCl + H₃PO₃; or with SOCl₂: CH₃COOH + SOCl₂ → CH₃COCl + SO₂ + HCl).\n"
  "Acid anhydride: two molecules lose water on heating with P₂O₅: 2CH₃COOH → (CH₃CO)₂O + H₂O; or CH₃COCl + CH₃COONa → (CH₃CO)₂O + NaCl.\n"
  "Ester: CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O (conc. H₂SO₄, heat); ethyl ethanoate has a fruity smell.\n"
  "Amide: the ammonium salt is heated: CH₃COOH + NH₃ → CH₃COONH₄; CH₃COONH₄ → CH₃CONH₂ + H₂O (ethanamide). Or CH₃COCl + 2NH₃ → CH₃CONH₂ + NH₄Cl.\n"
  "Order of reactivity: acyl chloride > anhydride > ester > amide."),
 ("20.1", "medium", "b", "How is ethanoic acid prepared by (i) oxidation of ethanol (ii) hydrolysis of methyl cyanide (iii) carbonation of a Grignard reagent? Give equations.",
  "(i) Ethanol is oxidized with acidified K₂Cr₂O₇ (or KMnO₄) under reflux: CH₃CH₂OH + 2[O] → CH₃COOH + H₂O (via ethanal).\n"
  "(ii) Methyl cyanide (ethanenitrile) is boiled with dilute acid: CH₃CN + 2H₂O + H⁺ → CH₃COOH + NH₄⁺.\n"
  "(iii) Methylmagnesium bromide reacts with dry CO₂ (dry ice) and the adduct is hydrolysed with dilute acid: CH₃MgBr + CO₂ → CH₃COOMgBr; CH₃COOMgBr + H₂O → CH₃COOH + Mg(OH)Br.\n"
  "Methods (ii) and (iii) increase the carbon chain by one carbon atom."),
])

# ---------------------------------------------------------------- 21 Biochemistry
U[21] = dict(MCQ=[
 ("21.1", "easy", "Glucose is classified as an:",
  ["aldohexose", "ketohexose", "aldopentose", "ketopentose"], "Glucose has six carbon atoms and an aldehyde group."),
 ("21.1", "medium", "Hydrolysis of sucrose gives:",
  ["glucose and fructose", "glucose only", "glucose and galactose", "fructose only"], "Sucrose is a disaccharide of one glucose and one fructose unit."),
 ("21.1", "medium", "The storage polysaccharide found in the liver and muscles of animals is:",
  ["glycogen", "starch", "cellulose", "sucrose"], "Animals store glucose as glycogen."),
 ("21.2", "easy", "Proteins are polymers of:",
  ["α-amino acids", "monosaccharides", "fatty acids", "nucleotides"], "Amino acids are joined by peptide bonds to form proteins."),
 ("21.2", "easy", "The peptide linkage is:",
  ["–CO–NH–", "–CO–O–", "–O–", "–NH–NH–"], "It forms between the –COOH of one amino acid and the –NH₂ of the next."),
 ("21.3", "easy", "Fats and oils are esters of glycerol with:",
  ["long-chain fatty acids", "amino acids", "phosphoric acid only", "glucose"], "Fats and oils are triglycerides."),
 ("21.4", "medium", "Which base is present in RNA but not in DNA?",
  ["Uracil", "Thymine", "Adenine", "Guanine"], "RNA contains uracil in place of thymine."),
 ("21.2", "hard", "The lock and key model of enzyme action explains:",
  ["the specificity of enzymes", "the denaturation of enzymes by heat", "the effect of pH on enzymes", "the high molar mass of enzymes"],
  "Only a substrate of the right shape fits the active site, like a key in a lock."),
], SHORT=[
 ("21.1", "easy", "What are reducing and non-reducing sugars? Give one example of each.",
  "Reducing sugars have a free (or potentially free) aldehyde or ketone group, so they reduce Fehling's solution and Tollens' reagent; examples are glucose, fructose and maltose. Non-reducing sugars have no free carbonyl group because it is used in the glycosidic link, so they do not reduce these reagents; sucrose is an example."),
 ("21.2", "medium", "Describe the secondary structure of proteins.",
  "The secondary structure is the regular folding of the polypeptide chain held by hydrogen bonds between the C=O of one peptide link and the N–H of another. In the α-helix the chain coils into a right-handed spiral, with hydrogen bonds between groups four residues apart along the same chain (e.g. keratin of hair). In the β-pleated sheet stretched chains lie side by side and are joined by hydrogen bonds between neighbouring chains (e.g. silk fibroin)."),
 ("21.3", "medium", "What is rancidity of fats? How can it be prevented?",
  "Rancidity is the development of an unpleasant smell and taste in fats and oils on keeping. It is caused by hydrolysis of the fat into free fatty acids (often by microbes or enzymes) and by air oxidation of the double bonds of unsaturated fatty acids into smaller aldehydes and acids. It is prevented by storing fats in closed containers in a cool, dark place and by adding antioxidants, e.g. vitamin E or BHT."),
 ("21.4", "easy", "Give three differences between DNA and RNA.",
  "(i) Sugar: DNA contains 2-deoxyribose, RNA contains ribose. (ii) Bases: DNA has A, G, C and thymine; RNA has A, G, C and uracil. (iii) Structure: DNA is usually a double-stranded helix; RNA is usually single-stranded. (iv) Function: DNA stores genetic information; RNA helps in protein synthesis (mRNA, tRNA, rRNA)."),
], LONG=[
 ("21.2", "medium", "a", "Describe the primary, secondary, tertiary and quaternary structures of proteins. What is meant by denaturation of proteins?",
  "Primary structure: the sequence of amino acids in the polypeptide chain, joined by peptide (–CO–NH–) bonds. A change of even one amino acid can change the function (e.g. sickle-cell haemoglobin).\n"
  "Secondary structure: regular local folding of the chain held by hydrogen bonds between C=O and N–H groups of peptide links: α-helix (coiled, e.g. keratin) and β-pleated sheet (side-by-side chains, e.g. silk).\n"
  "Tertiary structure: further folding of the whole chain into a three-dimensional shape (globular or fibrous), held by hydrogen bonds, ionic bonds (salt bridges), disulphide (–S–S–) bridges and hydrophobic interactions between side chains (e.g. myoglobin).\n"
  "Quaternary structure: association of two or more polypeptide chains (subunits) into one functional protein, e.g. haemoglobin with four chains.\n"
  "Denaturation: the loss of the natural three-dimensional shape (secondary, tertiary, quaternary structure) of a protein by heat, strong acids or bases, heavy metal ions or organic solvents, without breaking peptide bonds. The protein loses its biological activity, e.g. coagulation of egg white on boiling."),
 ("21.4", "easy", "b", "Describe the structure of DNA according to the Watson–Crick model.",
  "1. DNA is a polymer of nucleotides; each nucleotide contains a phosphate group, the sugar 2-deoxyribose and a nitrogenous base (adenine, guanine, cytosine or thymine).\n"
  "2. Nucleotides are joined by phosphodiester bonds between the sugar of one and the phosphate of the next, forming a sugar–phosphate backbone.\n"
  "3. Two such strands run in opposite directions (antiparallel) and are coiled around a common axis to form a right-handed double helix.\n"
  "4. The bases point inward and pair by hydrogen bonds: A with T (two hydrogen bonds) and G with C (three hydrogen bonds), so the strands are complementary.\n"
  "5. One complete turn has about 10 base pairs (3.4 nm) and the helix is about 2 nm wide. Complementary pairing allows DNA to copy itself (replication)."),
])

# ---------------------------------------------------------------- 22 Industrial Chemistry
U[22] = dict(MCQ=[
 ("22.1", "easy", "Petrochemicals are chemicals obtained from:",
  ["petroleum and natural gas", "coal only", "plants and animals", "metal ores"], "Petrochemicals are made from petroleum and natural gas."),
 ("22.2", "medium", "Nylon-6,6 is made from hexamethylenediamine and:",
  ["adipic acid", "terephthalic acid", "ethylene glycol", "caprolactam"], "Condensation of these two monomers forms polyamide links."),
 ("22.2", "easy", "The monomer of PVC is:",
  ["vinyl chloride", "ethene", "styrene", "tetrafluoroethene"], "PVC is poly(vinyl chloride), made from CH₂=CHCl."),
 ("22.2", "medium", "Which of the following is an addition polymer?",
  ["Polyethene", "Nylon-6,6", "Terylene", "Bakelite"], "Polyethene is made by adding ethene molecules without loss of any small molecule."),
 ("22.3", "hard", "Which of the following groups is a chromophore in dyes?",
  ["–N=N–", "–OH", "–NH₂", "–SO₃H"], "The azo group gives colour; –OH and –NH₂ are auxochromes."),
 ("22.4", "hard", "The percentage of nitrogen in urea, CO(NH₂)₂, is about:",
  ["46.7%", "35.0%", "21.2%", "82.2%"], "28.0 g N in 60.1 g urea gives 46.7%; the others are for NH₄NO₃, (NH₄)₂SO₄ and NH₃."),
], SHORT=[
 ("22.1", "easy", "What are petrochemicals? Name four basic petrochemicals.",
  "Petrochemicals are chemicals made from petroleum or natural gas, other than fuels. Basic (primary) petrochemicals include methane, ethene, propene, butadiene, benzene, toluene and xylenes. They are converted into plastics, synthetic fibres, rubber, detergents, solvents, dyes and fertilizers."),
 ("22.2", "medium", "Differentiate between addition and condensation polymerization with one example of each.",
  "In addition polymerization, unsaturated monomers join together without losing any atoms, so the polymer has the same empirical formula as the monomer; e.g. n CH₂=CH₂ → (–CH₂–CH₂–)ₙ (polyethene). In condensation polymerization, monomers with two functional groups join with the loss of a small molecule such as water or HCl; e.g. hexamethylenediamine and adipic acid give nylon-6,6 and water."),
 ("22.3", "medium", "What are adhesives? Give two examples.",
  "Adhesives are substances used to stick two surfaces together by forming a bond with both surfaces. They may be natural, such as starch paste and animal glue, or synthetic, such as epoxy resins, polyvinyl acetate (white glue) and phenol–formaldehyde and urea–formaldehyde resins used in plywood."),
 ("22.4", "medium", "Write the chemical reactions involved in the manufacture of urea.",
  "Ammonia and carbon dioxide react under high pressure (about 140–200 atm) and 180–200 °C to form ammonium carbamate: 2NH₃ + CO₂ → NH₂COONH₄. The ammonium carbamate then loses water to form urea: NH₂COONH₄ → NH₂CONH₂ + H₂O. The first step is fast and exothermic; the second is slow and endothermic."),
], LONG=[
 ("22.4", "medium", "a", "Describe the manufacture of urea. Give the raw materials, steps, conditions and equations, and state the advantages of urea as a fertilizer.",
  "Raw materials: ammonia and carbon dioxide (both obtained in an ammonia plant from natural gas, air and steam).\n"
  "1. Compression: NH₃ and CO₂ in a molar ratio of about 2 : 1 (ammonia in excess) are compressed to about 140–200 atm.\n"
  "2. Reactor: at about 180–200 °C they form ammonium carbamate: 2NH₃ + CO₂ → NH₂COONH₄ (exothermic). The carbamate partly dehydrates to urea: NH₂COONH₄ ⇌ NH₂CONH₂ + H₂O (endothermic).\n"
  "3. Decomposition/recovery: unconverted carbamate is decomposed back to NH₃ and CO₂ by lowering pressure and heating, and these gases are recycled.\n"
  "4. Concentration: the aqueous urea solution is evaporated to about 99% molten urea.\n"
  "5. Prilling: molten urea is sprayed from the top of a prilling tower against rising cold air, forming small solid granules (prills).\n"
  "Advantages: highest nitrogen content of solid nitrogen fertilizers (about 46.7%), cheap to transport per unit of nitrogen, neutral, non-explosive, and soluble in water. In the soil it hydrolyses slowly: NH₂CONH₂ + H₂O → 2NH₃ + CO₂."),
 ("22.2", "medium", "b", "Describe the preparation and uses of nylon-6,6 and polyester (terylene).",
  "Nylon-6,6: a polyamide made by condensation polymerization of hexamethylenediamine, H₂N(CH₂)₆NH₂, and adipic acid, HOOC(CH₂)₄COOH, on heating, with loss of water: n H₂N(CH₂)₆NH₂ + n HOOC(CH₂)₄COOH → [–NH(CH₂)₆NH–CO(CH₂)₄CO–]ₙ + 2n H₂O. The name 6,6 shows six carbon atoms in each monomer. Uses: textiles, ropes, fishing nets, tyre cords, brushes.\n"
  "Polyester (terylene/dacron): made by condensation of ethylene glycol, HOCH₂CH₂OH, and terephthalic acid, HOOC–C₆H₄–COOH, with loss of water: n HOCH₂CH₂OH + n HOOCC₆H₄COOH → [–OCH₂CH₂O–COC₆H₄CO–]ₙ + 2n H₂O. Uses: crease-resistant fabrics (often blended with cotton or wool), bottles (PET), films and sails."),
])

# ---------------------------------------------------------------- 23 Environmental Chemistry
U[23] = dict(MCQ=[
 ("23.1", "easy", "The layer of the atmosphere closest to the earth's surface is the:",
  ["troposphere", "stratosphere", "mesosphere", "thermosphere"], "The troposphere extends up to about 10–15 km above the surface."),
 ("23.1", "medium", "In the troposphere, temperature:",
  ["decreases with increasing altitude", "increases with increasing altitude", "remains constant with altitude", "first increases then becomes constant"],
  "Temperature falls by about 6.5 °C for each kilometre of height in the troposphere."),
 ("23.1", "easy", "The ozone layer is located mainly in the:",
  ["stratosphere", "troposphere", "mesosphere", "ionosphere"], "Most atmospheric ozone lies at about 20–35 km, in the stratosphere."),
 ("23.2", "medium", "Peroxyacetyl nitrate (PAN) is a component of:",
  ["photochemical smog", "acid rain", "classical (London) smog", "the ozone layer"], "PAN forms when hydrocarbons and NOₓ react in sunlight."),
 ("23.3", "easy", "Rain is called acid rain when its pH is less than about:",
  ["5.6", "7.0", "8.5", "3.0"], "Normal rain is slightly acidic (pH about 5.6) because of dissolved CO₂."),
 ("23.3", "medium", "Chlorofluorocarbons destroy ozone in the stratosphere by releasing:",
  ["chlorine free radicals", "fluoride ions", "carbon dioxide", "hydrogen gas"], "UV light breaks C–Cl bonds, and Cl• destroys ozone in a chain reaction."),
 ("23.4", "medium", "Biochemical oxygen demand (BOD) is a measure of:",
  ["the oxygen used by microorganisms to decompose organic matter in water", "the oxygen dissolved in pure water", "the oxygen needed to burn fuel", "the oxygen produced by aquatic plants"],
  "A high BOD shows heavy organic pollution."),
 ("23.2", "hard", "Carbon monoxide is poisonous because it:",
  ["combines with haemoglobin more strongly than oxygen does", "dissolves in blood to form an acid", "destroys red blood cells", "is a strong oxidizing agent"],
  "CO forms carboxyhaemoglobin about 200 times more readily than oxyhaemoglobin, reducing oxygen transport."),
], SHORT=[
 ("23.1", "easy", "What is the composition of the troposphere?",
  "The troposphere contains most of the mass of the atmosphere. Dry air in it contains about 78% nitrogen, 21% oxygen, 0.93% argon and about 0.04% carbon dioxide by volume, with traces of neon, helium, methane, hydrogen and ozone. It also contains variable amounts of water vapour and dust, so clouds and weather form here."),
 ("23.2", "medium", "What is temperature inversion? Why does it increase air pollution?",
  "Normally air temperature falls with height, so warm polluted air near the ground rises and is dispersed. In a temperature inversion, a layer of warm air lies above cooler air near the ground, often on calm winter nights. The cool polluted air cannot rise through the warm layer, so smoke, dust, SO₂ and other pollutants are trapped near the surface and smog forms."),
 ("23.3", "medium", "How do chlorofluorocarbons (CFCs) deplete the ozone layer? Give equations.",
  "In the stratosphere UV light breaks a C–Cl bond in CFCs, releasing chlorine free radicals: CF₂Cl₂ → •CF₂Cl + Cl•. The chlorine radical destroys ozone: Cl• + O₃ → ClO• + O₂. ClO• then reacts with an oxygen atom: ClO• + O → Cl• + O₂, regenerating Cl•. So one chlorine radical can destroy thousands of ozone molecules in a chain reaction."),
 ("23.4", "easy", "What is eutrophication? How does it harm aquatic life?",
  "Eutrophication is the over-enrichment of lakes and slow-moving water with nutrients, mainly nitrates and phosphates from fertilizers, detergents and sewage. These nutrients cause rapid growth of algae (algal bloom). When the algae die, bacteria decompose them and use up the dissolved oxygen, so fish and other aquatic animals die from lack of oxygen."),
], LONG=[
 ("23.1", "hard", "b", "Describe the chemistry of the troposphere. Explain the formation and reactions of nitrogen oxides and the role of the hydroxyl radical, with equations.",
  "Composition: about 78% N₂, 21% O₂, 0.93% Ar, about 0.04% CO₂, water vapour and traces of other gases; temperature falls with height.\n"
  "Nitrogen oxides: at high temperatures in engines and lightning, N₂ + O₂ → 2NO. Nitric oxide is oxidized in air: 2NO + O₂ → 2NO₂ (brown gas).\n"
  "Photolysis of NO₂: sunlight splits NO₂: NO₂ → NO + O. The oxygen atom forms ozone: O + O₂ → O₃. Tropospheric ozone is a harmful pollutant.\n"
  "Hydroxyl radical: formed when ozone is photolysed to excited O atoms that react with water: O₃ → O₂ + O*; O* + H₂O → 2•OH. The •OH radical is the 'detergent' of the troposphere: it oxidizes CO (CO + •OH → CO₂ + H•), methane and other hydrocarbons, and converts NO₂ to nitric acid (NO₂ + •OH → HNO₃) and SO₂ to sulphuric acid."),
 ("23.2", "medium", "b", "What is photochemical smog? Explain its formation with equations and give its harmful effects.",
  "Photochemical smog is a brownish haze formed in warm, sunny weather in cities with heavy traffic, when nitrogen oxides and hydrocarbons from vehicle exhaust react in sunlight.\n"
  "Formation: N₂ + O₂ → 2NO (in engines); 2NO + O₂ → 2NO₂; NO₂ + sunlight → NO + O; O + O₂ → O₃. Ozone and other oxidants react with unburnt hydrocarbons to form aldehydes (e.g. formaldehyde), and with NO₂ to form peroxyacetyl nitrate (PAN, CH₃COOONO₂).\n"
  "Effects: irritation of eyes, nose and throat; breathing problems and asthma; damage to plant leaves and crops; cracking of rubber and fading of paints and fabrics; reduced visibility."),
 ("23.3", "medium", "b", "What is acid rain? Explain how sulphuric acid and nitric acid are formed in the atmosphere, and describe the effects of acid rain.",
  "Acid rain is rain, snow or fog with pH below about 5.6, caused by oxides of sulphur and nitrogen dissolving in rainwater.\n"
  "Sulphuric acid: burning of coal and oil containing sulphur gives SO₂: S + O₂ → SO₂. In air it is oxidized (catalysed by dust or •OH): 2SO₂ + O₂ → 2SO₃; then SO₃ + H₂O → H₂SO₄.\n"
  "Nitric acid: N₂ + O₂ → 2NO (engines, lightning); 2NO + O₂ → 2NO₂; 4NO₂ + O₂ + 2H₂O → 4HNO₃.\n"
  "Effects: corrodes buildings and monuments made of marble and limestone (CaCO₃ + H₂SO₄ → CaSO₄ + H₂O + CO₂) and metal structures; makes lakes acidic and kills fish; leaches nutrients from soil and releases toxic Al³⁺, damaging forests and crops; harms human health."),
 ("23.3", "medium", "a", "Explain how ozone is formed and broken down naturally in the stratosphere. How do CFCs and nitrogen oxides deplete the ozone layer? Why is the ozone layer important?",
  "Natural formation: UV light (below about 240 nm) splits oxygen molecules: O₂ → 2O. Each oxygen atom joins an O₂ molecule: O + O₂ + M → O₃ + M (M is a third body that removes energy).\n"
  "Natural breakdown: ozone absorbs UV (about 200–320 nm): O₃ → O₂ + O; and O₃ + O → 2O₂. Formation and breakdown balance, keeping a steady ozone concentration.\n"
  "Depletion by CFCs: CF₂Cl₂ → •CF₂Cl + Cl• (UV); Cl• + O₃ → ClO• + O₂; ClO• + O → Cl• + O₂. The chlorine radical is regenerated, so one Cl• can destroy thousands of O₃ molecules.\n"
  "Depletion by nitrogen oxides (from supersonic aircraft): NO + O₃ → NO₂ + O₂; NO₂ + O → NO + O₂.\n"
  "Importance: the ozone layer absorbs most of the harmful UV-B and UV-C radiation of the sun. Its thinning (ozone hole over Antarctica) increases skin cancer, cataracts, damage to the immune system, and harms crops and marine plankton. The Montreal Protocol (1987) phased out CFCs."),
])

# ---------------------------------------------------------------- 24 Analytical Chemistry
U[24] = dict(MCQ=[
 ("24.1", "easy", "In combustion analysis, the carbon dioxide produced is absorbed in:",
  ["50% KOH solution", "magnesium perchlorate", "copper(II) oxide", "concentrated H₂SO₄"], "KOH absorbs CO₂, while magnesium perchlorate absorbs water."),
 ("24.2", "easy", "Absorption of UV-visible radiation by a molecule causes:",
  ["electronic transitions", "nuclear spin changes", "molecular vibrations only", "ionization of nuclei"], "UV-visible light excites electrons to higher energy levels."),
 ("24.3", "medium", "In an IR spectrum, the C=O stretching vibration of a ketone gives a strong absorption near:",
  ["1715 cm⁻¹", "3300 cm⁻¹", "2900 cm⁻¹", "1050 cm⁻¹"], "Carbonyl stretching absorbs strongly around 1650–1750 cm⁻¹."),
 ("24.3", "easy", "A broad absorption band at 3200–3600 cm⁻¹ in an IR spectrum indicates the presence of:",
  ["a hydrogen-bonded O–H group", "a C=O group", "a C≡C bond", "a C–Cl bond"], "Hydrogen bonding broadens the O–H stretching band of alcohols."),
 ("24.4", "medium", "The most intense peak in a mass spectrum is called the:",
  ["base peak", "molecular ion peak", "M + 1 peak", "isotope peak"], "All other peaks are measured relative to the base peak, set at 100%."),
 ("24.4", "hard", "A compound containing one chlorine atom shows M⁺ and M + 2 peaks in its mass spectrum in the ratio of about:",
  ["3 : 1", "1 : 1", "1 : 3", "9 : 1"], "Natural chlorine contains ³⁵Cl and ³⁷Cl in about a 3 : 1 ratio."),
], SHORT=[
 ("24.1", "medium", "0.30 g of an organic compound containing C, H and O gave 0.44 g of CO₂ and 0.18 g of H₂O on complete combustion. Find the percentage composition and empirical formula of the compound.",
  "Mass of C = 0.44 × 12/44 = 0.12 g; % C = 0.12/0.30 × 100 = 40.0%.\n"
  "Mass of H = 0.18 × 2/18 = 0.02 g; % H = 0.02/0.30 × 100 = 6.67%.\n"
  "Mass of O = 0.30 − 0.12 − 0.02 = 0.16 g; % O = 53.33%.\n"
  "Moles: C = 0.12/12 = 0.010, H = 0.02/1 = 0.020, O = 0.16/16 = 0.010; ratio 1 : 2 : 1.\n"
  "Empirical formula = CH₂O."),
 ("24.2", "easy", "What is spectroscopy? Name the regions of electromagnetic radiation used in UV-visible and IR spectroscopy.",
  "Spectroscopy is the study of the interaction of electromagnetic radiation with matter, used to identify substances and find their structures. UV-visible spectroscopy uses ultraviolet radiation of about 200–400 nm and visible light of about 400–800 nm, which cause electronic transitions. IR spectroscopy uses infrared radiation, usually 4000–400 cm⁻¹ (2.5–25 μm), which causes molecular vibrations."),
 ("24.2", "hard", "What is a chromophore? Why do conjugated compounds absorb at longer wavelengths in UV-visible spectroscopy?",
  "A chromophore is a group of atoms in a molecule that absorbs UV or visible radiation, usually one containing π electrons or lone pairs, such as C=C, C=O, –N=N– and –NO₂. In a conjugated system (alternate single and double bonds) the π electrons are delocalized, so the energy gap between the highest occupied and lowest unoccupied orbitals becomes smaller. Less energy is needed for the π → π* transition, so absorption shifts to a longer wavelength; e.g. buta-1,3-diene absorbs at about 217 nm, while ethene absorbs at about 171 nm."),
 ("24.3", "medium", "How can IR spectroscopy distinguish between ethanol and propanone?",
  "Ethanol has an O–H group, so its IR spectrum shows a strong, broad band at about 3200–3600 cm⁻¹ due to hydrogen-bonded O–H stretching, and a C–O stretch near 1050 cm⁻¹; it has no band near 1700 cm⁻¹. Propanone has a C=O group, so it shows a strong, sharp band at about 1715 cm⁻¹ and no broad O–H band. The presence of one band and absence of the other identifies each compound."),
 ("24.4", "medium", "The mass spectrum of chlorine shows that it contains 75.77% ³⁵Cl (isotopic mass 34.969) and 24.23% ³⁷Cl (isotopic mass 36.966). Calculate the relative atomic mass of chlorine.",
  "Relative atomic mass = Σ(isotopic mass × fractional abundance).\n"
  "= (34.969 × 0.7577) + (36.966 × 0.2423)\n"
  "= 26.496 + 8.957 = 35.45.\n"
  "The relative atomic mass of chlorine is 35.45."),
], LONG=[
 ("24.1", "medium", "a", "Describe the combustion analysis method for determining the percentages of carbon and hydrogen in an organic compound. Give the formulas used for calculating the percentages of C, H and O.",
  "Principle: a known mass of the organic compound is burnt completely in a stream of dry oxygen; carbon is converted to CO₂ and hydrogen to H₂O, which are absorbed and weighed.\n"
  "Apparatus: a combustion tube containing the weighed sample in a platinum boat, heated by a furnace, with copper(II) oxide which oxidizes any CO or unburnt vapours. Dry oxygen enters at one end. The other end is joined to a weighed U-tube (or bulb) of magnesium perchlorate, which absorbs water, followed by a weighed tube of 50% KOH solution, which absorbs CO₂. The water absorber comes first because KOH solution would also take up water.\n"
  "Procedure: the sample is heated until combustion is complete; oxygen sweeps all products into the absorbers. The increases in mass give the masses of H₂O and CO₂.\n"
  "Calculations: % C = (mass of CO₂ / mass of sample) × (12/44) × 100. % H = (mass of H₂O / mass of sample) × (2/18) × 100. % O = 100 − (% C + % H) (when only C, H and O are present).\n"
  "The percentages are then divided by atomic masses to find the mole ratio and the empirical formula."),
 ("24.3", "medium", "a", "Explain the principle of infrared spectroscopy. What are stretching and bending vibrations? Describe the functional group and fingerprint regions and give the characteristic absorptions of three groups.",
  "Principle: covalent bonds vibrate at definite frequencies. When IR radiation of the same frequency falls on a molecule, the bond absorbs energy and vibrates with larger amplitude, provided its dipole moment changes during the vibration. A plot of transmittance against wavenumber (cm⁻¹) is the IR spectrum.\n"
  "Stretching vibrations change the bond length (symmetric or asymmetric stretching); bending vibrations change the bond angle (scissoring, rocking, wagging, twisting). Stretching needs more energy than bending.\n"
  "Functional group region (about 4000–1500 cm⁻¹): absorptions here are characteristic of particular bonds and groups and are used to identify functional groups.\n"
  "Fingerprint region (about 1500–400 cm⁻¹): complex pattern of many bands, unique for each compound; it is compared with spectra of known compounds to confirm identity.\n"
  "Characteristic absorptions: O–H (alcohol) 3200–3600 cm⁻¹, broad; C=O (aldehyde/ketone) 1680–1750 cm⁻¹, strong and sharp; C–H (alkane) 2850–2960 cm⁻¹; N–H (amine) 3300–3500 cm⁻¹; C≡C about 2100–2260 cm⁻¹."),
 ("24.4", "hard", "a", "Describe the working of a mass spectrometer. How does a mass spectrum give the relative molecular mass and isotopic composition of a substance?",
  "1. Vaporization: the sample is vaporized under high vacuum.\n"
  "2. Ionization: the vapour is bombarded with high-energy electrons, which knock out electrons to form positive ions: M + e⁻ → M⁺ + 2e⁻. Some molecular ions break into fragment ions.\n"
  "3. Acceleration: the positive ions are accelerated by an electric field between negatively charged plates so that all ions of the same charge have the same kinetic energy.\n"
  "4. Deflection: the ion beam passes through a magnetic field and is deflected into a curved path. Lighter ions (smaller m/z) are deflected more than heavier ones. By changing the field strength, ions of each m/z are focused in turn on the detector.\n"
  "5. Detection: the detector (electrometer) measures the current produced by each ion stream; this is proportional to the abundance of the ions. The record of relative abundance against m/z is the mass spectrum.\n"
  "Uses: the molecular ion peak (M⁺, usually of highest m/z apart from isotope peaks) gives the relative molecular mass, e.g. m/z 46 for ethanol. For an element, the heights of the peaks give the relative abundance of each isotope, from which the average atomic mass is calculated. The fragmentation pattern and peaks such as M + 2 (Cl, Br) help in finding the structure."),
 ("24.1", "medium", "b", "0.2475 g of an organic compound containing carbon, hydrogen and oxygen gave 0.495 g of CO₂ and 0.2025 g of H₂O on combustion. Find its empirical formula. If its molar mass is 88 g mol⁻¹, find its molecular formula.",
  "Mass of C = 0.495 × 12/44 = 0.135 g → % C = 0.135/0.2475 × 100 = 54.55%.\n"
  "Mass of H = 0.2025 × 2/18 = 0.0225 g → % H = 9.09%.\n"
  "Mass of O = 0.2475 − 0.135 − 0.0225 = 0.090 g → % O = 36.36%.\n"
  "Moles: C = 0.135/12 = 0.01125; H = 0.0225/1 = 0.0225; O = 0.090/16 = 0.005625.\n"
  "Dividing by 0.005625: C = 2, H = 4, O = 1, so empirical formula = C₂H₄O (empirical formula mass = 44).\n"
  "n = 88/44 = 2, so molecular formula = (C₂H₄O)₂ = C₄H₈O₂."),
])
