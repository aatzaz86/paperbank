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
