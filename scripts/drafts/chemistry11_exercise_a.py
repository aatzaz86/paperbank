# -*- coding: utf-8 -*-
"""Class 11 Chemistry (Punjab) - the book's END-OF-CHAPTER EXERCISE, chapters 1-4. See chemistry11_exercise_helpers.py.
Exercise pages (printed): ch1 p. 17-19, ch2 p. 40-42, ch3 p. 66-69, ch4 p. 88-90.
Left out: MCQ 3.6 ("The shape of ICl5 according to the VSEPR model is": tetrahedral / trigonal planar / trigonal bipyramidal /
T-shape) - ICl5 is square pyramidal, so no option is correct.
Book labelling: ch2 Q.2 prints two items lettered "i)" (the aluminium ionization-energy item between g and h, and the phosphorus
orbital-box item after h). Both are kept with the book's letter: the first as Short 2(i), the second as Short 2(i)(2). The ALP
lists ch2 SAQ "i" without saying which, so both come out removed (automatic). Ch4 Q.2 prints two items lettered "g)" (p. 89
stoichiometry, p. 90 limiting reactant): Short 4(g) is the p. 89 one (the ALP note puts its SAQ g on p. 89), Short 4(g)(2) the
p. 90 one (removed anyway: topic 4.7).
Wording fixes: MCQ 3.1 "force or repulsion" -> "force of repulsion"; MCQ 3.5 option "B" -> "B₂"; MCQ 2.10 "gives" -> "give";
Short 1(l) "Ne0 and F" -> "Ne and F⁻"; Short 3(c) the XeO3 structure figure is put into words; Short 3(i) the PF3 / SiF4
figures are put into words; Numerical 4.8 "molecules of solid CO2" -> "molecules of CO2", "CH bond" -> "C-H bonds".
MCQ 3.10: the book writes AB6 for [ICl4]⁻ (6 electron pairs, AB4E2), square planar; kept as printed.
Duplicates of the site bank are listed with X(...)."""
exec(open("scripts/drafts/chemistry11_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 1: Periodic Table and Periodic Properties (exercise p. 17-19)
 M(1, 1, 17, "1.1", "Which scientist first time observed the periodicity in the elements?",
   ["J. Newlands", "L. Meyer", "J.W. Döbereiner", "D. I. Mendeleev"], 2,
   "Döbereiner's triads (1817-1829) were the first observed periodic relationship among elements."),
 X("MCQ", 1, 2, "1.6", "Recognize the element with 3 electron shells, in the s-block, with 2 electrons in its outermost shell:"),
 M(1, 3, 18, "1.7", "Which one do you think is correct about metallic character?",
   ["It decreases from top to bottom in a group.", "It increases from top to bottom in a group.",
    "It remains constant from left to right in a period.", "It increases from left to right in a period."], 1,
   "Atoms get bigger down a group, so they lose electrons more easily."),
 X("MCQ", 1, 4, "1.7", "Which property increases on going down a group?"),
 X("MCQ", 1, 5, "1.7", "Which set of conditions results in higher ionization energy?"),
 X("MCQ", 1, 6, "1.10", "Which of the following shows more than one (variable) oxidation state?"),
 X("MCQ", 1, 7, "1.7", "The correct general trend of electron affinity in a group is that it:"),
 X("MCQ", 1, 8, "1.10", "The oxidation state of sulfur in the sulfate ion (SO₄²⁻) is:"),
 X("MCQ", 1, 9, "1.7", "Electronegativity across a period from left to right:"),
 X("MCQ", 1, 10, "1.7", "The atomic radius generally ______ across a period."),
 X("MCQ", 1, 11, "1.7", "Which element has the highest ionization energy?"),
 X("Short", 1, "a", "1.7", "What is first ionization energy? Give an example."),
 X("Short", 1, "b", "1.7", "Explain why sulfur has a lower first ionization energy than phosphorus."),
 X("Short", 1, "c", "1.6", "Why are the elements in groups 13 to 17 called p-block elements?"),
 X("Short", 1, "d", "1.7", "What are the factors that affect electronegativity?"),
 S(1, "e", 19, "1.7", "What factors are responsible for the increasing reactivity of alkali metals as we move down the group?",
   "Down group 1 the atomic radius and the number of inner (shielding) shells increase, so the single valence electron is "
   "farther from the nucleus and held less strongly. The ionization energy therefore decreases and the atom loses its electron "
   "more easily, so reactivity (metallic character) increases from Li to Cs."),
 X("Short", 1, "f", "1.10", "Why do some elements show variable oxidation numbers while others do not?"),
 S(1, "g", 19, "1.6", "Identify the element which is in period 5 and group 15?",
   "Antimony (Sb, Z = 51): period 5 means valence shell n = 5 and group 15 means 5 valence electrons, [Kr] 4d¹⁰ 5s² 5p³."),
 X("Short", 1, "h", "1.9", "Why are oxides of sodium and magnesium more ionic than oxides of nitrogen and phosphorus?"),
 X("Short", 1, "i", "1.8", "Give the reason for the different reactivities of Na and Mg toward oxygen and chlorine."),
 X("Short", 1, "j", "1.7", "Why is the ionization energy of lithium much lower than that of helium though the nuclear charge of Li is +3?"),
 X("Short", 1, "k", "1.7", "The ionization energy of Be is higher than that of B. Explain."),
 X("Short", 1, "l", "1.7", "What is common in Na⁺, Mg²⁺, Al³⁺, Ne and F⁻? Arrange them in increasing order of size."),
 X("Short", 1, "m", "1.9", "Classify NaCl, MgCl₂ and PCl₅ as acidic, basic or neutral in water."),
 X("Descriptive", 1, 3, "1.8", "Write equations for the reactions of Na and Mg with oxygen, chlorine and water. Compare their reactivity in terms of metallic character."),
 X("Descriptive", 1, 4, "1.9", "Explain with equations the acidic and basic behaviour of oxides and chlorides of period 3."),
 X("Descriptive", 1, 5, "1.7", "Describe the factors affecting electron affinity and its periodic trends."),
 X("Descriptive", 1, 6, "1.7", "Define ionization energy. Discuss the factors affecting it and its periodic trends."),

 # ---- Chapter 2: Atomic Structure (exercise p. 40-42)
 M(2, 1, 40, "2.4", "The quantum number 'm' of a free gaseous atom is associated with:",
   ["the effective volume of the orbital", "the shape of the orbital", "the spatial orientation of the orbital",
    "the energy of the orbital in the absence of a magnetic field"], 2,
   "The magnetic quantum number gives the orientation of an orbital in space."),
 X("MCQ", 2, 2, "2.6", "When the 3d subshell is completely filled, the next electron goes into:"),
 X("MCQ", 2, 3, "2.4", "Quantum number values for 2p orbitals are:"),
 X("MCQ", 2, 4, "2.4", "An electron with n = 4, l = 0, m = 0, s = +½ lies in:"),
 M(2, 5, 40, "2.4", "The quantum number values (n, l, m) for the fourth electron of ⁹₄Be atom are:",
   ["1, 0, 0", "2, 0, 0", "2, 1, 0", "1, 1, 1"], 1,
   "Be is 1s² 2s²; the 4th electron is in 2s: n = 2, l = 0, m = 0."),
 M(2, 6, 40, "2.3", "The correct order of first ionization energies is:",
   ["F > He > Mg > N > O", "He > F > N > O > Mg", "He > O > F > N > Mg", "N > F > He > O > Mg"], 1,
   "He 2372 > F 1681 > N 1402 > O 1314 > Mg 738 kJ mol⁻¹ (N is above O: half-filled 2p)."),
 X("MCQ", 2, 7, "2.5", "A p orbital has how many lobes?"),
 X("MCQ", 2, 8, "2.5", "The three p orbitals in a given energy level are oriented:"),
 X("MCQ", 2, 9, "2.5", "How many d orbitals are there in a given energy level?"),
 M(2, 10, 41, "2.4", "What information does the principal quantum number (n) give us about orbitals?",
   ["Size", "Shape", "Size and shape", "Spin"], 0,
   "n gives the shell, i.e. the size (and energy) of the orbital; shape comes from l."),
 X("MCQ", 2, 11, "2.6", "How many unpaired electrons are present in a cobalt atom (Z = 27)?"),
 X("Short", 2, "a", "2.4", "There are three orientations of p orbitals due to three values of the magnetic quantum number. Justify."),
 X("Short", 2, "b", "2.3", "The third ionization energy of Mg is much bigger than its second. Justify."),
 X("Short", 2, "c", "2.3", "Among Li, K, Ca, S and Kr, which has the lowest and which the highest first ionization energy?"),
 X("Short", 2, "d", "2.6", "Write the electronic configuration of potassium and explain why 4s fills before 3d."),
 X("Short", 2, "e", "2.1", "An atom X has atomic number 17 and mass number 35. Find the number of protons, neutrons and electrons in the atom and in X⁻."),
 S(2, "f", 41, "2.6", "In the ground state of mercury ₈₀Hg: (i) How many electrons occupy atomic orbitals with n = 3? "
   "(ii) How many electrons occupy 4d atomic orbitals? (iii) How many electrons occupy the 4pz atomic orbital? "
   "(iv) How many electrons in the valence shell have spin \"up\" (s = −½)?",
   "Hg = [Xe] 4f¹⁴ 5d¹⁰ 6s². (i) n = 3 shell is full: 3s² 3p⁶ 3d¹⁰ = 18 electrons. (ii) 4d¹⁰ = 10 electrons. "
   "(iii) one orbital holds 2 electrons: 4pz has 2. (iv) The valence shell is 6s² (one up, one down), so 1 electron.",
   diff="medium"),
 S(2, "g", 41, "2.3", "The successive ionization energies for an unknown element are I₁ = 896 kJ/mol, I₂ = 1752 kJ/mol, "
   "I₃ = 14,807 kJ/mol, I₄ = 17,948 kJ/mol. To which family in the periodic table does the unknown element most likely belong?",
   "The big jump comes between I₂ and I₃ (1752 → 14,807 kJ/mol), so the atom has 2 valence electrons and the third comes from an "
   "inner noble-gas shell. It belongs to group 2, the alkaline earth metals (the values fit beryllium).", diff="medium"),
 S(2, "i", 42, "2.3", "Consider the following ionization energies for aluminium: Al(g) → Al⁺(g) + e⁻, I₁ = 580 kJ/mol; "
   "Al⁺(g) → Al²⁺(g) + e⁻, I₂ = 1815 kJ/mol; Al²⁺(g) → Al³⁺(g) + e⁻, I₃ = 2740 kJ/mol; Al³⁺(g) → Al⁴⁺(g) + e⁻, I₄ = 11,600 kJ/mol. "
   "(i) Account for the trend in the values of the ionization energies. (ii) Explain the large increase from I₃ to I₄. "
   "(iii) List the four aluminium ions given in order of increasing size, and explain your ordering.",
   "(i) Each electron is removed from an ion that is more positive, so the remaining electrons are held more tightly and each "
   "IE is larger than the one before. (ii) Al is [Ne] 3s² 3p¹; I₁-I₃ remove the three n = 3 electrons, while I₄ removes an electron "
   "from the inner, filled 2p subshell, much closer to the nucleus and less shielded, hence the huge jump. "
   "(iii) Al⁴⁺ < Al³⁺ < Al²⁺ < Al⁺: with the same nuclear charge (+13), fewer electrons means less repulsion and a greater pull per "
   "electron; Al³⁺ has also lost the whole third shell.", diff="medium"),
 X("Short", 2, "h", "2.6", "State the order of filling orbitals up to 4p."),
 S(2, "i", 42, "2.6", "Draw the orbital box diagram for the valence electrons of a phosphorus atom (atomic number 15), ensuring that "
   "your diagram adheres to Hund's rule and the Pauli Exclusion Principle.",
   "P = [Ne] 3s² 3p³. Boxes: 3s [↑↓]; 3p [↑][↑][↑]. The 3s box holds two electrons of opposite spin (Pauli); the three 3p "
   "electrons go singly into the three 3p orbitals with parallel spins (Hund's rule), giving 3 unpaired electrons.",
   sub="(2)"),
 X("Descriptive", 2, 3, "2.4", "What are quantum numbers? Describe briefly the principal and spin quantum numbers."),
 X("Descriptive", 2, 4, "2.5", "Draw the shapes of s, p and d orbitals. Justify them from azimuthal and magnetic quantum numbers."),
 L(2, 5, 42, "2.3", "What do you mean by successive ionization energies? How is the electronic shell structure of magnesium (Mg) "
   "derived from the successive ionization energies?",
   "Successive ionization energies are the energies needed to remove electrons one after another from a gaseous atom and its "
   "ions: M(g) → M⁺(g) + e⁻ (I₁), M⁺(g) → M²⁺(g) + e⁻ (I₂), and so on. Each is larger than the one before, because an electron is "
   "removed from an increasingly positive ion.\n"
   "Magnesium (Z = 12): I₁ = 738, I₂ = 1451, I₃ = 7733, I₄ = 10,540 kJ mol⁻¹, then a gradual rise up to I₁₀, and another huge jump "
   "at I₁₁ (about 1.7 × 10⁵ kJ mol⁻¹).\n"
   "• The first big jump (I₂ → I₃, about five-fold) shows that the first 2 electrons are in the outermost shell (n = 3) and the 3rd "
   "comes from a new shell closer to the nucleus.\n"
   "• I₃ to I₁₀ increase steadily: these 8 electrons are in the same shell (n = 2: 2s² 2p⁶).\n"
   "• The next huge jump at I₁₁ shows the last 2 electrons are in the innermost shell (n = 1).\n"
   "So the shell structure is 2, 8, 2 (1s² 2s² 2p⁶ 3s²), and Mg has 2 valence electrons and belongs to group 2. A plot of "
   "log I against the number of the electron removed shows these three groups clearly.", diff="medium"),

 # ---- Chapter 3: Chemical Bonding (exercise p. 66-69)
 M(3, 1, 66, "3.1", "Chemical bond formation takes place when:",
   ["Force of attraction is equal to the force of repulsion", "Force of repulsion is greater than force of attraction",
    "Force of attraction overcomes force of repulsion", "None of these"], 2,
   "A bond forms when attraction wins over repulsion and the energy of the system falls."),
 M(3, 2, 66, "3.2", "An ionic compound A⁺B⁻ is most likely to be formed when:",
   ["Ionization energy of A is high and electron affinity of B is low.",
    "Ionization energy of A is low and electron affinity of B is high.",
    "Both the ionization energy of A and electron affinity of B are high.",
    "Both the ionization energy of A and electron affinity of B are low."], 1,
   "A must lose an electron easily (low IE) and B must accept it readily (high EA)."),
 M(3, 3, 67, "3.2", "Which of the following molecules has zero dipole moment?",
   ["NH₃", "CHCl₃", "H₂O", "BF₃"], 3, "BF₃ is trigonal planar; the three B-F bond dipoles cancel."),
 X("MCQ", 3, 4, "3.6", "The number of σ and π bonds in the N₂ molecule are:"),
 M(3, 5, 67, "3.9", "Which of the following species has unpaired electrons in antibonding molecular orbitals?",
   ["O₂²⁺", "N₂²⁻", "B₂", "F₂"], 1,
   "N₂²⁻ has 12 valence electrons like O₂: two unpaired electrons in π*2p."),
 # MCQ 3.6 left out: ICl5 is square pyramidal; none of the four options is correct.
 M(3, 7, 67, "3.2", "Which of the following molecules has a net dipole moment?",
   ["CO₂", "CS₂", "SO₂", "CCl₄"], 2, "SO₂ is bent (lone pair on S), so its bond dipoles do not cancel."),
 M(3, 8, 67, "3.8", "How many electrons are present in the valence shell of P in PO₄³⁻?",
   ["8", "10", "12", "14"], 1,
   "In the expanded-octet structure P forms four σ bonds and one π bond (P=O): 5 bond pairs = 10 electrons."),
 M(3, 9, 67, "3.8", "How many extra electrons than a normal octet are there in the valence shell of I in ICl₅?",
   ["2", "3", "4", "5"], 2, "I has 5 bond pairs + 1 lone pair = 12 electrons, 4 more than an octet."),
 M(3, 10, 67, "3.8", "What is the type and shape of [ICl₄]⁻ according to the VSEPR model?",
   ["AB₄, tetrahedral", "AB₄, pyramidal", "AB₅, trigonal bipyramidal", "AB₆, square planar"], 3,
   "I has 6 electron pairs (4 bond pairs + 2 lone pairs, AB₄E₂): octahedral arrangement, square planar shape."),
 M(3, 11, 67, "3.7", "Which of the following molecules has a central atom with sp³ hybridization and a tetrahedral electron pair geometry?",
   ["BF₃", "SO₂", "CCl₄", "PCl₅"], 2, "C in CCl₄ has four bond pairs: sp³, tetrahedral."),
 M(3, 12, 67, "3.1", "Which of the following species contains a dative bond?",
   ["CH₄", "NaCl", "NH₄⁺", "O₂"], 2, "In NH₄⁺ the lone pair of N is donated to H⁺ (coordinate bond)."),
 S(3, "a", 68, "3.3", "Define the following: (i) Dipole (ii) Bond order (iii) Permanent dipole-permanent dipole force "
   "(iv) London dispersion force",
   "(i) Dipole: a pair of equal and opposite partial charges (δ+ and δ−) separated by a distance, as in a polar bond or molecule. "
   "(ii) Bond order: half the difference between the numbers of bonding and antibonding electrons, ½(Nb − Na). "
   "(iii) The attraction between the δ+ end of one polar molecule and the δ− end of another, e.g. between HCl molecules. "
   "(iv) The weak attraction between temporary (instantaneous) and induced dipoles, present in all molecules, e.g. in He, Cl₂.",
   diff="medium"),
 S(3, "b", 68, "3.1", "Draw the Lewis (electron dot) structures for the following species: (i) HCN (ii) NCl₃ (iii) CO (iv) O₃ (v) NO₂",
   "(i) H-C≡N: with one lone pair on N. (ii) NCl₃: N with three N-Cl bonds and one lone pair; each Cl has three lone pairs. "
   "(iii) :C≡O: (one σ, two π, one of them dative from O; one lone pair on each atom). (iv) O₃: O=O-O (central O has one lone "
   "pair and a dative bond to the end O; end O atoms 2 and 3 lone pairs). (v) NO₂: O=N-O with an unpaired electron on N "
   "(odd-electron molecule, 17 valence electrons).", diff="medium"),
 S(3, "c", 68, "3.8", "Xenon is a noble gas (group 18); xenon trioxide (XeO₃) has a structure in which Xe is bonded to three O "
   "atoms and the molecule is pyramidal. (i) By counting electron pairs around the central atom, explain why xenon trioxide has this "
   "shape. (ii) Draw a structure of xenon trioxide showing partial charges on the atoms and the direction of the dipole moment in "
   "the molecule.",
   "(i) Xe has 8 valence electrons: 6 are used in three Xe=O bonds and 2 remain as one lone pair. Four electron domains (3 bond + "
   "1 lone pair) take a tetrahedral arrangement, so the shape is trigonal pyramidal (AB₃E), angles below 109.5°. "
   "(ii) Xe is δ+ and each O is δ−; the bond dipoles add up along the axis of the pyramid, so the net dipole points from Xe "
   "towards the base formed by the three O atoms.", diff="hard"),
 X("Short", 3, "d", "3.6", "Explain the difference between the formation of σ and π bonds in terms of VBT."),
 X("Short", 3, "e", "3.7", "Show how the central carbon atom of propanone forms σ and π bonds through hybridization."),
 X("Short", 3, "f", "3.8", "Predict the shapes of SO₄²⁻, BH₄⁻ and I₃⁻ by VSEPR."),
 X("Short", 3, "g", "3.9", "Sketch the molecular orbital pictures of π2p and π*2p."),
 X("Short", 3, "h", "3.7", "Sketch the hybrid orbitals and bond formation in PCl₃, SiCl₄ and NH₄⁺."),
 S(3, "i", 68, "3.2", "PF₃ is a pyramidal molecule (P bonded to three F atoms) and SiF₄ is a tetrahedral molecule (Si bonded to "
   "four F atoms). Redraw these with partial charges and state which is polar and which is non-polar.",
   "In both, the central atom is δ+ and every F is δ− (F is more electronegative). PF₃ is pyramidal with a lone pair on P, so the "
   "bond dipoles do not cancel: PF₃ is polar. SiF₄ is symmetrical tetrahedral, the four equal bond dipoles cancel: SiF₄ is non-polar.",
   diff="medium"),
 X("Short", 3, "j", "3.6", "Draw the orbital structure of CO₂ in terms of VBT."),
 S(3, "k", 69, "3.1", "Draw the Lewis structures and tell whether the following ions involve expanded octets. "
   "(i) ClO₄⁻ (ii) ICl₄⁻ (iii) NH₄⁺ (iv) I₃⁻",
   "(i) ClO₄⁻: Cl bonded to four O (three Cl=O and one Cl-O⁻ in the expanded form): 14 electrons round Cl, expanded. "
   "(ii) ICl₄⁻: I with four I-Cl bonds and two lone pairs = 12 electrons, expanded. (iii) NH₄⁺: N with four N-H bonds (one dative) "
   "= 8 electrons, not expanded. (iv) I₃⁻: central I with two bonds and three lone pairs = 10 electrons, expanded.",
   diff="medium"),
 S(3, "l", 69, "3.2", "The bond between K and Cl is ionic but that between Si and Cl is polar covalent. Explain why.",
   "Electronegativity difference: K-Cl = 3.0 − 0.8 = 2.2 (greater than 1.7), so the electron is transferred and the bond is ionic. "
   "Si-Cl = 3.0 − 1.8 = 1.2 (less than 1.7), so electrons are shared unequally: polar covalent."),
 S(3, "m", 69, "3.2", "SO₂ is a polar molecule but SO₃ not. Justify.",
   "SO₂ has a lone pair on S and is bent (about 119°), so the S=O bond dipoles do not cancel: polar. SO₃ is trigonal planar "
   "(120°) with no lone pair on S, so the three equal bond dipoles cancel: non-polar."),
 S(3, "n", 69, "3.9", "Which of O₂²⁺ and O₂²⁻ would be paramagnetic? Give reason in the light of MOT.",
   "Neither. O₂²⁺ (10 valence electrons) has π*2p empty; O₂²⁻ (14 valence electrons) has π*2p completely filled. All electrons are "
   "paired in both, so both are diamagnetic (bond orders 3 and 1). Only O₂ (and O₂⁺, O₂⁻) have unpaired π* electrons.",
   diff="medium"),
 S(3, "o", 69, "3.2", "Which of the following bonds would be most polar? (i) C-Cl (ii) Si-F (iii) Se-F",
   "Si-F. Electronegativity differences: C-Cl = 3.0 − 2.5 = 0.5, Si-F = 4.0 − 1.8 = 2.2, Se-F = 4.0 − 2.4 = 1.6; the largest "
   "difference gives the most polar bond."),
 S(3, "p", 69, "3.4", "Compare the bond energies of single, double, and triple bonds between the same two atoms (e.g., H-H, O=O, "
   "N≡N). Explain the trend in terms of the number of shared electrons.",
   "Bond energy increases single < double < triple (e.g. C-C 348, C=C 614, C≡C 839 kJ mol⁻¹; N≡N 946 kJ mol⁻¹ is very high). "
   "More shared electron pairs (2, 4, 6 electrons) mean more electron density between the nuclei, a stronger attraction and a "
   "shorter bond, so more energy is needed to break it.", diff="medium"),
 X("Descriptive", 3, 3, "3.6", "How can the bonding in Cl₂, O₂, N₂, HF and H₂S be explained by valence bond theory?"),
 X("Descriptive", 3, 4, "3.8", "What are the postulates of VSEPR theory? Discuss the structures of CH₄, NH₃, H₃O⁺, PCl₅, SO₂ and SF₆."),
 X("Descriptive", 3, 5, "3.7", "Explain orbital hybridization in CH₄, NH₃, BF₃ and BeCl₂."),
 X("Descriptive", 3, 6, "3.9", "Draw the molecular orbital diagrams of H₂, He₂, N₂ and O₂ and calculate their bond orders."),
 X("Descriptive", 3, 7, "3.9", "Discuss the formation of the F₂ molecule in the light of the Lewis concept, VBT and MOT."),

 # ---- Chapter 4: Stoichiometry (exercise p. 88-90)
 M(4, 1, 88, "4.2", "Which one of the following statements is incorrect?",
   ["One mole of nitrogen gas contains Avogadro's number of molecules",
    "One mole of ozone gas contains Avogadro's number of molecules",
    "One mole of ozone contains Avogadro's number of O atoms",
    "One mole of hydrogen gas contains Avogadro's number of molecules"], 2,
   "One mole of O₃ has 6.02 × 10²³ molecules but 3 × 6.02 × 10²³ O atoms."),
 X("MCQ", 4, 2, "4.2", "Which of the following has the greatest mass?"),
 M(4, 3, 88, "4.3", "Which one of the following gases will have greatest volume at STP?",
   ["22 g of CO₂", "88 g of N₂O", "28 g of CO", "28 g of N₂"], 1,
   "88 g N₂O = 2 mol (44.8 dm³); the others are 0.5, 1 and 1 mol."),
 M(4, 4, 88, "4.2", "Which of the following contains same number of particles as present in 12 g of carbon?",
   ["28 g of iron (Atomic mass of Fe = 56)", "48 g of magnesium (Atomic mass of Mg = 24)",
    "32 g of S₈ molecules (Atomic mass S = 32)", "40 g of carbon dioxide (molar mass of CO₂ = 44)"], 2,
   "12 g C = 1 mol of atoms; 32 g of sulfur also contains 1 mol (6.02 × 10²³) S atoms (Fe 0.5 mol, Mg 2 mol, CO₂ 0.91 mol)."),
 M(4, 5, 88, "4.3", "Volume at S.T.P. of 22 g of CO₂ is same as that of:",
   ["2 g of hydrogen", "8.5 g of NH₃", "64 g of gaseous SO₂", "7 g of CO"], 1,
   "22 g CO₂ = 0.5 mol; 8.5 g NH₃ = 8.5/17 = 0.5 mol, so both occupy 11.2 dm³."),
 M(4, 6, 88, "4.2", "4.0 g of NaOH (molar mass 40 g mol⁻¹) contains same number of sodium ions as are present in:",
   ["10.6 g of Na₂CO₃ (molar mass 106)", "58.5 g of NaCl (molar mass 58.5)", "76 g Na₂SO₄ (formula mass 142)",
    "8.5 g of NaNO₃ (molar mass 85)"], 3,
   "4.0 g NaOH = 0.1 mol Na⁺; 8.5 g NaNO₃ = 0.1 mol Na⁺ (10.6 g Na₂CO₃ gives 0.2 mol)."),
 M(4, 7, 88, "4.3", "A container holds 0.5 moles of an ideal gas at STP. What is the volume of the gas in dm³?",
   ["11.2 dm³", "22.4 dm³", "44.8 dm³", "12.2 dm³"], 0, "V = 0.5 × 22.4 = 11.2 dm³."),
 M(4, 8, 89, "4.5", "A solution contains 4.0 g of sodium hydroxide (NaOH, molar mass = 40.0 g mol⁻¹) in 250 cm³ of solution. "
   "What is the molar concentration of this solution?",
   ["0.10 mol dm⁻³", "0.20 mol dm⁻³", "0.40 mol dm⁻³", "0.80 mol dm⁻³"], 2,
   "n = 4.0/40.0 = 0.10 mol; C = 0.10/0.250 = 0.40 mol dm⁻³."),
 M(4, 9, 89, "4.5", "A solution contains 10.0 g of an unknown solute in 250 cm³ of solution. If the molar concentration of the "
   "solution is 0.20 mol dm⁻³, what is the molar mass of the solute?",
   ["50 g mol⁻¹", "100 g mol⁻¹", "200 g mol⁻¹", "400 g mol⁻¹"], 2,
   "n = 0.20 × 0.250 = 0.050 mol; M = 10.0/0.050 = 200 g mol⁻¹."),
 M(4, 10, 89, "4.2", "A sample of nitrogen gas (N₂, molar mass = 28.0 g mol⁻¹) has a mass of 14.0 g. How many nitrogen atoms are "
   "present in this sample?",
   ["3.01 × 10²³ atoms", "6.02 × 10²³ atoms", "1.20 × 10²⁴ atoms", "2.40 × 10²⁴ atoms"], 1,
   "14.0 g = 0.500 mol N₂ = 1.00 mol N atoms = 6.02 × 10²³ atoms."),
 M(4, 11, 89, "4.4", "A gas has a density of 1.43 g dm⁻³ at STP. What is the molar mass of the gas? (Molar volume at STP = 22.4 dm³ mol⁻¹)",
   ["14.3 g mol⁻¹", "22.4 g mol⁻¹", "32.0 g mol⁻¹", "64.0 g mol⁻¹"], 2, "M = 1.43 × 22.4 = 32.0 g mol⁻¹ (O₂)."),
 M(4, 12, 89, "4.4", "A gas has a density of 1.96 g dm⁻³ at STP (0 °C and 1.00 atm). What is its molecular mass? "
   "(Molar volume at STP = 22.4 dm³ mol⁻¹)",
   ["11.2 g mol⁻¹", "22.4 g mol⁻¹", "44.0 g mol⁻¹", "88.0 g mol⁻¹"], 2, "M = 1.96 × 22.4 = 43.9 ≈ 44.0 g mol⁻¹ (CO₂)."),
 X("Short", 4, "a", "4.1", "How is the concept of mole derived from Avogadro's number?"),
 S(4, "b", 89, "4.2", "Define the following terms with one example in each case. (a) Molar mass (b) Molar volume (c) Molar concentration",
   "(a) Molar mass: the mass of one mole of a substance in g mol⁻¹, e.g. H₂O = 18 g mol⁻¹. (b) Molar volume: the volume of one "
   "mole of a gas, 22.4 dm³ at STP, e.g. 32 g O₂ occupies 22.4 dm³. (c) Molar concentration: moles of solute per dm³ of solution "
   "(mol dm⁻³), e.g. 40 g NaOH in 1 dm³ of solution is 1 mol dm⁻³.", diff="medium"),
 X("Short", 4, "c", "4.3", "What is molar volume? How is Avogadro's number related to it?"),
 X("Short", 4, "d", "4.2", "39 g of potassium and 56 g of iron have equal numbers of atoms. Justify."),
 X("Short", 4, "e", "4.3", "4 g He, 17 g NH₃ and 64 g SO₂ each occupy 22.4 dm³ at STP. Explain."),
 S(4, "f", 89, "4.2", "Do you think that 1 mole of H₂ and 1 mole of NH₃ at 0 °C and 1 atm will have Avogadro's number of particles?",
   "Yes. One mole of any substance contains 6.02 × 10²³ particles whatever the conditions; here each contains 6.02 × 10²³ molecules "
   "(and at 0 °C and 1 atm each also occupies 22.4 dm³). The numbers of atoms differ: 2 × 6.02 × 10²³ in H₂, 4 × 6.02 × 10²³ in NH₃."),
 S(4, "g", 89, "4.6", "What is stoichiometry? Give the basic assumptions of stoichiometric calculations.",
   "Stoichiometry is the study of quantitative relationships (mass, moles, volume) between reactants and products in a balanced "
   "chemical equation. Assumptions: all reactants are completely converted into products as shown by the balanced equation; no "
   "side reactions take place; the law of conservation of mass (and of definite proportions) is obeyed."),
 S(4, "g", 90, "4.7", "What is a limiting reactant? How does it control the quantity of the product formed?",
   "The limiting reactant is the reactant that is completely used up first in a reaction. When it is finished the reaction stops, "
   "so the amount of product is calculated from the moles of the limiting reactant; the other reactant is left in excess.",
   sub="(2)"),
 X("Short", 4, "h", "4.8", "Differentiate theoretical and actual yields. How is percentage yield calculated?"),
 X("Short", 4, "i", "4.8", "What factors are responsible for low yields of products?"),
 L(4, 3, 90, "4.7", "Differentiate limiting and non-limiting reactants. How is a limiting reactant determined from a balanced "
   "chemical equation and given data?",
   "Limiting reactant: the reactant present in the smaller stoichiometric amount; it is consumed completely first, stops the "
   "reaction and decides the maximum amount of product. Non-limiting (excess) reactant: the reactant present in more than the "
   "required amount; some of it is left over when the reaction stops.\n"
   "Determining the limiting reactant:\n"
   "1. Write the balanced equation.\n"
   "2. Convert the given masses of reactants into moles (n = m/M).\n"
   "3. Using the mole ratio, find the amount of product each reactant can form (or the amount of the other reactant each needs).\n"
   "4. The reactant that gives the smaller amount of product is the limiting reactant; base all product calculations on it.\n"
   "Example: 2H₂ + O₂ → 2H₂O with 4 g H₂ (2 mol) and 48 g O₂ (1.5 mol). 2 mol H₂ needs only 1 mol O₂, so H₂ is limiting, "
   "O₂ is in excess by 0.5 mol (16 g), and 2 mol (36 g) of water is formed.", diff="medium"),
 X("Descriptive", 4, 4, "4.8", "Differentiate between actual and theoretical yields. Why is the theoretical yield always greater than the actual yield?"),
 X("Numerical", 4, 5, "4.5", "2.00 g of NaOH is dissolved to make 250 cm³ of solution. Find the moles and concentration. What is the concentration if diluted to 500 cm³?"),
 N(4, 6, 90, "4.7", "Ammonia gas (NH₃) reacts with oxygen gas (O₂) according to the following balanced equation: "
   "4NH₃(g) + 5O₂(g) → 4NO(g) + 6H₂O(g). In an experiment, 34.0 g of ammonia is reacted with 96 g of oxygen. "
   "(a) Determine the limiting reactant. (b) Calculate the maximum mass of nitrogen monoxide (NO) that can be formed. "
   "(c) Calculate the mass of the excess reactant remaining after the reaction is complete. "
   "(Relative atomic masses: H = 1.0, N = 14.0, O = 16.0)",
   "Molar masses: NH₃ = 17.0, O₂ = 32.0, NO = 30.0 g mol⁻¹.\n"
   "Moles: NH₃ = 34.0/17.0 = 2.00 mol; O₂ = 96/32.0 = 3.00 mol.\n"
   "(a) 2.00 mol NH₃ needs 2.00 × 5/4 = 2.50 mol O₂; 3.00 mol O₂ is available, so O₂ is in excess and NH₃ is the limiting "
   "reactant.\n"
   "(b) n(NO) = n(NH₃) × 4/4 = 2.00 mol; mass = 2.00 × 30.0 = 60.0 g NO.\n"
   "(c) O₂ left = 3.00 − 2.50 = 0.50 mol; mass = 0.50 × 32.0 = 16.0 g O₂ remains.", diff="medium"),
 X("Numerical", 4, 7, "4.8", "1.00 kg of Fe₂O₃ reacts with excess CO and 650 g of iron is obtained. Calculate the percentage yield. (Fe = 55.8, O = 16)"),
 X("Numerical", 4, 8, "4.3", "1.5 g of C₂H₆ is burnt in excess oxygen: 2C₂H₆ + 7O₂ → 4CO₂ + 6H₂O. Find the volume of CO₂ at STP and the number of O₂ molecules used."),
]

globals().update(split(ITEMS))
