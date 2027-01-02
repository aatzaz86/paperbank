# -*- coding: utf-8 -*-
"""Class 11 Chemistry (Punjab) - the book's END-OF-CHAPTER EXERCISE, chapters 9-12. See chemistry11_exercise_helpers.py.
Exercise pages (printed): ch9 p. 204-206, ch10 p. 232-235, ch11 p. 261-264, ch12 p. 280-282.
Left out:
- MCQ 9.7 (equivalence point): no correct option as printed (a pH 7 / b indicator changes colour / c equal volumes added /
  d reaction stops; the equivalence point is equal MOLES, not equal volumes). Also removed by the ALP.
- MCQ 10.5 (which half-reaction is a reduction): two correct options, c) Cl₂ + 2e⁻ → 2Cl⁻ and d) 2H⁺ + 2e⁻ → H₂.
- Short 10(j) (Avogadro's number from 0.500 A, 30.0 min, 0.503 g Ag): impossible as printed, the data give
  N_A = 1.20 × 10²⁴ (twice the true value; 0.503 g needs 15.0 min or 0.250 A). Also removed by the ALP.
Misprints fixed: MCQ 10.10 "Wrinkler's" -> Winkler's; MCQ 12.8 "hard water" -> heavy water (H₂S, Girdler sulfide process);
MCQ 11.8 "Markownikov's" -> Markovnikov's; Short 11(l) ii) (CH₃) C=CH₂ -> (CH₃)₂C=CH₂, ix) (CH₃) C-CH₂-C(CH₃)₃ ->
(CH₃)₃C-CH₂-C(CH₃)₃, viii)/x) C=C printed for C≡C, c) printed H₃C-CH-CH₂-CH(CH₃)₂ with no group on C-2 (answered as
H₃C-CH₂-CH₂-CH(CH₃)₂); Short 11(k) x) "But-1 -en.3 -yne" -> but-1-en-3-yne; Numerical 10.7 "immersed in a 0.010 mol dm⁻³".
Short 10(k) E° values are lost in the PDF text layer (standard values Ni -0.25 V, Co -0.28 V, as in the bank item).
Duplicates (X): ch9 MCQ 11, Short g h i j l, Descriptive 5 6, Numerical 8 9 10; ch10 Short a-f, k, Descriptive 5 6;
ch11 MCQ 7, Short c d e g i, Descriptive 3 4 5; ch12 Short a-h, j, k, Descriptive 3 4.
Note for the bank: the bank answer to "most stable oxidation states of sulfur at pH 0 and pH 14" says +6 at both; the book
(12.9, p. 273) says reduced forms (H₂S, -2) are more stable in acid and SO₄²⁻ (+6) in base.
MCQ 12.7 answered SO₄²⁻ from the book's line "In acidic environment SO₄²⁻ is kinetically stable due to strong O-S bonds";
MCQ 12.5 answered NO₂ as in the bank's model-paper item (book options include HO•)."""
exec(open("scripts/drafts/chemistry11_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 9: Acid-Base Chemistry (exercise p. 204-206)
 M(9, 1, 204, "9.1", "Given the following reaction: NH₃(g) + H₂O(l) ⇌ NH₄⁺(aq) + OH⁻(aq)",
   ["NH₃ is the acid, H₂O is the base.", "NH₃ is the base, H₂O is the acid.", "NH₄⁺ is the base, OH⁻ is the acid.",
    "H₂O is the base, OH⁻ is the acid."], 1, "NH₃ accepts a proton (base) from H₂O, which donates it (acid)."),
 M(9, 2, 204, "9.4", "The pH of 10⁻³ mol dm⁻³ of an aqueous solution of H₂SO₄ is:",
   ["3.0", "2.7", "2.0", "1.5"], 1, "H₂SO₄ gives 2H⁺: [H⁺] = 2 × 10⁻³ M, pH = −log(2 × 10⁻³) = 2.7."),
 M(9, 3, 204, "9.8", "The solubility product of AgCl is 2.0 × 10⁻¹⁰ mol² dm⁻⁶. The maximum concentration of Ag⁺ ions in the solution is:",
   ["2.0 × 10⁻¹⁰ mol dm⁻³", "1.41 × 10⁻⁵ mol dm⁻³", "1.0 × 10⁻¹⁰ mol dm⁻³", "4.0 × 10⁻²⁰ mol dm⁻³"], 1,
   "Ksp = [Ag⁺][Cl⁻] = s², s = √(2.0 × 10⁻¹⁰) = 1.41 × 10⁻⁵ mol dm⁻³."),
 M(9, 4, 204, "9.10", "Which indicator is typically used for titrations involving strong acids and strong bases?",
   ["Methyl red", "Phenolphthalein", "Bromothymol blue", "Litmus solution"], 1,
   "The book's indicator table lists phenolphthalein (and methyl orange) for strong acid-strong base titrations."),
 M(9, 5, 204, "9.1", "Which of the following is the conjugate base of water?",
   ["OH⁻(aq)", "H⁺(aq)", "H₂O(l)", "H₃O⁺(aq)"], 0, "H₂O − H⁺ = OH⁻."),
 M(9, 6, 204, "9.2", "Which of the following is a Lewis acid but not a Bronsted-Lowry acid?",
   ["HCl", "NH₃", "AlCl₃", "H₂O"], 2, "AlCl₃ accepts an electron pair but has no proton to donate."),
 # MCQ 9.7 left out: no correct option as printed (see docstring).
 M(9, 8, 205, "9.6", "If the concentration of Cl⁻ ion in a solution is increased, the solubility of silver chloride (AgCl) will:",
   ["Decrease", "Increase", "Remain unchanged", "Become zero"], 0, "Common ion effect: extra Cl⁻ shifts AgCl ⇌ Ag⁺ + Cl⁻ to the left."),
 M(9, 9, 205, "9.1", "Which of the following pairs of substances can act as a conjugate acid-base pair according to the Bronsted-Lowry theory?",
   ["HCl and NaOH", "NH₃ and NH₄⁺", "H₂O and H₂SO₄", "H₂O and CH₄"], 1, "NH₃ and NH₄⁺ differ by one proton."),
 M(9, 10, 205, "9.4", "If the pH of a solution is 11, what is the [OH⁻] concentration in the solution?",
   ["1 × 10⁻³ M", "1 × 10⁻¹¹ M", "1 × 10⁻² M", "1 × 10⁻¹⁴ M"], 0, "pOH = 14 − 11 = 3, so [OH⁻] = 10⁻³ M."),
 X("MCQ", 9, 11, "9.7", "Which pair forms a buffer solution?"),
 S(9, "a", 205, "9.5", "Define the following with an example for each: i) Ionization constant ii) Solubility product iii) Common ion effect iv) Acid-base indicator",
   "i) Ionization constant: the equilibrium constant for the ionization of a weak electrolyte, e.g. CH₃COOH ⇌ CH₃COO⁻ + H⁺, Ka = [CH₃COO⁻][H⁺]/[CH₃COOH] = 1.8 × 10⁻⁵. "
   "ii) Solubility product: the product of the molar concentrations of the ions of a sparingly soluble salt in its saturated solution, each raised to its coefficient, e.g. AgCl ⇌ Ag⁺ + Cl⁻, Ksp = [Ag⁺][Cl⁻]. "
   "iii) Common ion effect: suppression of the ionization/solubility of a weak electrolyte by adding a strong electrolyte having a common ion, e.g. NH₄Cl suppresses the ionization of NH₄OH. "
   "iv) Acid-base indicator: a weak organic acid or base that changes colour with pH to show the end point, e.g. phenolphthalein (colourless in acid, pink in base)."),
 S(9, "b", 205, "9.7", "Differentiate between: i) Hydrolysis and dissolution ii) Acidic and basic buffer solutions",
   "i) Dissolution is the physical dispersion of a solute into ions/molecules in water (NaCl(s) → Na⁺ + Cl⁻); hydrolysis is the reaction of an ion of a salt with water that changes the pH (NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺). "
   "ii) An acidic buffer is a weak acid with its salt of a strong base (CH₃COOH + CH₃COONa), pH below 7; a basic buffer is a weak base with its salt of a strong acid (NH₄OH + NH₄Cl), pH above 7."),
 S(9, "c", 205, "9.1", "Explain the concept of conjugate acid-base pairs. How are they related in terms of proton transfer?",
   "An acid that donates a proton becomes its conjugate base, and a base that accepts a proton becomes its conjugate acid; the pair differs by one H⁺. E.g. HCl + H₂O → Cl⁻ + H₃O⁺: HCl/Cl⁻ and H₃O⁺/H₂O are conjugate pairs."),
 S(9, "d", 205, "9.1", "What is the relationship between the strength of an acid and the strength of its conjugate base?",
   "They are inversely related: the stronger the acid, the weaker its conjugate base (Ka × Kb = Kw). HCl is strong, so Cl⁻ is a very weak base; CH₃COOH is weak, so CH₃COO⁻ is a noticeable base."),
 S(9, "e", 205, "9.2", "For the following three reactions, identify the reactants that are Arrhenius bases, Bronsted-Lowry bases, and/or Lewis bases. State which type(s) of bases each reactant is. Explain your answers. i) NaOH(s) → Na⁺(aq) + OH⁻(aq) ii) HF(aq) + H₂O(l) ⇌ F⁻(aq) + H₃O⁺(aq) iii) H⁺(aq) + NH₃(aq) → NH₄⁺(aq)",
   "i) NaOH is an Arrhenius base (gives OH⁻ in water); its OH⁻ can also accept a proton/donate an electron pair. ii) H₂O is a Bronsted-Lowry base (accepts H⁺ from HF) and a Lewis base (donates a lone pair to H⁺); not Arrhenius. iii) NH₃ is a Bronsted-Lowry base (accepts H⁺) and a Lewis base (donates its lone pair to H⁺)."),
 S(9, "f", 206, "9.1", "An amphoteric substance can behave as either an acid or a base. Identify whether water behaves as an acid or a base in each of the following reactions. i) H₂O + HCl → H₃O⁺ + Cl⁻ ii) NH₃ + H₂O ⇌ NH₄⁺ + OH⁻ iii) HNO₃ + H₂O → H₃O⁺ + NO₃⁻ iv) CH₃COOH + H₂O ⇌ CH₃COO⁻ + H₃O⁺",
   "i) base (accepts H⁺ from HCl) ii) acid (donates H⁺ to NH₃) iii) base (accepts H⁺ from HNO₃) iv) base (accepts H⁺ from CH₃COOH)."),
 X("Short", 9, "g", "9.8", "Which salt dissolves more readily in acidic solution, BaCO₃ (Ksp 1.1 × 10⁻¹⁰) or CuS (Ksp 8 × 10⁻³⁴)? Explain."),
 X("Short", 9, "h", "9.6", "Why does the common ion effect decrease the solubility of a sparingly soluble salt?"),
 X("Short", 9, "i", "9.8", "State the principle of solubility product. Mention factors affecting it."),
 X("Short", 9, "j", "9.6", "Prove by equations what happens when Na₂CrO₄ is added to a saturated solution of PbCrO₄."),
 S(9, "k", 206, "9.2", "According to the Lewis acid-base concept, boron trifluoride (BF₃) can act as an acid. Is this statement correct?",
   "Yes. B in BF₃ has only six valence electrons and an empty orbital, so it accepts an electron pair: BF₃ + :NH₃ → F₃B←NH₃. An electron-pair acceptor is a Lewis acid."),
 X("Short", 9, "l", "9.4", "If [H⁺] of a solution is 1 × 10⁻⁵ M, what is its pH?"),
 L(9, 3, 206, "9.1", "Describe the Bronsted-Lowry theory of acids and bases. Provide examples of conjugate acid-base pairs and explain clearly their relationship.",
   "Bronsted-Lowry theory: an acid is a proton (H⁺) donor and a base is a proton acceptor; an acid-base reaction is a proton transfer. "
   "Examples: HCl + H₂O → H₃O⁺ + Cl⁻ (acid HCl, base H₂O); NH₃ + H₂O ⇌ NH₄⁺ + OH⁻ (base NH₃, acid H₂O). "
   "Conjugate pairs: when an acid loses H⁺ it becomes its conjugate base, and when a base gains H⁺ it becomes its conjugate acid: HCl/Cl⁻, H₃O⁺/H₂O, NH₄⁺/NH₃, H₂O/OH⁻, CH₃COOH/CH₃COO⁻. "
   "Relationship: the members of a pair differ by one proton, and their strengths are inversely related (Ka × Kb = Kw): a strong acid (HCl) has a very weak conjugate base (Cl⁻), a weak acid (CH₃COOH) has a fairly strong conjugate base (CH₃COO⁻). "
   "Water is amphoteric: it acts as a base with HCl and as an acid with NH₃. The theory also covers reactions without water, e.g. HCl(g) + NH₃(g) → NH₄Cl(s)."),
 L(9, 4, 206, "9.2", "Define the Lewis theory of acids and bases. How does this theory differ from the Bronsted-Lowry theory? Give examples of Lewis acids and bases that do not involve proton transfer.",
   "Lewis theory: an acid is an electron-pair acceptor and a base is an electron-pair donor; the reaction forms a coordinate (dative) bond: A + :B → A←B. "
   "Difference: Bronsted-Lowry theory needs a proton transfer, Lewis theory needs only an electron pair, so it is wider. Every Bronsted base is a Lewis base (it gives a lone pair to H⁺), but many Lewis acids have no proton (BF₃, AlCl₃, metal ions). "
   "Examples without proton transfer: BF₃ + :NH₃ → F₃B←NH₃ (BF₃ acid, NH₃ base); AlCl₃ + Cl⁻ → [AlCl₄]⁻; Ag⁺ + 2:NH₃ → [Ag(NH₃)₂]⁺; Cu²⁺ + 4NH₃ → [Cu(NH₃)₄]²⁺; CO₂ + OH⁻ → HCO₃⁻. "
   "Lewis acids: electron-deficient molecules (BF₃, AlCl₃), cations (Ag⁺, Fe³⁺), molecules with polar multiple bonds (CO₂, SO₃). Lewis bases: molecules/ions with lone pairs (NH₃, H₂O, Cl⁻, OH⁻, CN⁻)."),
 X("Descriptive", 9, 5, "9.6", "Discuss the applications and implications of the common ion effect in various fields."),
 X("Descriptive", 9, 6, "9.8", "What is the solubility product of a sparingly soluble salt? Give its two applications."),
 L(9, 7, 206, "9.10", "Describe the general shape of a titration curve for a strong acid titrated with a strong base. How can you identify the equivalence point on this titration curve?",
   "A titration curve plots pH against the volume of base added (e.g. HCl with NaOH). "
   "Shape: 1) At the start the pH is low (about 1 for 0.1 M HCl) because the strong acid is fully ionized. 2) As NaOH is added the pH rises only slowly, since most H⁺ is still present. "
   "3) Near the equivalence point the pH rises very steeply (from about 3 to 11) on adding a drop or two of base. 4) After it, the curve flattens at high pH (about 12-13) as excess OH⁻ builds up. The curve is S-shaped. "
   "Equivalence point: the mid-point of the steep vertical part, where moles of acid = moles of base; for a strong acid-strong base it is at pH 7.0 (the salt NaCl does not hydrolyze). "
   "It is found from the inflection point of the curve (or a pH meter), or with an indicator that changes colour within the steep rise, e.g. phenolphthalein (8.2-10) or methyl orange (3.2-4.5)."),
 X("Numerical", 9, 8, "9.7", "A buffer has pH 5.0 and is made from a weak acid HA with pKa 4.8. Find the ratio [A⁻]/[HA]."),
 X("Numerical", 9, 9, "9.8", "Calculate the solubility of PbI₂ in water. Ksp = 1.4 × 10⁻⁸."),
 X("Numerical", 9, 10, "9.8", "The molar solubility of Ag₂CrO₄ in water at 298 K is 6.5 × 10⁻⁵ mol dm⁻³. Calculate its Ksp."),

 # ---- Chapter 10: Electrochemistry (exercise p. 232-235)
 M(10, 1, 232, "10.19", "The activity series of metals arranges metals in order of their:",
   ["Atomic mass", "Density", "Ease of oxidation", "Ease of reduction"], 2, "Metals are listed by how readily they lose electrons (oxidize)."),
 M(10, 2, 232, "10.20", "According to the activity series, which of the following metals would most readily displace hydrogen gas from dilute acids?",
   ["Copper (Cu)", "Silver (Ag)", "Magnesium (Mg)", "Platinum (Pt)"], 2, "Mg is above hydrogen (E° = −2.37 V); Cu, Ag, Pt are below it."),
 M(10, 3, 232, "10.15", "The salt bridge allows transfer of ------------ in Zn-Cu voltaic cell.",
   ["Zn²⁺ ions", "SO₄²⁻ ions", "Both", "None of these"], 2, "Ions migrate to keep both compartments neutral: cations towards the cathode, anions towards the anode."),
 M(10, 4, 232, "10.15", "If Zn-Cu galvanic cell works ideally after complete discharge, both compartments will have:",
   ["CuSO₄ solution", "ZnSO₄ solution", "Cu²⁺ ions", "Zn solid"], 1, "All Cu²⁺ is reduced and replaced by Zn²⁺, so only ZnSO₄ solution is left."),
 # MCQ 10.5 left out: options c) and d) are both reductions (see docstring).
 M(10, 6, 233, "10.3", "Which of the following half-reactions represents the oxidation process occurring in the disproportionation of Cu⁺?",
   ["Cu²⁺(aq) + 2e⁻ → Cu(s)", "Cu⁺(aq) + e⁻ → Cu(s)", "Cu⁺(aq) → Cu²⁺(aq) + e⁻", "2Cu⁺(aq) → Cu²⁺(aq) + Cu(s)"], 2,
   "In 2Cu⁺ → Cu²⁺ + Cu, the oxidation half is Cu⁺ → Cu²⁺ + e⁻."),
 M(10, 7, 233, "10.15", "If salt bridge is not used between two half cells in a Galvanic cell, then the voltage",
   ["Decrease slowly", "Decrease rapidly", "Does not change", "Drop to zero"], 3, "Without a salt bridge the circuit is incomplete, so no current flows."),
 M(10, 8, 233, "10.8", "In an electrolysis experiment, if a charge of 96,500 Coulombs is passed through a solution, the amount of substance liberated or deposited at the electrode is directly related to:",
   ["Mass number of the ion", "One mole of electrons being transferred", "Avogadro's number of ions being discharged",
    "Standard electrode potential of the metal ion"], 1, "96,500 C = 1 faraday = the charge of one mole of electrons."),
 M(10, 9, 233, "10.10", "The experimental determination of Avogadro's number through electrolysis typically involves measuring:",
   ["The current and voltage applied.", "The mass of the substance deposited or liberated by a known charge.",
    "The conductivity of the electrolytic solution.", "The temperature changes during electrolysis."], 1,
   "N_A = (charge passed ÷ charge of one electron) ÷ moles deposited."),
 M(10, 10, 233, "10.22", "The principle of measuring DO by Winkler's Method is based on",
   ["Iodimetry", "Iodometry", "Acid-Base titration", "Complexometry"], 1,
   "Dissolved O₂ liberates I₂ from KI, and the I₂ is titrated with sodium thiosulfate (iodometry)."),
 M(10, 11, 233, "10.13", "A positive value for the standard electrode potential (E°) of a metal ion/metal half-cell (e.g., Cu²⁺/Cu) indicates that:",
   ["The metal is a strong reducing agent.", "The metal ion is readily oxidized.", "The metal ion is readily reduced.",
    "The metal will readily displace hydrogen from dilute acids."], 2, "A positive reduction potential means the ion gains electrons more readily than H⁺."),
 M(10, 12, 233, "10.7", "Which of the following changes would typically lead to an increase in the rate of electrolysis?",
   ["Decreasing the concentration of the electrolyte", "Increasing the distance between the electrodes",
    "Decreasing the surface area of the electrodes", "Increasing the current passed through the electrolytic cell"], 3,
   "The amount discharged per second is proportional to the current (Faraday's law)."),
 X("Short", 10, "a", "10.11", "How and why is the electrical double layer formed?"),
 X("Short", 10, "b", "10.13", "Why is the electrode potential of Cu called a reduction potential?"),
 X("Short", 10, "c", "10.15", "What are the advantages of a salt bridge in a galvanic cell?"),
 X("Short", 10, "d", "10.15", "How can we predict the feasibility of a chemical reaction using the cell voltage?"),
 X("Short", 10, "e", "10.7", "During electrolysis of aqueous NaCl, why is Na not liberated at the cathode?"),
 X("Short", 10, "f", "10.2", "Calculate the oxidation number of Cr in CrCl₃, Cr₂(SO₄)₃ and Cr₂O₇²⁻."),
 S(10, "g", 234, "10.19", "The order of decreasing reactivity of metals based on their position is K > Mg > Zn > Fe > Cu. Write balanced chemical equations for the reactions that would occur (if any) when: i) Copper is added to a solution of magnesium sulfate. ii) Iron is added to a dilute solution of hydrochloric acid.",
   "i) No reaction: Cu is less reactive than Mg and cannot displace it (Cu + MgSO₄ → no reaction). ii) Fe is above hydrogen and displaces it: Fe(s) + 2HCl(aq) → FeCl₂(aq) + H₂(g)."),
 S(10, "h", 234, "10.20", "Explain why some metals higher in the activity series can displace hydrogen from acids, while others lower in the series cannot.",
   "Metals above hydrogen have negative E° (reduction) values, so they lose electrons more easily than H₂ and reduce H⁺ to H₂ (Zn + 2H⁺ → Zn²⁺ + H₂, E°cell positive). Metals below hydrogen (Cu, Ag, Au) have positive E°, so E°cell would be negative and the reaction is not feasible."),
 S(10, "i", 234, "10.8", "Calculate the number of Faradays required to deposit 108 g of Ag¹⁺, 63.5 g of Cu²⁺ and 27 g of Al³⁺.",
   "Each mass is 1 mol. Ag⁺ + e⁻ → Ag: 1 F; Cu²⁺ + 2e⁻ → Cu: 2 F; Al³⁺ + 3e⁻ → Al: 3 F (6 F in all)."),
 # Short 10(j) left out: impossible as printed (see docstring).
 X("Short", 10, "k", "10.15", "For a cell of Ni (E° = −0.25 V) and Co (E° = −0.28 V), identify anode and cathode and calculate E°cell."),
 L(10, 3, 234, "10.18", "How electrode potential varies with concentration of an aqueous solution? Use the Nernst equation to explain this variation.",
   "The electrode potential depends on the concentration of the ions (and temperature). For Mⁿ⁺(aq) + ne⁻ → M(s), the Nernst equation is "
   "E = E° − (RT/nF) ln(1/[Mⁿ⁺]) = E° + (0.0591/n) log[Mⁿ⁺] at 298 K (R = 8.314 J K⁻¹ mol⁻¹, F = 96500 C mol⁻¹). "
   "Variation: increasing [Mⁿ⁺] makes E more positive (the reduction is favoured, Le Chatelier); decreasing [Mⁿ⁺] makes E more negative. At 1 M, E = E°. "
   "Example: Zn²⁺/Zn, E° = −0.76 V: in 0.01 M Zn²⁺, E = −0.76 + (0.0591/2) log(0.01) = −0.76 − 0.059 = −0.819 V; Cu²⁺/Cu in 0.1 M: E = 0.34 − 0.0296 = 0.31 V. "
   "For a cell aA + bB → cC + dD: Ecell = E°cell − (0.0591/n) log Q, so the cell voltage falls as products build up and becomes zero at equilibrium. A cell with the same electrodes in different concentrations (concentration cell) gives a voltage only because of this effect."),
 L(10, 4, 234, "10.10", "How Avogadro's number can be derived using an electrolytic cell?",
   "Principle: one faraday (96,500 C) is the charge of one mole of electrons, so N_A = F/e, where e = 1.602 × 10⁻¹⁹ C. "
   "Method: electrolyse a solution (e.g. CuSO₄ or AgNO₃) between weighed electrodes with an ammeter and rheostat in series. Pass a steady current I for a measured time t; charge Q = I × t. "
   "Wash, dry and reweigh the cathode to find the mass m of metal deposited; moles of metal = m/M; moles of electrons = n × m/M (n = charge on the ion, 2 for Cu²⁺, 1 for Ag⁺). "
   "Number of electrons passed = Q/e. N_A = (Q/e) ÷ (n m/M) = Q M/(n m e). "
   "Example: 1.00 A for 1930 s deposits 0.635 g Cu: Q = 1930 C, moles e⁻ = 2 × 0.635/63.5 = 0.0200 mol, electrons = 1930/1.602 × 10⁻¹⁹ = 1.205 × 10²², N_A = 1.205 × 10²²/0.0200 = 6.02 × 10²³ mol⁻¹."),
 X("Descriptive", 10, 5, "10.15", "Describe the construction and working of the Zn-Cu galvanic cell."),
 X("Descriptive", 10, 6, "10.12", "What is the standard hydrogen electrode? How is it used to measure the electrode potential of another electrode?"),
 N(10, 7, 235, "10.18", "Calculate the electrode potential for a zinc electrode immersed in a 0.010 mol dm⁻³ solution of zinc sulfate (ZnSO₄) at 298 K. The standard electrode potential (E°) for Zn²⁺(aq) + 2e⁻ ⇌ Zn(s) is −0.76 V. (Gas constant, R = 8.31 J K⁻¹ mol⁻¹, Faraday constant, F = 96500 C mol⁻¹)",
   "Nernst equation: E = E° − (RT/nF) ln(1/[Zn²⁺]), n = 2. "
   "RT/nF = (8.31 × 298)/(2 × 96500) = 0.01283 V. ln(1/0.010) = ln 100 = 4.605. "
   "E = −0.76 − 0.01283 × 4.605 = −0.76 − 0.059 = −0.819 V. "
   "Answer: E ≈ −0.82 V (more negative than E° because [Zn²⁺] is below 1 M)."),
 N(10, 8, 235, "10.8", "A constant current of 2.00 A is passed through a solution of copper(II) sulfate (CuSO₄) for 30.0 minutes. Calculate the mass of copper deposited at the cathode. (Molar mass of Cu = 63.5 g mol⁻¹, Faraday constant, F = 96500 C mol⁻¹)",
   "Q = I × t = 2.00 A × (30.0 × 60) s = 3600 C. "
   "Moles of electrons = 3600/96500 = 0.03731 mol. Cu²⁺ + 2e⁻ → Cu, so moles of Cu = 0.03731/2 = 0.01865 mol. "
   "Mass of Cu = 0.01865 × 63.5 = 1.18 g."),
 N(10, 9, 235, "10.14", "A galvanic cell consists of a standard hydrogen electrode (SHE) and a Ni²⁺(aq)/Ni(s) half-cell. The measured cell potential at 298 K is 0.25 V, and the nickel electrode is the negative terminal. a) Write the balanced overall cell reaction. b) Determine the standard electrode potential (E°) of the Ni²⁺(aq)/Ni(s) half-cell. c) Identify which electrode is the anode and which is the cathode.",
   "a) Ni is the negative terminal, so Ni is oxidized and H⁺ is reduced: Ni(s) → Ni²⁺ + 2e⁻; 2H⁺ + 2e⁻ → H₂(g); overall Ni(s) + 2H⁺(aq) → Ni²⁺(aq) + H₂(g). "
   "b) E°cell = E°cathode − E°anode: 0.25 V = 0.00 V − E°(Ni²⁺/Ni), so E°(Ni²⁺/Ni) = −0.25 V. "
   "c) Anode (negative, oxidation): Ni²⁺/Ni electrode. Cathode (positive, reduction): the standard hydrogen electrode."),

 # ---- Chapter 11: Hydrocarbons (exercise p. 261-264)
 M(11, 1, 261, "11.8", "An alkene undergoes ozonolysis followed by reduction with zinc dust and water to yield propanone and methanal. The alkene is:",
   ["1-Butene", "2-Butene", "2-Methylpropene", "2-Methyl-2-butene"], 2,
   "Joining (CH₃)₂C=O and O=CH₂ at the C=O carbons gives (CH₃)₂C=CH₂, 2-methylpropene."),
 M(11, 2, 262, "11.8", "Which of the following reagents is typically used for the acid-catalyzed hydration of alkenes to form alcohols?",
   ["H₂/Ni", "O₃ followed by Zn/H₂O", "Dilute H₂SO₄", "Br₂ in CCl₄"], 2, "Alkene + H₂O (dilute H₂SO₄ catalyst) → alcohol."),
 M(11, 3, 262, "11.5", "Halogenation of alkanes is an example of:",
   ["Electrophilic substitution", "Nucleophilic substitution", "Free-radical substitution", "Oxidation"], 2,
   "CH₄ + Cl₂ (light) → CH₃Cl + HCl by a free-radical chain mechanism."),
 M(11, 4, 262, "11.4", "Which of the following reactions can an alkane undergo?",
   ["Addition", "Substitution", "Polymerization", "Nitration"], 1, "Alkanes are saturated, so they undergo substitution, not addition."),
 M(11, 5, 262, "11.8", "What is the first step in the electrophilic addition reaction of alkenes?",
   ["Formation of a carbocation", "Attack by a nucleophile", "Attack by an electrophile on the double bond", "Formation of a free radical"], 2,
   "The electrophile (e.g. H⁺) first attacks the π electrons; this produces the carbocation."),
 M(11, 6, 262, "11.8", "The addition of unsymmetrical reagent to an unsymmetrical alkene is in accordance with the rule/principle?",
   ["Markovnikov's rule", "Hund's rule", "Le Chatelier's principle", "Aufbau principle"], 0, "E.g. propene + HBr → 2-bromopropane."),
 X("MCQ", 11, 7, "11.3", "The most stable carbocation is:"),
 M(11, 8, 262, "11.8", "Markovnikov's rule is applicable to:",
   ["CH₂=CH₂", "CH₃-CH₂-CH₃", "CH₃-CH=CH-CH₃", "(CH₃)₂C=CH₂"], 3, "Only (CH₃)₂C=CH₂ is an unsymmetrical alkene."),
 M(11, 9, 262, "11.8", "What intermediate is formed during the electrophilic addition of HBr to an alkene?",
   ["Carbocation", "Carbanion", "Radical", "Epoxide"], 0, "H⁺ adds to the double bond giving a carbocation, which Br⁻ then attacks."),
 M(11, 10, 262, "11.9", "The enhanced stability of conjugated dienes compared to isolated dienes is primarily attributed to:",
   ["Inductive effects of the double bonds.", "Increased s-character of the hybridised orbitals.",
    "Delocalisation of π electrons across the conjugated system.", "Steric hindrance between the double bonds."], 2,
   "The p orbitals overlap over all four carbons, spreading out the π electrons."),
 M(11, 11, 263, "11.3", "Which of the following carbocations would be the least stable?",
   ["(CH₃)₂CH⁺", "CH₃CH₂⁺", "CH₃⁺", "(CH₃)₃C⁺"], 2, "CH₃⁺ has no alkyl groups to donate electron density."),
 M(11, 12, 263, "11.8", "Which of the following is the repeating unit in the polymer poly(ethene)?",
   ["-CH₂-CH₃", "-CH=CH-", "-CH₂-CH₂-", "-CH(CH₃)-CH₂-"], 2, "n CH₂=CH₂ → (-CH₂-CH₂-)n."),
 S(11, "a", 263, "11.1", "Define the following: i) Cycloalkanes ii) Isomerism iii) Conjugated dienes iv) Inductive effect",
   "i) Cycloalkanes: saturated hydrocarbons whose carbon atoms form a ring, CnH2n, e.g. cyclohexane C₆H₁₂. "
   "ii) Isomerism: compounds with the same molecular formula but different structures/arrangements, e.g. butane and 2-methylpropane (C₄H₁₀). "
   "iii) Conjugated dienes: dienes in which two C=C bonds are separated by one single bond, e.g. CH₂=CH-CH=CH₂ (buta-1,3-diene). "
   "iv) Inductive effect: the permanent shift of σ-bond electrons along a carbon chain caused by an electronegative atom or group (−I, e.g. Cl) or an electron-releasing group (+I, e.g. alkyl groups)."),
 S(11, "b", 263, "11.3", "Differentiate between: i) Aliphatic and Aromatic hydrocarbons ii) Homolytic and Heterolytic Fission iii) Electrophile and Nucleophile",
   "i) Aliphatic hydrocarbons have open chains or non-aromatic rings (alkanes, alkenes, alkynes); aromatic hydrocarbons contain a benzene ring with delocalised π electrons (benzene, toluene). "
   "ii) Homolytic fission: a bond breaks evenly, each atom keeps one electron, giving free radicals (Cl-Cl → 2Cl•, in light); heterolytic fission: one atom takes both electrons, giving ions (H-Br → H⁺ + Br⁻). "
   "iii) An electrophile is an electron-deficient species that attacks electron-rich sites (H⁺, Br⁺, NO₂⁺); a nucleophile is an electron-rich species with a lone pair or negative charge that attacks electron-poor sites (OH⁻, CN⁻, NH₃)."),
 X("Short", 11, "c", "11.4", "Explain why alkanes do not undergo addition reactions."),
 X("Short", 11, "d", "11.6", "How is an elimination reaction the opposite of an addition reaction?"),
 X("Short", 11, "e", "11.3", "Compare the stability of carbocations formed from propene and 2-butene."),
 S(11, "f", 263, "11.10", "Given the molecular formula C₅H₁₀, list all possible structural isomers that are alkenes.",
   "Five structural isomers: pent-1-ene CH₂=CH-CH₂CH₂CH₃; pent-2-ene CH₃-CH=CH-CH₂CH₃ (cis and trans forms); 2-methylbut-1-ene CH₂=C(CH₃)-CH₂CH₃; 3-methylbut-1-ene CH₂=CH-CH(CH₃)₂; 2-methylbut-2-ene (CH₃)₂C=CH-CH₃."),
 X("Short", 11, "g", "11.8", "When propene reacts with HBr, 2-bromopropane is the major product. Explain."),
 S(11, "h", 263, "11.9", "Explain why conjugated alkenes may show different reactivity compared to isolated alkenes.",
   "In conjugated alkenes the π electrons are delocalised over all the double-bond carbons, so they are more stable. Electrophilic attack gives a resonance-stabilised allylic carbocation, so they react readily and give both 1,2- and 1,4-addition products (CH₂=CH-CH=CH₂ + HBr → CH₃CHBrCH=CH₂ + CH₃CH=CHCH₂Br); isolated double bonds react independently like simple alkenes."),
 X("Short", 11, "i", "11.3", "How do inductive effects of alkyl groups stabilize carbocations?"),
 S(11, "j", 263, "11.8", "Write the equation for each reaction. i. CH₃CH₂CH=CH₂ with H₂ (Ni catalyst) ii. CH₃CH=CH₂ with Cl₂ iii. CH₃CH₂CH=CHCH₂CH₃ with H₂O (H₂SO₄ catalyst)",
   "i) CH₃CH₂CH=CH₂ + H₂ →(Ni) CH₃CH₂CH₂CH₃ (butane). ii) CH₃CH=CH₂ + Cl₂ → CH₃CHClCH₂Cl (1,2-dichloropropane). iii) CH₃CH₂CH=CHCH₂CH₃ + H₂O →(H₂SO₄) CH₃CH₂CH(OH)CH₂CH₂CH₃ (hexan-3-ol)."),
 S(11, "k", 263, "11.2", "Write structural formulas for each of the following compounds: i) Isobutylene ii) 2,3,4,4-Tetramethyl-2-pentene iii) 2,5-Heptadiene iv) 4,5-Dimethyl-2-hexene v) Vinylacetylene vi) 1,3-Pentadiene vii) 1-Butyne viii) 3-n-Propyl-1,4-pentadiene ix) Vinyl bromide x) But-1-en-3-yne xi) 4-Methyl-2-pentyne xii) Isopentane",
   "i) CH₂=C(CH₃)₂ ii) (CH₃)₂C=C(CH₃)-C(CH₃)₃ iii) CH₃-CH=CH-CH₂-CH=CH-CH₃ iv) CH₃-CH=CH-CH(CH₃)-CH(CH₃)-CH₃ v) CH₂=CH-C≡CH vi) CH₂=CH-CH=CH-CH₃ vii) HC≡C-CH₂-CH₃ viii) CH₂=CH-CH(CH₂CH₂CH₃)-CH=CH₂ ix) CH₂=CHBr x) CH₂=CH-C≡CH xi) CH₃-C≡C-CH(CH₃)-CH₃ xii) (CH₃)₂CH-CH₂-CH₃",
   diff="medium"),
 S(11, "l", 264, "11.2", "Write down names of the following compounds according to IUPAC system: i) H₃C-CH=CH(CH₂)₂CH₃ ii) (CH₃)₂C=CH₂ iii) CH₃-CH₂-CH₂-C(=CH₂)-CH(CH₃)₂ iv) CH₂=CH-CH=CH₂ v) CH₂=C(C₂H₅)-CH₂CH₂CH₃ vi) (CH₃CH₂)₃CH vii) CH₃CH₂C(CH₃)₂CH(CH₂CH₃)CH₃ viii) CH₂=CH-C≡C-CH=CH₂ ix) (CH₃)₃C-CH₂-C(CH₃)₃ x) CH₂=CH-C≡CH xi) CH₃C(CH₃)₂(CH₂)CH₃ a) H₃C-CH₂-CH(CH₂CH₃)-CH₂-CH₂CH₃ b) (CH₃)₂CH-CH(CH₃)-CH(CH₃)₂ c) H₃C-CH₂-CH₂-CH(CH₃)₂",
   "i) hex-2-ene ii) 2-methylpropene iii) 2-isopropylpent-1-ene iv) buta-1,3-diene v) 2-ethylpent-1-ene vi) 3-ethylpentane vii) 3,3,4-trimethylhexane viii) hexa-1,5-dien-3-yne ix) 2,2,4,4-tetramethylpentane x) but-1-en-3-yne xi) 2,2-dimethylbutane a) 3-ethylhexane b) 2,3,4-trimethylpentane c) 2-methylpentane",
   diff="medium"),
 X("Descriptive", 11, 3, "11.5", "Describe the free radical halogenation of methane using Cl₂ as an example."),
 X("Descriptive", 11, 4, "11.6", "Describe the preparation of alkenes by dehydrohalogenation of alkyl halides and dehydration of alcohols."),
 X("Descriptive", 11, 5, "11.8", "Describe the mechanism of electrophilic addition of hydrogen halides to alkenes. Discuss Markovnikov's rule."),
 L(11, 6, 264, "11.8", "Explain the following reactions of alkenes with examples: a) Halogenation b) Ozonolysis c) Epoxidation d) Polymerization",
   "a) Halogenation: alkenes add Br₂ or Cl₂ (in CCl₄) across the double bond at room temperature to give vicinal dihalides: CH₂=CH₂ + Br₂ → BrCH₂-CH₂Br (1,2-dibromoethane). The red-brown colour of bromine disappears, a test for unsaturation. "
   "b) Ozonolysis: O₃ adds to the C=C to form an ozonide, which is reduced with Zn dust and water to give carbonyl compounds; the double bond is cleaved: CH₃CH=CH₂ + O₃ → ozonide →(Zn/H₂O) CH₃CHO + HCHO. The products locate the double bond. "
   "c) Epoxidation: alkenes react with a peroxy acid (e.g. peroxybenzoic acid) or with O₂ over Ag at about 250 °C to give epoxides (three-membered cyclic ethers): 2CH₂=CH₂ + O₂ →(Ag) 2 ethylene oxide (oxirane); epoxides are hydrolysed to glycols. "
   "d) Polymerization: many alkene molecules (monomers) join at high pressure/temperature with a catalyst or initiator to form a polymer: n CH₂=CH₂ → (-CH₂-CH₂-)n polyethene; n CH₂=CHCl → PVC; n CH₂=CHCH₃ → polypropene. Used for plastics, bags, pipes."),

 # ---- Chapter 12: Nitrogen and Sulfur (exercise p. 280-282)
 M(12, 1, 280, "12.1", "Despite being the most abundant gas in the Earth's atmosphere, nitrogen does not readily participate in combustion reactions because:",
   ["It is denser than oxygen.", "It has a high specific heat capacity.", "Breaking the N≡N bond requires a large amount of energy.", "It is a noble gas."], 2,
   "The N≡N bond energy is about 945 kJ mol⁻¹."),
 M(12, 2, 280, "12.2", "A student heats a solid ammonium salt with a solution of a strong alkali. The gas produced turns damp red litmus paper blue and has a characteristic pungent smell. The gas is:",
   ["Hydrogen (H₂)", "Carbon dioxide (CO₂)", "Ammonia (NH₃)", "Sulfur dioxide (SO₂)"], 2,
   "NH₄Cl + NaOH → NaCl + H₂O + NH₃; NH₃ is basic and pungent."),
 M(12, 3, 280, "12.2", "The shape of ammonium is",
   ["Pyramidal", "Triangular planar", "Tetrahedral", "Linear"], 2, "NH₄⁺ has four bond pairs and no lone pair: tetrahedral (109.5°)."),
 M(12, 4, 281, "12.6", "In a catalytic converter, the conversion of nitrogen oxides (NOx) into nitrogen gas (N₂) and oxygen gas (O₂) is a process of:",
   ["Oxidation", "Reduction", "Combustion", "Neutralization"], 1, "N goes from +2/+4 to 0: 2NO → N₂ + O₂ over Rh."),
 M(12, 5, 281, "12.5", "PAN formation starts when______ reacts with the hydrocarbon.",
   ["NO", "NO₂", "O₃", "HO•"], 1, "NO₂ combines with hydrocarbon-derived peroxy radicals to give peroxyacetyl nitrate."),
 M(12, 6, 281, "12.7", "Nitrification is the process by which:",
   ["Atmospheric nitrogen is converted into ammonia.", "Nitrate is converted into nitrogen gas.",
    "Ammonia is converted into nitrite and then nitrate.", "Organic nitrogen is converted into ammonia."], 2,
   "NH₄⁺ → NO₂⁻ → NO₃⁻ by nitrifying bacteria."),
 M(12, 7, 281, "12.9", "The most stable species in an acidic environment is",
   ["SO₄²⁻", "SO₂", "H₂S", "S"], 2, "At pH 0 the −2 state (H₂S) has the lowest free energy (book p. 273: H₂S in acid, SO₄²⁻ in base)."),
 M(12, 8, 281, "12.11", "Which gas is used in separating heavy water from normal water?",
   ["SO₂", "H₂S", "NH₃", "NO₂"], 1, "Heavy water (D₂O) is concentrated by H₂S-water exchange (Girdler sulfide process)."),
 M(12, 9, 281, "12.9", "The oxidation state of sulfur in H₂SO₄ is",
   ["+1", "+2", "+4", "+6"], 3, "2(+1) + x + 4(−2) = 0, x = +6."),
 M(12, 10, 281, "12.12", "The drug omeprazole contains ______ group.",
   ["Thiol", "Sulfoxide", "Bisulfide", "Sulfone"], 1, "Omeprazole has an S=O (sulfinyl/sulfoxide) group."),
 M(12, 11, 281, "12.13", "Sulfur dioxide (SO₂) produced from the combustion of sulfur can be further oxidized to sulfur trioxide (SO₃) under specific conditions, such as in the presence of a:",
   ["Catalyst (e.g., vanadium(V) oxide) and high temperature", "Catalyst (e.g., iron) and low temperature",
    "Strong reducing agent and high pressure", "Dilute acid and room temperature"], 0, "2SO₂ + O₂ ⇌ 2SO₃ over V₂O₅ at about 450 °C."),
 M(12, 12, 282, "12.13", "Sulfur trioxide (SO₃) is not directly dissolved in water to produce sulfuric acid in the Contact Process because this reaction is:",
   ["Too slow", "Reversible and would result in a low yield", "Highly exothermic and produces a mist of sulfuric acid", "Requires very high pressures"], 2,
   "So SO₃ is absorbed in conc. H₂SO₄ to form oleum, which is then diluted."),
 X("Short", 12, "a", "12.1", "List two reasons for the inertness of N₂."),
 X("Short", 12, "b", "12.1", "How is nitrogen isolated from air?"),
 X("Short", 12, "c", "12.2", "Why is ammonia a weak base?"),
 X("Short", 12, "d", "12.5", "Write the reactions of photochemical smog formation."),
 X("Short", 12, "e", "12.6", "What is the construction and function of a catalytic converter?"),
 X("Short", 12, "f", "12.8", "Why is sulfur quite unreactive at room temperature?"),
 X("Short", 12, "g", "12.9", "Which are the most stable oxidation states of sulfur in water at pH 0 and pH 14?"),
 X("Short", 12, "h", "12.10", "How does sulfur react with halogens?"),
 S(12, "i", 282, "12.8", "Draw the structures of cyclo-octasulfur (S₈) and sulfuric acid.",
   "S₈: a puckered eight-membered ring of S atoms joined by single S-S bonds (crown shape, S-S-S angle about 108°). H₂SO₄: S at the centre, tetrahedral, bonded to two OH groups and two O atoms by S=O double bonds: (HO)₂S(=O)₂."),
 X("Short", 12, "j", "12.11", "What is the role of sulfur in the vulcanization of rubber?"),
 X("Short", 12, "k", "12.11", "What is the composition of gunpowder and its combustion reaction?"),
 S(12, "l", 282, "12.12", "What is the importance of disulfide bridges?",
   "Disulfide bridges (-S-S-) are covalent links formed between the -SH groups of two cysteine units. They hold protein chains in their 3-D shape (e.g. insulin, keratin of hair), give strength and stability, and cross-link rubber during vulcanization."),
 S(12, "m", 282, "12.13", "Write down self-ionization equation of sulfuric acid and its ionization in water.",
   "Self-ionization: 2H₂SO₄ ⇌ H₃SO₄⁺ + HSO₄⁻. In water (dibasic acid): H₂SO₄ + H₂O → H₃O⁺ + HSO₄⁻ (complete); HSO₄⁻ + H₂O ⇌ H₃O⁺ + SO₄²⁻ (partial)."),
 S(12, "n", 282, "12.13", "Give two examples where sulfuric acid acts as a dehydrating agent.",
   "C₁₂H₂₂O₁₁ (sugar) →(conc. H₂SO₄) 12C + 11H₂O (charring); HCOOH →(conc. H₂SO₄) CO + H₂O (also C₂H₅OH → C₂H₄ + H₂O at 170 °C; blue CuSO₄·5H₂O turns white)."),
 S(12, "o", 282, "12.13", "How does V₂O₅ catalyze the formation of SO₃?",
   "V₂O₅ oxidizes SO₂ to SO₃ and is itself reduced: SO₂ + V₂O₅ → SO₃ + 2VO₂; the reduced oxide is reoxidized by oxygen: 2VO₂ + ½O₂ → V₂O₅. So it is regenerated (vanadium changes between +5 and +4) and speeds up 2SO₂ + O₂ ⇌ 2SO₃ at about 450 °C."),
 S(12, "p", 282, "12.13", "What is purpose of formation of oleum?",
   "SO₃ dissolved directly in water gives a mist of acid (very exothermic), so it is absorbed in 98% H₂SO₄ to form oleum, SO₃ + H₂SO₄ → H₂S₂O₇, which is then diluted safely: H₂S₂O₇ + H₂O → 2H₂SO₄. Oleum is also a convenient form to store/transport SO₃."),
 X("Descriptive", 12, 3, "12.2", "Explain the preparation and basicity of ammonia."),
 X("Descriptive", 12, 4, "12.5", "How do oxides of nitrogen (NOx) cause photochemical smog and PAN? Give the mechanism."),
 L(12, 5, 282, "12.13", "Give flowsheet diagram and equations involved in the contact process.",
   "Flowsheet (in words): sulfur (or pyrite) burner → dust remover → washing tower → drying tower (conc. H₂SO₄) → arsenic purifier → heat exchanger → converter (V₂O₅) → cooler → absorption tower (98% H₂SO₄) → oleum → dilution tank → H₂SO₄. "
   "1) Burning: S + O₂ → SO₂ (or 4FeS₂ + 11O₂ → 2Fe₂O₃ + 8SO₂). 2) Purification: SO₂ and air are freed of dust, moisture and arsenic oxide, which would poison the catalyst. "
   "3) Conversion: 2SO₂ + O₂ ⇌ 2SO₃, ΔH = −196 kJ mol⁻¹, over V₂O₅ at 400-450 °C and 1-2 atm with excess air (exothermic and reversible, so a moderate temperature gives a good yield at a good rate). "
   "4) Absorption: SO₃ + H₂SO₄ → H₂S₂O₇ (oleum), since direct absorption in water forms an acid mist. 5) Dilution: H₂S₂O₇ + H₂O → 2H₂SO₄ (98%)."),
 L(12, 6, 282, "12.13", "Discuss sulfuric acid as an oxidizing agent and a dehydrating agent with three reactions for each.",
   "Oxidizing agent: hot concentrated H₂SO₄ gives nascent oxygen (H₂SO₄ → H₂O + SO₂ + [O]) and is reduced to SO₂. "
   "1) Cu + 2H₂SO₄ → CuSO₄ + SO₂ + 2H₂O; 2) C + 2H₂SO₄ → CO₂ + 2SO₂ + 2H₂O; 3) S + 2H₂SO₄ → 3SO₂ + 2H₂O (also 2HBr + H₂SO₄ → Br₂ + SO₂ + 2H₂O). "
   "Dehydrating agent: conc. H₂SO₄ has a strong affinity for water and removes water or the elements of water from compounds. "
   "1) C₁₂H₂₂O₁₁ → 12C + 11H₂O (sugar chars black); 2) HCOOH → CO + H₂O; 3) C₂H₅OH → CH₂=CH₂ + H₂O at 170 °C (also CuSO₄·5H₂O, blue → CuSO₄, white; it is used to dry gases)."),
]

globals().update(split(ITEMS))
