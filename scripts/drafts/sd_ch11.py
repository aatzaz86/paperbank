# -*- coding: utf-8 -*-
"""Sindh boards Chemistry XI (HSSC-I) — STBB Chemistry for Class XI, Sindh revised curriculum.
Chapters and section names follow the ZUEB Grade XI Chemistry exam syllabus 2025 (12 chapters). Written in our own
words from the standard HSSC-I Chemistry curriculum; every item carries English and Urdu (⟨ ⟩ = text that reads LTR).
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT (4 marks): (sec, diff, q, q_ur, ans)
LONGA / LONGB (8 marks each — the two parts of an extended-response question): (sec, diff, q, q_ur, ans)"""

U = {}

# ───────────── Chapter 1: Stoichiometry ─────────────
U[1] = dict(MCQ=[
("1.3", "easy", "The number of particles in one mole of a substance (Avogadro's number) is:", "کسی مادے کے ایک مول میں ذرات کی تعداد (ایواگاڈرو نمبر) ہے:",
 ["6.02 × 10²³", "3.01 × 10²³", "6.02 × 10²⁴", "1.6 × 10⁻¹⁹"], ["⟨6.02 × 10²³⟩", "⟨3.01 × 10²³⟩", "⟨6.02 × 10²⁴⟩", "⟨1.6 × 10⁻¹⁹⟩"], "Avogadro's number NA = 6.02 × 10²³ mol⁻¹."),
("1.2", "easy", "The number of moles in 36 g of water (molar mass 18 g mol⁻¹) is:", "⟨36 g⟩ پانی (مولر کمیت ⟨18 g mol⁻¹⟩) میں مولوں کی تعداد ہے:",
 ["2", "1", "18", "0.5"], ["⟨2⟩", "⟨1⟩", "⟨18⟩", "⟨0.5⟩"], "moles = 36 ÷ 18 = 2."),
("1.1", "medium", "The molar mass of CO₂ (C = 12, O = 16) is:", "⟨CO₂⟩ کی مولر کمیت (⟨C = 12، O = 16⟩) ہے:",
 ["44 g mol⁻¹", "28 g mol⁻¹", "16 g mol⁻¹", "60 g mol⁻¹"], ["⟨44 g mol⁻¹⟩", "⟨28 g mol⁻¹⟩", "⟨16 g mol⁻¹⟩", "⟨60 g mol⁻¹⟩"], "12 + 2×16 = 44."),
("1.4", "medium", "A compound with empirical formula CH₂O and molar mass 180 g mol⁻¹ has the molecular formula:", "جس مرکب کا اساسی فارمولا ⟨CH₂O⟩ اور مولر کمیت ⟨180 g mol⁻¹⟩ ہو اس کا سالماتی فارمولا ہے:",
 ["C₆H₁₂O₆", "C₂H₄O₂", "CH₂O", "C₃H₆O₃"], ["⟨C₆H₁₂O₆⟩", "⟨C₂H₄O₂⟩", "⟨CH₂O⟩", "⟨C₃H₆O₃⟩"], "Empirical mass 30; 180/30 = 6, so (CH₂O)₆."),
("1.6", "medium", "The reactant that is completely consumed first in a reaction is called the:", "تعامل میں جو متعامل سب سے پہلے مکمل طور پر استعمال ہو جائے کہلاتا ہے:",
 ["limiting reactant", "excess reactant", "catalyst", "product"], ["محدود کرنے والا متعامل", "زائد متعامل", "محرک", "پیداوار"], "It limits the amount of product formed."),
("1.2", "medium", "The mass of 0.25 mol of NaOH (molar mass 40 g mol⁻¹) is:", "⟨0.25 mol⟩ ⟨NaOH⟩ (مولر کمیت ⟨40 g mol⁻¹⟩) کی کمیت ہے:",
 ["10 g", "40 g", "160 g", "4 g"], ["⟨10 g⟩", "⟨40 g⟩", "⟨160 g⟩", "⟨4 g⟩"], "mass = 0.25 × 40 = 10 g."),
], SHORT=[
("1.2", "easy", "Define the mole and molar mass.", "مول اور مولر کمیت کی تعریف کیجیے۔",
 "A mole is the amount of a substance that contains Avogadro's number (6.02 × 10²³) of particles. Molar mass is the mass of one mole of a substance, expressed in g mol⁻¹, numerically equal to its atomic or molecular mass."),
("1.1", "medium", "Differentiate between empirical and molecular formula with an example.", "اساسی اور سالماتی فارمولے میں فرق ایک مثال سے کیجیے۔",
 "The empirical formula gives the simplest whole-number ratio of atoms (e.g. CH₂O), while the molecular formula gives the actual number of atoms in a molecule (e.g. glucose C₆H₁₂O₆). The molecular formula is a whole-number multiple of the empirical formula."),
("1.2", "medium", "How many molecules are present in 8.8 g of CO₂? (molar mass 44 g mol⁻¹)", "⟨8.8 g⟩ ⟨CO₂⟩ میں کتنے سالمے موجود ہیں؟ (مولر کمیت ⟨44 g mol⁻¹⟩)",
 "moles = 8.8 ÷ 44 = 0.2 mol. Number of molecules = 0.2 × 6.02 × 10²³ = 1.204 × 10²³ molecules."),
("1.5", "medium", "What is meant by a stoichiometric calculation?", "اسٹوائیکیومیٹرک حساب سے کیا مراد ہے؟",
 "It is a calculation based on a balanced chemical equation that uses mole ratios to work out the quantities (mass, moles or volume) of reactants used or products formed."),
("1.6", "medium", "Define limiting reactant and theoretical yield.", "محدود کرنے والے متعامل اور نظری پیداوار کی تعریف کیجیے۔",
 "The limiting reactant is the reactant that is used up first and so decides how much product can form. The theoretical yield is the maximum amount of product calculated from the limiting reactant using the balanced equation."),
], LONGA=[
("1.2", "medium", "Explain the mole concept and show how the number of moles is related to mass and to the number of particles.", "مول کے تصور کی وضاحت کیجیے اور بتائیے کہ مولوں کی تعداد کمیت اور ذرات کی تعداد سے کیسے متعلق ہے۔",
 "A mole is the SI unit for the amount of substance; one mole contains Avogadro's number NA = 6.02 × 10²³ particles and has a mass equal to the molar mass M in grams. The number of moles is found from mass by n = mass ÷ M, and from the number of particles by n = N ÷ NA. Combining these, mass = n × M and N = n × NA. For example, 1 mole of water (M = 18) has a mass of 18 g and contains 6.02 × 10²³ molecules."),
("1.5", "medium", "Define stoichiometry and outline the steps used to solve a mass-to-mass stoichiometry problem.", "اسٹوائیکیومیٹری کی تعریف کیجیے اور کمیت تا کمیت مسئلہ حل کرنے کے مراحل بیان کیجیے۔",
 "Stoichiometry is the study of the quantitative relationships (mole ratios) between reactants and products in a balanced chemical equation. Steps for a mass-to-mass problem: (1) write and balance the equation; (2) convert the given mass to moles using n = mass/M; (3) use the mole ratio from the equation to find the moles of the required substance; (4) convert those moles back to mass using mass = n × M."),
], LONGB=[
("1.6", "medium", "Define limiting reactant. 4 g of H₂ reacts with 32 g of O₂ to form water (2H₂ + O₂ → 2H₂O). Find the limiting reactant and the mass of water formed.", "محدود کرنے والے متعامل کی تعریف کیجیے۔ ⟨4 g⟩ ⟨H₂⟩ اور ⟨32 g⟩ ⟨O₂⟩ پانی بناتے ہیں (⟨2H₂ + O₂ → 2H₂O⟩)۔ محدود کرنے والا متعامل اور بننے والے پانی کی کمیت معلوم کیجیے۔",
 "Moles of H₂ = 4 ÷ 2 = 2 mol; moles of O₂ = 32 ÷ 32 = 1 mol. The equation needs 2 mol H₂ for 1 mol O₂, which is exactly the ratio available, so neither is in excess — both are used up completely (here O₂ and H₂ are in the exact stoichiometric ratio). 2 mol H₂ gives 2 mol H₂O = 2 × 18 = 36 g of water."),
("1.1", "medium", "A compound contains 40% carbon, 6.7% hydrogen and 53.3% oxygen by mass. Find its empirical formula (C = 12, H = 1, O = 16).", "ایک مرکب میں بلحاظ کمیت ⟨40%⟩ کاربن، ⟨6.7%⟩ ہائیڈروجن اور ⟨53.3%⟩ آکسیجن ہے۔ اس کا اساسی فارمولا معلوم کیجیے (⟨C = 12، H = 1، O = 16⟩)۔",
 "Divide each percentage by the atomic mass: C = 40/12 = 3.33, H = 6.7/1 = 6.7, O = 53.3/16 = 3.33. Divide by the smallest (3.33): C = 1, H = 2, O = 1. The empirical formula is CH₂O."),
])

# ───────────── Chapter 2: Atomic Structure ─────────────
U[2] = dict(MCQ=[
("2.1", "easy", "The particle with a negative charge and negligible mass is the:", "منفی چارج اور نہ ہونے کے برابر کمیت والا ذرہ ہے:",
 ["electron", "proton", "neutron", "positron"], ["الیکٹرون", "پروٹون", "نیوٹرون", "پوزیٹرون"], "Electron: charge −e, very small mass."),
("2.1", "easy", "The mass number of an atom is equal to the number of:", "ایٹم کا کمیت عدد (mass number) برابر ہے:",
 ["protons + neutrons", "protons only", "electrons + protons", "neutrons only"], ["پروٹونوں + نیوٹرونوں کے", "صرف پروٹونوں کے", "الیکٹرونوں + پروٹونوں کے", "صرف نیوٹرونوں کے"], "Mass number A = Z + N."),
("2.3", "medium", "The maximum number of electrons that can be held in the d-subshell is:", "⟨d⟩ ذیلی خول میں زیادہ سے زیادہ کتنے الیکٹرون سما سکتے ہیں:",
 ["10", "6", "2", "14"], ["⟨10⟩", "⟨6⟩", "⟨2⟩", "⟨14⟩"], "d holds 5 orbitals × 2 = 10 electrons."),
("2.4", "medium", "The electronic configuration of the chloride ion Cl⁻ (Z = 17) is:", "کلورائیڈ آئن ⟨Cl⁻⟩ (⟨Z = 17⟩) کی الیکٹرونی ترتیب ہے:",
 ["1s² 2s² 2p⁶ 3s² 3p⁶", "1s² 2s² 2p⁶ 3s² 3p⁵", "1s² 2s² 2p⁶ 3s² 3p⁴", "1s² 2s² 2p⁶"], ["⟨1s² 2s² 2p⁶ 3s² 3p⁶⟩", "⟨1s² 2s² 2p⁶ 3s² 3p⁵⟩", "⟨1s² 2s² 2p⁶ 3s² 3p⁴⟩", "⟨1s² 2s² 2p⁶⟩"], "Cl⁻ gains one electron to reach 18 (argon configuration)."),
("2.2", "medium", "According to Bohr's model, an electron does not radiate energy while it is in a:", "بوہر ماڈل کے مطابق الیکٹرون توانائی خارج نہیں کرتا جب وہ ہو:",
 ["stationary orbit", "nucleus", "free state", "ground to excited jump"], ["ساکن مدار میں", "نیوکلیس میں", "آزاد حالت میں", "زمینی سے بلند حالت میں چھلانگ کے دوران"], "Electrons revolve in fixed energy orbits without radiating."),
("2.3", "medium", "The quantum number that describes the shape of an orbital is the:", "وہ کوانٹم نمبر جو آربیٹل کی شکل بیان کرتا ہے:",
 ["azimuthal quantum number", "principal quantum number", "spin quantum number", "magnetic quantum number"], ["سمتی (azimuthal) کوانٹم نمبر", "اصل (principal) کوانٹم نمبر", "اسپن کوانٹم نمبر", "مقناطیسی کوانٹم نمبر"], "l (azimuthal) gives subshell shape."),
], SHORT=[
("2.1", "easy", "Define atomic number and mass number.", "جوہری عدد اور کمیت عدد کی تعریف کیجیے۔",
 "The atomic number (Z) is the number of protons in the nucleus of an atom. The mass number (A) is the total number of protons and neutrons in the nucleus (A = Z + number of neutrons)."),
("2.2", "medium", "State the main postulates of Bohr's atomic model.", "بوہر کے جوہری ماڈل کے بنیادی مفروضے بیان کیجیے۔",
 "(1) Electrons revolve round the nucleus only in certain fixed circular orbits of definite energy. (2) While in an orbit an electron neither absorbs nor radiates energy. (3) An electron absorbs or emits a photon of energy equal to the difference between two orbits when it jumps between them."),
("2.3", "medium", "What are quantum numbers? Name them.", "کوانٹم نمبر کیا ہیں؟ ان کے نام لکھیے۔",
 "Quantum numbers are a set of numbers that describe the energy, shape and orientation of an orbital and the spin of an electron. They are the principal (n), azimuthal (l), magnetic (m) and spin (s) quantum numbers."),
("2.4", "medium", "State Pauli's exclusion principle and Hund's rule.", "پاؤلی کا اخراجی اصول اور ہنڈ کا قاعدہ بیان کیجیے۔",
 "Pauli's exclusion principle: no two electrons in an atom can have all four quantum numbers the same (an orbital holds at most two electrons with opposite spins). Hund's rule: electrons fill the orbitals of a subshell singly first, with parallel spins, before pairing up."),
("2.1", "medium", "What are isotopes? Give one example.", "آئسوٹوپ کیا ہیں؟ ایک مثال دیجیے۔",
 "Isotopes are atoms of the same element having the same atomic number but different mass numbers (different numbers of neutrons). Example: ¹H, ²H and ³H are isotopes of hydrogen; ³⁵Cl and ³⁷Cl are isotopes of chlorine."),
], LONGA=[
("2.4", "medium", "State the rules for filling electrons into orbitals and write the electronic configuration of potassium (Z = 19).", "آربیٹلز میں الیکٹرون بھرنے کے قواعد بیان کیجیے اور پوٹاشیم (⟨Z = 19⟩) کی الیکٹرونی ترتیب لکھیے۔",
 "Electrons fill orbitals following three rules. Aufbau principle: orbitals fill in order of increasing energy (1s, 2s, 2p, 3s, 3p, 4s, 3d …). Pauli's exclusion principle: each orbital holds at most two electrons with opposite spins. Hund's rule: electrons occupy degenerate orbitals singly before pairing. For potassium (19 electrons): 1s² 2s² 2p⁶ 3s² 3p⁶ 4s¹."),
("2.2", "medium", "Describe Rutherford's atomic model and state its defects.", "ردرفورڈ کے جوہری ماڈل کی وضاحت کیجیے اور اس کی خامیاں بیان کیجیے۔",
 "From the gold-foil experiment Rutherford proposed that an atom has a tiny, dense, positively charged nucleus at its centre, with electrons revolving around it; most of the atom is empty space. Defects: according to classical theory a revolving (accelerating) electron should continuously radiate energy, spiral into the nucleus and make the atom unstable; the model also could not explain the line spectrum of hydrogen. These defects were removed by Bohr's model."),
], LONGB=[
("2.5", "medium", "Explain how the line spectrum of hydrogen is produced and how Bohr's model accounts for it.", "ہائیڈروجن کا خطی طیف (line spectrum) کیسے پیدا ہوتا ہے اور بوہر ماڈل اس کی وضاحت کیسے کرتا ہے، بیان کیجیے۔",
 "When hydrogen gas is excited, its electrons jump to higher orbits and then fall back to lower orbits. According to Bohr's model, each orbit has a fixed energy, so when an electron falls from a higher orbit to a lower one it emits a photon whose energy equals the difference between the two orbits, E = hf. Because only certain orbits (and hence certain energy differences) are allowed, only certain frequencies are emitted, giving a spectrum of sharp bright lines rather than a continuous band. The series (Lyman, Balmer, etc.) correspond to transitions ending on different orbits."),
("2.3", "medium", "Define the four quantum numbers and state the permitted values of each.", "چاروں کوانٹم نمبروں کی تعریف کیجیے اور ہر ایک کی جائز قیمتیں بیان کیجیے۔",
 "Principal quantum number n (1, 2, 3 …) gives the main energy level and size of the orbital. Azimuthal (orbital) quantum number l (0 to n−1) gives the subshell and shape (s, p, d, f). Magnetic quantum number m (−l to +l) gives the orientation of the orbital in space. Spin quantum number s (+½ or −½) gives the direction of electron spin. Together they specify the state of an electron, and no two electrons in an atom can share all four."),
])

# ───────────── Chapter 3: Covalent Bonding and Shapes of Molecules ─────────────
U[3] = dict(MCQ=[
("3.1", "easy", "A covalent bond is formed by the:", "ہم ظرفی (کوویلنٹ) بندھن بنتا ہے:",
 ["sharing of electrons", "transfer of electrons", "loss of electrons", "gain of protons"], ["الیکٹرونوں کے اشتراک سے", "الیکٹرونوں کی منتقلی سے", "الیکٹرونوں کے اخراج سے", "پروٹونوں کے حصول سے"], "Atoms share electron pairs in a covalent bond."),
("3.2", "medium", "The hybridization of carbon in methane (CH₄) is:", "میتھین (⟨CH₄⟩) میں کاربن کی ہائبرڈائزیشن ہے:",
 ["sp³", "sp²", "sp", "sp³d"], ["⟨sp³⟩", "⟨sp²⟩", "⟨sp⟩", "⟨sp³d⟩"], "Four σ bonds, tetrahedral, sp³."),
("3.1", "medium", "According to VSEPR theory, the shape of a molecule with four bonding pairs and no lone pair is:", "⟨VSEPR⟩ نظریے کے مطابق چار بندھنی جوڑوں اور کوئی تنہا جوڑا نہ رکھنے والے سالمے کی شکل ہے:",
 ["tetrahedral", "linear", "trigonal planar", "bent"], ["چار سطحی (tetrahedral)", "خطی", "سہ کونی ہموار", "خمیدہ"], "Four bond pairs → tetrahedral, 109.5°."),
("3.5", "medium", "As the bond order increases, the bond length:", "جیسے جیسے بندھن درجہ (bond order) بڑھتا ہے، بندھن کی لمبائی:",
 ["decreases", "increases", "stays the same", "becomes zero"], ["کم ہوتی ہے", "بڑھتی ہے", "یکساں رہتی ہے", "صفر ہو جاتی ہے"], "Higher bond order → shorter, stronger bond."),
("3.1", "medium", "The shape of the water molecule (two bond pairs, two lone pairs) is:", "پانی کے سالمے (دو بندھنی جوڑے، دو تنہا جوڑے) کی شکل ہے:",
 ["bent (angular)", "linear", "tetrahedral", "trigonal planar"], ["خمیدہ (زاویائی)", "خطی", "چار سطحی", "سہ کونی ہموار"], "Lone pairs push bonds to a bent shape, ~104.5°."),
("3.2", "medium", "The hybridization of carbon in ethene (C₂H₄) is:", "ایتھین (⟨C₂H₄⟩) میں کاربن کی ہائبرڈائزیشن ہے:",
 ["sp²", "sp³", "sp", "dsp²"], ["⟨sp²⟩", "⟨sp³⟩", "⟨sp⟩", "⟨dsp²⟩"], "C=C double bond → sp², trigonal planar."),
], SHORT=[
("3.1", "easy", "What is a covalent bond? Give one example.", "ہم ظرفی بندھن کیا ہے؟ ایک مثال دیجیے۔",
 "A covalent bond is formed when two atoms share one or more pairs of electrons so that each attains a stable (usually noble-gas) configuration. Example: the H–H bond in hydrogen, or the bonds in water (H₂O)."),
("3.1", "medium", "State the main postulates of VSEPR theory.", "⟨VSEPR⟩ نظریے کے بنیادی مفروضے بیان کیجیے۔",
 "The valence-shell electron-pair repulsion theory states that electron pairs around a central atom arrange themselves as far apart as possible to minimise repulsion, which fixes the shape of the molecule. Lone pairs repel more strongly than bonding pairs, so they reduce the bond angles."),
("3.2", "medium", "What is hybridization? Name the hybridization in BF₃.", "ہائبرڈائزیشن کیا ہے؟ ⟨BF₃⟩ میں ہائبرڈائزیشن بتائیے۔",
 "Hybridization is the mixing of atomic orbitals of nearly equal energy to form new, equivalent hybrid orbitals used in bonding. In BF₃ the boron atom is sp² hybridized, giving a trigonal planar shape."),
("3.5", "medium", "Define bond length and bond energy.", "بندھن کی لمبائی اور بندھن توانائی کی تعریف کیجیے۔",
 "Bond length is the average distance between the nuclei of two bonded atoms. Bond energy is the energy needed to break one mole of a particular bond in the gaseous state. A shorter bond is generally stronger and has a higher bond energy."),
("3.3", "medium", "Differentiate between a sigma (σ) and a pi (π) bond.", "سگما (⟨σ⟩) اور پائی (⟨π⟩) بندھن میں فرق کیجیے۔",
 "A sigma bond is formed by the head-on (axial) overlap of orbitals and is stronger; a single bond is a σ bond. A pi bond is formed by the sideways (lateral) overlap of p-orbitals and is weaker; it is present in double and triple bonds in addition to a σ bond."),
], LONGA=[
("3.1", "medium", "State VSEPR theory and use it to explain the shapes of CH₄, NH₃ and H₂O.", "⟨VSEPR⟩ نظریہ بیان کیجیے اور اس کی مدد سے ⟨CH₄، NH₃⟩ اور ⟨H₂O⟩ کی شکلیں واضح کیجیے۔",
 "VSEPR theory says the electron pairs (bonding and lone) in the valence shell of the central atom arrange themselves to be as far apart as possible, and lone pairs repel more than bonding pairs. CH₄ has four bonding pairs and no lone pair, so it is tetrahedral with bond angle 109.5°. NH₃ has three bonding pairs and one lone pair; the lone pair pushes the bonds closer, giving a trigonal pyramidal shape with angle ~107°. H₂O has two bonding pairs and two lone pairs; the greater repulsion of two lone pairs gives a bent shape with angle ~104.5°."),
("3.2", "medium", "What is hybridization? Explain sp³, sp² and sp hybridization with one example each.", "ہائبرڈائزیشن کیا ہے؟ ⟨sp³، sp²⟩ اور ⟨sp⟩ ہائبرڈائزیشن کی ایک ایک مثال سے وضاحت کیجیے۔",
 "Hybridization is the mixing of atomic orbitals of similar energy to give the same number of equivalent hybrid orbitals. In sp³ hybridization one s and three p orbitals mix to give four orbitals at 109.5° (tetrahedral), as in CH₄. In sp² hybridization one s and two p orbitals give three orbitals at 120° in a plane (trigonal planar), as in C₂H₄ or BF₃. In sp hybridization one s and one p orbital give two orbitals at 180° (linear), as in C₂H₂ or BeCl₂."),
], LONGB=[
("3.3", "medium", "Compare sigma and pi bonds and explain the bonding in a nitrogen molecule (N₂).", "سگما اور پائی بندھنوں کا موازنہ کیجیے اور نائٹروجن سالمے (⟨N₂⟩) میں بندھن کی وضاحت کیجیے۔",
 "A sigma (σ) bond forms by end-on overlap of orbitals along the bond axis and is strong; a pi (π) bond forms by sideways overlap of parallel p-orbitals above and below the axis and is weaker. In a nitrogen molecule each N atom has three unpaired p-electrons; the two atoms form a triple bond consisting of one σ bond (axial overlap) and two π bonds (sideways overlap of the other two p-orbitals). The triple bond makes N₂ very short, strong and unreactive."),
("3.5", "medium", "Explain how bond length, bond energy and bond order are related, using single, double and triple carbon-carbon bonds as examples.", "بندھن کی لمبائی، بندھن توانائی اور بندھن درجہ کے باہمی تعلق کی وضاحت کاربن-کاربن یک، دو اور سہ بندھنوں کی مثال سے کیجیے۔",
 "Bond order is the number of bonds between two atoms. As bond order increases, the atoms are pulled closer, so bond length decreases and bond energy (strength) increases. For carbon-carbon bonds: a single bond C–C (order 1) is longest (~154 pm) and weakest; a double bond C=C (order 2) is shorter (~134 pm) and stronger; a triple bond C≡C (order 3) is shortest (~120 pm) and strongest. Thus higher bond order means shorter, stronger bonds."),
])

# ───────────── Chapter 4: States of Matter I: Gases ─────────────
U[4] = dict(MCQ=[
("4.1", "easy", "At constant temperature, the volume of a fixed mass of gas is inversely proportional to its pressure. This is:", "مستقل درجہ حرارت پر گیس کی مقررہ کمیت کا حجم اس کے دباؤ کے بالعکس متناسب ہے۔ یہ ہے:",
 ["Boyle's law", "Charles's law", "Avogadro's law", "Graham's law"], ["بوائل کا قانون", "چارلس کا قانون", "ایواگاڈرو کا قانون", "گراہم کا قانون"], "PV = constant at fixed T."),
("4.2", "medium", "The volume occupied by one mole of an ideal gas at STP is:", "ایس ٹی پی پر ایک مول مثالی گیس کا حجم ہے:",
 ["22.4 dm³", "11.2 dm³", "44.8 dm³", "1 dm³"], ["⟨22.4 dm³⟩", "⟨11.2 dm³⟩", "⟨44.8 dm³⟩", "⟨1 dm³⟩"], "Molar volume at STP = 22.4 dm³."),
("4.1", "medium", "At constant pressure, the volume of a gas is directly proportional to its absolute temperature. This is:", "مستقل دباؤ پر گیس کا حجم اس کے مطلق درجہ حرارت کے راست متناسب ہے۔ یہ ہے:",
 ["Charles's law", "Boyle's law", "Dalton's law", "Graham's law"], ["چارلس کا قانون", "بوائل کا قانون", "ڈالٹن کا قانون", "گراہم کا قانون"], "V/T = constant at fixed P."),
("4.2", "medium", "The value of the general gas constant R in SI units is about:", "عمومی گیس مستقل ⟨R⟩ کی ایس آئی اکائیوں میں قیمت تقریباً ہے:",
 ["8.314 J mol⁻¹ K⁻¹", "0.0821 J mol⁻¹ K⁻¹", "1.987 J mol⁻¹ K⁻¹", "22.4 J mol⁻¹ K⁻¹"], ["⟨8.314 J mol⁻¹ K⁻¹⟩", "⟨0.0821 J mol⁻¹ K⁻¹⟩", "⟨1.987 J mol⁻¹ K⁻¹⟩", "⟨22.4 J mol⁻¹ K⁻¹⟩"], "R = 8.314 J mol⁻¹ K⁻¹."),
("4.4", "medium", "The total pressure of a mixture of non-reacting gases equals the sum of their partial pressures. This is:", "غیر متعامل گیسوں کے مرکب کا کل دباؤ ان کے جزوی دباؤ کے مجموعے کے برابر ہے۔ یہ ہے:",
 ["Dalton's law", "Boyle's law", "Charles's law", "Avogadro's law"], ["ڈالٹن کا قانون", "بوائل کا قانون", "چارلس کا قانون", "ایواگاڈرو کا قانون"], "Dalton's law of partial pressures."),
("4.5", "medium", "Real gases deviate most from ideal behaviour at:", "حقیقی گیسیں مثالی رویے سے سب سے زیادہ انحراف کرتی ہیں:",
 ["high pressure and low temperature", "low pressure and high temperature", "standard conditions", "zero pressure"], ["زیادہ دباؤ اور کم درجہ حرارت پر", "کم دباؤ اور زیادہ درجہ حرارت پر", "معیاری حالات پر", "صفر دباؤ پر"], "At high P and low T, molecular size and forces matter."),
], SHORT=[
("4.1", "easy", "State Boyle's law and Charles's law.", "بوائل کا قانون اور چارلس کا قانون بیان کیجیے۔",
 "Boyle's law: at constant temperature the volume of a fixed mass of gas is inversely proportional to its pressure (PV = constant). Charles's law: at constant pressure the volume of a fixed mass of gas is directly proportional to its absolute temperature (V/T = constant)."),
("4.2", "medium", "Write the ideal gas equation and name all its terms.", "مثالی گیس مساوات لکھیے اور اس کی تمام اصطلاحات کے نام بتائیے۔",
 "The ideal gas equation is PV = nRT, where P is pressure, V is volume, n is the number of moles, R is the general gas constant and T is the absolute (kelvin) temperature."),
("4.3", "medium", "State any three postulates of the kinetic molecular theory of gases.", "گیسوں کے حرکی سالماتی نظریے کے کوئی سے تین مفروضے بیان کیجیے۔",
 "(1) A gas consists of a very large number of tiny molecules in constant, random motion. (2) The actual volume of the molecules is negligible compared with the volume of the container, and there are no attractive forces between them. (3) Collisions between molecules are perfectly elastic, and the average kinetic energy is proportional to the absolute temperature."),
("4.1", "medium", "A gas occupies 3 dm³ at 2 atm. What volume will it occupy at 6 atm at constant temperature?", "ایک گیس ⟨2 atm⟩ پر ⟨3 dm³⟩ گھیرتی ہے۔ مستقل درجہ حرارت پر ⟨6 atm⟩ پر یہ کتنا حجم گھیرے گی؟",
 "By Boyle's law P₁V₁ = P₂V₂: V₂ = P₁V₁/P₂ = (2 × 3)/6 = 1 dm³."),
("4.5", "medium", "Why do real gases deviate from ideal behaviour?", "حقیقی گیسیں مثالی رویے سے انحراف کیوں کرتی ہیں؟",
 "Because two assumptions of the kinetic theory are not strictly true: real molecules have a finite volume, and there are attractive forces between them. These effects become significant at high pressure and low temperature, so real gases deviate most under those conditions."),
], LONGA=[
("4.2", "medium", "Derive the ideal gas equation PV = nRT by combining the gas laws.", "گیس قوانین کو ملا کر مثالی گیس مساوات ⟨PV = nRT⟩ اخذ کیجیے۔",
 "From Boyle's law V ∝ 1/P (constant T, n). From Charles's law V ∝ T (constant P, n). From Avogadro's law V ∝ n (constant P, T). Combining the three, V ∝ nT/P, so V = R nT/P where R is the constant of proportionality (the general gas constant). Rearranging gives the ideal gas equation PV = nRT, which relates the pressure, volume, amount and temperature of an ideal gas."),
("4.3", "medium", "State the postulates of the kinetic molecular theory of gases and explain how it accounts for gas pressure.", "گیسوں کے حرکی سالماتی نظریے کے مفروضے بیان کیجیے اور وضاحت کیجیے کہ یہ گیس کے دباؤ کی توجیہ کیسے کرتا ہے۔",
 "The kinetic theory assumes: gas molecules are very small and far apart, in constant random motion; their own volume and mutual forces are negligible; collisions are perfectly elastic; and average kinetic energy ∝ absolute temperature. Pressure arises because the molecules continually strike the walls of the container; each collision exerts a tiny force, and the combined effect of countless collisions per second over the wall area produces the steady pressure of the gas. Raising the temperature makes the molecules move faster, so they hit the walls harder and more often, increasing the pressure."),
], LONGB=[
("4.1", "medium", "A fixed mass of gas has a volume of 250 cm³ at 27 °C. Find its volume at 127 °C at constant pressure (Charles's law).", "ایک مقررہ کمیت گیس کا حجم ⟨27 °C⟩ پر ⟨250 cm³⟩ ہے۔ مستقل دباؤ پر ⟨127 °C⟩ پر اس کا حجم معلوم کیجیے (چارلس کا قانون)۔",
 "Convert to kelvin: T₁ = 27 + 273 = 300 K, T₂ = 127 + 273 = 400 K. By Charles's law V₁/T₁ = V₂/T₂, so V₂ = V₁ × T₂/T₁ = 250 × 400/300 = 333.3 cm³."),
("4.2", "medium", "Calculate the volume occupied by 0.5 mol of an ideal gas at 300 K and 1 atm (R = 0.0821 dm³ atm mol⁻¹ K⁻¹).", "⟨0.5 mol⟩ مثالی گیس کا ⟨300 K⟩ اور ⟨1 atm⟩ پر حجم معلوم کیجیے (⟨R = 0.0821 dm³ atm mol⁻¹ K⁻¹⟩)۔",
 "Using PV = nRT, V = nRT/P = (0.5 × 0.0821 × 300) ÷ 1 = 12.3 dm³."),
])

# ───────────── Chapter 5: States of Matter II: Liquids ─────────────
U[5] = dict(MCQ=[
("5.2", "easy", "The pressure exerted by the vapour in equilibrium with its liquid at a given temperature is called:", "دیے گئے درجہ حرارت پر مائع کے ساتھ توازن میں موجود بخارات کا دباؤ کہلاتا ہے:",
 ["vapour pressure", "atmospheric pressure", "osmotic pressure", "partial pressure"], ["بخاری دباؤ", "فضائی دباؤ", "اسموٹک دباؤ", "جزوی دباؤ"], "Equilibrium vapour pressure."),
("5.3", "medium", "A liquid boils when its vapour pressure becomes equal to the:", "مائع ابلتا ہے جب اس کا بخاری دباؤ برابر ہو جائے:",
 ["external pressure", "critical pressure", "zero", "half the external pressure"], ["بیرونی دباؤ کے", "تنقیدی دباؤ کے", "صفر کے", "بیرونی دباؤ کے نصف کے"], "Boiling point: vapour pressure = external pressure."),
("5.4", "medium", "Unusually high boiling point of water is due to:", "پانی کے غیر معمولی بلند نقطہ جوش کی وجہ ہے:",
 ["hydrogen bonding", "ionic bonding", "metallic bonding", "weak dispersion forces"], ["ہائیڈروجن بندھن", "آئنی بندھن", "دھاتی بندھن", "کمزور پھیلاؤ قوتیں"], "H-bonds between water molecules."),
("5.1", "medium", "The weak forces of attraction between molecules of a liquid are called:", "مائع کے سالموں کے درمیان کشش کی کمزور قوتیں کہلاتی ہیں:",
 ["intermolecular forces", "nuclear forces", "covalent bonds", "ionic bonds"], ["بین سالماتی قوتیں", "نیوکلیائی قوتیں", "ہم ظرفی بندھن", "آئنی بندھن"], "Van der Waals / intermolecular forces."),
("5.3", "medium", "The boiling point of a liquid decreases when the external pressure is:", "مائع کا نقطہ جوش کم ہوتا ہے جب بیرونی دباؤ:",
 ["lowered", "raised", "kept constant", "doubled"], ["کم کیا جائے", "بڑھایا جائے", "مستقل رکھا جائے", "دگنا کیا جائے"], "Lower pressure → lower boiling point (e.g. on mountains)."),
("5.2", "medium", "Evaporation of a liquid causes:", "مائع کے بخارات بننے سے ہوتا ہے:",
 ["cooling", "heating", "no temperature change", "freezing instantly"], ["ٹھنڈک", "گرمی", "درجہ حرارت میں کوئی تبدیلی نہیں", "فوری انجماد"], "Faster molecules escape, lowering average KE → cooling."),
], SHORT=[
("5.1", "easy", "Name and briefly describe the types of intermolecular forces.", "بین سالماتی قوتوں کی اقسام کے نام اور مختصر وضاحت کیجیے۔",
 "The main intermolecular (van der Waals) forces are: dipole–dipole forces between polar molecules; London (dispersion) forces between all molecules due to temporary dipoles; and hydrogen bonding, a specially strong attraction when H is bonded to F, O or N."),
("5.2", "medium", "Define vapour pressure. How does it change with temperature?", "بخاری دباؤ کی تعریف کیجیے۔ یہ درجہ حرارت کے ساتھ کیسے بدلتا ہے؟",
 "Vapour pressure is the pressure exerted by the vapour in equilibrium with its liquid at a given temperature. It increases as temperature rises, because more molecules have enough energy to escape into the vapour."),
("5.3", "medium", "Define boiling point. Why does water boil below 100 °C on a high mountain?", "نقطہ جوش کی تعریف کیجیے۔ بلند پہاڑ پر پانی ⟨100 °C⟩ سے کم پر کیوں ابلتا ہے؟",
 "Boiling point is the temperature at which the vapour pressure of a liquid equals the external pressure. On a high mountain the atmospheric pressure is lower, so a lower vapour pressure (reached at a lower temperature) is enough for boiling; hence water boils below 100 °C."),
("5.4", "medium", "What is hydrogen bonding? Give two effects of it in water.", "ہائیڈروجن بندھن کیا ہے؟ پانی میں اس کے دو اثرات بتائیے۔",
 "Hydrogen bonding is a relatively strong attraction between a hydrogen atom bonded to a highly electronegative atom (F, O or N) and a lone pair on another such atom. In water it causes an unusually high boiling point and makes ice less dense than liquid water, so ice floats."),
("5.1", "medium", "Why are London dispersion forces stronger in larger molecules?", "بڑے سالموں میں لندن پھیلاؤ قوتیں زیادہ مضبوط کیوں ہوتی ہیں؟",
 "Larger molecules have more electrons that are more loosely held, so they are more easily polarised. This produces larger temporary dipoles and hence stronger London dispersion forces, which is why boiling points rise down a group of similar molecules."),
], LONGA=[
("5.1", "medium", "Describe the different types of intermolecular forces and their effect on the physical properties of liquids.", "بین سالماتی قوتوں کی مختلف اقسام اور مائعات کی طبیعی خصوصیات پر ان کے اثر کو بیان کیجیے۔",
 "Intermolecular forces are weak attractions between molecules. Dipole–dipole forces act between polar molecules (e.g. HCl). London (dispersion) forces act between all molecules because of instantaneous dipoles, and grow with molecular size. Hydrogen bonding is the strongest, between H bonded to F, O or N and a lone pair on a neighbouring molecule. The stronger these forces, the higher the boiling point, the greater the viscosity and surface tension, and the lower the vapour pressure of the liquid."),
("5.4", "medium", "Explain hydrogen bonding and use it to account for the anomalous properties of water.", "ہائیڈروجن بندھن کی وضاحت کیجیے اور اس کی مدد سے پانی کی غیر معمولی خصوصیات بیان کیجیے۔",
 "Hydrogen bonding occurs when a hydrogen atom bonded to a strongly electronegative atom (F, O, N) is attracted to a lone pair on another electronegative atom. Water molecules form an extensive network of such bonds. This explains water's anomalous properties: a much higher boiling point than expected for its size; a high specific heat and heat of vaporisation; and the fact that ice is less dense than liquid water (the open hydrogen-bonded structure of ice makes it float), which is vital for aquatic life."),
], LONGB=[
("5.2", "medium", "Define evaporation and explain the factors that affect the rate of evaporation of a liquid.", "بخارات بننے (evaporation) کی تعریف کیجیے اور مائع کے بخارات بننے کی شرح کو متاثر کرنے والے عوامل بیان کیجیے۔",
 "Evaporation is the escape of molecules from the surface of a liquid into the vapour phase below the boiling point. Its rate increases with: higher temperature (more molecules have enough energy to escape); larger surface area; lower humidity and removal of vapour above the surface (e.g. a breeze); and weaker intermolecular forces (volatile liquids evaporate faster). Because the fastest molecules leave, evaporation lowers the average kinetic energy of the remaining liquid and so cools it."),
("5.3", "medium", "Define boiling point and explain how external pressure and dissolved solute affect it.", "نقطہ جوش کی تعریف کیجیے اور بیان کیجیے کہ بیرونی دباؤ اور حل شدہ محلول اسے کیسے متاثر کرتے ہیں۔",
 "The boiling point is the temperature at which a liquid's vapour pressure equals the external pressure, so bubbles of vapour can form throughout it. If the external pressure is increased (e.g. in a pressure cooker), a higher temperature is needed, so the boiling point rises; if it is lowered (e.g. on a mountain), the boiling point falls. Dissolving a non-volatile solute lowers the vapour pressure of the liquid, so a higher temperature is needed to reach the external pressure — the boiling point is raised (elevation of boiling point)."),
])

# ───────────── Chapter 6: States of Matter III: Solids ─────────────
U[6] = dict(MCQ=[
("6.1", "easy", "A solid in which the particles are arranged in a regular, repeating pattern is called:", "وہ ٹھوس جس میں ذرات باقاعدہ، دہرائی جانے والی ترتیب میں ہوں کہلاتا ہے:",
 ["crystalline", "amorphous", "liquid", "gaseous"], ["قلمی (crystalline)", "بے ترتیب (amorphous)", "مائع", "گیسی"], "Crystalline solids have long-range order."),
("6.1", "medium", "Glass is an example of a/an:", "شیشہ مثال ہے:",
 ["amorphous solid", "crystalline solid", "ionic solid", "metallic solid"], ["بے ترتیب (amorphous) ٹھوس کی", "قلمی ٹھوس کی", "آئنی ٹھوس کی", "دھاتی ٹھوس کی"], "Glass has no long-range order."),
("6.3", "medium", "Diamond and graphite are examples of:", "ہیرا اور گریفائٹ مثالیں ہیں:",
 ["allotropes of carbon", "isotopes of carbon", "isomers", "compounds of carbon"], ["کاربن کے ہمہ شکلوں (allotropes) کی", "کاربن کے آئسوٹوپ کی", "آئسومرز کی", "کاربن کے مرکبات کی"], "Different structural forms of the same element."),
("6.2", "medium", "The smallest repeating unit of a crystal lattice is called the:", "قلمی جالی کی سب سے چھوٹی دہرائی جانے والی اکائی کہلاتی ہے:",
 ["unit cell", "molecule", "ion", "atom"], ["وحدانی خلیہ (unit cell)", "سالمہ", "آئن", "ایٹم"], "Unit cell repeats to build the lattice."),
("6.4", "medium", "Compared with amorphous solids, crystalline solids have:", "بے ترتیب ٹھوسوں کے مقابلے میں قلمی ٹھوس رکھتے ہیں:",
 ["sharp melting points", "no fixed shape", "no melting point", "random arrangement"], ["واضح نقطہ پگھلاؤ", "کوئی مقررہ شکل نہیں", "کوئی نقطہ پگھلاؤ نہیں", "بے ترتیب ترتیب"], "Ordered lattice → sharp melting point."),
("6.1", "easy", "In which state of matter are the particles held in fixed positions and only vibrate?", "مادے کی کس حالت میں ذرات مقررہ مقامات پر رہتے ہیں اور صرف مرتعش ہوتے ہیں؟",
 ["solid", "liquid", "gas", "plasma"], ["ٹھوس", "مائع", "گیس", "پلازما"], "Solids have fixed positions and vibration only."),
], SHORT=[
("6.1", "easy", "Differentiate between crystalline and amorphous solids.", "قلمی اور بے ترتیب ٹھوسوں میں فرق کیجیے۔",
 "Crystalline solids have a regular, repeating arrangement of particles (long-range order), sharp melting points and definite geometric shapes (e.g. NaCl, diamond). Amorphous solids have a disordered arrangement, soften over a range of temperature rather than melting sharply, and have no definite shape (e.g. glass, rubber)."),
("6.2", "medium", "Define crystal lattice and unit cell.", "قلمی جالی اور وحدانی خلیے کی تعریف کیجیے۔",
 "A crystal lattice is the regular three-dimensional arrangement of the particles (atoms, ions or molecules) of a crystalline solid. The unit cell is the smallest portion of the lattice that, when repeated in all directions, builds up the whole crystal."),
("6.3", "medium", "What is allotropy? Give one example.", "ہمہ شکلی (allotropy) کیا ہے؟ ایک مثال دیجیے۔",
 "Allotropy is the existence of an element in two or more different physical forms (allotropes) in the same physical state, differing in the arrangement of atoms. Example: carbon exists as diamond, graphite and fullerenes."),
("6.1", "medium", "Name the four types of crystalline solids based on their bonding.", "بندھن کی بنیاد پر قلمی ٹھوسوں کی چار اقسام کے نام لکھیے۔",
 "Ionic solids (e.g. NaCl), covalent (network) solids (e.g. diamond), molecular solids (e.g. ice, iodine) and metallic solids (e.g. copper)."),
("6.4", "medium", "Why do crystalline solids have sharp melting points while amorphous solids do not?", "قلمی ٹھوسوں کے نقطہ پگھلاؤ واضح کیوں ہوتے ہیں جبکہ بے ترتیب ٹھوسوں کے نہیں؟",
 "In a crystalline solid all the bonds between particles are of the same strength because of the regular lattice, so they all break at one temperature, giving a sharp melting point. In an amorphous solid the particles are irregularly arranged with bonds of different strengths, so it softens gradually over a range of temperature."),
], LONGA=[
("6.1", "medium", "Compare crystalline and amorphous solids in detail with examples.", "قلمی اور بے ترتیب ٹھوسوں کا تفصیلی موازنہ مثالوں سمیت کیجیے۔",
 "Crystalline solids have their particles arranged in a regular, repeating three-dimensional pattern (long-range order). They have sharp melting points, definite geometric shapes, flat faces and sharp edges, and are usually anisotropic (properties differ with direction); examples are sodium chloride, quartz and diamond. Amorphous solids have their particles arranged irregularly (only short-range order). They have no definite shape, soften over a range of temperature instead of a sharp melting point, and are isotropic; examples are glass, plastic and rubber. Amorphous solids are sometimes regarded as super-cooled liquids."),
("6.3", "medium", "What is allotropy? Compare the structures and properties of diamond and graphite.", "ہمہ شکلی کیا ہے؟ ہیرے اور گریفائٹ کی ساخت اور خصوصیات کا موازنہ کیجیے۔",
 "Allotropy is the existence of an element in more than one structural form in the same physical state. Diamond and graphite are allotropes of carbon. In diamond each carbon is sp³ hybridized and bonded tetrahedrally to four others, forming a rigid 3-D network; this makes diamond extremely hard, non-conducting and the hardest natural substance. In graphite each carbon is sp² hybridized and bonded to three others in flat hexagonal layers held together by weak forces, with one delocalised electron per atom; this makes graphite soft, slippery (a lubricant) and a good conductor of electricity."),
], LONGB=[
("6.2", "medium", "Define crystal lattice and unit cell, and describe the main parameters that define a unit cell.", "قلمی جالی اور وحدانی خلیے کی تعریف کیجیے، اور وحدانی خلیے کو متعین کرنے والے بنیادی سرے (parameters) بیان کیجیے۔",
 "A crystal lattice is the orderly, repeating three-dimensional arrangement of particles in a crystal. The unit cell is the smallest repeating block that reproduces the whole lattice when stacked in three directions. A unit cell is defined by the lengths of its three edges (a, b, c) and the three angles between them (α, β, γ). Different combinations of these give the seven crystal systems (cubic, tetragonal, orthorhombic, etc.). The number and position of particles in the unit cell determine the properties of the crystalline solid."),
("6.4", "medium", "Explain the four main types of crystalline solids in terms of their constituent particles, bonding and properties.", "قلمی ٹھوسوں کی چار اہم اقسام کو ان کے ذرات، بندھن اور خصوصیات کے لحاظ سے بیان کیجیے۔",
 "Ionic solids (e.g. NaCl) are made of oppositely charged ions held by strong electrostatic forces; they are hard, brittle, high-melting and conduct only when molten or dissolved. Covalent (network) solids (e.g. diamond, SiO₂) are atoms joined by a continuous network of covalent bonds; they are very hard and high-melting. Molecular solids (e.g. ice, iodine) are molecules held by weak intermolecular forces; they are soft, low-melting and non-conducting. Metallic solids (e.g. copper) are metal cations in a 'sea' of delocalised electrons; they are malleable, ductile and good conductors of heat and electricity."),
])

# ───────────── Chapter 7: Chemical Equilibrium ─────────────
U[7] = dict(MCQ=[
("7.1", "easy", "A reaction in which products can reform the reactants under the same conditions is called:", "وہ تعامل جس میں پیدا شدہ اشیاء انہی حالات میں دوبارہ متعاملات بنا سکیں کہلاتا ہے:",
 ["a reversible reaction", "an irreversible reaction", "a combustion reaction", "a precipitation reaction"], ["ایک رجعت پذیر (reversible) تعامل", "ایک ناقابلِ رجعت تعامل", "احتراقی تعامل", "ترسیبی تعامل"], "Reversible: ⇌ in both directions."),
("7.1", "medium", "At chemical equilibrium, the rate of the forward reaction is:", "کیمیائی توازن پر، اگلے (forward) تعامل کی شرح ہوتی ہے:",
 ["equal to the rate of the reverse reaction", "greater than the reverse", "zero", "less than the reverse"], ["رجعتی (reverse) تعامل کی شرح کے برابر", "رجعتی سے زیادہ", "صفر", "رجعتی سے کم"], "Dynamic equilibrium: forward rate = reverse rate."),
("7.2", "medium", "For the reaction N₂ + 3H₂ ⇌ 2NH₃, the equilibrium constant Kc is:", "تعامل ⟨N₂ + 3H₂ ⇌ 2NH₃⟩ کے لیے توازنی مستقل ⟨Kc⟩ ہے:",
 ["[NH₃]² / ([N₂][H₂]³)", "[N₂][H₂]³ / [NH₃]²", "[NH₃] / ([N₂][H₂])", "[N₂][H₂] / [NH₃]"], ["⟨[NH₃]² / ([N₂][H₂]³)⟩", "⟨[N₂][H₂]³ / [NH₃]²⟩", "⟨[NH₃] / ([N₂][H₂])⟩", "⟨[N₂][H₂] / [NH₃]⟩"], "Products over reactants, each raised to its coefficient."),
("7.3", "medium", "Increasing the pressure on the equilibrium N₂ + 3H₂ ⇌ 2NH₃ shifts it towards:", "⟨N₂ + 3H₂ ⇌ 2NH₃⟩ توازن پر دباؤ بڑھانے سے یہ منتقل ہوتا ہے:",
 ["the product side", "the reactant side", "no change", "both sides equally"], ["پیداوار کی طرف", "متعاملات کی طرف", "کوئی تبدیلی نہیں", "دونوں طرف برابر"], "Higher pressure favours fewer moles (2 vs 4) → products."),
("7.3", "easy", "The principle that predicts how an equilibrium responds to a disturbance is:", "وہ اصول جو یہ پیشگوئی کرتا ہے کہ توازن کسی خلل پر کیسے ردِعمل دے گا:",
 ["Le Chatelier's principle", "Hess's law", "Avogadro's law", "Dalton's law"], ["لی شاٹیلیئر کا اصول", "ہیس کا قانون", "ایواگاڈرو کا قانون", "ڈالٹن کا قانون"], "Le Chatelier's principle."),
("7.2", "medium", "A very large value of Kc for a reaction means that at equilibrium:", "کسی تعامل کے لیے ⟨Kc⟩ کی بہت بڑی قیمت کا مطلب ہے کہ توازن پر:",
 ["products predominate", "reactants predominate", "no reaction occurs", "the reaction is reversible only"], ["پیداوار غالب ہے", "متعاملات غالب ہیں", "کوئی تعامل نہیں ہوتا", "تعامل صرف رجعت پذیر ہے"], "Large Kc → forward reaction nearly complete."),
], SHORT=[
("7.1", "easy", "What is a reversible reaction? Give one example.", "رجعت پذیر تعامل کیا ہے؟ ایک مثال دیجیے۔",
 "A reversible reaction is one that can proceed in both the forward and the backward direction under the same conditions, shown by ⇌. Example: N₂ + 3H₂ ⇌ 2NH₃, or the dissociation of PCl₅ into PCl₃ and Cl₂."),
("7.1", "medium", "What is meant by dynamic equilibrium?", "متحرک (dynamic) توازن سے کیا مراد ہے؟",
 "Dynamic equilibrium is the state of a reversible reaction in which the forward and reverse reactions occur at equal rates, so the concentrations of reactants and products stay constant although both reactions are still going on."),
("7.2", "medium", "Write the equilibrium-constant (Kc) expression for the reaction 2SO₂ + O₂ ⇌ 2SO₃.", "تعامل ⟨2SO₂ + O₂ ⇌ 2SO₃⟩ کے لیے توازنی مستقل (⟨Kc⟩) کا اظہار لکھیے۔",
 "Kc = [SO₃]² / ([SO₂]² [O₂]), with each concentration raised to the power of its coefficient in the balanced equation."),
("7.3", "medium", "State Le Chatelier's principle.", "لی شاٹیلیئر کا اصول بیان کیجیے۔",
 "If a system at equilibrium is disturbed by a change in concentration, pressure or temperature, the equilibrium shifts in the direction that tends to oppose (reduce) that change and restore equilibrium."),
("7.3", "medium", "How does an increase in temperature affect an exothermic reaction at equilibrium?", "درجہ حرارت میں اضافہ کسی خارج حرارت (exothermic) توازنی تعامل کو کیسے متاثر کرتا ہے؟",
 "For an exothermic forward reaction, raising the temperature shifts the equilibrium in the backward (endothermic) direction, decreasing the yield of products and lowering the value of Kc, because the system opposes the added heat."),
], LONGA=[
("7.2", "medium", "State the law of mass action and derive the expression for the equilibrium constant Kc of a general reaction.", "کمیتِ عمل (law of mass action) کا قانون بیان کیجیے اور ایک عمومی تعامل کے لیے توازنی مستقل ⟨Kc⟩ کا اظہار اخذ کیجیے۔",
 "The law of mass action states that the rate of a reaction is proportional to the product of the molar concentrations of the reactants, each raised to the power of its coefficient. For a general reaction aA + bB ⇌ cC + dD, the forward rate = kf[A]ᵃ[B]ᵇ and the reverse rate = kr[C]ᶜ[D]ᵈ. At equilibrium the two rates are equal, so kf[A]ᵃ[B]ᵇ = kr[C]ᶜ[D]ᵈ. Rearranging, Kc = kf/kr = [C]ᶜ[D]ᵈ / ([A]ᵃ[B]ᵇ). This ratio, the equilibrium constant, is fixed at a given temperature."),
("7.3", "medium", "State Le Chatelier's principle and apply it to the synthesis of ammonia (N₂ + 3H₂ ⇌ 2NH₃, forward reaction exothermic).", "لی شاٹیلیئر کا اصول بیان کیجیے اور اسے امونیا کی تیاری (⟨N₂ + 3H₂ ⇌ 2NH₃⟩، اگلا تعامل خارج حرارت) پر لاگو کیجیے۔",
 "Le Chatelier's principle: a system at equilibrium opposes any change imposed on it. For the Haber process N₂ + 3H₂ ⇌ 2NH₃ (ΔH negative): (1) Increasing pressure shifts the equilibrium to the side with fewer gas moles (2 mol of NH₃ vs 4 mol of reactants), so high pressure increases the yield of ammonia. (2) Lowering temperature favours the exothermic forward reaction and raises the yield, but makes the reaction slow, so a moderate temperature with a catalyst is used. (3) Removing ammonia as it forms shifts the equilibrium forward. These are the conditions chosen industrially in the Haber process."),
], LONGB=[
("7.2", "medium", "For the reaction H₂ + I₂ ⇌ 2HI, the equilibrium concentrations are [H₂] = 0.2, [I₂] = 0.2 and [HI] = 0.8 mol dm⁻³. Calculate Kc.", "تعامل ⟨H₂ + I₂ ⇌ 2HI⟩ کے لیے توازنی ارتکاز ⟨[H₂] = 0.2، [I₂] = 0.2⟩ اور ⟨[HI] = 0.8 mol dm⁻³⟩ ہیں۔ ⟨Kc⟩ معلوم کیجیے۔",
 "Kc = [HI]² / ([H₂][I₂]) = (0.8)² / (0.2 × 0.2) = 0.64 / 0.04 = 16. As Kc has no net change in moles, it is dimensionless."),
("7.1", "medium", "Explain the characteristics of a system in dynamic chemical equilibrium.", "متحرک کیمیائی توازن میں موجود نظام کی خصوصیات بیان کیجیے۔",
 "A dynamic equilibrium can only be reached in a closed system for a reversible reaction. Its characteristics are: the forward and reverse reactions continue but at equal rates, so the reaction appears to have stopped; the concentrations of all reactants and products remain constant; the equilibrium can be approached from either direction; and it is disturbed only by changing conditions (concentration, pressure or temperature), after which it re-establishes itself in line with Le Chatelier's principle. The equilibrium constant stays fixed at a given temperature."),
])

# ───────────── Chapter 8: Acids, Bases and Salts ─────────────
U[8] = dict(MCQ=[
("8.1", "easy", "According to the Brønsted–Lowry concept, an acid is a substance that:", "برونسٹڈ-لوری تصور کے مطابق تیزاب وہ مادہ ہے جو:",
 ["donates a proton", "accepts a proton", "donates an electron pair", "accepts a hydroxide ion"], ["پروٹون دیتا ہے", "پروٹون قبول کرتا ہے", "الیکٹرون جوڑا دیتا ہے", "ہائیڈرآکسائیڈ آئن قبول کرتا ہے"], "Brønsted acid = proton donor."),
("8.1", "medium", "According to Lewis, a base is a substance that:", "لیوس کے مطابق اساس وہ مادہ ہے جو:",
 ["donates an electron pair", "accepts an electron pair", "donates a proton", "releases OH⁻ only"], ["الیکٹرون جوڑا دیتا ہے", "الیکٹرون جوڑا قبول کرتا ہے", "پروٹون دیتا ہے", "صرف ⟨OH⁻⟩ خارج کرتا ہے"], "Lewis base = electron-pair donor."),
("8.2", "easy", "The pH of a neutral solution at 25 °C is:", "⟨25 °C⟩ پر متعادل محلول کی ⟨pH⟩ ہے:",
 ["7", "0", "14", "1"], ["⟨7⟩", "⟨0⟩", "⟨14⟩", "⟨1⟩"], "Neutral: [H⁺] = 10⁻⁷, pH = 7."),
("8.2", "medium", "A solution with [H⁺] = 1 × 10⁻³ mol dm⁻³ has a pH of:", "جس محلول میں ⟨[H⁺] = 1 × 10⁻³ mol dm⁻³⟩ ہو اس کی ⟨pH⟩ ہے:",
 ["3", "11", "7", "10⁻³"], ["⟨3⟩", "⟨11⟩", "⟨7⟩", "⟨10⁻³⟩"], "pH = −log(10⁻³) = 3."),
("8.3", "medium", "The ionic product of water Kw at 25 °C is:", "⟨25 °C⟩ پر پانی کا آئنی حاصل ضرب ⟨Kw⟩ ہے:",
 ["1 × 10⁻¹⁴", "1 × 10⁻⁷", "1 × 10⁷", "1 × 10⁻¹"], ["⟨1 × 10⁻¹⁴⟩", "⟨1 × 10⁻⁷⟩", "⟨1 × 10⁷⟩", "⟨1 × 10⁻¹⟩"], "Kw = [H⁺][OH⁻] = 10⁻¹⁴."),
("8.4", "medium", "A solution that resists a change in pH on adding a small amount of acid or base is a:", "وہ محلول جو تھوڑا تیزاب یا اساس ملانے پر ⟨pH⟩ کی تبدیلی کی مزاحمت کرے کہلاتا ہے:",
 ["buffer solution", "neutral solution", "saturated solution", "standard solution"], ["بفر محلول", "متعادل محلول", "سیر شدہ محلول", "معیاری محلول"], "A buffer resists pH change."),
], SHORT=[
("8.1", "easy", "Define an acid and a base according to the Brønsted–Lowry concept.", "برونسٹڈ-لوری تصور کے مطابق تیزاب اور اساس کی تعریف کیجیے۔",
 "According to Brønsted and Lowry, an acid is a proton (H⁺) donor and a base is a proton acceptor. For example, in HCl + H₂O → H₃O⁺ + Cl⁻, HCl is the acid (donates H⁺) and water is the base (accepts H⁺)."),
("8.2", "easy", "Define pH and pOH.", "⟨pH⟩ اور ⟨pOH⟩ کی تعریف کیجیے۔",
 "pH is the negative logarithm of the hydrogen-ion concentration, pH = −log[H⁺]. pOH is the negative logarithm of the hydroxide-ion concentration, pOH = −log[OH⁻]. At 25 °C, pH + pOH = 14."),
("8.3", "medium", "What is the ionic product of water? Write its expression.", "پانی کا آئنی حاصل ضرب کیا ہے؟ اس کا اظہار لکھیے۔",
 "Water slightly ionises: H₂O ⇌ H⁺ + OH⁻. The ionic product Kw = [H⁺][OH⁻], which equals 1 × 10⁻¹⁴ mol² dm⁻⁶ at 25 °C. It stays constant at a given temperature."),
("8.4", "medium", "What is a buffer solution? Give one example.", "بفر محلول کیا ہے؟ ایک مثال دیجیے۔",
 "A buffer solution resists a change in its pH when a small amount of acid or base is added, or when it is diluted. It is usually a mixture of a weak acid and its salt (e.g. CH₃COOH + CH₃COONa) or a weak base and its salt (e.g. NH₃ + NH₄Cl)."),
("8.5", "medium", "What is meant by hydrolysis of a salt?", "نمک کی آبی تحلیل (hydrolysis) سے کیا مراد ہے؟",
 "Salt hydrolysis is the reaction of the ions of a dissolved salt with water to give an acidic or basic solution. A salt of a strong base and weak acid (e.g. CH₃COONa) gives a basic solution; a salt of a strong acid and weak base (e.g. NH₄Cl) gives an acidic solution."),
], LONGA=[
("8.1", "medium", "Compare the Arrhenius, Brønsted–Lowry and Lewis concepts of acids and bases with examples.", "تیزاب اور اساس کے ارہینیس، برونسٹڈ-لوری اور لیوس تصورات کا موازنہ مثالوں سمیت کیجیے۔",
 "Arrhenius: an acid gives H⁺ ions and a base gives OH⁻ ions in water (HCl is an acid, NaOH a base); this is limited to aqueous solutions. Brønsted–Lowry: an acid is a proton donor and a base a proton acceptor (HCl donates H⁺, NH₃ accepts it); this works in non-aqueous systems too and introduces conjugate acid–base pairs. Lewis: an acid is an electron-pair acceptor and a base an electron-pair donor (BF₃ is a Lewis acid, NH₃ a Lewis base); this is the most general and covers reactions with no proton transfer."),
("8.2", "medium", "Define pH and explain the pH scale, showing how it distinguishes acidic, neutral and basic solutions.", "⟨pH⟩ کی تعریف کیجیے اور ⟨pH⟩ پیمانے کی وضاحت کیجیے کہ یہ تیزابی، متعادل اور اساسی محلولوں میں کیسے فرق کرتا ہے۔",
 "pH is defined as pH = −log[H⁺], a convenient way to express hydrogen-ion concentration. The pH scale usually runs from 0 to 14 at 25 °C. Since Kw = [H⁺][OH⁻] = 10⁻¹⁴, a neutral solution has [H⁺] = 10⁻⁷ and pH = 7. If [H⁺] > 10⁻⁷ the solution is acidic and pH < 7; if [H⁺] < 10⁻⁷ it is basic and pH > 7. Each unit change in pH means a tenfold change in [H⁺]; for example a solution of pH 3 is ten times more acidic than one of pH 4."),
], LONGB=[
("8.2", "medium", "Calculate the pH and pOH of a 0.01 mol dm⁻³ solution of HCl (fully ionised).", "⟨0.01 mol dm⁻³⟩ ⟨HCl⟩ (مکمل آئنیت) کے محلول کی ⟨pH⟩ اور ⟨pOH⟩ معلوم کیجیے۔",
 "HCl is a strong acid and fully ionises, so [H⁺] = 0.01 = 1 × 10⁻² mol dm⁻³. pH = −log(10⁻²) = 2. Since pH + pOH = 14, pOH = 14 − 2 = 12."),
("8.4", "medium", "What is a buffer solution and how does an acidic buffer (e.g. CH₃COOH / CH₃COONa) resist a change in pH?", "بفر محلول کیا ہے اور تیزابی بفر (مثلاً ⟨CH₃COOH / CH₃COONa⟩) ⟨pH⟩ کی تبدیلی کی مزاحمت کیسے کرتا ہے؟",
 "A buffer resists pH change on adding small amounts of acid or base. An acetic acid / sodium acetate buffer contains plenty of undissociated CH₃COOH and acetate ions CH₃COO⁻. If H⁺ is added, the acetate ions combine with it to form CH₃COOH, removing the added H⁺. If OH⁻ is added, the acetic acid neutralises it to form water and acetate ions. In both cases the ratio of acid to salt changes only slightly, so the pH stays almost constant. Buffers are important in blood and in many industrial processes."),
])

# ───────────── Chapter 9: Chemical Kinetics ─────────────
U[9] = dict(MCQ=[
("9.1", "easy", "The branch of chemistry that studies the rate of reactions is called:", "کیمیا کی وہ شاخ جو تعاملات کی شرح کا مطالعہ کرتی ہے کہلاتی ہے:",
 ["chemical kinetics", "thermochemistry", "electrochemistry", "stoichiometry"], ["کیمیائی حرکیات (kinetics)", "حرارتی کیمیا", "برقی کیمیا", "اسٹوائیکیومیٹری"], "Kinetics = study of reaction rates."),
("9.2", "easy", "The rate of most reactions increases when the temperature is:", "اکثر تعاملات کی شرح بڑھتی ہے جب درجہ حرارت:",
 ["increased", "decreased", "kept constant", "made zero"], ["بڑھایا جائے", "گھٹایا جائے", "مستقل رکھا جائے", "صفر کر دیا جائے"], "Higher T → more energetic, frequent collisions."),
("9.4", "medium", "A substance that speeds up a reaction without being used up is a:", "وہ مادہ جو تعامل کو تیز کرے مگر خود ختم نہ ہو کہلاتا ہے:",
 ["catalyst", "reactant", "product", "inhibitor"], ["محرک (catalyst)", "متعامل", "پیداوار", "روکنے والا (inhibitor)"], "Catalyst lowers activation energy, is not consumed."),
("9.4", "medium", "A catalyst increases the rate of a reaction by:", "محرک تعامل کی شرح بڑھاتا ہے:",
 ["lowering the activation energy", "raising the activation energy", "increasing ΔH", "removing the products"], ["فعال توانائی (activation energy) کم کر کے", "فعال توانائی بڑھا کر", "⟨ΔH⟩ بڑھا کر", "پیداوار ہٹا کر"], "It provides a path of lower activation energy."),
("9.2", "medium", "Increasing the concentration of a reactant generally increases the reaction rate because it increases the:", "متعامل کا ارتکاز بڑھانے سے عموماً تعاملی شرح بڑھتی ہے کیونکہ اس سے بڑھتی ہے:",
 ["frequency of collisions", "activation energy", "temperature", "catalyst amount"], ["تصادم کی تعدد", "فعال توانائی", "درجہ حرارت", "محرک کی مقدار"], "More particles per volume → more collisions."),
("9.3", "medium", "The sum of the powers of the concentration terms in the rate law is called the:", "شرحی قانون میں ارتکاز کی اصطلاحات کی قوتوں کا مجموعہ کہلاتا ہے:",
 ["order of reaction", "molecularity", "rate constant", "activation energy"], ["تعامل کا درجہ (order)", "سالماتیت (molecularity)", "شرحی مستقل", "فعال توانائی"], "Overall order = sum of exponents."),
], SHORT=[
("9.1", "easy", "Define the rate of a reaction.", "تعامل کی شرح کی تعریف کیجیے۔",
 "The rate of a reaction is the change in concentration of a reactant or product per unit time. Its units are usually mol dm⁻³ s⁻¹."),
("9.2", "medium", "State any three factors that affect the rate of a chemical reaction.", "کیمیائی تعامل کی شرح کو متاثر کرنے والے کوئی سے تین عوامل بیان کیجیے۔",
 "The rate is affected by: (1) the concentration (or pressure for gases) of the reactants — higher concentration gives more collisions; (2) temperature — higher temperature gives faster, more energetic collisions; (3) a catalyst; also the surface area of a solid reactant and the nature of the reactants."),
("9.4", "medium", "What is a catalyst? How does it work?", "محرک کیا ہے؟ یہ کیسے کام کرتا ہے؟",
 "A catalyst is a substance that changes (usually increases) the rate of a reaction without being consumed in it. It works by providing an alternative reaction pathway with a lower activation energy, so more colliding molecules have enough energy to react."),
("9.3", "medium", "Define the order of a reaction with an example.", "تعامل کے درجے (order) کی تعریف ایک مثال سے کیجیے۔",
 "The order of a reaction is the sum of the powers to which the reactant concentrations are raised in the experimentally determined rate law. For rate = k[A][B], the order with respect to A is 1 and to B is 1, so the overall order is 2 (second order)."),
("9.2", "medium", "What is activation energy?", "فعال توانائی (activation energy) کیا ہے؟",
 "Activation energy is the minimum energy that colliding reactant molecules must have for a reaction to occur. Only collisions with energy equal to or greater than the activation energy, and with the correct orientation, lead to products."),
], LONGA=[
("9.2", "medium", "Explain, using collision theory, how concentration, temperature and a catalyst affect the rate of a reaction.", "تصادمی نظریے (collision theory) کی مدد سے وضاحت کیجیے کہ ارتکاز، درجہ حرارت اور محرک تعامل کی شرح کو کیسے متاثر کرتے ہیں۔",
 "Collision theory says a reaction occurs only when molecules collide with energy ≥ the activation energy and with the right orientation. Increasing concentration (or pressure) packs more molecules into the same space, so they collide more often, raising the rate. Increasing temperature makes molecules move faster, so collisions are more frequent and, more importantly, a larger fraction have energy above the activation energy — so the rate rises sharply. A catalyst provides an alternative path with a lower activation energy, so a greater fraction of collisions are successful, again raising the rate without being used up."),
("9.4", "medium", "What is a catalyst? Describe its characteristics and classify catalysis with examples.", "محرک کیا ہے؟ اس کی خصوصیات بیان کیجیے اور محرکیت (catalysis) کی اقسام مثالوں سمیت درجہ بندی کیجیے۔",
 "A catalyst changes the rate of a reaction without being permanently consumed. Characteristics: it is needed only in small amounts, is unchanged chemically at the end, does not start a reaction that is otherwise impossible, and does not change the position of equilibrium (only how fast it is reached) by lowering the activation energy for both directions. Catalysis is of two types: homogeneous, where the catalyst is in the same phase as the reactants (e.g. acid catalysis of ester hydrolysis); and heterogeneous, where it is in a different phase (e.g. solid iron in the Haber process, or platinum in a car's catalytic converter)."),
], LONGB=[
("9.3", "medium", "Explain what is meant by order of reaction and rate law, and distinguish order from molecularity.", "تعامل کے درجے اور شرحی قانون (rate law) سے کیا مراد ہے، وضاحت کیجیے، اور درجے کو سالماتیت سے ممتاز کیجیے۔",
 "The rate law (rate equation) expresses the reaction rate in terms of reactant concentrations, e.g. rate = k[A]ᵐ[B]ⁿ; it is found by experiment. The order of reaction is the sum of the exponents (m + n). Molecularity is the number of reactant particles that come together in a single elementary step; it is a theoretical whole number. Order is experimental and can be zero, fractional or whole and refers to the overall reaction, whereas molecularity applies to a single step and is always a small whole number. For a simple one-step reaction they may be equal, but for a multi-step reaction they usually differ."),
("9.2", "medium", "Draw (describe) and explain an energy profile diagram for an exothermic reaction, marking the activation energy and the effect of a catalyst.", "خارج حرارت تعامل کے لیے توانائی خاکہ (energy profile) بیان و وضاحت کیجیے، فعال توانائی اور محرک کے اثر کو ظاہر کیجیے۔",
 "An energy profile plots energy against the progress of the reaction. For an exothermic reaction the reactants start at a higher energy than the products, so energy is released (ΔH is negative). Between them is an energy 'hill' whose top is the transition state; the height from the reactants to the top is the activation energy Ea. Only molecules with at least Ea can cross the barrier. A catalyst lowers the top of the hill (a smaller Ea) by providing an alternative path, so more molecules can react and the rate increases; the energies of the reactants and products, and hence ΔH, are unchanged."),
])

# ───────────── Chapter 10: Solutions and Colloids ─────────────
U[10] = dict(MCQ=[
("10.1", "easy", "A solution in which no more solute can dissolve at a given temperature is said to be:", "وہ محلول جس میں دیے گئے درجہ حرارت پر مزید محلول شدہ شے حل نہ ہو کہلاتا ہے:",
 ["saturated", "unsaturated", "dilute", "supersaturated"], ["سیر شدہ (saturated)", "غیر سیر شدہ", "رقیق", "فوق سیر شدہ"], "Saturated: solvent holds the maximum solute."),
("10.1", "medium", "The number of moles of solute dissolved per dm³ of solution is called:", "محلول کے فی ⟨dm³⟩ میں حل شدہ شے کے مولوں کی تعداد کہلاتی ہے:",
 ["molarity", "molality", "mole fraction", "normality"], ["مولیرٹی (molarity)", "مولالٹی", "مول کسر", "نارملٹی"], "Molarity = moles of solute per dm³ of solution."),
("10.3", "medium", "The lowering of vapour pressure, elevation of boiling point and depression of freezing point are examples of:", "بخاری دباؤ میں کمی، نقطہ جوش میں اضافہ اور نقطہ انجماد میں کمی مثالیں ہیں:",
 ["colligative properties", "physical changes only", "chemical properties", "catalytic effects"], ["اجتماعی خواص (colligative properties) کی", "صرف طبیعی تبدیلیوں کی", "کیمیائی خصوصیات کی", "محرک اثرات کی"], "They depend on the number of solute particles."),
("10.4", "medium", "The scattering of a beam of light by the particles of a colloid is called:", "کولائیڈ کے ذرات کے ذریعے روشنی کی شعاع کا بکھرنا کہلاتا ہے:",
 ["Tyndall effect", "Brownian motion", "diffusion", "osmosis"], ["ٹنڈل اثر (Tyndall effect)", "براؤنی حرکت", "انتشار", "اسموسس"], "Tyndall effect scatters light in colloids."),
("10.1", "easy", "In a solution of salt in water, the solute is:", "پانی میں نمک کے محلول میں محلول شدہ شے (solute) ہے:",
 ["salt", "water", "both", "neither"], ["نمک", "پانی", "دونوں", "کوئی نہیں"], "The dissolved substance (salt) is the solute."),
("10.3", "medium", "Colligative properties of a solution depend on the:", "محلول کے اجتماعی خواص منحصر ہیں:",
 ["number of solute particles", "nature of the solute", "colour of the solute", "size of the container"], ["محلول شدہ ذرات کی تعداد پر", "محلول شدہ شے کی نوعیت پر", "محلول شدہ شے کے رنگ پر", "برتن کی جسامت پر"], "They depend on particle number, not nature."),
], SHORT=[
("10.1", "easy", "Define solution, solute and solvent.", "محلول، محلول شدہ شے (solute) اور محلل (solvent) کی تعریف کیجیے۔",
 "A solution is a homogeneous mixture of two or more substances. The solute is the substance that dissolves (usually the smaller amount), and the solvent is the substance in which it dissolves (usually the larger amount). For example, in salt water, salt is the solute and water is the solvent."),
("10.1", "medium", "Define molarity and molality.", "مولیرٹی اور مولالٹی کی تعریف کیجیے۔",
 "Molarity is the number of moles of solute dissolved per cubic decimetre (litre) of solution (mol dm⁻³). Molality is the number of moles of solute dissolved per kilogram of solvent (mol kg⁻¹); unlike molarity it does not change with temperature."),
("10.3", "medium", "What are colligative properties? Name any two.", "اجتماعی خواص کیا ہیں؟ کوئی سے دو کے نام لکھیے۔",
 "Colligative properties are properties of a solution that depend only on the number of solute particles present and not on their nature. Examples: lowering of vapour pressure, elevation of boiling point, depression of freezing point, and osmotic pressure."),
("10.4", "medium", "Differentiate between a true solution and a colloid.", "حقیقی محلول اور کولائیڈ میں فرق کیجیے۔",
 "In a true solution the solute particles are smaller than 1 nm, invisible, do not scatter light and pass through filter paper (e.g. salt water). In a colloid the particles are 1–1000 nm, scatter light (Tyndall effect), show Brownian motion and do not settle (e.g. milk, fog)."),
("10.1", "medium", "Calculate the molarity of a solution containing 4 g of NaOH (M = 40) in 500 cm³ of solution.", "⟨500 cm³⟩ محلول میں ⟨4 g⟩ ⟨NaOH⟩ (⟨M = 40⟩) کے محلول کی مولیرٹی معلوم کیجیے۔",
 "moles of NaOH = 4 ÷ 40 = 0.1 mol. Volume = 500 cm³ = 0.5 dm³. Molarity = 0.1 ÷ 0.5 = 0.2 mol dm⁻³."),
], LONGA=[
("10.1", "medium", "Define the main units for expressing the concentration of a solution (molarity, molality, mole fraction, percentage).", "محلول کے ارتکاز کو ظاہر کرنے کی اہم اکائیاں (مولیرٹی، مولالٹی، مول کسر، فیصد) بیان کیجیے۔",
 "Concentration can be expressed in several ways. Molarity = moles of solute per dm³ of solution (mol dm⁻³). Molality = moles of solute per kg of solvent (mol kg⁻¹), independent of temperature. Mole fraction = moles of a component ÷ total moles of all components (the fractions add to 1). Percentage composition can be by mass (mass of solute ÷ mass of solution × 100) or by volume. Each is useful in different situations; molarity is common in the laboratory, while molality and mole fraction are used where temperature changes matter."),
("10.4", "medium", "What is a colloid? Describe its characteristic properties (Tyndall effect and Brownian motion).", "کولائیڈ کیا ہے؟ اس کی خصوصی خصوصیات (ٹنڈل اثر اور براؤنی حرکت) بیان کیجیے۔",
 "A colloid is a mixture in which particles of 1–1000 nm (the dispersed phase) are spread through another medium (the dispersion medium), e.g. milk, fog, jelly. Its characteristic properties: the Tyndall effect — the colloidal particles are large enough to scatter a beam of light, making its path visible; and Brownian motion — the particles are seen under a microscope to move in constant, random, zig-zag paths because of uneven bombardment by the molecules of the medium. These particles do not settle under gravity and pass through filter paper but not through a membrane."),
], LONGB=[
("10.3", "medium", "Explain, with reasons, why a solution has a higher boiling point and a lower freezing point than the pure solvent.", "وجوہات سمیت بیان کیجیے کہ محلول کا نقطہ جوش خالص محلل سے زیادہ اور نقطہ انجماد کم کیوں ہوتا ہے۔",
 "Adding a non-volatile solute lowers the vapour pressure of the solvent, because solute particles occupy part of the surface and fewer solvent molecules escape. Since a liquid boils when its vapour pressure equals the external pressure, a solution must be heated to a higher temperature to reach that pressure — so its boiling point is raised (elevation of boiling point). For freezing, the lowered vapour pressure means the solution must be cooled further before the solid and liquid have equal vapour pressure — so its freezing point is lowered (depression of freezing point). Both effects are colligative, depending only on the number of solute particles (e.g. antifreeze in car radiators and salt on icy roads)."),
("10.1", "medium", "How is 250 cm³ of a 0.1 mol dm⁻³ solution of sodium carbonate (M = 106) prepared? Find the mass needed.", "⟨0.1 mol dm⁻³⟩ سوڈیم کاربونیٹ (⟨M = 106⟩) کا ⟨250 cm³⟩ محلول کیسے تیار کیا جائے؟ درکار کمیت معلوم کیجیے۔",
 "Moles required = molarity × volume (in dm³) = 0.1 × 0.250 = 0.025 mol. Mass = moles × M = 0.025 × 106 = 2.65 g. To prepare it, weigh 2.65 g of sodium carbonate, dissolve it in a little distilled water in a beaker, transfer to a 250 cm³ volumetric flask, rinse the beaker into the flask and make up to the 250 cm³ mark with distilled water, mixing well."),
])

# ───────────── Chapter 11: Thermochemistry ─────────────
U[11] = dict(MCQ=[
("11.2", "easy", "A reaction that releases heat to the surroundings is called:", "وہ تعامل جو گرد و پیش میں حرارت خارج کرے کہلاتا ہے:",
 ["exothermic", "endothermic", "reversible", "catalytic"], ["خارج حرارت (exothermic)", "جاذب حرارت (endothermic)", "رجعت پذیر", "محرکی"], "Exothermic: ΔH negative, releases heat."),
("11.2", "medium", "For an endothermic reaction, the sign of the enthalpy change ΔH is:", "جاذب حرارت تعامل کے لیے اینتھالپی تبدیلی ⟨ΔH⟩ کا نشان ہے:",
 ["positive", "negative", "zero", "always one"], ["مثبت", "منفی", "صفر", "ہمیشہ ایک"], "Endothermic absorbs heat, ΔH > 0."),
("11.1", "medium", "A property whose value depends only on the state of the system, not on the path, is called a:", "وہ خاصیت جس کی قیمت صرف نظام کی حالت پر منحصر ہو، راستے پر نہیں، کہلاتی ہے:",
 ["state function", "path function", "rate constant", "extensive error"], ["حالتی تفاعل (state function)", "راہی تفاعل", "شرحی مستقل", "وسیع خطا"], "Enthalpy, internal energy are state functions."),
("11.3", "medium", "The law which states that the total enthalpy change of a reaction is the same whatever the route is:", "وہ قانون جو کہتا ہے کہ تعامل کی کل اینتھالپی تبدیلی راستے سے قطع نظر یکساں رہتی ہے:",
 ["Hess's law", "Le Chatelier's principle", "Boyle's law", "Dalton's law"], ["ہیس کا قانون", "لی شاٹیلیئر کا اصول", "بوائل کا قانون", "ڈالٹن کا قانون"], "Hess's law of constant heat summation."),
("11.2", "easy", "The heat change at constant pressure is measured as the change in:", "مستقل دباؤ پر حرارتی تبدیلی ناپی جاتی ہے بطور تبدیلی:",
 ["enthalpy", "entropy", "volume", "pressure"], ["اینتھالپی", "اینٹروپی", "حجم", "دباؤ"], "ΔH = heat change at constant pressure."),
("11.1", "medium", "The part of the universe under study in thermochemistry is called the:", "حرارتی کیمیا میں زیرِ مطالعہ کائنات کا حصہ کہلاتا ہے:",
 ["system", "surroundings", "boundary", "state"], ["نظام (system)", "گرد و پیش", "سرحد", "حالت"], "System = part under study; rest = surroundings."),
], SHORT=[
("11.1", "easy", "Define system, surroundings and state function.", "نظام، گرد و پیش اور حالتی تفاعل کی تعریف کیجیے۔",
 "The system is the part of the universe chosen for study (e.g. the reacting chemicals). The surroundings are everything outside the system. A state function is a property (like enthalpy, internal energy or temperature) whose value depends only on the present state of the system, not on how that state was reached."),
("11.2", "easy", "Differentiate between exothermic and endothermic reactions.", "خارج حرارت اور جاذب حرارت تعاملات میں فرق کیجیے۔",
 "An exothermic reaction releases heat to the surroundings, so the products have lower enthalpy than the reactants and ΔH is negative (e.g. combustion). An endothermic reaction absorbs heat from the surroundings, so the products have higher enthalpy and ΔH is positive (e.g. decomposition of limestone)."),
("11.2", "medium", "Define enthalpy of reaction and enthalpy of formation.", "تعامل کی اینتھالپی اور تشکیل کی اینتھالپی کی تعریف کیجیے۔",
 "Enthalpy of reaction (ΔH) is the heat change when a reaction occurs at constant pressure. Standard enthalpy of formation is the enthalpy change when one mole of a compound is formed from its elements in their standard states under standard conditions."),
("11.3", "medium", "State Hess's law.", "ہیس کا قانون بیان کیجیے۔",
 "Hess's law states that the total enthalpy change of a reaction is the same whether it takes place in one step or in several steps, provided the initial and final conditions are the same. It follows from enthalpy being a state function."),
("11.2", "medium", "What is meant by the standard enthalpy of combustion?", "معیاری اینتھالپیِ احتراق (standard enthalpy of combustion) سے کیا مراد ہے؟",
 "It is the enthalpy change when one mole of a substance is completely burnt in excess oxygen under standard conditions (298 K, 1 atm). It is always negative because combustion is exothermic."),
], LONGA=[
("11.2", "medium", "Explain exothermic and endothermic reactions with the help of enthalpy (energy) diagrams.", "اینتھالپی (توانائی) خاکوں کی مدد سے خارج حرارت اور جاذب حرارت تعاملات کی وضاحت کیجیے۔",
 "In an exothermic reaction heat flows from the system to the surroundings. On an enthalpy diagram the reactants are at a higher enthalpy level than the products, so ΔH = H(products) − H(reactants) is negative; the released energy appears as heat and the surroundings warm up (e.g. burning of fuels, neutralisation). In an endothermic reaction heat flows from the surroundings into the system. The reactants are at a lower enthalpy level than the products, so ΔH is positive; the system absorbs heat and the surroundings cool (e.g. thermal decomposition of CaCO₃, dissolving of ammonium nitrate)."),
("11.3", "medium", "State Hess's law and explain how it is used to calculate an enthalpy change that cannot be measured directly.", "ہیس کا قانون بیان کیجیے اور وضاحت کیجیے کہ اسے کسی ایسی اینتھالپی تبدیلی کے حساب کے لیے کیسے استعمال کیا جاتا ہے جو براہِ راست نہ ناپی جا سکے۔",
 "Hess's law states that the enthalpy change of a reaction is independent of the route taken, depending only on the initial and final states, because enthalpy is a state function. This lets us find a ΔH that is hard to measure directly (such as the enthalpy of formation of CO) by adding the known ΔH values of a series of reactions that together give the required overall reaction. We arrange the known equations (reversing and multiplying as needed, with the same changes to their ΔH values) so that they add up to the target equation; the sum of their enthalpy changes equals the required ΔH. This is often set out in an energy cycle (Hess's cycle)."),
], LONGB=[
("11.3", "medium", "Given C + O₂ → CO₂ (ΔH = −394 kJ) and CO + ½O₂ → CO₂ (ΔH = −283 kJ), use Hess's law to find ΔH for C + ½O₂ → CO.", "دیے گئے ⟨C + O₂ → CO₂ (ΔH = −394 kJ)⟩ اور ⟨CO + ½O₂ → CO₂ (ΔH = −283 kJ)⟩ سے ہیس کے قانون کی مدد سے ⟨C + ½O₂ → CO⟩ کے لیے ⟨ΔH⟩ معلوم کیجیے۔",
 "Target: C + ½O₂ → CO. Take equation (1) C + O₂ → CO₂ (ΔH₁ = −394) and reverse equation (2) to CO₂ → CO + ½O₂ (ΔH = +283). Adding: C + O₂ + CO₂ → CO₂ + CO + ½O₂, i.e. C + ½O₂ → CO. So ΔH = ΔH₁ + (−ΔH₂) = −394 + 283 = −111 kJ."),
("11.2", "medium", "Define enthalpy and explain, with one example each, the terms enthalpy of neutralisation and enthalpy of solution.", "اینتھالپی کی تعریف کیجیے اور ایک ایک مثال سے اینتھالپیِ تعدیل (neutralisation) اور اینتھالپیِ محلول (solution) کی وضاحت کیجیے۔",
 "Enthalpy (H) is the total heat content of a system at constant pressure; the measurable quantity is the enthalpy change ΔH of a process. Enthalpy of neutralisation is the heat released when one mole of water is formed by the reaction of an acid with a base in dilute solution; for a strong acid and strong base it is about −57 kJ mol⁻¹ (e.g. HCl + NaOH → NaCl + H₂O). Enthalpy of solution is the heat change when one mole of a substance dissolves in a large amount of solvent; it may be exothermic (e.g. dissolving NaOH, which warms the water) or endothermic (e.g. dissolving ammonium nitrate, which cools it)."),
])

# ───────────── Chapter 12: Electrochemistry ─────────────
U[12] = dict(MCQ=[
("12.1", "easy", "Oxidation is defined as the:", "تکسید (oxidation) کی تعریف ہے:",
 ["loss of electrons", "gain of electrons", "gain of protons", "loss of neutrons"], ["الیکٹرونوں کا اخراج", "الیکٹرونوں کا حصول", "پروٹونوں کا حصول", "نیوٹرونوں کا اخراج"], "Oxidation = loss of electrons (OIL RIG)."),
("12.1", "easy", "In a redox reaction, the species that gains electrons is:", "تکسید-تحویل تعامل میں وہ نوع جو الیکٹرون حاصل کرے:",
 ["reduced", "oxidised", "a catalyst", "the solvent"], ["تحویل پاتی ہے", "تکسید پاتی ہے", "محرک ہے", "محلل ہے"], "Gain of electrons = reduction."),
("12.2", "medium", "The decomposition of a compound by passing electricity through it is called:", "کسی مرکب میں بجلی گزار کر اس کی تجزیہ کرنا کہلاتا ہے:",
 ["electrolysis", "oxidation", "neutralisation", "hydrolysis"], ["برق پاشیدگی (electrolysis)", "تکسید", "تعدیل", "آبی تحلیل"], "Electrolysis uses electricity to drive a reaction."),
("12.3", "medium", "A galvanic (voltaic) cell converts:", "گیلوانی (وولٹائی) سیل تبدیل کرتا ہے:",
 ["chemical energy into electrical energy", "electrical energy into chemical energy", "heat into light", "light into electricity"], ["کیمیائی توانائی کو برقی توانائی میں", "برقی توانائی کو کیمیائی توانائی میں", "حرارت کو روشنی میں", "روشنی کو بجلی میں"], "Galvanic cell: spontaneous redox → electricity."),
("12.2", "medium", "In electrolysis, reduction takes place at the:", "برق پاشیدگی میں تحویل (reduction) ہوتی ہے:",
 ["cathode", "anode", "salt bridge", "voltmeter"], ["کیتھوڈ پر", "اینوڈ پر", "نمکی پل پر", "وولٹ میٹر پر"], "Cations are reduced at the cathode."),
("12.1", "medium", "An oxidising agent is a species that:", "تکسیدی عامل (oxidising agent) وہ نوع ہے جو:",
 ["gains electrons (is itself reduced)", "loses electrons (is itself oxidised)", "gains protons", "does not change"], ["الیکٹرون حاصل کرے (خود تحویل پائے)", "الیکٹرون کھوئے (خود تکسید پائے)", "پروٹون حاصل کرے", "تبدیل نہ ہو"], "An oxidising agent oxidises others and is itself reduced."),
], SHORT=[
("12.1", "easy", "Define oxidation and reduction in terms of electrons.", "الیکٹرونوں کے لحاظ سے تکسید اور تحویل کی تعریف کیجیے۔",
 "Oxidation is the loss of electrons by a species, and reduction is the gain of electrons. In a redox reaction one species is oxidised (loses electrons) while another is reduced (gains them)."),
("12.1", "medium", "Define oxidising agent and reducing agent.", "تکسیدی عامل اور تحویلی عامل کی تعریف کیجیے۔",
 "An oxidising agent is a substance that oxidises another (takes electrons from it) and is itself reduced. A reducing agent is a substance that reduces another (gives electrons to it) and is itself oxidised."),
("12.2", "medium", "What is electrolysis? Name the electrodes used.", "برق پاشیدگی کیا ہے؟ استعمال ہونے والے الیکٹروڈ کے نام بتائیے۔",
 "Electrolysis is the chemical decomposition of a molten or dissolved electrolyte by passing a direct electric current through it. The electrode connected to the positive terminal is the anode (oxidation occurs here) and the one connected to the negative terminal is the cathode (reduction occurs here)."),
("12.3", "medium", "Differentiate between a galvanic cell and an electrolytic cell.", "گیلوانی سیل اور برق پاشیدہ (electrolytic) سیل میں فرق کیجیے۔",
 "A galvanic (voltaic) cell converts chemical energy into electrical energy using a spontaneous redox reaction (e.g. a battery). An electrolytic cell does the reverse: it uses an external supply of electrical energy to drive a non-spontaneous reaction (e.g. electrolysis, electroplating)."),
("12.1", "medium", "Balance by inspection and identify what is oxidised: Zn + Cu²⁺ → Zn²⁺ + Cu.", "⟨Zn + Cu²⁺ → Zn²⁺ + Cu⟩ کو توازن دیجیے اور بتائیے کہ کیا تکسید ہوتا ہے۔",
 "The equation is already balanced. Zinc loses two electrons (Zn → Zn²⁺ + 2e⁻), so zinc is oxidised; copper ions gain two electrons (Cu²⁺ + 2e⁻ → Cu), so copper is reduced. Zn is the reducing agent and Cu²⁺ the oxidising agent."),
], LONGA=[
("12.1", "medium", "Define oxidation and reduction (electron and oxidation-number concepts) and explain oxidising and reducing agents with an example.", "تکسید اور تحویل کی تعریف (الیکٹرون اور تکسیدی عدد کے تصورات) کیجیے اور تکسیدی و تحویلی عوامل کی مثال سے وضاحت کیجیے۔",
 "In terms of electrons, oxidation is loss of electrons and reduction is gain of electrons. In terms of oxidation number, oxidation is an increase and reduction a decrease in oxidation number. The two always occur together (redox). An oxidising agent takes electrons from another substance and is itself reduced; a reducing agent gives electrons and is itself oxidised. Example: in Zn + Cu²⁺ → Zn²⁺ + Cu, zinc is oxidised (0 → +2) and acts as the reducing agent, while Cu²⁺ is reduced (+2 → 0) and acts as the oxidising agent."),
("12.3", "medium", "Describe the construction and working of a simple galvanic cell (e.g. the Daniell cell).", "ایک سادہ گیلوانی سیل (مثلاً ڈینیل سیل) کی ساخت اور عمل بیان کیجیے۔",
 "A Daniell cell has a zinc rod dipped in zinc sulphate solution and a copper rod dipped in copper sulphate solution, in two separate half-cells joined by a salt bridge and connected by an external wire. At the zinc (negative) electrode, zinc is oxidised: Zn → Zn²⁺ + 2e⁻; the electrons flow through the wire to the copper (positive) electrode, where copper ions are reduced: Cu²⁺ + 2e⁻ → Cu. The salt bridge completes the circuit and keeps the solutions electrically neutral. Thus the spontaneous redox reaction produces an electric current — chemical energy is converted into electrical energy."),
], LONGB=[
("12.2", "medium", "Explain the electrolysis of molten sodium chloride, giving the electrode reactions and products.", "پگھلے سوڈیم کلورائیڈ کی برق پاشیدگی کی وضاحت کیجیے، الیکٹروڈ تعاملات اور پیداوار سمیت۔",
 "Molten sodium chloride contains free Na⁺ and Cl⁻ ions. On passing a direct current, the Na⁺ ions move to the cathode (negative) and are reduced: Na⁺ + e⁻ → Na, giving molten sodium metal. The Cl⁻ ions move to the anode (positive) and are oxidised: 2Cl⁻ → Cl₂ + 2e⁻, giving chlorine gas. The overall change is 2NaCl → 2Na + Cl₂. So electrolysis of molten NaCl produces sodium metal at the cathode and chlorine gas at the anode; this is the industrial method (Down's cell) for extracting sodium."),
("12.1", "medium", "What are oxidation numbers? State the main rules for assigning them and find the oxidation number of sulphur in H₂SO₄.", "تکسیدی اعداد (oxidation numbers) کیا ہیں؟ انہیں مقرر کرنے کے بنیادی قواعد بیان کیجیے اور ⟨H₂SO₄⟩ میں سلفر کا تکسیدی عدد معلوم کیجیے۔",
 "An oxidation number is the charge an atom would have if the bonding electrons were assigned to the more electronegative atom. Main rules: the oxidation number of a free element is 0; of a simple ion equals its charge; hydrogen is usually +1 and oxygen usually −2; and the sum of oxidation numbers in a neutral compound is 0 (in an ion, equal to its charge). For H₂SO₄: H = +1 (×2 = +2), O = −2 (×4 = −8). Let S = x. Then +2 + x − 8 = 0, so x = +6. The oxidation number of sulphur in H₂SO₄ is +6."),
])
