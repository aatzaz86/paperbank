# -*- coding: utf-8 -*-
"""Balochistan (BTBB) Chemistry 9 — bilingual (English + Urdu). Written by PaperBank in our own words from the
BTBB Chemistry 9 book (National Curriculum 2022-23), 16 units. All numericals verified by
scripts/check_bq_chem9.py. Formulas/numbers/symbols wrapped in ⟨ ⟩ for LTR in Urdu. The English answer (ans)
is not translated.
Format — MCQ: (sec, diff, q_en, q_ur, [en opts x4], [ur opts x4], why); SHORT/LONG: (sec, diff, q_en, q_ur, ans)."""

U = {}

# ───────── Unit 1: Nature of Science in Chemistry ─────────
U[1] = dict(MCQ=[
 ("1.1", "easy", "Chemistry is the study of matter, its properties and its:", "کیمیا مادے، اس کی خصوصیات اور اس کی ... کا مطالعہ ہے:",
  ["Interactions and changes", "Motion only", "Price", "Colour only"], ["باہمی عمل اور تبدیلیاں", "صرف حرکت", "قیمت", "صرف رنگ"], "Chemistry studies matter, its composition, properties and the changes it undergoes."),
 ("1.2", "easy", "The branch of chemistry that deals with carbon compounds is:", "کیمیا کی وہ شاخ جو کاربن کے مرکبات سے متعلق ہے:",
  ["Organic chemistry", "Nuclear chemistry", "Geochemistry", "Astrochemistry"], ["نامیاتی کیمیا", "نیوکلیائی کیمیا", "ارضی کیمیا", "فلکی کیمیا"], "Organic chemistry is the study of carbon-containing compounds."),
 ("1.2", "medium", "The study of the chemistry of living organisms is called:", "جانداروں کی کیمیا کا مطالعہ کہلاتا ہے:",
  ["Biochemistry", "Physical chemistry", "Polymer chemistry", "Inorganic chemistry"], ["حیاتی کیمیا", "طبیعی کیمیا", "پولیمر کیمیا", "غیر نامیاتی کیمیا"], "Biochemistry deals with the chemical processes in living things."),
], SHORT=[
 ("1.1", "easy", "Define chemistry.", "کیمیا کی تعریف کیجیے۔",
  "Chemistry is the branch of science that studies matter — its composition, structure, properties and the changes it undergoes during reactions."),
 ("1.2", "medium", "Name any four branches of chemistry.", "کیمیا کی کوئی چار شاخوں کے نام لکھیے۔",
  "Organic chemistry, inorganic chemistry, physical chemistry and biochemistry (others: analytical, environmental, nuclear chemistry)."),
], LONG=[])

# ───────── Unit 2: Matter ─────────
U[2] = dict(MCQ=[
 ("2.1", "easy", "A substance made of only one kind of atom is called:", "صرف ایک قسم کے ایٹموں سے بنا مادہ کہلاتا ہے:",
  ["An element", "A compound", "A mixture", "A solution"], ["عنصر", "مرکب", "آمیزہ", "محلول"], "An element contains only one kind of atom."),
 ("2.1", "medium", "Which of the following is a compound?", "درج ذیل میں سے کون سا مرکب ہے؟",
  ["Water", "Oxygen", "Iron", "Gold"], ["⟨پانی (H₂O)⟩", "⟨آکسیجن (O₂)⟩", "لوہا", "سونا"], "Water (H₂O) is made of hydrogen and oxygen chemically combined, so it is a compound."),
 ("2.2", "medium", "The smallest particle of a compound that can exist independently is a:", "مرکب کا سب سے چھوٹا ذرہ جو آزادانہ وجود رکھ سکتا ہے:",
  ["Molecule", "Proton", "Electron", "Nucleus"], ["سالمہ", "پروٹان", "الیکٹران", "مرکزہ"], "A molecule is the smallest unit of a compound that retains its properties."),
 ("2.2", "easy", "An atom or group of atoms carrying a charge is called:", "بار رکھنے والا ایٹم یا ایٹموں کا گروہ کہلاتا ہے:",
  ["An ion", "A molecule", "An isotope", "An element"], ["آئن", "سالمہ", "ہم جا", "عنصر"], "A charged atom or group of atoms is an ion."),
], SHORT=[
 ("2.1", "easy", "Differentiate between an element and a compound.", "عنصر اور مرکب میں فرق واضح کیجیے۔",
  "An element is made of only one kind of atom and cannot be broken into simpler substances by chemical means; a compound is formed when two or more elements combine chemically in a fixed ratio."),
 ("2.2", "medium", "Differentiate between a molecule and an ion.", "سالمہ اور آئن میں فرق واضح کیجیے۔",
  "A molecule is a neutral particle formed by two or more atoms joined by covalent bonds; an ion is an atom or group of atoms that carries a positive or negative charge."),
 ("2.3", "medium", "Differentiate between a mixture and a compound.", "آمیزہ اور مرکب میں فرق واضح کیجیے۔",
  "In a mixture substances are mixed physically in any ratio and keep their own properties; in a compound elements combine chemically in a fixed ratio and form a new substance with new properties."),
], LONG=[])

# ───────── Unit 3: Atomic Structure ─────────
U[3] = dict(MCQ=[
 ("3.1", "easy", "The sub-atomic particle with a positive charge is the:", "مثبت بار رکھنے والا ذیلی جوہری ذرہ ہے:",
  ["Proton", "Electron", "Neutron", "Photon"], ["پروٹان", "الیکٹران", "نیوٹران", "فوٹان"], "The proton carries a positive charge."),
 ("3.1", "medium", "The number of protons in the nucleus of an atom is its:", "ایٹم کے مرکزے میں پروٹانوں کی تعداد کہلاتی ہے:",
  ["Atomic number", "Mass number", "Valency", "Atomic mass unit"], ["جوہری عدد", "کمیتی عدد", "ویلنسی", "جوہری کمیت کا یونٹ"], "The atomic number equals the number of protons."),
 ("3.2", "medium", "Atoms of the same element with different numbers of neutrons are called:", "ایک ہی عنصر کے وہ ایٹم جن میں نیوٹرانوں کی تعداد مختلف ہو، کہلاتے ہیں:",
  ["Isotopes", "Ions", "Molecules", "Isomers"], ["ہم جا (isotopes)", "آئن", "سالمے", "ہم ساختہ (isomers)"], "Isotopes have the same number of protons but different numbers of neutrons."),
 ("3.3", "medium", "The maximum number of electrons that the first shell (K) can hold is:", "پہلے خول ⟨(K)⟩ میں زیادہ سے زیادہ کتنے الیکٹران سما سکتے ہیں؟",
  ["2", "8", "18", "32"], ["⟨2⟩", "⟨8⟩", "⟨18⟩", "⟨32⟩"], "The K shell holds a maximum of 2 electrons (2n² with n = 1)."),
], SHORT=[
 ("3.1", "easy", "Define atomic number and mass number.", "جوہری عدد اور کمیتی عدد کی تعریف کیجیے۔",
  "The atomic number is the number of protons in the nucleus; the mass number is the total number of protons and neutrons in the nucleus."),
 ("3.2", "medium", "Define isotopes and give one example.", "ہم جا (isotopes) کی تعریف ایک مثال سمیت کیجیے۔",
  "Isotopes are atoms of the same element that have the same atomic number but different mass numbers, e.g. carbon-12 and carbon-14."),
 ("3.3", "medium", "An atom has 11 protons, 12 neutrons and 11 electrons. Find its atomic number and mass number.", "ایک ایٹم میں ⟨11⟩ پروٹان، ⟨12⟩ نیوٹران اور ⟨11⟩ الیکٹران ہیں۔ اس کا جوہری عدد اور کمیتی عدد معلوم کیجیے۔",
  "Atomic number = number of protons = 11. Mass number = protons + neutrons = 11 + 12 = 23 (this is sodium, Na)."),
], LONG=[
 ("3.3", "hard", "Write the electronic configuration of an atom with atomic number 17 (chlorine) and state its valency.", "جوہری عدد ⟨17⟩ (کلورین) والے ایٹم کی برقی ترتیب لکھیے اور اس کی ویلنسی بتائیے۔",
  "Chlorine has 17 electrons arranged as 2, 8, 7 (K = 2, L = 8, M = 7). Its outermost shell has 7 electrons, so it needs 1 more electron to complete the octet; its valency is 1."),
])

# ───────── Unit 4: Chemical Bonding ─────────
U[4] = dict(MCQ=[
 ("4.1", "easy", "A bond formed by the complete transfer of electrons is a:", "الیکٹرانوں کی مکمل منتقلی سے بننے والا بندھن ہے:",
  ["Ionic bond", "Covalent bond", "Metallic bond", "Hydrogen bond"], ["آئنی بندھن", "ہم ویلنسی بندھن", "دھاتی بندھن", "ہائیڈروجن بندھن"], "In an ionic bond electrons are completely transferred from one atom to another."),
 ("4.2", "medium", "A bond formed by the sharing of electrons is called a:", "الیکٹرانوں کے اشتراک سے بننے والا بندھن کہلاتا ہے:",
  ["Covalent bond", "Ionic bond", "Metallic bond", "Electrovalent bond"], ["ہم ویلنسی بندھن", "آئنی بندھن", "دھاتی بندھن", "برقی ویلنسی بندھن"], "A covalent bond is formed by the mutual sharing of electrons."),
 ("4.1", "medium", "In the formation of NaCl, the sodium atom:", "⟨NaCl⟩ کی تشکیل میں سوڈیم کا ایٹم:",
  ["Loses one electron", "Gains one electron", "Shares one electron", "Loses two electrons"], ["ایک الیکٹران کھوتا ہے", "ایک الیکٹران حاصل کرتا ہے", "ایک الیکٹران شریک کرتا ہے", "دو الیکٹران کھوتا ہے"], "Sodium loses its single valence electron to become Na⁺."),
 ("4.2", "medium", "The number of covalent bonds in a methane (CH₄) molecule is:", "میتھین ⟨(CH₄)⟩ کے سالمے میں ہم ویلنسی بندھنوں کی تعداد ہے:",
  ["4", "2", "3", "1"], ["⟨4⟩", "⟨2⟩", "⟨3⟩", "⟨1⟩"], "Carbon shares one electron with each of four hydrogen atoms, forming 4 covalent bonds."),
], SHORT=[
 ("4.1", "easy", "Why do atoms form chemical bonds?", "ایٹم کیمیائی بندھن کیوں بناتے ہیں؟",
  "Atoms form chemical bonds to complete their outermost shell (achieve a stable, noble-gas electron arrangement) and thus become more stable."),
 ("4.2", "medium", "Differentiate between an ionic bond and a covalent bond.", "آئنی اور ہم ویلنسی بندھن میں فرق واضح کیجیے۔",
  "An ionic bond forms by the complete transfer of electrons between a metal and a non-metal; a covalent bond forms by the sharing of electrons, usually between non-metals."),
], LONG=[
 ("4.1", "hard", "Explain the formation of sodium chloride (NaCl) as an example of ionic bonding.", "آئنی بندھن کی مثال کے طور پر سوڈیم کلورائیڈ ⟨(NaCl)⟩ کی تشکیل بیان کیجیے۔",
  "Sodium (2,8,1) has one electron in its outer shell and chlorine (2,8,7) has seven. Sodium loses its one valence electron to form Na⁺, and chlorine gains that electron to form Cl⁻. Both now have complete octets. The oppositely charged Na⁺ and Cl⁻ ions attract each other electrostatically, forming the ionic compound NaCl."),
])

# ───────── Unit 5: Stoichiometry ─────────
U[5] = dict(MCQ=[
 ("5.1", "easy", "The number of particles in one mole of a substance is:", "کسی مادے کے ایک مول میں ذرات کی تعداد ہے:",
  ["6.02×10²³", "3.01×10²³", "6.02×10²⁴", "1.2×10²³"], ["⟨6.02×10²³⟩", "⟨3.01×10²³⟩", "⟨6.02×10²⁴⟩", "⟨1.2×10²³⟩"], "One mole contains Avogadro's number, 6.02×10²³, of particles."),
 ("5.1", "medium", "The molar mass of water (H₂O) is (H = 1, O = 16):", "پانی ⟨(H₂O)⟩ کی مولی کمیت ہے ⟨(H = 1, O = 16)⟩:",
  ["18 g/mol", "16 g/mol", "20 g/mol", "34 g/mol"], ["⟨18 g/mol⟩", "⟨16 g/mol⟩", "⟨20 g/mol⟩", "⟨34 g/mol⟩"], "Molar mass = 2×1 + 16 = 18 g/mol."),
 ("5.2", "medium", "The number of moles in 36 g of water (molar mass 18 g/mol) is:", "⟨36 g⟩ پانی (مولی کمیت ⟨18 g/mol⟩) میں مولوں کی تعداد ہے:",
  ["2", "1", "3", "0.5"], ["⟨2⟩", "⟨1⟩", "⟨3⟩", "⟨0.5⟩"], "Moles = mass ÷ molar mass = 36 ÷ 18 = 2."),
], SHORT=[
 ("5.1", "easy", "Define a mole.", "مول کی تعریف کیجیے۔",
  "A mole is the amount of a substance that contains Avogadro's number (6.02×10²³) of particles (atoms, molecules or ions)."),
 ("5.2", "medium", "Calculate the number of moles in 44 g of carbon dioxide (molar mass 44 g/mol).", "⟨44 g⟩ کاربن ڈائی آکسائیڈ (مولی کمیت ⟨44 g/mol⟩) میں مولوں کی تعداد معلوم کیجیے۔",
  "Moles = mass ÷ molar mass = 44 ÷ 44 = 1 mole."),
 ("5.1", "medium", "Differentiate between empirical formula and molecular formula.", "اساسی (empirical) اور سالماتی (molecular) فارمولے میں فرق واضح کیجیے۔",
  "The empirical formula gives the simplest whole-number ratio of atoms in a compound; the molecular formula gives the actual number of atoms of each element in one molecule."),
], LONG=[
 ("5.2", "hard", "Calculate the mass of 0.5 mole of calcium carbonate, CaCO₃ (Ca = 40, C = 12, O = 16).", "⟨0.5⟩ مول کیلشیم کاربونیٹ ⟨CaCO₃ (Ca = 40, C = 12, O = 16)⟩ کی کمیت معلوم کیجیے۔",
  "Molar mass of CaCO₃ = 40 + 12 + (3×16) = 40 + 12 + 48 = 100 g/mol. Mass = moles × molar mass = 0.5 × 100 = 50 g."),
])

# ───────── Unit 6: Electrochemistry ─────────
U[6] = dict(MCQ=[
 ("6.1", "easy", "The loss of electrons in a chemical reaction is called:", "کیمیائی تعامل میں الیکٹرانوں کا کھونا کہلاتا ہے:",
  ["Oxidation", "Reduction", "Neutralization", "Hydration"], ["تکسید (oxidation)", "تخفیف (reduction)", "تعدیل", "ہائیڈریشن"], "Oxidation is the loss of electrons."),
 ("6.1", "easy", "The gain of electrons in a chemical reaction is called:", "کیمیائی تعامل میں الیکٹرانوں کا حاصل کرنا کہلاتا ہے:",
  ["Reduction", "Oxidation", "Combustion", "Corrosion"], ["تخفیف (reduction)", "تکسید (oxidation)", "احتراق", "زنگ آلودگی"], "Reduction is the gain of electrons."),
 ("6.2", "medium", "The process of decomposing a compound by passing electricity through it is:", "کسی مرکب میں بجلی گزار کر اسے توڑنے کا عمل ہے:",
  ["Electrolysis", "Electroplating", "Neutralization", "Filtration"], ["برقی تجزیہ (electrolysis)", "برقی ملمع کاری", "تعدیل", "چھاننا"], "Electrolysis uses electric current to break a compound into its elements."),
], SHORT=[
 ("6.1", "easy", "Define oxidation and reduction in terms of electrons.", "الیکٹرانوں کے لحاظ سے تکسید اور تخفیف کی تعریف کیجیے۔",
  "Oxidation is the loss of electrons by a species, and reduction is the gain of electrons by a species."),
 ("6.2", "medium", "What is electrolysis?", "برقی تجزیہ (electrolysis) کیا ہے؟",
  "Electrolysis is the chemical decomposition of an electrolyte (molten or in solution) when an electric current is passed through it."),
], LONG=[
 ("6.1", "medium", "Explain oxidation and reduction with one example of each, and state why they always occur together.", "تکسید اور تخفیف کی ہر ایک کی مثال سمیت وضاحت کیجیے اور بتائیے کہ یہ ہمیشہ ساتھ ساتھ کیوں ہوتی ہیں۔",
  "Oxidation is the loss of electrons (e.g. Na → Na⁺ + e⁻, sodium is oxidised) and reduction is the gain of electrons (e.g. Cl + e⁻ → Cl⁻, chlorine is reduced). They always occur together because the electrons lost by one species must be gained by another; such a combined reaction is called a redox reaction."),
])

# ───────── Unit 7: Chemical Energetics ─────────
U[7] = dict(MCQ=[
 ("7.1", "easy", "A reaction that releases heat to its surroundings is:", "وہ تعامل جو اپنے ماحول میں حرارت خارج کرے:",
  ["Exothermic", "Endothermic", "Reversible", "Neutral"], ["گرماخارج (exothermic)", "گرماجاذب (endothermic)", "پلٹاؤ پذیر", "تعدیلی"], "An exothermic reaction gives out heat."),
 ("7.1", "easy", "A reaction that absorbs heat from its surroundings is:", "وہ تعامل جو اپنے ماحول سے حرارت جذب کرے:",
  ["Endothermic", "Exothermic", "Spontaneous", "Combustion"], ["گرماجاذب (endothermic)", "گرماخارج (exothermic)", "خودبخود", "احتراق"], "An endothermic reaction absorbs heat."),
 ("7.2", "medium", "For an exothermic reaction, the enthalpy change (ΔH) is:", "گرماخارج تعامل کے لیے اینتھالپی کی تبدیلی ⟨(ΔH)⟩ ہوتی ہے:",
  ["Negative", "Positive", "Zero", "Infinite"], ["منفی", "مثبت", "صفر", "لامحدود"], "Heat is released, so ΔH is negative."),
], SHORT=[
 ("7.1", "easy", "Differentiate between exothermic and endothermic reactions.", "گرماخارج اور گرماجاذب تعاملات میں فرق واضح کیجیے۔",
  "An exothermic reaction releases heat to the surroundings (ΔH negative), while an endothermic reaction absorbs heat from the surroundings (ΔH positive)."),
 ("7.2", "medium", "What is enthalpy change (ΔH)?", "اینتھالپی کی تبدیلی ⟨(ΔH)⟩ کیا ہے؟",
  "Enthalpy change is the heat energy absorbed or released by a reaction at constant pressure; it is the difference between the enthalpies of the products and the reactants."),
], LONG=[
 ("7.1", "medium", "Differentiate between exothermic and endothermic reactions and give one everyday example of each.", "گرماخارج اور گرماجاذب تعاملات میں فرق واضح کیجیے اور ہر ایک کی روزمرہ مثال دیجیے۔",
  "An exothermic reaction releases heat to the surroundings so the temperature rises and ΔH is negative; for example, the burning of natural gas (combustion). An endothermic reaction absorbs heat from the surroundings so the temperature falls and ΔH is positive; for example, the melting of ice or photosynthesis in plants."),
])

# ───────── Unit 8: Chemical Equilibrium ─────────
U[8] = dict(MCQ=[
 ("8.1", "easy", "A reaction that can proceed in both the forward and backward directions is:", "وہ تعامل جو آگے اور پیچھے دونوں سمتوں میں چل سکے:",
  ["Reversible", "Irreversible", "Exothermic", "Spontaneous"], ["پلٹاؤ پذیر (reversible)", "ناقابلِ پلٹاؤ", "گرماخارج", "خودبخود"], "A reversible reaction can go in both directions."),
 ("8.2", "medium", "At equilibrium, the rate of the forward reaction is:", "توازن پر، آگے کے تعامل کی شرح ہوتی ہے:",
  ["Equal to the backward rate", "Greater than the backward rate", "Zero", "Less than the backward rate"], ["پیچھے کے تعامل کی شرح کے برابر", "پیچھے سے زیادہ", "صفر", "پیچھے سے کم"], "At equilibrium the forward and backward rates are equal."),
], SHORT=[
 ("8.1", "easy", "What is a reversible reaction?", "پلٹاؤ پذیر (reversible) تعامل کیا ہے؟",
  "A reversible reaction is one in which the products can react together to re-form the reactants, so it can proceed in both the forward and backward directions."),
 ("8.2", "medium", "State the condition for a reaction to be at dynamic equilibrium.", "کسی تعامل کے متحرک توازن (dynamic equilibrium) پر ہونے کی شرط بیان کیجیے۔",
  "A reaction is at dynamic equilibrium when the rate of the forward reaction equals the rate of the backward reaction, so the concentrations of reactants and products remain constant."),
], LONG=[])

# ───────── Unit 9: Acids and Bases ─────────
U[9] = dict(MCQ=[
 ("9.1", "easy", "A substance that releases H⁺ ions in water is:", "پانی میں ⟨H⁺⟩ آئن خارج کرنے والا مادہ ہے:",
  ["An acid", "A base", "A salt", "A metal"], ["تیزاب", "اساس", "نمک", "دھات"], "An acid releases hydrogen ions (H⁺) in water."),
 ("9.2", "easy", "The pH of a neutral solution at 25°C is:", "⟨25°C⟩ پر تعدیلی محلول کی ⟨pH⟩ ہوتی ہے:",
  ["7", "0", "14", "1"], ["⟨7⟩", "⟨0⟩", "⟨14⟩", "⟨1⟩"], "A neutral solution has a pH of 7."),
 ("9.1", "medium", "A base that is soluble in water is called a(n):", "پانی میں حل پذیر اساس کہلاتی ہے:",
  ["Alkali", "Acid", "Salt", "Oxide"], ["قلوی (alkali)", "تیزاب", "نمک", "آکسائیڈ"], "A water-soluble base is called an alkali."),
 ("9.3", "medium", "The reaction between an acid and a base to form salt and water is called:", "تیزاب اور اساس کے درمیان نمک اور پانی بنانے والا تعامل کہلاتا ہے:",
  ["Neutralization", "Oxidation", "Electrolysis", "Hydrolysis"], ["تعدیل (neutralization)", "تکسید", "برقی تجزیہ", "آبی تحلیل"], "Acid + base → salt + water is a neutralization reaction."),
], SHORT=[
 ("9.1", "easy", "Define an acid and a base (Arrhenius concept).", "تیزاب اور اساس کی تعریف کیجیے (ارہینیس تصور)۔",
  "According to Arrhenius, an acid is a substance that produces H⁺ ions in water and a base is a substance that produces OH⁻ ions in water."),
 ("9.2", "medium", "What does the pH scale measure? Give the pH range of acids and bases.", "⟨pH⟩ پیمانہ کیا ماپتا ہے؟ تیزاب اور اساس کی ⟨pH⟩ رینج بتائیے۔",
  "The pH scale measures the acidity or basicity of a solution from 0 to 14. Acids have pH below 7, a neutral solution has pH 7, and bases have pH above 7."),
 ("9.3", "medium", "Write a word equation for the neutralization of hydrochloric acid with sodium hydroxide.", "ہائیڈروکلورک ایسڈ اور سوڈیم ہائیڈروآکسائیڈ کی تعدیل کی لفظی مساوات لکھیے۔",
  "Hydrochloric acid + sodium hydroxide → sodium chloride + water (HCl + NaOH → NaCl + H₂O)."),
], LONG=[
 ("9.3", "medium", "What is a neutralization reaction? Explain with one everyday example.", "تعدیلی تعامل کیا ہے؟ روزمرہ کی ایک مثال سے وضاحت کیجیے۔",
  "Neutralization is the reaction of an acid with a base to produce a salt and water, in which the acidic and basic properties cancel out. For example, taking an antacid (a base) relieves acidity in the stomach by neutralizing excess hydrochloric acid, forming salt and water."),
])

# ───────── Unit 10: Periodic Table and Group Properties ─────────
U[10] = dict(MCQ=[
 ("10.1", "easy", "In the modern periodic table, elements are arranged in order of increasing:", "جدید دوری جدول میں عناصر کو بڑھتے ہوئے ... کی ترتیب میں رکھا جاتا ہے:",
  ["Atomic number", "Atomic mass", "Density", "Valency"], ["جوہری عدد", "جوہری کمیت", "کثافت", "ویلنسی"], "The modern periodic table is arranged by increasing atomic number."),
 ("10.1", "easy", "The vertical columns of the periodic table are called:", "دوری جدول کے عمودی کالم کہلاتے ہیں:",
  ["Groups", "Periods", "Shells", "Blocks"], ["گروہ (groups)", "دور (periods)", "خول", "بلاک"], "Vertical columns are groups; horizontal rows are periods."),
 ("10.2", "medium", "The highly reactive metals of Group I are called:", "گروہ ⟨I⟩ کی انتہائی فعال دھاتیں کہلاتی ہیں:",
  ["Alkali metals", "Halogens", "Noble gases", "Transition metals"], ["قلوی دھاتیں (alkali metals)", "ہیلوجن", "نایاب گیسیں", "عبوری دھاتیں"], "Group I elements are the alkali metals."),
 ("10.2", "medium", "The unreactive elements of Group VIII (18) are called:", "گروہ ⟨VIII (18)⟩ کے غیر فعال عناصر کہلاتے ہیں:",
  ["Noble gases", "Halogens", "Alkali metals", "Alkaline earth metals"], ["نایاب گیسیں (noble gases)", "ہیلوجن", "قلوی دھاتیں", "قلوی ارضی دھاتیں"], "Group VIII elements are the noble (inert) gases."),
], SHORT=[
 ("10.1", "easy", "Differentiate between a group and a period in the periodic table.", "دوری جدول میں گروہ اور دور میں فرق واضح کیجیے۔",
  "A group is a vertical column of elements with the same number of valence electrons and similar properties; a period is a horizontal row of elements with the same number of occupied electron shells."),
 ("10.2", "medium", "Why are the noble gases chemically unreactive?", "نایاب گیسیں کیمیائی طور پر غیر فعال کیوں ہوتی ہیں؟",
  "Noble gases have completely filled outermost electron shells (a stable octet, or duplet for helium), so they have no tendency to lose, gain or share electrons."),
], LONG=[
 ("10.2", "hard", "Describe how atomic size and metallic character change across a period and down a group.", "بیان کیجیے کہ دور میں اور گروہ میں نیچے جاتے ہوئے جوہری حجم اور دھاتی خاصیت کیسے بدلتی ہے۔",
  "Across a period (left to right) the atomic size decreases because the increasing nuclear charge pulls the electrons closer, and metallic character decreases. Down a group the atomic size increases because new electron shells are added, and metallic character increases because the outer electrons are lost more easily."),
])

# ───────── Unit 11: Environmental Chemistry ─────────
U[11] = dict(MCQ=[
 ("11.1", "easy", "The gas mainly responsible for the greenhouse effect is:", "گرین ہاؤس اثر کا بنیادی طور پر ذمہ دار گیس ہے:",
  ["Carbon dioxide", "Oxygen", "Nitrogen", "Hydrogen"], ["⟨کاربن ڈائی آکسائیڈ (CO₂)⟩", "⟨آکسیجن (O₂)⟩", "⟨نائٹروجن (N₂)⟩", "⟨ہائیڈروجن (H₂)⟩"], "Carbon dioxide is the main greenhouse gas."),
 ("11.2", "medium", "Acid rain is mainly caused by oxides of:", "تیزابی بارش بنیادی طور پر ... کے آکسائیڈز سے ہوتی ہے:",
  ["Sulphur and nitrogen", "Carbon and hydrogen", "Oxygen and helium", "Sodium and potassium"], ["سلفر اور نائٹروجن", "کاربن اور ہائیڈروجن", "آکسیجن اور ہیلیم", "سوڈیم اور پوٹاشیم"], "Sulphur dioxide and nitrogen oxides dissolve in rain to form acid rain."),
 ("11.1", "medium", "The layer of the atmosphere that protects us from harmful UV rays is the:", "فضا کی وہ تہہ جو ہمیں نقصان دہ بالائے بنفشی شعاعوں سے بچاتی ہے:",
  ["Ozone layer", "Carbon layer", "Water layer", "Nitrogen layer"], ["اوزون کی تہہ", "کاربن کی تہہ", "پانی کی تہہ", "نائٹروجن کی تہہ"], "The ozone layer absorbs most of the Sun's harmful ultraviolet radiation."),
], SHORT=[
 ("11.1", "easy", "What is the greenhouse effect?", "گرین ہاؤس اثر کیا ہے؟",
  "The greenhouse effect is the warming of the Earth's surface caused by greenhouse gases (such as CO₂) trapping heat radiated from the Earth in the atmosphere."),
 ("11.2", "medium", "What causes acid rain and name one of its harmful effects.", "تیزابی بارش کس وجہ سے ہوتی ہے اور اس کا ایک نقصان دہ اثر بتائیے۔",
  "Acid rain is caused by sulphur dioxide and nitrogen oxides (from burning fossil fuels) dissolving in rainwater to form acids; it damages buildings, soil and aquatic life."),
], LONG=[
 ("11.1", "medium", "What is the greenhouse effect? Explain how human activities are intensifying it and name two of its consequences.", "گرین ہاؤس اثر کیا ہے؟ وضاحت کیجیے کہ انسانی سرگرمیاں اسے کیسے بڑھا رہی ہیں اور اس کے دو نتائج بتائیے۔",
  "The greenhouse effect is the trapping of heat near the Earth's surface by greenhouse gases such as carbon dioxide and methane, which keeps the planet warm enough for life. Human activities — burning fossil fuels and cutting down forests — add extra carbon dioxide to the atmosphere, strengthening the effect. Two consequences are global warming (rising average temperatures) and the melting of glaciers, which raises sea levels."),
])

# ───────── Unit 12: Organic Chemistry ─────────
U[12] = dict(MCQ=[
 ("12.1", "easy", "Organic chemistry is mainly the study of compounds of:", "نامیاتی کیمیا بنیادی طور پر ... کے مرکبات کا مطالعہ ہے:",
  ["Carbon", "Sodium", "Iron", "Oxygen"], ["کاربن", "سوڈیم", "لوہا", "آکسیجن"], "Organic chemistry deals with carbon compounds."),
 ("12.2", "medium", "Compounds containing only carbon and hydrogen are called:", "صرف کاربن اور ہائیڈروجن پر مشتمل مرکبات کہلاتے ہیں:",
  ["Hydrocarbons", "Carbohydrates", "Oxides", "Halides"], ["ہائیڈرو کاربن", "کاربوہائیڈریٹ", "آکسائیڈ", "ہیلائیڈ"], "Hydrocarbons contain only carbon and hydrogen."),
 ("12.2", "medium", "The simplest hydrocarbon (alkane) is:", "سب سے سادہ ہائیڈرو کاربن (الکین) ہے:",
  ["Methane", "Ethane", "Propane", "Butane"], ["⟨میتھین (CH₄)⟩", "⟨ایتھین (C₂H₆)⟩", "⟨پروپین (C₃H₈)⟩", "⟨بیوٹین (C₄H₁₀)⟩"], "Methane (CH₄) is the simplest alkane."),
], SHORT=[
 ("12.1", "easy", "What is organic chemistry?", "نامیاتی کیمیا کیا ہے؟",
  "Organic chemistry is the branch of chemistry that deals with the compounds of carbon, especially those containing carbon and hydrogen (hydrocarbons) and their derivatives."),
 ("12.2", "medium", "What are hydrocarbons? Give one example.", "ہائیڈرو کاربن کیا ہیں؟ ایک مثال دیجیے۔",
  "Hydrocarbons are organic compounds made up of only carbon and hydrogen atoms, for example methane (CH₄)."),
], LONG=[])

# ───────── Unit 13: Biochemistry ─────────
U[13] = dict(MCQ=[
 ("13.1", "easy", "Sugars and starch are examples of:", "شکر اور نشاستہ کس کی مثالیں ہیں؟",
  ["Carbohydrates", "Proteins", "Lipids", "Vitamins"], ["کاربوہائیڈریٹ", "لحمیات (proteins)", "چکنائیاں (lipids)", "وٹامن"], "Sugars and starch are carbohydrates."),
 ("13.2", "medium", "The building blocks (monomers) of proteins are:", "لحمیات (proteins) کی بنیادی اکائیاں (monomers) ہیں:",
  ["Amino acids", "Fatty acids", "Glucose units", "Nucleotides"], ["امینو ایسڈ", "چکنائی تیزاب", "گلوکوز اکائیاں", "نیوکلیوٹائیڈ"], "Proteins are made of amino acids joined together."),
 ("13.3", "medium", "Biological catalysts that speed up reactions in living cells are:", "جاندار خلیوں میں تعاملات کو تیز کرنے والے حیاتی محرکات ہیں:",
  ["Enzymes", "Hormones", "Vitamins", "Minerals"], ["خامرے (enzymes)", "ہارمون", "وٹامن", "معدنیات"], "Enzymes are biological catalysts."),
], SHORT=[
 ("13.1", "easy", "Name the three main classes of biomolecules found in food.", "خوراک میں پائے جانے والے حیاتی سالمات کی تین بڑی اقسام کے نام لکھیے۔",
  "Carbohydrates, proteins and lipids (fats). Vitamins, minerals and nucleic acids are also biomolecules."),
 ("13.3", "medium", "What are enzymes and what is their function?", "خامرے (enzymes) کیا ہیں اور ان کا کام کیا ہے؟",
  "Enzymes are proteins that act as biological catalysts; they speed up the chemical reactions in living cells without being used up themselves."),
], LONG=[])

# ───────── Unit 14: Empirical Data Collection and Analysis ─────────
U[14] = dict(MCQ=[
 ("14.1", "easy", "A quantity that can be measured directly, such as mass or length, gives:", "وہ مقدار جو براہِ راست ناپی جا سکے، جیسے کمیت یا لمبائی، دیتی ہے:",
  ["Empirical data", "An opinion", "A theory only", "A guess"], ["تجرباتی اعداد و شمار (empirical data)", "رائے", "صرف نظریہ", "اندازہ"], "Empirical data are obtained by direct observation or measurement."),
 ("14.2", "medium", "The closeness of a measured value to the true value is called:", "ناپی گئی قدر کا حقیقی قدر کے قریب ہونا کہلاتا ہے:",
  ["Accuracy", "Precision", "Error", "Range"], ["درستی (accuracy)", "باریکی (precision)", "خامی", "مدی"], "Accuracy is how close a measurement is to the true value."),
], SHORT=[
 ("14.1", "easy", "What is empirical data?", "تجرباتی اعداد و شمار (empirical data) کیا ہیں؟",
  "Empirical data are facts or measurements obtained directly through observation or experiment, rather than from theory alone."),
 ("14.2", "medium", "Differentiate between accuracy and precision.", "درستی (accuracy) اور باریکی (precision) میں فرق واضح کیجیے۔",
  "Accuracy is how close a measured value is to the true value; precision is how close repeated measurements are to each other."),
], LONG=[])

# ───────── Unit 15: Separation Techniques ─────────
U[15] = dict(MCQ=[
 ("15.1", "easy", "The method used to separate an insoluble solid from a liquid is:", "ناقابلِ حل ٹھوس کو مائع سے جدا کرنے کا طریقہ ہے:",
  ["Filtration", "Distillation", "Chromatography", "Evaporation"], ["چھاننا (filtration)", "تقطیر", "کروماٹوگرافی", "تبخیر"], "Filtration separates an insoluble solid from a liquid."),
 ("15.2", "medium", "The technique used to separate a liquid from a solution by boiling and condensing is:", "محلول سے مائع کو جوش دے کر اور تکثیف کر کے جدا کرنے کی تکنیک ہے:",
  ["Distillation", "Filtration", "Sublimation", "Decantation"], ["تقطیر (distillation)", "چھاننا", "تصعید", "اُنڈیلنا"], "Distillation separates a liquid by evaporating and then condensing it."),
 ("15.3", "medium", "The technique used to separate the coloured components of a mixture (e.g. ink) is:", "آمیزے (مثلاً سیاہی) کے رنگین اجزاء کو جدا کرنے کی تکنیک ہے:",
  ["Chromatography", "Filtration", "Crystallization", "Distillation"], ["کروماٹوگرافی (chromatography)", "چھاننا", "نتیجہ سازی", "تقطیر"], "Chromatography separates components by their different movement through a medium."),
], SHORT=[
 ("15.1", "easy", "What is filtration?", "چھاننا (filtration) کیا ہے؟",
  "Filtration is a method of separating an insoluble solid from a liquid by passing the mixture through a filter that retains the solid and lets the liquid through."),
 ("15.2", "medium", "How does distillation separate a mixture?", "تقطیر (distillation) کسی آمیزے کو کیسے جدا کرتی ہے؟",
  "Distillation separates a liquid from a solution by heating it until the liquid boils and turns to vapour, then cooling the vapour so it condenses back into a pure liquid in a separate container."),
], LONG=[
 ("15.2", "medium", "Describe how you would obtain pure water from salt solution in the laboratory.", "لیبارٹری میں نمکین محلول سے خالص پانی حاصل کرنے کا طریقہ بیان کیجیے۔",
  "Use simple distillation. Heat the salt solution in a flask so the water boils and turns to vapour, leaving the salt behind. Pass the water vapour through a condenser, where cold water cools it and it condenses back into liquid water. Collect this pure water (the distillate) in a separate beaker; the salt remains in the flask."),
])

# ───────── Unit 16: Qualitative Analysis ─────────
U[16] = dict(MCQ=[
 ("16.1", "easy", "A flame test is used to identify certain:", "شعلہ ٹیسٹ کچھ ... کی شناخت کے لیے استعمال ہوتا ہے:",
  ["Metal ions", "Gases only", "Acids only", "Non-metals only"], ["دھاتی آئن", "صرف گیسیں", "صرف تیزاب", "صرف غیر دھاتیں"], "A flame test identifies metal ions by the characteristic colour they give to a flame."),
 ("16.1", "medium", "Sodium gives which colour in a flame test?", "شعلہ ٹیسٹ میں سوڈیم کون سا رنگ دیتا ہے؟",
  ["Golden yellow", "Green", "Blue", "Violet"], ["سنہری زرد", "سبز", "نیلا", "بنفشی"], "Sodium ions give a golden-yellow flame."),
], SHORT=[
 ("16.1", "easy", "What is qualitative analysis?", "کیفیتی تجزیہ (qualitative analysis) کیا ہے؟",
  "Qualitative analysis is the branch of chemistry concerned with identifying which substances (ions or compounds) are present in a sample, rather than how much of each is present."),
 ("16.1", "medium", "What is a flame test used for?", "شعلہ ٹیسٹ کس لیے استعمال ہوتا ہے؟",
  "A flame test is used to identify certain metal ions in a sample from the characteristic colour they impart to a non-luminous flame (e.g. sodium gives golden-yellow, potassium gives lilac)."),
], LONG=[])
