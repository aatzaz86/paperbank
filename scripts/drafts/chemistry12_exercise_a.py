# -*- coding: utf-8 -*-
"""Class 12 Chemistry (Punjab) - the book's END-OF-CHAPTER EXERCISE, chapters 17-20. See chemistry12_exercise_helpers.py.
Exercise pages (printed): ch17 p. 12-13, ch18 p. 32-34, ch19 p. 53-55, ch20 p. 68-71.

Left out (misprinted / impossible as printed, all removed by the ALP anyway):
- MCQ 19.6 "Which carbon in CH3CH(CH3)CH2CH(OH)CH3 is chiral?" (C-1 / C-2 / C-3 / C-4): the chiral carbon is the CH(OH)
  carbon, which is C-4 counting along the formula as written but C-2 in the IUPAC numbering (4-methylpentan-2-ol), so two
  options are defensible.
- Short 19(a) "Define enantiomers. Give enantiomers of 2-methylbutan-2-ol.": 2-methylbutan-2-ol, (CH3)2C(OH)CH2CH3, has no
  chiral carbon and no enantiomers (MCQ 19.5 of the same exercise uses it as the achiral option).
- Descriptive 19.7 "... Draw the structures of enantiomers and meso form of lactic acid.": lactic acid has one chiral carbon
  and no meso form.

Book numbering: ch18's descriptive questions are printed Q4, Q3, Q4, Q5, Q6 (five questions). They are numbered in order as
Descriptive 18.4-18.8; the ALP's descriptive 7 and 8 then fall on the redox (18.10) and stereoisomerism (18.9) questions,
whose topics are removed.

Wording fixes: CRQ 17(a) "Why the melting point and density of beryllium are higher than other" -> "Why are ... higher than
those of other"; Short 17(f) reworded into a question ("increase down the group"); MCQ 18.7 "occurbesides" -> "occur besides",
"form +2" -> "from +2"; Short 18(b) "." -> "?"; Short 18(d) "Why the complex ... is more stable" -> "Why is the complex ...
more stable"; Short 18(j)/(k) "How it reflects" / "How coordination number 4 has" -> "How does it reflect" / "How does
coordination number 4 have"; Short 18(l) "[PtNH ) Cl ]" -> "[Pt(NH₃)₂Cl₂]"; Short 18(m) "cis-plantin" -> "cisplatin";
Descriptive 18.7 "takes place" -> "take place"; MCQ 19.3 "substation" -> "substitution"; MCQ 20.3 "aluminium chloride." ->
"aluminium chloride:"; Short 20(c) acylium ion written R–C⁺=O.
Figures put into words: Short 19(c) (cyclohexane, penta-1,3-diene and cyclobuta-1,3-diene skeletal formulae); Short 20(d)
(2-hydroxybenzoic acid, 1-iodo-2-nitrobenzene, 1,2-dimethylbenzene, 1-bromo-3,5-dimethylbenzene); CRQ 20(b) (methylbenzene
+ SO₃ → 4-methylbenzenesulfonic acid D, intermediate box to be completed); CRQ 20(c) (benzoic acid → 3-nitrobenzoic acid).
CRQ 17(a): the book's premise holds for the melting point; beryllium is denser than Mg and Ca but not than Sr and Ba - the
answer says so.

Topic vs ALP list (sec is the honest topic; rem follows from the sec or the ALP list):
- About a removed topic but not named by the ALP: Short 17(a) (solubility of hydroxides, 17.5); MCQ 18.10, Short 18(l),
  Short 18(m) (stereoisomerism, 18.9); CRQ 19(a) (free-radical substitution mechanism, 19.8); Descriptive 20.4 (benzene vs
  alkene reactivity, 20.3).
- Named by the ALP although their topic is live: MCQ 18.9, Short 18(g), 18(j), 18(k) (complexes, 18.3); CRQ 20(a), 20(b)
  (electrophilic substitution, 20.3.1).
Duplicates of the site bank are listed with X(...)."""
exec(open("scripts/drafts/chemistry12_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 17: Group 2 Elements (exercise p. 12-13)
 X("MCQ", 17, 1, "17.2", "Which Group 2 oxide forms the most alkaline solution in water?"),
 M(17, 2, 12, "17.2", "Which Group 2 element does not react with water or steam?",
   ["Beryllium (Be)", "Magnesium (Mg)", "Calcium (Ca)", "All Group 2 metals react"], 0,
   "Beryllium is protected by a thin, tightly held BeO layer and does not react with water even as steam."),
 M(17, 3, 12, "17.2", "What are the products when magnesium reacts with steam?",
   ["Mg(OH)₂ and H₂", "MgO and H₂", "Mg(OH)₂ only", "MgO and H₂O"], 1,
   "Mg(s) + H₂O(g) → MgO(s) + H₂(g); with steam the oxide, not the hydroxide, is formed."),
 M(17, 4, 12, "17.2", "The species formed when a Group 2 basic oxide (e.g., CaO) reacts with water:",
   ["A salt and hydrogen", "A metal hydroxide", "A metal carbonate", "A salt and water"], 1,
   "CaO(s) + H₂O(l) → Ca(OH)₂; a basic oxide and water give the metal hydroxide."),
 M(17, 5, 12, "17.4", "Which Group 2 carbonate is the most thermally stable?",
   ["BeCO₃", "MgCO₃", "CaCO₃", "BaCO₃"], 3,
   "Ba²⁺ is the largest cation with the lowest polarizing power, so it distorts the carbonate ion least."),
 M(17, 6, 12, "17.4", "What are the products of heating a Group 2 nitrate (e.g., Ca(NO₃)₂)?",
   ["Metal oxide, CO₂, O₂", "Metal oxide, NO₂, O₂", "Metal hydroxide, N₂, O₂", "Metal, NO₂, H₂O"], 1,
   "2Ca(NO₃)₂ → 2CaO + 4NO₂ + O₂."),
 M(17, 7, 12, "17.4", "The reason for the increasing thermal stability of Group 2 nitrates down the group is:",
   ["Smaller cations, higher polarizing power", "Larger cations, lower polarizing power",
    "Larger size of the nitrate ion (NO₃⁻)", "Decrease in the charge on the cation"], 1,
   "Down the group the 2+ cations get larger, polarize the nitrate ion less, so more heat is needed to decompose it."),
 M(17, 8, 12, "17.5", "Which Group 2 sulphate is the least soluble in water?",
   ["MgSO₄", "BaSO₄", "CaSO₄", "BeSO₄"], 1,
   "Sulphate solubility falls down the group; BaSO₄ is practically insoluble."),
 M(17, 9, 12, "17.5", "Which of the following is the least soluble in water?",
   ["Mg(OH)₂", "Ba(OH)₂", "MgSO₄", "BaSO₄"], 3,
   "BaSO₄ (about 10⁻⁵ mol dm⁻³) is even less soluble than Mg(OH)₂ (about 10⁻⁴ mol dm⁻³); Ba(OH)₂ and MgSO₄ are soluble."),
 M(17, 10, 13, "17.6", "Why does Be²⁺ form complexes more easily than Ba²⁺?",
   ["Larger size", "Lower charge density", "Higher charge density", "More d-orbitals"], 2,
   "The very small Be²⁺ ion has a high charge density and strongly attracts ligand lone pairs."),
 S(17, "a", 13, "17.5", "Exactly 0.1 moles of calcium hydroxide and barium hydroxide are added to separate beakers containing "
   "100 cm³ of water and stirred to form saturated solutions. Explain which solution has the higher pH value.",
   "The barium hydroxide solution. Solubility of Group 2 hydroxides increases down the group: Ba(OH)₂ is much more soluble "
   "than Ca(OH)₂ (sparingly soluble), so more of it dissolves, [OH⁻] is higher and the pH is higher."),
 S(17, "b", 13, "17.5", "The size of dichromate ion is larger than the sulphate ion. Following the pattern for the solubilities "
   "of Group 2 sulphates, predict which of calcium dichromate and strontium dichromate is more soluble in water?",
   "Calcium dichromate. With a large anion the lattice enthalpy changes little down the group while the hydration enthalpy "
   "of the cation falls sharply, so (as for sulphates) solubility decreases down the group; Ca²⁺ is above Sr²⁺."),
 S(17, "c", 13, "17.2", "Write balanced equations for the reaction of Ba with cold water.",
   "Ba(s) + 2H₂O(l) → Ba(OH)₂(aq) + H₂(g)"),
 S(17, "d", 13, "17.2", "Why does Be metal form a protective layer on reacting with air while other members do not do so? Explain "
   "in terms of the strength of bonding between Be²⁺ and oxide ion.",
   "Be²⁺ is very small with a very high charge density, so the Be–O bond is short, strong and largely covalent. The BeO formed "
   "is a thin, compact, non-porous layer that sticks firmly to the metal and stops further attack; the larger ions of the "
   "other members bond less strongly and their oxide layers are not protective."),
 S(17, "e", 13, "17.4", "Predict the products of the thermal decomposition of barium nitrate. Write the chemical equation.",
   "Barium oxide, nitrogen dioxide and oxygen: 2Ba(NO₃)₂(s) → 2BaO(s) + 4NO₂(g) + O₂(g)"),
 S(17, "f", 13, "17.5", "Why does the solubility of Group 2 hydroxides increase down the group? Explain in terms of the relative "
   "changes in ΔH_hyd and ΔH_lattice.",
   "The OH⁻ ion is small, so as the cation gets larger the lattice enthalpy falls sharply, while the hydration enthalpy of "
   "the cation falls less. ΔH_solution (= ΔH_lattice + ΔH_hyd) therefore becomes more favourable (less endothermic / more "
   "exothermic) down the group, and solubility increases from Mg(OH)₂ to Ba(OH)₂."),
 S(17, "g", 13, "17.7", "In Dow Process, write the balanced equation for the precipitation of magnesium ions from seawater.",
   "Slaked lime is added: Mg²⁺(aq) + Ca(OH)₂(aq) → Mg(OH)₂(s) + Ca²⁺(aq), i.e. Mg²⁺(aq) + 2OH⁻(aq) → Mg(OH)₂(s)"),
 S(17, "h", 13, "17.8", "State one medical use of BaSO₄ and Mg(OH)₂ each.",
   "BaSO₄: 'barium meal' for X-ray imaging of the digestive tract (insoluble, so not toxic). Mg(OH)₂: antacid / laxative "
   "(milk of magnesia) to neutralize excess stomach acid."),
 C(17, "a", 13, "17.1", "Why are the melting point and density of beryllium higher than those of other Group 2 elements?",
   "Beryllium has the smallest atoms, so its two valence electrons are held close to the small Be²⁺ cores and the metallic "
   "bonding is the strongest in the group; this gives the highest melting point (1287 °C). Its small atoms also pack very "
   "closely, so it is denser than Mg and Ca; Sr and Ba are denser still only because of their much larger atomic masses."),
 C(17, "b", 13, "17.1", "Why are Group 1 metals more reactive than Group 2 metals in the same period?",
   "A Group 1 atom is larger and has one less proton, so its single outer electron is held less strongly. It needs to lose "
   "only one electron (low first ionization energy), whereas a Group 2 atom must lose two electrons needing I₁ + I₂. So Group 1 "
   "metals form their ions more easily and react faster."),
 C(17, "c", 13, "17.8", "Explain why calcium hydroxide is used in agriculture.",
   "Calcium hydroxide (slaked lime) is a base: it neutralizes excess acidity in soil (liming), e.g. 2H⁺ + Ca(OH)₂ → Ca²⁺ + "
   "2H₂O, raising the pH to suit crops and supplying calcium; it is also used to treat acidic lakes."),
 L(17, 4, 13, "17.2", "Describe the reactivity of Group 2 elements with water and dilute hydrochloric acid. Provide relevant "
   "chemical equations and differences in their reactivity.",
   "With water: Be does not react even with steam (protective BeO layer). Mg reacts very slowly with cold water but burns in "
   "steam: Mg + H₂O(g) → MgO + H₂. Ca, Sr and Ba react with cold water, increasingly vigorously, giving the hydroxide and "
   "hydrogen: M(s) + 2H₂O(l) → M(OH)₂(aq) + H₂(g), e.g. Ca + 2H₂O → Ca(OH)₂ + H₂; the solutions become more alkaline down "
   "the group as the hydroxides become more soluble.\n"
   "With dilute HCl: all react (Be slowly) to give the chloride and hydrogen: M(s) + 2HCl(aq) → MCl₂(aq) + H₂(g), e.g. "
   "Mg + 2HCl → MgCl₂ + H₂; the rate increases from Be to Ba.\n"
   "Reason for the trend: down the group atomic radius and shielding increase, so I₁ + I₂ decrease and the atoms lose their "
   "two electrons more easily; reactivity (and electropositive character) therefore increases Be < Mg < Ca < Sr < Ba."),
 X("Descriptive", 17, 5, "17.4", "Explain the thermal decomposition of Group 2 nitrates and carbonates and the trend in their stability."),
 L(17, 6, 13, "17.5", "Explain the solubility of sulphates and hydroxides of Group 2 elements, and discuss the trend in their "
   "solubility down the group with appropriate examples.",
   "Solubility depends on the balance between lattice enthalpy (energy needed to break the lattice) and hydration enthalpy "
   "of the ions (energy released): ΔH_sol = ΔH_lattice + ΔH_hyd. Both become smaller down the group as the cation grows.\n"
   "Hydroxides: solubility increases down the group. OH⁻ is small, so the lattice enthalpy falls faster than the hydration "
   "enthalpy; Mg(OH)₂ is almost insoluble, Ca(OH)₂ sparingly soluble (lime water), Sr(OH)₂ more soluble and Ba(OH)₂ fairly "
   "soluble, giving strongly alkaline solutions.\n"
   "Sulphates: solubility decreases down the group. SO₄²⁻ is large, so the lattice enthalpy hardly changes, while the "
   "hydration enthalpy of the cation falls sharply; MgSO₄ (Epsom salt) is very soluble, CaSO₄ sparingly soluble, SrSO₄ and "
   "BaSO₄ almost insoluble (BaSO₄ is the basis of the test for sulphate ions and of the barium meal)."),
 X("Descriptive", 17, 7, "17.7", "Explain the extraction of magnesium from sea water by Dow's process."),

 # ---- Chapter 18: Transition Metals (exercise p. 32-34)
 M(18, 1, 32, "18.2", "Which statement about the general physical properties of the first-row transition elements (titanium "
   "to copper) is incorrect?",
   ["They generally have high densities.", "They are typically soft solids at room temperature.",
    "They are good conductors of heat and electricity.", "They possess high melting and boiling points."], 1,
   "The first-row transition metals are hard, rigid solids because both 3d and 4s electrons take part in metallic bonding."),
 M(18, 2, 32, "18.2", "The ability of transition elements to behave as catalysts is primarily linked to which of their properties:",
   ["Their high density.", "Their ability to easily change oxidation states.", "Their shiny surface appearance.",
    "Their formation of complex ions."], 1,
   "Switching between stable oxidation states (e.g. Fe²⁺ ⇌ Fe³⁺) lets them form intermediates and provide a lower-energy path."),
 M(18, 3, 32, "18.2", "What is the reason for variable oxidation states in 3d transition metals?",
   ["High density.", "Stable, filled 4s subshell.", "Comparable energy of 3d and 4s subshells.", "High ionization energies."], 2,
   "3d and 4s electrons have very similar energies, so different numbers of them can be lost."),
 M(18, 4, 32, "18.1", "Which ionic configuration represents a metal that lost only its 4s electrons?",
   ["Ti⁴⁺ ([Ar])", "V⁵⁺ ([Ar])", "Fe²⁺ ([Ar] 3d⁶)", "Sc³⁺ ([Ar])"], 2,
   "Fe is [Ar] 3d⁶4s²; losing the two 4s electrons gives Fe²⁺ [Ar] 3d⁶. The others also lost 3d electrons."),
 X("MCQ", 18, 5, "18.3", "In the complex ion [Fe(CN)₆]⁴⁻, the coordination number of the central metal ion is:"),
 M(18, 6, 32, "18.6", "The colour displayed by a transition metal complex is a result of electrons moving between d-orbitals. "
   "This process is called a:",
   ["p-p transition", "d-d transition", "s-p transition", "Ligand-to-metal charge transfer"], 1,
   "An electron absorbs light and is promoted from a lower to a higher split d level: a d-d transition."),
 M(18, 7, 32, "18.6", "Adding excess ammonia to pink [Co(H₂O)₆]²⁺ gives a yellow solution. What other changes occur besides colour change?",
   ["Coordination number changes from 6 to 4", "Oxidation state of Co changes from +2 to +3",
    "d-orbital splitting magnitude (ΔE) changes", "Complex becomes a precipitate"], 2,
   "NH₃ replaces H₂O to give octahedral [Co(NH₃)₆]²⁺; the stronger ligand changes ΔE (and so the colour), CN stays 6."),
 M(18, 8, 33, "18.3", "Which one of the following complex has different geometry than others?",
   ["[CuCl₄]²⁻", "[Cu(H₂O)₄(OH)₂]", "[Cu(H₂O)₆]²⁺", "[Cu(NH₃)₄(H₂O)₂]²⁺"], 0,
   "[CuCl₄]²⁻ has four ligands (tetrahedral); the other three are six-coordinate (octahedral)."),
 M(18, 9, 33, "18.3", "What geometry is typical when Co²⁺(aq) reacts with six monodentate anionic ligands?",
   ["Octahedral", "Square Planar", "Linear", "Tetrahedral"], 0,
   "Six monodentate ligands around one metal ion give coordination number 6, i.e. an octahedral complex."),
 M(18, 10, 33, "18.9", "Optical isomers are characterized by their ability to rotate plane-polarized light. The isomer that "
   "rotates light to the right is called:",
   ["Laevorotatory (–)", "Superimposable", "Dextrorotatory (+)", "Achiral"], 2,
   "Rotation to the right (clockwise) is dextrorotatory, shown as (+)."),
 S(18, "a", 33, "18.1", "Why is zinc not included in the transition metals, although it shows electronic configuration with "
   "d-orbitals and also the member of d-block?",
   "A transition element must form at least one stable ion with an incomplete d subshell. Zinc ([Ar] 3d¹⁰4s²) forms only Zn²⁺, "
   "[Ar] 3d¹⁰, whose d subshell is full, so it shows no transition-metal properties (no coloured ions, no variable oxidation state)."),
 S(18, "b", 33, "18.2", "What is the correlation between the ability of transition elements to exhibit variable oxidation states "
   "and their electron configuration?",
   "Their 3d and 4s subshells have very similar energies, so after the two 4s electrons a variable number of 3d electrons can "
   "also be lost with little extra energy. Hence they show +2 (only 4s lost) and higher states (4s + 3d lost), e.g. Mn from +2 "
   "to +7; the maximum rises to Mn (3d⁵4s²) and then falls as the 3d electrons pair up."),
 X("Short", 18, "c", "18.2", "How do transition metals act as effective catalysts? Give examples."),
 S(18, "d", 33, "18.3", "Why is the complex [Cr(en)₃]³⁺ more stable than [Cr(H₂O)₆]³⁺?",
   "Chelate effect: each en (1,2-diaminoethane) is bidentate and forms a ring with Cr³⁺. In [Cr(H₂O)₆]³⁺ + 3en → [Cr(en)₃]³⁺ + "
   "6H₂O, four particles give seven, so entropy increases and the equilibrium lies far to the right; [Cr(en)₃]³⁺ has the much "
   "larger stability constant."),
 S(18, "e", 33, "18.3", "Define a complex and the nature of the bond between its components.",
   "A complex is a molecule or ion formed by a central metal atom/ion surrounded by one or more ligands. Each ligand donates a "
   "lone pair into a vacant orbital of the metal, so the bonds are dative (coordinate) covalent bonds."),
 S(18, "f", 33, "18.3", "What is the coordination number? Give this number for [Fe(CN)₆]⁴⁻.",
   "Coordination number is the number of dative bonds formed by the ligands with the central metal atom/ion. In [Fe(CN)₆]⁴⁻ "
   "six CN⁻ ions are bonded, so it is 6."),
 S(18, "g", 33, "18.3", "Define a bidentate ligand and state how many bonds it forms to the central ion.",
   "A bidentate ligand has two donor atoms, each with a lone pair, e.g. 1,2-diaminoethane (en) or ethanedioate C₂O₄²⁻; it forms "
   "two dative bonds to the central ion."),
 S(18, "h", 33, "18.3", "Draw the structure of EDTA ligand and label its electron pair donating sites.",
   "EDTA⁴⁻ (ethylenediaminetetraacetate) is (⁻OOCCH₂)₂N–CH₂–CH₂–N(CH₂COO⁻)₂. Donor sites: the lone pairs on the 2 nitrogen "
   "atoms and on one oxygen of each of the 4 carboxylate groups, i.e. 6 sites, so it is hexadentate."),
 S(18, "i", 33, "18.6", "Draw the colour wheel used to predict the colour of transition metal complexes. Also pair up the "
   "complementary colours with each other.",
   "The colour wheel places red, orange, yellow, green, blue and violet in a circle; colours opposite each other are "
   "complementary: red–green, orange–blue, yellow–violet. A complex appears in the colour complementary to the one it absorbs "
   "(absorbs orange → looks blue)."),
 S(18, "j", 33, "18.3", "Define K_stab. How does it reflect the stability of coordination complexes?",
   "K_stab is the equilibrium constant for forming a complex from the aqueous metal ion and ligands, e.g. for Cu²⁺ + 4NH₃ ⇌ "
   "[Cu(NH₃)₄]²⁺, K_stab = [[Cu(NH₃)₄]²⁺]/([Cu²⁺][NH₃]⁴). The larger K_stab (or log K_stab), the more stable the complex and "
   "the more readily its ligands replace weaker ones."),
 S(18, "k", 33, "18.3", "How does coordination number 4 have two shapes i.e., tetrahedral and square planar?",
   "Four ligands can be arranged in two ways. Usually they point to the corners of a tetrahedron (109.5°), e.g. [CuCl₄]²⁻, "
   "[CoCl₄]²⁻. Metal ions with d⁸ configuration and strong-field ligands (Pt²⁺, Ni²⁺ with CN⁻) prefer a square planar "
   "arrangement (90°), e.g. [Pt(NH₃)₂Cl₂], [Ni(CN)₄]²⁻, because this gives greater d-orbital stabilization."),
 S(18, "l", 33, "18.9", "Illustrate the type of isomerism shown by [Pt(NH₃)₂Cl₂] complex.",
   "Geometrical (cis-trans) isomerism of a square planar complex: in the cis isomer the two Cl (and two NH₃) are on the same "
   "side, at 90° to each other; in the trans isomer they are opposite, at 180°."),
 S(18, "m", 33, "18.9", "Give medicinal importance of cisplatin.",
   "cis-[Pt(NH₃)₂Cl₂] (cisplatin) is an anticancer drug: it loses Cl⁻ ligands and binds to nitrogen atoms of guanine bases in "
   "DNA, cross-linking the strands and stopping the replication of cancer cells. The trans isomer is not effective."),
 S(18, "n", 33, "18.3", "What happens when excess of ammonia solution is added to Co(II) hydroxide precipitates?",
   "The blue/pink Co(OH)₂ precipitate dissolves by ligand exchange, forming the straw-yellow hexaammine complex: "
   "Co(OH)₂(s) + 6NH₃ → [Co(NH₃)₆]²⁺ + 2OH⁻; on standing in air it darkens as it is oxidized to [Co(NH₃)₆]³⁺."),
 S(18, "o", 33, "18.3", "Is there any effect of excessive dilution of complexes? If yes then justify how does dilution affect the "
   "position of equilibrium in ligand ion exchange reactions?",
   "Yes. Ligand exchange is an equilibrium, e.g. [Cu(H₂O)₆]²⁺ + 4Cl⁻ ⇌ [CuCl₄]²⁻ + 6H₂O. Adding much water lowers [Cl⁻] and "
   "raises the amount of water, so by Le Chatelier's principle the equilibrium shifts to the left: yellow-green [CuCl₄]²⁻ "
   "turns back into blue [Cu(H₂O)₆]²⁺."),
 C(18, "a", 33, "18.9", "Discuss the two types of stereoisomerism found in transition metal complexes. Use the examples "
   "[Pt(NH₃)₂Cl₂] (square planar) and [Ni(NH₂CH₂CH₂NH₂)₃]²⁺ (octahedral) to illustrate the key structural differences that give "
   "rise to geometrical and optical isomerism, respectively.",
   "Geometrical (cis-trans): square planar [Pt(NH₃)₂Cl₂] has the two Cl either adjacent (cis, 90°) or opposite (trans, 180°); "
   "the isomers have different shapes and properties. Optical: octahedral [Ni(en)₃]²⁺ has three bidentate en rings arranged in "
   "a propeller-like way; the molecule has no plane of symmetry, so it exists as two non-superimposable mirror images "
   "(enantiomers) that rotate plane-polarized light in opposite directions."),
 C(18, "b", 34, "18.10", "The reaction between Cu²⁺ and I⁻ results in a solid precipitate of CuI and aqueous I₂. (a) Write down "
   "the two relevant reduction half-equations and their E° values (provided in the text). (b) Explain why comparing only the "
   "E° values suggests the reaction is not feasible as written. (c) Use Le Chatelier's principle to explain why the reaction "
   "proceeds forward in practice.",
   "(a) Cu²⁺ + e⁻ ⇌ Cu⁺, E° = +0.15 V; I₂ + 2e⁻ ⇌ 2I⁻, E° = +0.54 V. (b) For 2Cu²⁺ + 2I⁻ → 2Cu⁺ + I₂, E°cell = 0.15 − 0.54 = "
   "−0.39 V; a negative value means it should not be feasible. (c) Cu⁺ is removed at once as the very insoluble CuI "
   "(2Cu²⁺ + 4I⁻ → 2CuI + I₂), so [Cu⁺] stays tiny and the Cu²⁺/Cu⁺ equilibrium keeps shifting to the right; the reaction goes."),
 C(18, "c", 34, "18.3", "Using the examples [Co(NH₃)₆]³⁺ and [Fe(CN)₆]³⁻, demonstrate how to predict the formula and overall "
   "charge of a complex ion. Clearly explain the role of the central metal ion charge, ligand charge, and coordination number "
   "in determining the final result for both examples.",
   "Overall charge = charge of metal ion + (coordination number × ligand charge), and the coordination number gives how many "
   "ligands are written. [Co(NH₃)₆]³⁺: Co³⁺ (+3), 6 neutral NH₃ (0) → +3 + 0 = +3. [Fe(CN)₆]³⁻: Fe³⁺ (+3), 6 CN⁻ (−1 each) → "
   "+3 − 6 = −3."),
 L(18, 4, 34, "18.3", "Explain the factors that determine the specific geometry (shape) of a transition metal complex.",
   "1. Coordination number (number of dative bonds): 2 → linear (e.g. [Ag(NH₃)₂]⁺, 180°); 4 → tetrahedral (e.g. [CuCl₄]²⁻, "
   "[CoCl₄]²⁻, 109.5°) or square planar (e.g. [Pt(NH₃)₂Cl₂], 90°); 6 → octahedral (e.g. [Cu(H₂O)₆]²⁺, [Fe(CN)₆]³⁻, 90°).\n"
   "2. Size of the ligands: large ligands such as Cl⁻ crowd each other, so only four fit around Cu²⁺ or Co²⁺ (tetrahedral), "
   "while small H₂O or NH₃ allow six (octahedral).\n"
   "3. Electronic configuration of the metal ion: d⁸ ions (Pt²⁺, Ni²⁺ with strong-field ligands such as CN⁻) prefer square "
   "planar geometry because it gives more d-orbital stabilization.\n"
   "4. Type of ligand (denticity): bidentate (en, C₂O₄²⁻) and polydentate (EDTA⁴⁻) ligands occupy two or six positions, "
   "e.g. [Ni(en)₃]²⁺ and [Cu(EDTA)]²⁻ are octahedral.\n"
   "Electron pairs (bonds) arrange themselves as far apart as possible to minimize repulsion (VSEPR idea)."),
 X("Descriptive", 18, 5, "18.6", "Describe the splitting of d orbitals and colour formation in octahedral and tetrahedral complexes."),
 L(18, 6, 34, "18.6", "Compare the reactions of conc. HCl with aqueous Cu²⁺ and aqueous Co²⁺. Include equations, colour/geometry "
   "changes, and the reason for different colours.",
   "Both undergo ligand exchange: the large Cl⁻ ions replace the six water ligands, and only four fit, so the octahedral aqua "
   "ion becomes a tetrahedral chloro complex.\n"
   "Copper: [Cu(H₂O)₆]²⁺(aq) + 4Cl⁻ ⇌ [CuCl₄]²⁻ + 6H₂O; blue → yellow (green when both are present).\n"
   "Cobalt: [Co(H₂O)₆]²⁺(aq) + 4Cl⁻ ⇌ [CoCl₄]²⁻ + 6H₂O; pink → blue.\n"
   "The equilibria are reversible: adding water turns them back.\n"
   "Reason for the colours: the colour depends on ΔE between the split d orbitals, which changes with the ligand, the "
   "geometry and the metal ion. Tetrahedral splitting is smaller than octahedral and Cl⁻ is a weaker ligand than H₂O, so the "
   "chloro complexes absorb different (lower-energy) light. Cu²⁺ (d⁹) and Co²⁺ (d⁷) have different numbers of d electrons, "
   "so the absorbed frequencies, and hence the complementary colours seen, differ."),
 L(18, 7, 34, "18.10", "Describe the various redox reactions that take place in transition metal complex ions?",
   "Transition metal ions change oxidation state easily, so their complexes take part in redox reactions, judged with E° "
   "values (E°cell positive → feasible).\n"
   "1. Fe²⁺/Fe³⁺: [Fe(H₂O)₆]²⁺ (pale green) is oxidized by air or H₂O₂ to [Fe(H₂O)₆]³⁺ (yellow); MnO₄⁻ titration: "
   "MnO₄⁻ + 8H⁺ + 5Fe²⁺ → Mn²⁺ + 5Fe³⁺ + 4H₂O (purple → colourless).\n"
   "2. Dichromate: Cr₂O₇²⁻ + 14H⁺ + 6Fe²⁺ → 2Cr³⁺ + 6Fe³⁺ + 7H₂O (orange → green).\n"
   "3. Cobalt: [Co(NH₃)₆]²⁺ is oxidized by air to [Co(NH₃)₆]³⁺ (straw → dark brown); the ligand changes E°.\n"
   "4. Copper: 2Cu²⁺ + 4I⁻ → 2CuI(s) + I₂ (used to estimate Cu²⁺ by titrating I₂ with thiosulphate); Cu⁺ disproportionates "
   "in water: 2Cu⁺ → Cu²⁺ + Cu.\n"
   "Ligands and precipitation change electrode potentials, so a reaction 'not feasible' for the aqua ions may go for the "
   "complexes."),
 L(18, 8, 34, "18.9", "Explain the stereoisomerism with its types in transition metal complexes.",
   "Stereoisomers have the same formula and the same bonds but a different arrangement of ligands in space.\n"
   "1. Geometrical (cis-trans) isomerism: in square planar [MA₂B₂], e.g. [Pt(NH₃)₂Cl₂], the two identical ligands can be "
   "adjacent (cis, 90°) or opposite (trans, 180°); cis-platin is an anticancer drug, the trans isomer is not. Octahedral "
   "[MA₄B₂], e.g. [Co(NH₃)₄Cl₂]⁺, also has cis (violet) and trans (green) forms.\n"
   "2. Optical isomerism: an octahedral complex with two or three bidentate ligands, e.g. [Ni(en)₃]²⁺ or cis-[Co(en)₂Cl₂]⁺, "
   "has no plane of symmetry and exists as two non-superimposable mirror images (enantiomers), which rotate plane-polarized "
   "light equally in opposite directions (dextrorotatory + and laevorotatory −); a 1:1 mixture is racemic."),

 # ---- Chapter 19: Basics of Organic Chemistry (exercise p. 53-55)
 M(19, 1, 53, "19.1", "Which of the following is organic in nature?", ["CO₂", "CS₂", "HCN", "CCl₄"], 3,
   "CCl₄ is a carbon compound derived from methane (tetrachloromethane); CO₂, CS₂ and HCN are treated as inorganic."),
 M(19, 2, 53, "19.1", "The empirical formula of CH₃CH₂CH=CH₂ matches with:",
   ["CH₃CH₃", "CH₂=CHCH₃", "CH₃CH₂CH₂CH₃", "CH≡CH"], 1,
   "But-1-ene C₄H₈ and propene C₃H₆ both have the empirical formula CH₂."),
 M(19, 3, 53, "19.8", "Compounds having single bonds usually undergo reactions:",
   ["addition", "elimination", "substitution", "both elimination and substitution"], 3,
   "Saturated compounds cannot add; they react by substitution, and those with a leaving group (e.g. haloalkanes) also by elimination."),
 M(19, 4, 53, "19.3", "The functional group present in urea (H₂N–CO–NH₂) is:", ["carbonyl", "amino", "amide", "all of these"], 2,
   "The –CO–NH₂ unit is the amide group; urea (carbamide) is the diamide of carbonic acid."),
 M(19, 5, 54, "19.9", "Which molecule is chiral and can rotate the plane polarised light?",
   ["Pentan-1-ol", "Pentan-2-ol", "2,2-dimethylpropan-1-ol", "2-methylbutan-2-ol"], 1,
   "In pentan-2-ol, C-2 carries four different groups (H, OH, CH₃, C₃H₇); none of the others has a chiral carbon."),
 M(19, 7, 54, "19.9", "In what ways could two compounds of molecular formula C₂H₂Br₂ be related to each other?",
   ["optical isomers", "cis-trans isomers", "constitutional isomers", "both cis-trans and constitutional isomers"], 3,
   "1,1-dibromoethene and 1,2-dibromoethene are constitutional isomers; cis- and trans-1,2-dibromoethene are cis-trans isomers."),
 M(19, 8, 54, "19.9", "Which of following shows cis-trans isomerism?", ["1-butene", "propene", "2-butene", "1,1-dichloro ethene"], 2,
   "In but-2-ene each double-bond carbon carries two different groups (H and CH₃)."),
 M(19, 9, 54, "19.9", "Which one of the following pairs do the isomers have identical boiling points?",
   ["cis and trans isomers", "(+) and (-) enantiomers", "cis-trans and optical isomers", "structural isomers"], 1,
   "Enantiomers have identical physical properties except the direction in which they rotate plane-polarized light."),
 X("Short", 19, "b", "19.1", "Alkanes have no functional group. Justify."),
 S(19, "c", 54, "19.1", "Deduce the empirical and molecular formulae of the following compounds (skeletal formulae in the book): "
   "(a) a six-membered carbon ring with single bonds only (cyclohexane); (b) a five-carbon zigzag chain with C=C double bonds "
   "between C-1 and C-2 and between C-3 and C-4 (penta-1,3-diene); (c) a four-membered carbon ring with two C=C double bonds on "
   "opposite sides (cyclobuta-1,3-diene).",
   "(a) Cyclohexane: molecular C₆H₁₂, empirical CH₂. (b) Penta-1,3-diene CH₂=CH–CH=CH–CH₃: molecular C₅H₈, empirical C₅H₈. "
   "(c) Cyclobuta-1,3-diene: molecular C₄H₄, empirical CH."),
 S(19, "d", 54, "19.4", "Give systematic names of the following compounds. (i) CH₃–CH₂–CN (ii) CH₃COCH₂CH₂–CH₃ (iii) CH₃CH₂COOCH₃",
   "(i) Propanenitrile (ii) Pentan-2-one (iii) Methyl propanoate"),
 X("Short", 19, "e", "19.7", "Define electrophile and nucleophile with two examples each."),
 S(19, "f", 54, "19.9", "Pent-2-ene shows cis-trans isomerism but pent-1-ene does not. Give reason.",
   "Rotation about C=C is restricted, and cis-trans isomers need two different groups on each double-bond carbon. In "
   "pent-2-ene, CH₃–CH=CH–CH₂CH₃, C-2 has H and CH₃ and C-3 has H and C₂H₅. In pent-1-ene, CH₂=CH–CH₂CH₂CH₃, C-1 carries two "
   "identical H atoms, so no cis and trans forms exist."),
 S(19, "g", 54, "19.9", "Define: (i) Constitutional isomerism (ii) Stereoisomerism",
   "(i) Constitutional (structural) isomers have the same molecular formula but different structural formulae, i.e. atoms "
   "joined in a different order (e.g. butane and 2-methylpropane). (ii) Stereoisomers have the same molecular and structural "
   "formula but a different arrangement of atoms in space (cis-trans and optical isomers)."),
 S(19, "h", 54, "19.9", "Define: (i) racemic mixture (ii) Optical activity",
   "(i) A racemic mixture is an equimolar (1:1) mixture of two enantiomers; it is optically inactive because their rotations "
   "cancel. (ii) Optical activity is the ability of a chiral substance to rotate the plane of plane-polarized light, to the "
   "right (+, dextrorotatory) or to the left (−, laevorotatory)."),
 S(19, "i", 54, "19.9", "Explain why meso tartaric acid is optically inactive although it has two chiral carbon atoms.",
   "In meso-tartaric acid, HOOC–CH(OH)–CH(OH)–COOH, the two chiral carbons carry identical groups with opposite "
   "configurations (R,S). The molecule has an internal plane of symmetry and is superimposable on its mirror image, so the "
   "rotation caused by one half is cancelled by the other half (internal compensation)."),
 C(19, "a", 54, "19.8", "A compound C₆H₅CH₃ reacts with Cl₂ in the presence of sunlight to form the product C₆H₅CCl₃. Name the "
   "mechanism of the reaction. Give its different steps.",
   "Free-radical substitution in the side chain. Initiation: Cl₂ → 2Cl• (homolysis by UV light). Propagation: C₆H₅CH₃ + Cl• → "
   "C₆H₅CH₂• + HCl; C₆H₅CH₂• + Cl₂ → C₆H₅CH₂Cl + Cl•; repeated to give C₆H₅CHCl₂ and finally C₆H₅CCl₃. Termination: two "
   "radicals combine, e.g. Cl• + Cl• → Cl₂, C₆H₅CCl₂• + Cl• → C₆H₅CCl₃."),
 C(19, "b", 54, "19.9", "Draw the mirror image of each of the following compounds. Label each molecule as chiral or achiral. "
   "(i) 2-bromo-2-chloropropane (ii) 1-bromo-1-chloroethane (iii) ethoxyethane (iv) 2-aminopropanoic acid",
   "(i) (CH₃)₂CBrCl: two CH₃ groups on the central carbon, mirror image superimposable → achiral. (ii) CH₃CHBrCl: C-1 has H, "
   "CH₃, Br and Cl → chiral, mirror images are enantiomers. (iii) CH₃CH₂OCH₂CH₃: no chiral carbon, symmetric → achiral. "
   "(iv) CH₃CH(NH₂)COOH (alanine): C-2 has H, CH₃, NH₂ and COOH → chiral."),
 C(19, "c", 55, "19.9", "What is the alkane of lowest relative molecular mass that contains a chiral centre? Give its systematic "
   "name and molecular formula. Also draw mirror image of this compound.",
   "3-Methylhexane, C₇H₁₆ (Mr = 100): CH₃CH₂C*H(CH₃)CH₂CH₂CH₃, where C-3 carries H, CH₃, C₂H₅ and C₃H₇. Its mirror image is the "
   "other enantiomer, with H and CH₃ exchanged in space (non-superimposable). (2,3-Dimethylpentane, also C₇H₁₆, is chiral too.)"),
 C(19, "d", 55, "19.9", "3-chlorobutan-2-ol is an optically active compound. Draw all its possible optical isomers. Is there any "
   "meso form of this compound? Give reason.",
   "CH₃–C*H(OH)–C*H(Cl)–CH₃ has two different chiral centres, so 2² = 4 optical isomers: (2R,3R) and (2S,3S) are one pair of "
   "enantiomers, (2R,3S) and (2S,3R) another; members of different pairs are diastereomers. There is no meso form, because "
   "the two chiral carbons carry different groups (OH on one, Cl on the other), so no isomer can have an internal plane of symmetry."),
 L(19, 4, 55, "19.7", "Explain the difference between homolytic and heterolytic fissions of a covalent bond.",
   "Homolytic fission: the bond breaks evenly and each atom takes one of the two shared electrons, giving free radicals "
   "(species with an unpaired electron): Cl–Cl → Cl• + Cl•; CH₃–H → CH₃• + H•. It occurs in non-polar bonds, in the gas phase "
   "or in non-polar solvents, with UV light, high temperature or peroxides, and leads to free-radical reactions (e.g. "
   "chlorination of methane).\n"
   "Heterolytic fission: the bond breaks unevenly and the more electronegative atom takes both electrons, giving ions: "
   "(CH₃)₃C–Br → (CH₃)₃C⁺ + Br⁻; H–Cl → H⁺ + Cl⁻. It occurs in polar bonds, usually in polar solvents, and gives carbocations "
   "(positively charged carbon, electrophiles) or carbanions (negatively charged carbon, nucleophiles), leading to ionic "
   "(polar) reactions.\n"
   "Difference in summary: homolysis → neutral radicals, equal sharing of electrons; heterolysis → oppositely charged ions, "
   "one fragment gets the bonding pair."),
 L(19, 5, 55, "19.9", "Discuss cis-trans isomerism. Explain with two examples.",
   "Cis-trans (geometrical) isomerism is a type of stereoisomerism caused by restricted rotation about a C=C double bond (or a "
   "ring). It occurs when each double-bond carbon carries two different atoms or groups. In the cis isomer similar groups are "
   "on the same side of the double bond; in the trans isomer they are on opposite sides.\n"
   "Example 1: but-2-ene, CH₃CH=CHCH₃: cis-but-2-ene (both CH₃ on one side, b.p. 4 °C) and trans-but-2-ene (b.p. 1 °C). "
   "But-1-ene shows no such isomerism (two H on C-1).\n"
   "Example 2: butenedioic acid, HOOC–CH=CH–COOH: cis (maleic acid, m.p. 135 °C, forms an anhydride on heating because the "
   "two COOH groups are close) and trans (fumaric acid, m.p. about 287 °C, no anhydride).\n"
   "Cis and trans isomers differ in physical properties (m.p., b.p., dipole moment) and sometimes in chemical properties."),
 L(19, 6, 55, "19.9", "Describe the phenomenon of optical activity. Explain with an example.",
   "Optical activity is the ability of a substance to rotate the plane of plane-polarized light; it is measured with a "
   "polarimeter. A compound is optically active when its molecules are chiral, usually because they contain a chiral "
   "(asymmetric) carbon atom bonded to four different groups, so the molecule is not superimposable on its mirror image.\n"
   "The two mirror-image forms are enantiomers: one rotates the plane to the right (dextrorotatory, +), the other to the left "
   "(laevorotatory, −) by the same angle; all other physical properties are identical. An equimolar mixture (racemic "
   "mixture) is optically inactive.\n"
   "Example: lactic acid, CH₃–C*H(OH)–COOH; C-2 carries H, OH, CH₃ and COOH, so (+)-lactic acid (from muscle) and (−)-lactic "
   "acid exist, while lactic acid from sour milk is the racemic (±) form. Butan-2-ol is another example."),

 # ---- Chapter 20: Aromatic Hydrocarbons (exercise p. 68-71)
 M(20, 1, 68, "20.4", "Which of the following is the major product when methyl chloride (CH₃Cl) reacts with methylbenzene in the "
   "presence of AlCl₃:",
   ["1,2-dimethyl benzene", "1,4-dimethyl benzene", "1,3-dimethyl benzene", "both 1,2- and 1,4-dimethyl benzene"], 3,
   "–CH₃ is an activating, ortho/para-directing group, so 1,2- and 1,4-dimethylbenzene are formed."),
 X("MCQ", 20, 2, "20.4", "Bromine reacts more readily with phenol than with benzene because:"),
 M(20, 3, 69, "20.3.1", "Aluminium chloride catalyses the reaction of benzene and ethanoyl chloride. This is because aluminium chloride:",
   ["has significant covalent character", "exists as a dimer in non-polar solvents", "is an electron pair acceptor",
    "is rapidly hydrolysed"], 2,
   "AlCl₃ is a Lewis acid: it accepts a lone pair from Cl of CH₃COCl, producing the CH₃CO⁺ electrophile and AlCl₄⁻."),
 M(20, 4, 69, "20.3.1", "Benzene is nitrated using a mixture of concentrated nitric and sulphuric acids. The sulphuric acid",
   ["acts as a solvent for the benzene and the nitric acid", "protonates the benzene to speed up the reaction",
    "protonates the nitric acid which acts as a base", "reacts with the benzene to form a benzenesulfonic acid intermediate"], 2,
   "HNO₃ + 2H₂SO₄ → NO₂⁺ + H₃O⁺ + 2HSO₄⁻; nitric acid acts as a base and the nitronium ion is formed."),
 M(20, 5, 69, "20.3.1", "In the reaction of benzene with chloromethane, aluminium chloride is added because it reacts with",
   ["benzene to produce an electrophile", "benzene to produce a nucleophile", "chloromethane to produce a nucleophile",
    "chloromethane to produce an electrophile"], 3,
   "CH₃Cl + AlCl₃ → CH₃⁺ + AlCl₄⁻; the carbocation (electrophile) attacks the ring."),
 M(20, 6, 69, "20.3.1", "Methylbenzene reacts with a mixture of concentrated nitric acid and concentrated sulphuric acid. What is "
   "the name of the mechanism for this reaction?",
   ["electrophilic addition", "electrophilic substitution", "nucleophilic addition", "nucleophilic substitution"], 1,
   "NO₂⁺ replaces a ring H and the aromatic ring is kept: electrophilic substitution."),
 M(20, 7, 69, "20.1", "X-ray diffraction provides evidence that benzene molecules have:",
   ["delocalised π-electrons", "carbon-carbon bonds that are all the same length",
    "lower thermodynamic stability than molecules of 1,3,5-cyclohexatriene",
    "greater thermodynamic stability than molecules of 1,3,5-cyclohexatriene"], 1,
   "X-ray diffraction measures bond lengths: all six C–C bonds are 139 pm."),
 M(20, 8, 69, "20.1", "Which statement(s) support(s) the delocalised model for the structure of benzene? 1. All carbon–carbon "
   "bonds have the same length. 2. The enthalpy change of hydrogenation of benzene is less exothermic than expected. "
   "3. Bromine reacts with benzene less readily than with cyclohexene.",
   ["1, 2 and 3", "Only 1 and 2", "Only 2 and 3", "Only 1"], 0,
   "Equal bond lengths, extra stability (less exothermic hydrogenation) and reluctance to add Br₂ all follow from delocalisation."),
 M(20, 9, 70, "20.3.1", "Benzene reacts with an organic reagent in the presence of a halogen carrier to form phenylethanone. "
   "Which organic reagent is required?",
   ["CH₃CH₂OH", "CH₃CHO", "CH₃COCl", "CH₃COOH"], 2,
   "Friedel–Crafts acylation: C₆H₆ + CH₃COCl → C₆H₅COCH₃ + HCl (AlCl₃)."),
 S(20, "a", 70, "20.3.1", "Benzene reacts with chlorine in the presence of a halogen carrier, such as AlCl₃. (i) Write the equation "
   "for the reaction of benzene with chlorine. (ii) How does the halogen carrier allow the reaction to take place? (iii) Outline "
   "a mechanism for this reaction. Include curly arrows and relevant dipoles. (iv) State the name of this mechanism.",
   "(i) C₆H₆ + Cl₂ → C₆H₅Cl + HCl (AlCl₃). (ii) AlCl₃ accepts a lone pair from Cl₂, polarizing it (Clδ+–Clδ−→AlCl₃) and giving "
   "the electrophile Cl⁺ and AlCl₄⁻. (iii) The π electrons of the ring attack Cl⁺ (arrow from ring to Cl⁺), forming the "
   "arenium ion C₆H₆Cl⁺; AlCl₄⁻ removes H⁺ (arrow from C–H bond into the ring), restoring the ring: C₆H₅Cl + HCl + AlCl₃. "
   "(iv) Electrophilic substitution."),
 S(20, "b", 70, "20.1", "Diphenylethanedione is a pale yellow colour, which disappears when it is reduced. The colour results from "
   "the arrangement of the delocalised π-bond electrons. Explain what is meant by the term delocalised π-bond electrons.",
   "They are π electrons that are not confined between two particular atoms but are spread over several atoms. In benzene "
   "the unhybridized p orbitals of all six sp² carbons overlap sideways, forming a continuous π cloud above and below the ring "
   "in which the six electrons move freely; this extends over the C=O groups in diphenylethanedione."),
 S(20, "c", 70, "20.3.1", "An acylium ion has the structure R–C⁺=O where R is any alkyl group. In the conversion of benzene into "
   "phenylethanone, C₆H₅COCH₃, an acylium ion CH₃CO⁺ reacts with a benzene molecule. (i) Write an equation to show the formation "
   "of this acylium ion from ethanoyl chloride and one other substance. (ii) Name and outline the mechanism of the reaction of "
   "this acylium ion with benzene.",
   "(i) CH₃COCl + AlCl₃ → CH₃CO⁺ + AlCl₄⁻. (ii) Electrophilic substitution: the ring's π electrons attack CH₃CO⁺ to give the "
   "arenium ion C₆H₆COCH₃⁺; AlCl₄⁻ removes H⁺ from the sp³ carbon, restoring the aromatic ring: C₆H₅COCH₃ + HCl + AlCl₃."),
 S(20, "d", 70, "20.1", "Name the following molecules (structures in the book): (i) a benzene ring with –COOH and, on the "
   "adjacent carbon, –OH; (ii) a benzene ring with –I and, on the adjacent carbon, –NO₂; (iii) a benzene ring with two –CH₃ "
   "groups on adjacent carbons; (iv) a benzene ring with –CH₃, –CH₃ and –Br on alternate carbons (1,3,5-positions).",
   "(i) 2-Hydroxybenzoic acid (salicylic acid) (ii) 1-Iodo-2-nitrobenzene (iii) 1,2-Dimethylbenzene (o-xylene) "
   "(iv) 1-Bromo-3,5-dimethylbenzene"),
 S(20, "e", 70, "20.4", "Phenol reacts much more readily with bromine than benzene does. (i) Describe, with the aid of a diagram, "
   "the bonding in benzene. (ii) Explain why electrophiles, such as bromine, react much more readily with phenol than with benzene.",
   "(i) Each carbon is sp² hybridized and forms σ bonds to two C and one H (planar hexagon, 120°); the six unhybridized p "
   "orbitals overlap sideways to form a delocalised π ring above and below the plane, with all C–C bonds 139 pm. (ii) A lone "
   "pair on the O of –OH overlaps with the delocalised π system, increasing the electron density of the ring (especially at 2-, "
   "4-, 6-positions); the ring attracts and polarizes Br₂ without a halogen carrier, giving 2,4,6-tribromophenol."),
 C(20, "a", 70, "20.3.1", "The compound iodine monobromide, IBr, also reacts with benzene in an electrophilic reaction. (i) Which "
   "compound would be the main product of this reaction, iodobenzene or bromobenzene? Explain your answer. (ii) Deduce an "
   "equation for the reaction of iodine monobromide with benzene.",
   "(i) Iodobenzene. Br is more electronegative than I, so the bond is polarized Iδ+–Brδ−; the iodine end is the electrophile "
   "that is attacked by the ring, and Br⁻ leaves (then takes H⁺). (ii) C₆H₆ + IBr → C₆H₅I + HBr"),
 C(20, "b", 71, "20.3.1", "Methylbenzene reacts with sulphur trioxide, SO₃, to form D (4-methylbenzenesulfonic acid; the book shows "
   "the ring with CH₃ and, para to it, –SO₃⁻ + H⁺). The electrophile in this reaction is SO₃ (Sδ+, Oδ−). Complete the mechanism "
   "for the formation of D. Show curly arrows and the structure of the intermediate.",
   "A curly arrow goes from the ring's π electrons to the δ+ sulfur of SO₃, while the π pair of one S=O bond moves onto that O. "
   "Intermediate: the arenium ion in which the para carbon (to CH₃) is sp³ and carries both H and –SO₃⁻, the positive charge "
   "being delocalised over the other five ring carbons. An arrow from the C–H bond back into the ring expels H⁺ and restores "
   "aromaticity, giving CH₃C₆H₄SO₃⁻ + H⁺, i.e. D, CH₃C₆H₄SO₃H."),
 C(20, "c", 71, "20.3.1", "This question is about the chemistry of aromatic compounds. Benzoic acid can be nitrated by concentrated "
   "nitric acid in the presence of concentrated sulphuric acid as a catalyst: C₆H₅COOH + HNO₃ → 3-NO₂C₆H₄COOH + H₂O (H₂SO₄). "
   "The organic product of this reaction is 3-nitrobenzoic acid. (i) Outline the mechanism for this nitration of benzoic acid. "
   "Show how H₂SO₄ behaves as a catalyst. (ii) A chemist carries out the reaction using 4.97 g of benzoic acid. The chemist "
   "obtains 3-nitrobenzoic acid as an impure solid, and purifies the solid to obtain 4.85 g of 3-nitrobenzoic acid. Describe a "
   "method to obtain a pure sample of 3-nitrobenzoic acid from the impure solid, determine the percentage yield and check its purity.",
   "(i) HNO₃ + 2H₂SO₄ → NO₂⁺ + H₃O⁺ + 2HSO₄⁻; NO₂⁺ attacks the ring at C-3 (–COOH is meta-directing) to form the arenium ion; "
   "HSO₄⁻ removes H⁺ and H₂SO₄ is regenerated (HSO₄⁻ + H⁺ → H₂SO₄), so it is a catalyst. (ii) Recrystallize: dissolve in the "
   "minimum hot water (or ethanol), filter hot, cool to crystallize, filter, wash with a little cold solvent and dry. "
   "n(benzoic acid) = 4.97/122 = 0.0407 mol → theoretical 0.0407 × 167 = 6.80 g; yield = 4.85/6.80 × 100 = 71.3%. Purity: a "
   "sharp melting point close to the data value (about 140 °C) or a single spot on TLC.", diff="medium"),
 L(20, 4, 71, "20.3", "In contrast to benzene, the reaction of an alkene with bromine does not need a halogen carrier. Compare the "
   "different reactivities of benzene and alkenes towards chlorine.",
   "Alkenes: the π electrons of C=C are localized between two carbons, giving a region of high electron density. It polarizes "
   "an approaching Cl₂ molecule (Clδ+–Clδ−) by itself, so electrophilic addition occurs readily at room temperature without a "
   "catalyst: CH₂=CH₂ + Cl₂ → CH₂Cl–CH₂Cl (1,2-dichloroethane); the product is saturated.\n"
   "Benzene: its six π electrons are delocalised over the ring, so the electron density at any one bond is lower and cannot "
   "polarize Cl₂ enough. Benzene also has extra stability (delocalisation energy about 150 kJ mol⁻¹), which addition would "
   "destroy. A halogen carrier (AlCl₃ or FeCl₃) is needed to generate the stronger electrophile Cl⁺: Cl₂ + AlCl₃ → Cl⁺ + "
   "AlCl₄⁻. Benzene then undergoes electrophilic substitution, keeping the aromatic ring: C₆H₆ + Cl₂ → C₆H₅Cl + HCl.\n"
   "Without a carrier, benzene adds chlorine only in UV light/heat by a free-radical path, giving C₆H₆Cl₆.\n"
   "Thus alkenes are more reactive (addition, no catalyst), benzene less reactive (substitution, catalyst needed)."),
 L(20, 5, 71, "20.3.1", "Many organic reactions use electrophiles as reagents. Explain the role of electrophiles in organic chemistry. "
   "Your answer should include one reaction of an aliphatic compound and one reaction of an aromatic compound, including "
   "relevant mechanisms.",
   "An electrophile is an electron-pair acceptor (positive ion or the δ+ end of a polar molecule, e.g. H⁺, Br⁺, NO₂⁺, CH₃CO⁺, "
   "Brδ+–Brδ−). Electrophiles attack electron-rich centres such as C=C double bonds and aromatic rings, forming a new covalent "
   "bond with the π electrons; this starts electrophilic addition (alkenes) and electrophilic substitution (arenes).\n"
   "Aliphatic - electrophilic addition of HBr to ethene: the π electrons of C=C attack Hδ+ of H–Brδ−, the H–Br bond breaks "
   "heterolytically and a carbocation CH₃–CH₂⁺ forms; Br⁻ then attacks the carbocation: CH₂=CH₂ + HBr → CH₃CH₂Br.\n"
   "Aromatic - nitration of benzene (electrophilic substitution): HNO₃ + 2H₂SO₄ → NO₂⁺ + H₃O⁺ + 2HSO₄⁻; the π electrons of the "
   "ring attack NO₂⁺ forming the arenium ion C₆H₆NO₂⁺ (delocalised positive charge); HSO₄⁻ removes H⁺ and the aromatic ring is "
   "restored: C₆H₆ + HNO₃ → C₆H₅NO₂ + H₂O (conc. H₂SO₄, about 50 °C).\n"
   "Alkenes add the electrophile because addition gives a more stable saturated product; benzene substitutes because "
   "substitution keeps its delocalisation energy."),
]

globals().update(split(ITEMS))
