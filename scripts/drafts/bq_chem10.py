# -*- coding: utf-8 -*-
"""Balochistan (BTBB) Chemistry 10 — bilingual (English + Urdu). Written by PaperBank in our own words from the
BTBB Chemistry 10 book (National Curriculum 2006 edition — the edition currently prescribed for Class 10 in
Balochistan; the 2022-23 edition has not been published for Class 10 yet). Chapters 9-16. Numericals verified
by scripts/check_bq_chem10.py. Formulas/numbers/symbols wrapped in ⟨ ⟩ for LTR in Urdu; answers English-only.
Format — MCQ: (sec, diff, q_en, q_ur, [en opts x4], [ur opts x4], why); SHORT/LONG: (sec, diff, q_en, q_ur, ans)."""

U = {}

# ───────── Chapter 9: Chemical Equilibrium ─────────
U[9] = dict(MCQ=[
 ("9.1", "easy", "A reaction that can proceed in both forward and backward directions is called:", "وہ تعامل جو آگے اور پیچھے دونوں سمتوں میں چل سکے، کہلاتا ہے:",
  ["Reversible reaction", "Irreversible reaction", "Exothermic reaction", "Fast reaction"], ["پلٹ پذیر تعامل", "ناقابلِ پلٹ تعامل", "گرماخارج تعامل", "تیز تعامل"], "A reversible reaction can go both ways."),
 ("9.1", "medium", "At dynamic equilibrium, the rate of the forward reaction is:", "متحرک توازن پر، آگے کے تعامل کی شرح ہوتی ہے:",
  ["Equal to the backward rate", "Greater than the backward rate", "Zero", "Less than the backward rate"], ["پیچھے کی شرح کے برابر", "پیچھے سے زیادہ", "صفر", "پیچھے سے کم"], "At equilibrium forward rate = backward rate."),
 ("9.3", "medium", "For the reaction N₂ + 3H₂ ⇌ 2NH₃, the equilibrium constant expression Kc is:", "تعامل ⟨N₂ + 3H₂ ⇌ 2NH₃⟩ کے لیے توازنی مستقل ⟨Kc⟩ کا اظہار ہے:",
  ["[NH₃]² / ([N₂][H₂]³)", "[N₂][H₂]³ / [NH₃]²", "[NH₃] / ([N₂][H₂])", "[N₂][H₂] / [NH₃]"], ["⟨[NH₃]² / ([N₂][H₂]³)⟩", "⟨[N₂][H₂]³ / [NH₃]²⟩", "⟨[NH₃] / ([N₂][H₂])⟩", "⟨[N₂][H₂] / [NH₃]⟩"], "Kc = products over reactants, each raised to its coefficient."),
], SHORT=[
 ("9.1", "easy", "Define a reversible reaction with one example.", "پلٹ پذیر تعامل کی تعریف ایک مثال سمیت کیجیے۔",
  "A reversible reaction is one in which products can react to re-form the reactants, so it proceeds in both directions, e.g. N₂ + 3H₂ ⇌ 2NH₃."),
 ("9.1", "medium", "What is dynamic equilibrium?", "متحرک توازن (dynamic equilibrium) کیا ہے؟",
  "Dynamic equilibrium is the state of a reversible reaction at which the forward and backward reactions occur at the same rate, so the concentrations of reactants and products stay constant although both reactions continue."),
 ("9.2", "medium", "State the law of mass action.", "کمیتِ عمل کا قانون (law of mass action) بیان کیجیے۔",
  "The law of mass action states that the rate of a chemical reaction is directly proportional to the product of the molar concentrations of the reactants, each raised to the power of its coefficient in the balanced equation."),
], LONG=[
 ("9.3", "hard", "Write the equilibrium constant (Kc) expression for the reaction 2SO₂ + O₂ ⇌ 2SO₃ and state its unit in terms of concentration.", "تعامل ⟨2SO₂ + O₂ ⇌ 2SO₃⟩ کے لیے توازنی مستقل ⟨Kc⟩ کا اظہار لکھیے اور ارتکاز کے لحاظ سے اس کی اکائی بتائیے۔",
  "Kc = [SO₃]² / ([SO₂]²[O₂]). Taking concentration in mol dm⁻³, the unit is (mol dm⁻³)² / ((mol dm⁻³)²(mol dm⁻³)) = (mol dm⁻³)⁻¹ = dm³ mol⁻¹."),
])

# ───────── Chapter 10: Acids, Bases and Salts ─────────
U[10] = dict(MCQ=[
 ("10.1", "easy", "According to Arrhenius, an acid produces which ion in water?", "ارہینیس کے مطابق تیزاب پانی میں کون سا آئن پیدا کرتا ہے؟",
  ["H⁺", "OH⁻", "Na⁺", "Cl⁻"], ["⟨H⁺⟩", "⟨OH⁻⟩", "⟨Na⁺⟩", "⟨Cl⁻⟩"], "An Arrhenius acid gives H⁺ (hydrogen) ions in water."),
 ("10.2", "easy", "The pH of a neutral solution at 25 °C is:", "⟨25 °C⟩ پر تعدیلی محلول کی ⟨pH⟩ ہوتی ہے:",
  ["7", "0", "14", "1"], ["⟨7⟩", "⟨0⟩", "⟨14⟩", "⟨1⟩"], "A neutral solution has pH 7."),
 ("10.1", "medium", "According to Brønsted–Lowry, a base is a:", "برونسٹڈ-لاؤری کے مطابق اساس ہے:",
  ["Proton acceptor", "Proton donor", "Electron donor", "Electron acceptor"], ["پروٹان قبول کرنے والا", "پروٹان دینے والا", "الیکٹران دینے والا", "الیکٹران قبول کرنے والا"], "A Brønsted–Lowry base accepts a proton (H⁺)."),
 ("10.2", "medium", "A solution with pH = 2 is:", "وہ محلول جس کی ⟨pH = 2⟩ ہو:",
  ["Strongly acidic", "Weakly basic", "Neutral", "Strongly basic"], ["شدید تیزابی", "ہلکی اساسی", "تعدیلی", "شدید اساسی"], "A low pH (2) means a strongly acidic solution."),
], SHORT=[
 ("10.1", "easy", "Define an acid and a base according to the Brønsted–Lowry concept.", "برونسٹڈ-لاؤری تصور کے مطابق تیزاب اور اساس کی تعریف کیجیے۔",
  "According to Brønsted–Lowry, an acid is a substance that donates a proton (H⁺) and a base is a substance that accepts a proton."),
 ("10.2", "medium", "What is the pH scale? Give the pH range of acids and bases.", "⟨pH⟩ پیمانہ کیا ہے؟ تیزاب اور اساس کی ⟨pH⟩ رینج لکھیے۔",
  "The pH scale measures acidity or basicity from 0 to 14. Acids have pH less than 7, a neutral solution has pH 7, and bases have pH greater than 7."),
 ("10.3", "medium", "What is a salt? How is it formed?", "نمک (salt) کیا ہے؟ یہ کیسے بنتا ہے؟",
  "A salt is an ionic compound formed when the hydrogen of an acid is replaced by a metal (or ammonium) ion; it is produced by the neutralization of an acid with a base, e.g. HCl + NaOH → NaCl + H₂O."),
], LONG=[
 ("10.2", "hard", "A solution has a hydrogen-ion concentration [H⁺] = 1×10⁻³ mol dm⁻³. Calculate its pH and state whether it is acidic or basic.", "ایک محلول میں ہائیڈروجن آئن کا ارتکاز ⟨[H⁺] = 1×10⁻³ mol dm⁻³⟩ ہے۔ اس کی ⟨pH⟩ معلوم کیجیے اور بتائیے یہ تیزابی ہے یا اساسی۔",
  "pH = −log[H⁺] = −log(1×10⁻³) = 3. Since the pH (3) is less than 7, the solution is acidic."),
])

# ───────── Chapter 11: Organic Chemistry ─────────
U[11] = dict(MCQ=[
 ("11.1", "easy", "Organic chemistry is the study of the compounds of:", "نامیاتی کیمیا کس کے مرکبات کا مطالعہ ہے؟",
  ["Carbon", "Sodium", "Oxygen", "Iron"], ["کاربن", "سوڈیم", "آکسیجن", "لوہا"], "Organic chemistry deals with carbon compounds."),
 ("11.4", "medium", "The general formula of alkanes is:", "الکینز (alkanes) کا عام فارمولا ہے:",
  ["CₙH₂ₙ₊₂", "CₙH₂ₙ", "CₙH₂ₙ₋₂", "CₙHₙ"], ["⟨CₙH₂ₙ₊₂⟩", "⟨CₙH₂ₙ⟩", "⟨CₙH₂ₙ₋₂⟩", "⟨CₙHₙ⟩"], "Saturated hydrocarbons (alkanes) have the general formula CₙH₂ₙ₊₂."),
 ("11.5", "medium", "The functional group –OH is present in:", "فعلی گروہ ⟨–OH⟩ کس میں پایا جاتا ہے؟",
  ["Alcohols", "Carboxylic acids", "Aldehydes", "Ketones"], ["الکحل (alcohols)", "کاربوکسل تیزاب", "ایلڈیہائیڈ", "کیٹون"], "The hydroxyl group –OH is the functional group of alcohols."),
], SHORT=[
 ("11.1", "easy", "What is organic chemistry?", "نامیاتی کیمیا کیا ہے؟",
  "Organic chemistry is the branch of chemistry that deals with the compounds of carbon, especially hydrocarbons and their derivatives."),
 ("11.5", "medium", "What is a functional group? Give one example.", "فعلی گروہ (functional group) کیا ہے؟ ایک مثال دیجیے۔",
  "A functional group is an atom or group of atoms that gives an organic compound its characteristic chemical properties, e.g. the hydroxyl group –OH in alcohols."),
 ("11.2", "medium", "Name two natural sources of organic compounds.", "نامیاتی مرکبات کے دو قدرتی ذرائع کے نام لکھیے۔",
  "Petroleum (crude oil) and natural gas; coal and living organisms (plants and animals) are also sources of organic compounds."),
], LONG=[])

# ───────── Chapter 12: Hydrocarbons ─────────
U[12] = dict(MCQ=[
 ("12.1", "easy", "Compounds containing only carbon and hydrogen are called:", "صرف کاربن اور ہائیڈروجن پر مشتمل مرکبات کہلاتے ہیں:",
  ["Hydrocarbons", "Carbohydrates", "Oxides", "Halides"], ["ہائیڈرو کاربن", "کاربوہائیڈریٹ", "آکسائیڈ", "ہیلائیڈ"], "Hydrocarbons contain only carbon and hydrogen."),
 ("12.2", "medium", "Alkanes are also called ... hydrocarbons:", "الکینز کو ... ہائیڈرو کاربن بھی کہتے ہیں:",
  ["Saturated", "Unsaturated", "Aromatic", "Cyclic"], ["سیر شدہ (saturated)", "غیر سیر شدہ", "خوشبو دار", "حلقوی"], "Alkanes have only single bonds, so they are saturated."),
 ("12.3", "medium", "The general formula CₙH₂ₙ represents:", "عام فارمولا ⟨CₙH₂ₙ⟩ ظاہر کرتا ہے:",
  ["Alkenes", "Alkanes", "Alkynes", "Alcohols"], ["الکائنز (alkenes)", "الکینز (alkanes)", "الکائینز (alkynes)", "الکحل"], "Alkenes (one double bond) have the formula CₙH₂ₙ."),
], SHORT=[
 ("12.2", "easy", "Differentiate between saturated and unsaturated hydrocarbons.", "سیر شدہ اور غیر سیر شدہ ہائیڈرو کاربن میں فرق واضح کیجیے۔",
  "Saturated hydrocarbons (alkanes) contain only single carbon–carbon bonds; unsaturated hydrocarbons contain one or more double (alkenes) or triple (alkynes) carbon–carbon bonds."),
 ("12.3", "medium", "Write the general formulae of alkanes, alkenes and alkynes.", "الکینز، الکائنز اور الکائینز کے عام فارمولے لکھیے۔",
  "Alkanes: CₙH₂ₙ₊₂; alkenes: CₙH₂ₙ; alkynes: CₙH₂ₙ₋₂."),
], LONG=[
 ("12.2", "medium", "What are alkanes? Write the names and formulae of the first three alkanes.", "الکینز (alkanes) کیا ہیں؟ پہلے تین الکینز کے نام اور فارمولے لکھیے۔",
  "Alkanes are saturated hydrocarbons containing only single C–C bonds, with the general formula CₙH₂ₙ₊₂. The first three are: methane CH₄, ethane C₂H₆, and propane C₃H₈."),
])

# ───────── Chapter 13: Biochemistry ─────────
U[13] = dict(MCQ=[
 ("13.1", "easy", "Sugars and starch are examples of:", "شکر اور نشاستہ کس کی مثالیں ہیں؟",
  ["Carbohydrates", "Proteins", "Lipids", "Vitamins"], ["کاربوہائیڈریٹ", "لحمیات", "چکنائیاں", "حیاتین"], "Sugars and starch are carbohydrates."),
 ("13.2", "medium", "The building blocks (monomers) of proteins are:", "لحمیات کی بنیادی اکائیاں (monomers) ہیں:",
  ["Amino acids", "Fatty acids", "Glucose units", "Nucleotides"], ["امینو ایسڈ", "چکنائی تیزاب", "گلوکوز اکائیاں", "نیوکلیوٹائیڈ"], "Proteins are made of amino acids."),
 ("13.5", "medium", "A deficiency of vitamin C causes:", "حیاتین ⟨C⟩ کی کمی سے ہوتا ہے:",
  ["Scurvy", "Night blindness", "Rickets", "Goitre"], ["اسکروی", "رتوندھی", "سوکھا (rickets)", "گلھڑ"], "Lack of vitamin C causes scurvy."),
], SHORT=[
 ("13.1", "easy", "Name the main classes of biomolecules.", "حیاتی سالمات کی بڑی اقسام کے نام لکھیے۔",
  "Carbohydrates, proteins, lipids (fats) and nucleic acids; vitamins are also important biomolecules."),
 ("13.3", "medium", "What are lipids? State one function.", "چکنائیاں (lipids) کیا ہیں؟ ان کا ایک کام بتائیے۔",
  "Lipids are organic compounds (fats and oils) made of fatty acids and glycerol; they store energy, form part of cell membranes and protect body organs."),
], LONG=[])

# ───────── Chapter 14: Environmental Chemistry-I (The Atmosphere) ─────────
U[14] = dict(MCQ=[
 ("14.1", "easy", "The most abundant gas in the Earth's atmosphere is:", "زمین کی فضا میں سب سے زیادہ پائی جانے والی گیس ہے:",
  ["Nitrogen", "Oxygen", "Carbon dioxide", "Argon"], ["⟨نائٹروجن (N₂)⟩", "⟨آکسیجن (O₂)⟩", "⟨کاربن ڈائی آکسائیڈ (CO₂)⟩", "⟨آرگن (Ar)⟩"], "Nitrogen makes up about 78% of the atmosphere."),
 ("14.4", "medium", "Acid rain is mainly caused by oxides of:", "تیزابی بارش بنیادی طور پر ... کے آکسائیڈز سے ہوتی ہے:",
  ["Sulphur and nitrogen", "Carbon and hydrogen", "Oxygen and helium", "Sodium and potassium"], ["سلفر اور نائٹروجن", "کاربن اور ہائیڈروجن", "آکسیجن اور ہیلیم", "سوڈیم اور پوٹاشیم"], "SO₂ and NOₓ dissolve in rain to form acids."),
 ("14.5", "medium", "The ozone layer protects the Earth from harmful:", "اوزون کی تہہ زمین کو کس نقصان دہ چیز سے بچاتی ہے؟",
  ["Ultraviolet radiation", "Infrared radiation", "Sound waves", "Visible light"], ["بالائے بنفشی شعاعیں", "زیریں سرخ شعاعیں", "صوتی لہریں", "مرئی روشنی"], "The ozone layer absorbs harmful ultraviolet (UV) radiation."),
], SHORT=[
 ("14.1", "easy", "What is the composition of the atmosphere (main gases)?", "فضا کی ترکیب (بڑی گیسیں) کیا ہے؟",
  "The atmosphere is mainly nitrogen (about 78%) and oxygen (about 21%), with small amounts of argon, carbon dioxide and traces of other gases and water vapour."),
 ("14.4", "medium", "What causes acid rain and state one of its harmful effects.", "تیزابی بارش کس سے ہوتی ہے اور اس کا ایک نقصان دہ اثر بتائیے۔",
  "Acid rain is caused by sulphur dioxide and nitrogen oxides (from burning fossil fuels) dissolving in rainwater to form acids; it damages buildings, soil, forests and aquatic life."),
], LONG=[
 ("14.4", "medium", "What are air pollutants? Name any three and state their harmful effects.", "فضائی آلودہ کار (air pollutants) کیا ہیں؟ کوئی تین نام اور ان کے نقصان دہ اثرات بیان کیجیے۔",
  "Air pollutants are harmful substances released into the air. Carbon monoxide (CO) is poisonous and reduces oxygen in the blood; sulphur dioxide (SO₂) and nitrogen oxides (NOₓ) cause acid rain and breathing problems; carbon dioxide (CO₂) in excess causes the greenhouse effect and global warming; and chlorofluorocarbons (CFCs) damage the ozone layer."),
])

# ───────── Chapter 15: Environmental Chemistry-II (Water) ─────────
U[15] = dict(MCQ=[
 ("15.2", "easy", "Water is often called the 'universal' because it:", "پانی کو اکثر 'عالمگیر' کہا جاتا ہے کیونکہ یہ:",
  ["Solvent", "Acid", "Base", "Fuel"], ["محلل (solvent)", "تیزاب", "اساس", "ایندھن"], "Water dissolves so many substances that it is called the universal solvent."),
 ("15.3", "medium", "Water that does not easily form lather with soap is called:", "وہ پانی جو صابن کے ساتھ آسانی سے جھاگ نہ بنائے، کہلاتا ہے:",
  ["Hard water", "Soft water", "Distilled water", "Pure water"], ["کھارا پانی (hard water)", "نرم پانی", "تقطیر شدہ پانی", "خالص پانی"], "Hard water does not lather easily with soap."),
 ("15.4", "medium", "Hardness of water is mainly caused by dissolved salts of:", "پانی کی سختی بنیادی طور پر کن کے حل شدہ نمکیات سے ہوتی ہے؟",
  ["Calcium and magnesium", "Sodium and potassium", "Iron and copper", "Lead and zinc"], ["کیلشیم اور میگنیشیم", "سوڈیم اور پوٹاشیم", "لوہا اور تانبا", "سیسہ اور زنک"], "Dissolved calcium and magnesium salts make water hard."),
], SHORT=[
 ("15.3", "easy", "Differentiate between hard water and soft water.", "کھارے اور نرم پانی میں فرق واضح کیجیے۔",
  "Hard water contains dissolved calcium and magnesium salts and does not easily form lather with soap; soft water is free of these salts and lathers easily with soap."),
 ("15.5", "medium", "Name any two methods of removing hardness of water.", "پانی کی سختی دور کرنے کے کوئی دو طریقے لکھیے۔",
  "Temporary hardness can be removed by boiling or by adding slaked lime (Clark's method); permanent hardness can be removed by adding washing soda or by the ion-exchange (zeolite) method."),
], LONG=[
 ("15.5", "medium", "What is hardness of water? Explain temporary and permanent hardness and how each is removed.", "پانی کی سختی کیا ہے؟ عارضی اور مستقل سختی اور ہر ایک کو دور کرنے کا طریقہ بیان کیجیے۔",
  "Hardness of water is its inability to form lather easily with soap, caused by dissolved calcium and magnesium salts. Temporary hardness is due to bicarbonates of calcium and magnesium and is removed by boiling or by adding slaked lime. Permanent hardness is due to sulphates and chlorides of calcium and magnesium and is removed by adding washing soda (sodium carbonate) or by the ion-exchange (zeolite) method."),
])

# ───────── Chapter 16: Chemical Industries ─────────
U[16] = dict(MCQ=[
 ("16.1", "easy", "The process of extracting a metal from its ore is called:", "کسی دھات کو اس کی کچ دھات سے نکالنے کا عمل کہلاتا ہے:",
  ["Metallurgy", "Electrolysis", "Distillation", "Filtration"], ["دھات کاری (metallurgy)", "برقی تجزیہ", "تقطیر", "چھاننا"], "Metallurgy is the extraction and processing of metals from ores."),
 ("16.2", "medium", "The Solvay process is used to manufacture:", "سالوے کا عمل کس کی تیاری کے لیے استعمال ہوتا ہے؟",
  ["Sodium carbonate", "Sulphuric acid", "Ammonia", "Urea"], ["⟨سوڈیم کاربونیٹ (Na₂CO₃)⟩", "گندھک کا تیزاب", "امونیا", "یوریا"], "The Solvay process manufactures sodium carbonate (washing soda)."),
 ("16.3", "medium", "Urea is widely used as a:", "یوریا بڑے پیمانے پر استعمال ہوتا ہے بطور:",
  ["Fertilizer", "Fuel", "Medicine", "Metal"], ["کھاد (fertilizer)", "ایندھن", "دوا", "دھات"], "Urea is a nitrogen-rich fertilizer."),
], SHORT=[
 ("16.1", "easy", "What is metallurgy?", "دھات کاری (metallurgy) کیا ہے؟",
  "Metallurgy is the branch of chemistry and industry concerned with extracting metals from their ores and refining them for use."),
 ("16.4", "medium", "What is petroleum? Name any two products obtained from it.", "پٹرولیم (petroleum) کیا ہے؟ اس سے حاصل ہونے والی کوئی دو مصنوعات کے نام لکھیے۔",
  "Petroleum (crude oil) is a natural mixture of hydrocarbons found underground; by fractional distillation it gives products such as petrol, diesel, kerosene oil, LPG and lubricating oil (any two)."),
], LONG=[
 ("16.2", "medium", "Give an outline of the Solvay process for the manufacture of sodium carbonate.", "سوڈیم کاربونیٹ کی تیاری کے لیے سالوے کے عمل کا خاکہ بیان کیجیے۔",
  "In the Solvay process, ammonia and carbon dioxide are passed into a concentrated solution of sodium chloride (brine). Ammonium bicarbonate forms and reacts with the salt to give sodium bicarbonate, which is only slightly soluble and separates out. The sodium bicarbonate is then heated (calcined) to produce sodium carbonate, water and carbon dioxide (which is reused). Ammonia is also recovered and reused, making the process economical."),
])

# ───────── More questions for the BBISE paper layout (Dec 2026) ─────────
# The BBISE SSC Chemistry 10th paper (annual 2023 and 2024, 63 marks) has Q1 (b) "fill in the blanks" (5 x 1),
# Q2 any 10 of 12-13 short answers (x 3) and Part III any 3 of 5 detailed questions (x 6). BLANK items are
# (sec, diff, q_en, q_ur, ans) with ______ for the blank.
MORE = {
 9: dict(BLANK=[
  ("9.1", "easy", "At dynamic equilibrium, the rates of the forward and reverse reactions are ______.", "متحرک توازن پر آگے اور پیچھے کے تعاملات کی شرحیں ______ ہوتی ہیں۔", "equal"),
  ("9.1", "easy", "A reaction that proceeds in one direction only and goes to completion is called an ______ reaction.", "وہ تعامل جو صرف ایک سمت میں چلے اور مکمل ہو جائے، ______ تعامل کہلاتا ہے۔", "irreversible"),
  ("9.2", "medium", "The law of mass action was put forward by Guldberg and ______.", "قانونِ عمل کمیت گلڈبرگ اور ______ نے پیش کیا۔", "Waage"),
 ], SHORT=[
  ("9.3", "medium", "Write the equilibrium constant (Kc) expression for the reaction H₂ + I₂ ⇌ 2HI.", "تعامل ⟨H₂ + I₂ ⇌ 2HI⟩ کے لیے توازنی مستقل ⟨(Kc)⟩ کا اظہار لکھیے۔",
   "Kc = [HI]² / ([H₂][I₂]). Here Kc has no unit because the number of moles is the same on both sides."),
  ("9.4", "medium", "What does a very large value of Kc tell us about a reaction?", "⟨Kc⟩ کی بہت بڑی قدر کسی تعامل کے بارے میں کیا بتاتی ہے؟",
   "A very large Kc means that at equilibrium the concentration of products is much greater than that of reactants, so the forward reaction goes almost to completion."),
 ], LONG=[
  ("9.1", "medium", "What are reversible and irreversible reactions? Explain dynamic equilibrium with the help of an example.", "پلٹ پذیر اور ناقابلِ پلٹ تعاملات کیا ہیں؟ متحرک توازن کی وضاحت ایک مثال کی مدد سے کیجیے۔",
   "An irreversible reaction goes in one direction only and goes to completion, e.g. burning of wood. A reversible reaction goes in both directions; the products can react to re-form the reactants, e.g. N₂ + 3H₂ ⇌ 2NH₃. In a closed vessel the forward rate is high at first and falls as reactants are used up, while the reverse rate rises as products form. When the two rates become equal, the amounts of reactants and products stop changing. This state is called dynamic equilibrium: it is dynamic because both reactions are still going on at the same rate. Example: H₂ + I₂ ⇌ 2HI in a closed flask, where the purple colour of iodine stops changing at equilibrium."),
  ("9.4", "medium", "Explain the importance of the equilibrium constant. How does the value of Kc help to predict the direction and extent of a reaction?", "توازنی مستقل کی اہمیت بیان کیجیے۔ ⟨Kc⟩ کی قدر تعامل کی سمت اور حد کی پیش گوئی میں کیسے مدد دیتی ہے؟",
   "Kc tells us how far a reaction goes and in which direction it moves. Extent: a very large Kc means products are favoured and the reaction goes nearly to completion; a very small Kc means reactants are favoured and very little product forms; a moderate Kc means both reactants and products are present in comparable amounts. Direction: the reaction quotient Qc is worked out from the concentrations at any moment. If Qc < Kc the reaction moves forward, if Qc > Kc it moves backward, and if Qc = Kc the system is at equilibrium. Kc can also be used to work out the equilibrium concentrations of substances."),
 ]),
 10: dict(BLANK=[
  ("10.2", "easy", "A solution with pH 7 is ______.", "جس محلول کی ⟨pH 7⟩ ہو وہ ______ ہوتا ہے۔", "neutral"),
  ("10.1", "easy", "According to Arrhenius, an acid gives ______ ions in water.", "آرہینیئس کے مطابق تیزاب پانی میں ______ آئن دیتا ہے۔", "hydrogen (H⁺)"),
  ("10.3", "easy", "The reaction of an acid with a base to form salt and water is called ______.", "تیزاب اور اساس کا تعامل جس سے نمک اور پانی بنیں، ______ کہلاتا ہے۔", "neutralization"),
 ], SHORT=[
  ("10.1", "easy", "State the Arrhenius concept of acids and bases.", "تیزاب اور اساس کا آرہینیئس کا تصور بیان کیجیے۔",
   "An Arrhenius acid gives hydrogen ions (H⁺) in water, e.g. HCl; an Arrhenius base gives hydroxide ions (OH⁻) in water, e.g. NaOH."),
  ("10.3", "easy", "What is a neutralization reaction? Write one equation.", "تعدیلی تعامل (neutralization) کیا ہے؟ ایک مساوات لکھیے۔",
   "Neutralization is the reaction of an acid with a base to form a salt and water, e.g. HCl + NaOH → NaCl + H₂O."),
 ], LONG=[
  ("10.1", "medium", "Explain the Arrhenius and Lewis concepts of acids and bases with one example of each.", "تیزاب اور اساس کے آرہینیئس اور لیوس کے تصورات ایک ایک مثال کے ساتھ بیان کیجیے۔",
   "Arrhenius concept: an acid is a substance that gives hydrogen ions (H⁺) in water, e.g. HCl → H⁺ + Cl⁻; a base gives hydroxide ions (OH⁻) in water, e.g. NaOH → Na⁺ + OH⁻. Its limitation is that it applies only to water solutions. Lewis concept: an acid is an electron-pair acceptor and a base is an electron-pair donor. For example, in BF₃ + NH₃ → F₃B←NH₃, ammonia donates its lone pair (Lewis base) and boron trifluoride accepts it (Lewis acid). The Lewis concept also covers reactions that do not involve H⁺ ions."),
  ("10.3", "medium", "What are salts? Describe any two methods for the preparation of salts with equations.", "نمکیات کیا ہیں؟ نمکیات کی تیاری کے کوئی دو طریقے مساواتوں کے ساتھ بیان کیجیے۔",
   "A salt is an ionic compound formed when the hydrogen ion of an acid is replaced by a metal ion or ammonium ion, e.g. NaCl. Methods (any two): (1) Acid and base (neutralization): HCl + NaOH → NaCl + H₂O. (2) Acid and metal: Zn + H₂SO₄ → ZnSO₄ + H₂. (3) Acid and carbonate: CaCO₃ + 2HCl → CaCl₂ + H₂O + CO₂. (4) Acid and metal oxide: CuO + H₂SO₄ → CuSO₄ + H₂O. (5) Precipitation from two solutions: AgNO₃ + NaCl → AgCl↓ + NaNO₃."),
 ]),
 11: dict(BLANK=[
  ("11.1", "easy", "The first organic compound prepared in a laboratory by Wöhler was ______.", "ووہلر نے تجربہ گاہ میں جو پہلا نامیاتی مرکب تیار کیا وہ ______ تھا۔", "urea"),
  ("11.5", "easy", "The functional group of alcohols is ______.", "الکحلز کا فنکشنل گروپ ______ ہے۔", "hydroxyl (–OH)"),
  ("11.2", "medium", "Coal is formed from the remains of ______ buried under the earth for millions of years.", "کوئلہ ان ______ کی باقیات سے بنتا ہے جو کروڑوں سال زمین میں دبے رہے۔", "plants (trees)"),
 ], SHORT=[
  ("11.4", "easy", "What is an alkyl radical? Give one example.", "الکائل ریڈیکل کیا ہے؟ ایک مثال دیجیے۔",
   "An alkyl radical is the group left when one hydrogen atom is removed from an alkane, e.g. methyl (–CH₃) from methane."),
  ("11.3", "easy", "Give any two uses of organic compounds.", "نامیاتی مرکبات کے کوئی دو استعمالات بتائیے۔",
   "Organic compounds are used as fuels (natural gas, petrol), food (carbohydrates, proteins, fats), clothing (cotton, nylon), medicines and plastics (any two)."),
 ], LONG=[
  ("11.5", "medium", "What is meant by a functional group? Explain any four functional groups with one example each.", "فنکشنل گروپ سے کیا مراد ہے؟ کوئی چار فنکشنل گروپ ایک ایک مثال کے ساتھ بیان کیجیے۔",
   "A functional group is an atom or group of atoms in an organic molecule that decides its characteristic chemical properties. Examples (any four): (1) Hydroxyl group –OH in alcohols, e.g. ethanol CH₃CH₂OH. (2) Aldehyde group –CHO, e.g. methanal (formaldehyde) HCHO. (3) Ketone group >C=O, e.g. propanone (acetone) CH₃COCH₃. (4) Carboxyl group –COOH in carboxylic acids, e.g. ethanoic (acetic) acid CH₃COOH. (5) Amino group –NH₂ in amines, e.g. methylamine CH₃NH₂. (6) Halo group –X in alkyl halides, e.g. chloromethane CH₃Cl. (7) Ester group –COOR, e.g. ethyl ethanoate CH₃COOC₂H₅."),
  ("11.1", "medium", "Describe the general characteristics of organic compounds.", "نامیاتی مرکبات کی عمومی خصوصیات بیان کیجیے۔",
   "(1) All organic compounds contain carbon, usually with hydrogen and often oxygen, nitrogen, halogens etc. (2) They are mostly covalent compounds. (3) Most are insoluble in water but dissolve in organic solvents such as alcohol, ether and benzene. (4) They generally have low melting and boiling points. (5) Most are combustible and burn to give carbon dioxide and water. (6) Their reactions are usually slow. (7) They are poor conductors of electricity. (8) Carbon can form long chains and rings (catenation), so organic compounds are very large in number, and many show isomerism."),
  ("11.2", "medium", "Describe coal as a source of organic compounds. Name the types of coal and give their approximate carbon content.", "نامیاتی مرکبات کے ماخذ کے طور پر کوئلے کو بیان کیجیے۔ کوئلے کی اقسام کے نام اور ان میں کاربن کی تقریبی مقدار بتائیے۔",
   "Coal is a black solid fuel formed from the remains of plants buried under the earth for millions of years, under high pressure and temperature, in the absence of air (carbonization). Types of coal and approximate carbon content: peat about 60%, lignite about 70%, bituminous (soft coal) about 80%, anthracite (hard coal) about 90%. When coal is heated strongly in the absence of air (destructive distillation) it gives coke, coal gas, ammoniacal liquor and coal tar; coal tar is a source of many organic compounds such as benzene, toluene, phenol and naphthalene, used to make dyes, drugs and plastics."),
 ]),
 12: dict(BLANK=[
  ("12.3", "easy", "Alkenes contain at least one carbon–carbon ______ bond.", "الکینز میں کم از کم ایک کاربن کاربن ______ بانڈ ہوتا ہے۔", "double"),
  ("12.4", "easy", "Ethyne is commonly known as ______.", "ایتھائن کو عام طور پر ______ کہتے ہیں۔", "acetylene"),
  ("12.4", "medium", "The general formula of alkynes is ______.", "الکائنز کا عمومی فارمولا ______ ہے۔", "CₙH₂ₙ₋₂"),
 ], SHORT=[
  ("12.3", "medium", "How is ethene prepared from ethanol? Write the equation.", "ایتھانول سے ایتھین کیسے تیار کی جاتی ہے؟ مساوات لکھیے۔",
   "Ethene is prepared by heating ethanol with excess concentrated sulphuric acid at about 170 °C (dehydration): CH₃CH₂OH → CH₂=CH₂ + H₂O."),
  ("12.4", "easy", "Give any two uses of ethyne (acetylene).", "ایتھائن (ایسیٹیلین) کے کوئی دو استعمالات بتائیے۔",
   "Ethyne is used in the oxy-acetylene flame for welding and cutting metals, for ripening fruits, and for making plastics such as PVC and other organic compounds (any two)."),
 ], LONG=[
  ("12.4", "medium", "What are alkynes? Describe the preparation of ethyne and any two of its chemical reactions.", "الکائنز کیا ہیں؟ ایتھائن کی تیاری اور اس کے کوئی دو کیمیائی تعاملات بیان کیجیے۔",
   "Alkynes are unsaturated hydrocarbons that contain at least one carbon–carbon triple bond; general formula CₙH₂ₙ₋₂. Preparation of ethyne: (1) by adding water to calcium carbide: CaC₂ + 2H₂O → HC≡CH + Ca(OH)₂; or (2) by heating 1,2-dibromoethane with alcoholic KOH: BrCH₂CH₂Br + 2KOH → HC≡CH + 2KBr + 2H₂O. Reactions (any two): (a) Hydrogenation with Ni catalyst: HC≡CH + H₂ → CH₂=CH₂, and further to ethane. (b) Halogenation: HC≡CH + 2Br₂ → CHBr₂–CHBr₂ (the red-brown colour of bromine water disappears). (c) Combustion: 2C₂H₂ + 5O₂ → 4CO₂ + 2H₂O + heat, used in the oxy-acetylene flame. (d) Oxidation with KMnO₄ gives oxalic acid."),
  ("12.3", "medium", "What are alkenes? Describe the preparation of ethene and any two of its chemical reactions.", "الکینز کیا ہیں؟ ایتھین کی تیاری اور اس کے کوئی دو کیمیائی تعاملات بیان کیجیے۔",
   "Alkenes are unsaturated hydrocarbons that contain at least one carbon–carbon double bond; general formula CₙH₂ₙ. Preparation of ethene: (1) dehydration of ethanol with excess concentrated H₂SO₄ at about 170 °C: CH₃CH₂OH → CH₂=CH₂ + H₂O; or (2) dehydrohalogenation of ethyl bromide with alcoholic KOH: CH₃CH₂Br + KOH → CH₂=CH₂ + KBr + H₂O. Reactions (any two): (a) Hydrogenation with Ni catalyst: CH₂=CH₂ + H₂ → CH₃–CH₃. (b) Halogenation: CH₂=CH₂ + Br₂ → BrCH₂–CH₂Br (bromine water is decolourized; a test for unsaturation). (c) Combustion: C₂H₄ + 3O₂ → 2CO₂ + 2H₂O. (d) Oxidation with cold dilute KMnO₄ gives ethylene glycol and the purple colour disappears."),
 ]),
 13: dict(BLANK=[
  ("13.1", "easy", "Glucose and fructose are examples of ______.", "گلوکوز اور فرکٹوز ______ کی مثالیں ہیں۔", "monosaccharides"),
  ("13.2", "easy", "Proteins are polymers of ______.", "پروٹینز ______ کے پولیمر ہیں۔", "amino acids"),
  ("13.5", "medium", "Deficiency of vitamin D causes ______ in children.", "وٹامن ڈی کی کمی سے بچوں میں ______ ہو جاتی ہے۔", "rickets"),
 ], SHORT=[
  ("13.1", "easy", "What are carbohydrates? Give two examples.", "کاربوہائیڈریٹس کیا ہیں؟ دو مثالیں دیجیے۔",
   "Carbohydrates are compounds of carbon, hydrogen and oxygen (polyhydroxy aldehydes or ketones) that give energy, e.g. glucose, sucrose and starch."),
  ("13.4", "easy", "Name the two types of nucleic acids.", "نیوکلیئک ایسڈز کی دو اقسام کے نام لکھیے۔",
   "The two types are deoxyribonucleic acid (DNA) and ribonucleic acid (RNA)."),
  ("13.5", "medium", "Differentiate between fat-soluble and water-soluble vitamins with examples.", "چربی میں حل پذیر اور پانی میں حل پذیر وٹامنز میں مثالوں کے ساتھ فرق بیان کیجیے۔",
   "Fat-soluble vitamins (A, D, E and K) dissolve in fats and can be stored in the body; water-soluble vitamins (B-complex and C) dissolve in water, are not stored and must be taken daily."),
 ], LONG=[
  ("13.1", "medium", "What are carbohydrates? Describe monosaccharides, oligosaccharides and polysaccharides with examples.", "کاربوہائیڈریٹس کیا ہیں؟ مونوسیکرائیڈز، اولیگوسیکرائیڈز اور پولی سیکرائیڈز مثالوں کے ساتھ بیان کیجیے۔",
   "Carbohydrates are polyhydroxy aldehydes or ketones, or compounds that give them on hydrolysis; they contain carbon, hydrogen and oxygen and are the main source of energy. (1) Monosaccharides are the simplest sugars and cannot be hydrolysed further; they are sweet, crystalline and soluble in water, e.g. glucose and fructose (C₆H₁₂O₆). (2) Oligosaccharides give 2 to 9 monosaccharide units on hydrolysis; the most common are disaccharides such as sucrose (C₁₂H₂₂O₁₁), which gives glucose and fructose, maltose and lactose. They are sweet and soluble in water. (3) Polysaccharides are made of a large number of monosaccharide units; they are not sweet and are mostly insoluble in water, e.g. starch, cellulose and glycogen. Starch stores energy in plants and cellulose forms plant cell walls."),
  ("13.2", "medium", "What are proteins? Describe their sources and their importance for the human body.", "پروٹینز کیا ہیں؟ ان کے ذرائع اور انسانی جسم کے لیے ان کی اہمیت بیان کیجیے۔",
   "Proteins are large molecules (polymers) made of amino acids joined by peptide bonds; they contain carbon, hydrogen, oxygen and nitrogen, and some contain sulphur. Sources: meat, fish, eggs, milk and cheese (animal sources), and pulses, beans, nuts and cereals (plant sources). Importance: (1) they build and repair body tissues such as muscles, skin and hair; (2) enzymes are proteins and speed up body reactions; (3) some hormones such as insulin are proteins; (4) haemoglobin carries oxygen; (5) antibodies that fight disease are proteins; (6) they can also give energy."),
  ("13.3", "medium", "What are lipids? Describe their sources and uses.", "لپڈز کیا ہیں؟ ان کے ذرائع اور استعمالات بیان کیجیے۔",
   "Lipids are fats and oils; they are esters of fatty acids and glycerol, are insoluble in water and soluble in organic solvents. Fats are solid at room temperature and oils are liquid. Sources: animal sources such as butter, ghee, cream, meat and fish oil; plant sources such as seeds of cotton, sunflower, mustard, olive and coconut. Uses: (1) they give about twice as much energy per gram as carbohydrates; (2) they are stored under the skin and insulate the body; (3) they protect organs; (4) they form part of cell membranes; (5) they help absorb fat-soluble vitamins A, D, E and K; (6) they are used to make soap, ghee and cooking oil."),
 ]),
 14: dict(BLANK=[
  ("14.1", "easy", "The percentage of nitrogen in dry air is about ______.", "خشک ہوا میں نائٹروجن کی مقدار تقریباً ______ ہے۔", "78%"),
  ("14.2", "medium", "The ozone layer lies in the ______.", "اوزون کی تہہ ______ میں پائی جاتی ہے۔", "stratosphere"),
  ("14.5", "medium", "Depletion of the ozone layer is mainly caused by ______.", "اوزون کی تہہ میں کمی بنیادی طور پر ______ کی وجہ سے ہوتی ہے۔", "chlorofluorocarbons (CFCs)"),
 ], SHORT=[
  ("14.2", "easy", "Name the layers of the atmosphere.", "فضا کی تہوں کے نام لکھیے۔",
   "Starting from the Earth: troposphere, stratosphere, mesosphere and thermosphere (followed by the exosphere)."),
  ("14.5", "easy", "Why is the ozone layer important for life on Earth?", "زمین پر زندگی کے لیے اوزون کی تہہ کیوں اہم ہے؟",
   "The ozone layer absorbs most of the Sun's harmful ultraviolet radiation, which would otherwise cause skin cancer, eye damage and harm to plants and animals."),
 ], LONG=[
  ("14.4", "medium", "What is acid rain? Explain how it is formed and describe its effects.", "تیزابی بارش کیا ہے؟ وضاحت کیجیے کہ یہ کیسے بنتی ہے اور اس کے اثرات بیان کیجیے۔",
   "Acid rain is rain whose pH is below about 5.6 because acids are dissolved in it. Formation: burning of coal and petroleum in factories, power stations and vehicles releases sulphur dioxide and oxides of nitrogen. In the air, SO₂ is oxidized to SO₃, which dissolves in rainwater to give sulphuric acid (SO₃ + H₂O → H₂SO₄); nitrogen dioxide dissolves to give nitric acid (4NO₂ + O₂ + 2H₂O → 4HNO₃). Effects: (1) it corrodes buildings, statues and metal structures, especially those of marble and limestone; (2) it makes lakes and rivers acidic and kills fish and other aquatic life; (3) it washes nutrients out of soil and damages crops and forests; (4) it releases toxic metals such as aluminium into water; (5) it irritates the eyes and causes breathing problems in humans."),
  ("14.5", "medium", "What is the ozone layer? Explain how it is depleted and describe the effects of its depletion.", "اوزون کی تہہ کیا ہے؟ وضاحت کیجیے کہ اس میں کمی کیسے ہوتی ہے اور اس کمی کے اثرات بیان کیجیے۔",
   "The ozone layer is a layer of ozone gas (O₃) in the stratosphere that absorbs most of the Sun's harmful ultraviolet (UV) radiation. Depletion: chlorofluorocarbons (CFCs) used in refrigerators, air conditioners and aerosol sprays rise to the stratosphere, where UV light breaks them to give chlorine atoms. A chlorine atom reacts with ozone (Cl + O₃ → ClO + O₂), and ClO reacts with an oxygen atom to set the chlorine free again (ClO + O → Cl + O₂), so one chlorine atom can destroy thousands of ozone molecules. Effects: more UV radiation reaches the Earth, causing skin cancer, sunburn and eye cataracts, weakening the immune system, reducing crop yields and harming aquatic life."),
 ]),
 15: dict(BLANK=[
  ("15.2", "easy", "Water is called a universal ______.", "پانی کو ہمہ گیر ______ کہا جاتا ہے۔", "solvent"),
  ("15.4", "medium", "Temporary hardness of water is caused by dissolved ______ of calcium and magnesium.", "پانی کی عارضی سختی کیلشیم اور میگنیشیم کے حل شدہ ______ کی وجہ سے ہوتی ہے۔", "bicarbonates (hydrogencarbonates)"),
  ("15.5", "medium", "Permanent hardness of water can be removed by adding ______ (washing soda).", "پانی کی مستقل سختی ______ (کپڑے دھونے کا سوڈا) ملا کر دور کی جاتی ہے۔", "sodium carbonate (Na₂CO₃)"),
 ], SHORT=[
  ("15.2", "easy", "Why is water called a universal solvent?", "پانی کو ہمہ گیر محلل کیوں کہا جاتا ہے؟",
   "Water dissolves more substances than any other liquid because its molecules are polar and can surround ions and form hydrogen bonds with polar molecules."),
  ("15.7", "easy", "Name any two waterborne diseases.", "پانی سے پھیلنے والی کوئی دو بیماریوں کے نام لکھیے۔",
   "Cholera, typhoid, diarrhoea, dysentery, hepatitis and jaundice (any two)."),
 ], LONG=[
  ("15.7", "medium", "What is water pollution? Describe its main causes and its effects.", "آبی آلودگی کیا ہے؟ اس کی بڑی وجوہات اور اثرات بیان کیجیے۔",
   "Water pollution is the presence of harmful substances in water that make it unfit for drinking and for living things. Causes: (1) industrial waste containing toxic metals such as lead, mercury and cadmium, acids and dyes; (2) household sewage and detergents; (3) fertilizers and pesticides washed from fields; (4) oil spills from ships; (5) dumping of garbage and plastics into rivers and the sea. Effects: (1) waterborne diseases such as cholera, typhoid, diarrhoea and hepatitis; (2) toxic metals damage the kidneys, nerves and brain; (3) fertilizers cause excessive growth of algae, which uses up dissolved oxygen and kills fish; (4) oil spills kill sea birds and marine life; (5) polluted water damages crops and soil."),
 ]),
 16: dict(BLANK=[
  ("16.1", "easy", "The first step in metallurgical operations is the ______ of the ore.", "دھات کاری کا پہلا مرحلہ کچ دھات کی ______ ہے۔", "concentration"),
  ("16.3", "easy", "Urea is manufactured from ammonia and ______.", "یوریا امونیا اور ______ سے تیار کیا جاتا ہے۔", "carbon dioxide"),
  ("16.2", "medium", "The raw materials of the Solvay process are brine, limestone and ______.", "سالوے کے عمل کا خام مال نمکین پانی، چونے کا پتھر اور ______ ہیں۔", "ammonia"),
 ], SHORT=[
  ("16.3", "easy", "Write any two uses of urea.", "یوریا کے کوئی دو استعمالات لکھیے۔",
   "Urea is used as a nitrogenous fertilizer, in making plastics (urea-formaldehyde resins), as a protein supplement in cattle feed, and in some medicines (any two)."),
  ("16.1", "medium", "What is meant by roasting of an ore?", "کچ دھات کی روسٹنگ سے کیا مراد ہے؟",
   "Roasting is heating a concentrated ore strongly in excess air below its melting point, so that sulphide ores change to oxides and impurities such as sulphur and arsenic are removed as volatile oxides."),
 ], LONG=[
  ("16.3", "medium", "Why are fertilizers needed for better crops? Describe the manufacture of urea.", "بہتر فصلوں کے لیے کھادوں کی ضرورت کیوں ہے؟ یوریا کی تیاری بیان کیجیے۔",
   "Plants take nitrogen, phosphorus and potassium from the soil. Repeated cropping uses up these nutrients, so fertilizers are added to restore them, giving more and healthier crops; nitrogen helps leaf and stem growth. Urea, NH₂CONH₂, contains about 46% nitrogen and is a cheap nitrogenous fertilizer. Manufacture: (1) Ammonia is made by the Haber process from nitrogen and hydrogen. (2) Ammonia and carbon dioxide react under high pressure (about 200 atm) and temperature (about 180–200 °C) to form ammonium carbamate: 2NH₃ + CO₂ → NH₂COONH₄. (3) Ammonium carbamate loses water to give urea: NH₂COONH₄ → NH₂CONH₂ + H₂O. (4) The urea solution is concentrated and sprayed down a tower (prilling) against a current of air to form small solid granules, which are packed."),
  ("16.1", "hard", "Describe the metallurgy of copper (the extraction of copper from its ore).", "تانبے کی دھات کاری (کچ دھات سے تانبا نکالنا) بیان کیجیے۔",
   "The main ore of copper is copper pyrite (CuFeS₂). (1) Concentration: the crushed ore is concentrated by the froth flotation process, in which the sulphide ore sticks to oil froth while earthy impurities sink. (2) Roasting: the concentrated ore is heated in excess air; sulphur, arsenic and other volatile impurities are removed and part of the ore changes to oxides. (3) Smelting: the roasted ore is heated with sand (silica) and coke in a furnace; iron oxide combines with silica to form slag (FeSiO₃), and a molten mixture of Cu₂S and FeS called matte is obtained. (4) Bessemerization: air is blown through the molten matte in a Bessemer converter; the remaining iron is removed as slag and Cu₂S changes to copper (2Cu₂O + Cu₂S → 6Cu + SO₂). This copper is about 98% pure and is called blister copper. (5) Electrolytic refining: blister copper is made the anode and a thin sheet of pure copper the cathode in copper sulphate solution; on passing current, pure copper (about 99.9%) is deposited on the cathode."),
  ("16.4", "medium", "What is petroleum? Describe the fractional distillation of petroleum and name its main fractions.", "پٹرولیم کیا ہے؟ پٹرولیم کی جزوی تقطیر بیان کیجیے اور اس کے بڑے اجزا کے نام لکھیے۔",
   "Petroleum (crude oil) is a dark, thick natural liquid found under the earth, made mainly of hydrocarbons; it formed from the remains of tiny sea plants and animals over millions of years. Fractional distillation: crude oil is heated to about 400 °C in a furnace and the vapours enter a tall fractionating column, which is hot at the bottom and cooler at the top. Vapours rise and condense at different heights according to their boiling points; heavier fractions with higher boiling points condense lower down and lighter ones higher up, and are drawn off separately. Main fractions from top to bottom: petroleum gas (LPG), petrol (gasoline), naphtha, kerosene oil, diesel oil, fuel oil, lubricating oil and paraffin wax, with bitumen (asphalt) left at the bottom."),
 ]),
}
for _u, _more in MORE.items():
    for _k, _items in _more.items():
        U[_u].setdefault(_k, []).extend(_items)
