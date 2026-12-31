# -*- coding: utf-8 -*-
"""Class 9 Biology (Punjab) - the book's own END-OF-CHAPTER EXERCISE, chapters 7-10. See biology9_exercise_helpers.py.
Chapter 7 has no Inquisitive section; chapter 10 short question 10 (label the flower diagram) is figure-only and left out."""
exec(open("scripts/drafts/biology9_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 7: Enzymes (exercise p. 117-118)
 M(7, "1", 117, "7.2", "Primarily, all enzymes are:",
   ["Nucleic acids", "Proteins", "Carbohydrates", "Lipids"], 1,
   "Almost all enzymes are proteins (a few RNA enzymes, ribozymes, are exceptions).",
   "بنیادی طور پر تمام انزائمز کیا ہیں؟", ["نیوکلیک ایسڈز", "پروٹینز", "کاربوہائیڈریٹس", "لپڈز"], board=["enzyme-nature", "enzymes-basically"]),
 M(7, "2", 117, "7.2", "Which best defines an enzyme?",
   ["A chemical that breaks down food", "A hormone that regulates metabolism", "A protein that speeds up reactions", "A molecule that stores energy"], 2,
   "An enzyme is a biological catalyst, usually a protein, that speeds up chemical reactions.",
   "انزائم کی بہترین تعریف کون سی ہے؟",
   ["ایک کیمیکل جو خوراک کو توڑتا ہے", "ایک ہارمون جو میٹابولزم کو منظم کرتا ہے", "ایک پروٹین جو ری ایکشنز کو تیز کرتی ہے", "ایک مالیکیول جو توانائی ذخیرہ کرتا ہے"]),
 M(7, "3", 117, "7.4", "What can happen if an enzyme is exposed to a temperature higher than its optimal temperature?",
   ["Its activity rate will increase", "The enzyme's shape will change, potentially reducing its activity",
    "It will speed up the reaction and remain stable", "It will become a substrate itself"], 1,
   "High temperature changes the shape of the active site (denaturation), so activity falls.",
   "اگر انزائم کو اس کے موزوں ترین ٹمپریچر سے زیادہ ٹمپریچر پر رکھا جائے تو کیا ہو سکتا ہے؟",
   ["اس کی سرگرمی کی شرح بڑھ جائے گی", "انزائم کی شکل بدل جائے گی جس سے اس کی سرگرمی کم ہو سکتی ہے", "یہ ری ایکشن تیز کرے گا اور مستحکم رہے گا",
    "یہ خود سبسٹریٹ بن جائے گا"]),
 M(7, "4", 117, "7.2", "Enzymes are specific in their action because:",
   ["Their active sites fit specific substrates", "They are always proteins", "They are consumed in reactions", "They work only at high temperatures"], 0,
   "The shape of the active site fits only a particular substrate.",
   "انزائمز اپنے عمل میں مخصوص کیوں ہوتے ہیں؟",
   ["ان کی ایکٹو سائٹس مخصوص سبسٹریٹس سے مطابقت رکھتی ہیں", "یہ ہمیشہ پروٹینز ہوتے ہیں", "یہ ری ایکشنز میں خرچ ہو جاتے ہیں", "یہ صرف زیادہ ٹمپریچر پر کام کرتے ہیں"]),
 M(7, "5", 117, "7.2", "Prosthetic groups are:",
   ["Required by all enzymes", "Proteins in nature", "Loosely attached with enzymes", "Tightly bound to enzymes"], 3,
   "A prosthetic group is a cofactor that is tightly (covalently) bound to the enzyme; coenzymes are loosely attached.",
   "پروستھیٹک گروپس کیا ہیں؟",
   ["تمام انزائمز کو درکار ہوتے ہیں", "فطرتاً پروٹینز ہیں", "انزائمز سے ڈھیلے جڑے ہوتے ہیں", "انزائمز سے مضبوطی سے جڑے ہوتے ہیں"], diff="medium"),
 M(7, "6", 117, "7.4", "How does increasing temperature affect enzyme activity?",
   ["It increases activity up to a point", "It always decreases activity", "It makes enzymes non-functional", "It has no effect on the enzyme"], 0,
   "Activity rises up to the optimum temperature and then falls as the enzyme denatures.",
   "ٹمپریچر بڑھانے سے انزائم کی سرگرمی پر کیا اثر ہوتا ہے؟",
   ["ایک حد تک سرگرمی بڑھتی ہے", "ہمیشہ سرگرمی کم ہوتی ہے", "انزائمز ناکارہ ہو جاتے ہیں", "انزائم پر کوئی اثر نہیں ہوتا"]),
 M(7, "7", 118, "7.5", "How does a competitive inhibitor affect enzyme action?",
   ["It attaches with the substrate", "It changes the enzyme's shape", "It attaches to and blocks the active site", "It blocks the cofactors"], 2,
   "A competitive inhibitor looks like the substrate and occupies the active site.",
   "مسابقتی انہیبیٹر انزائم کے عمل پر کیسے اثر ڈالتا ہے؟",
   ["یہ سبسٹریٹ سے جڑ جاتا ہے", "یہ انزائم کی شکل بدل دیتا ہے", "یہ ایکٹو سائٹ سے جڑ کر اسے بند کر دیتا ہے", "یہ کوفیکٹرز کو روک دیتا ہے"]),
 M(7, "8", 118, "7.4", "An enzyme works best at pH 7.4. It is placed in an acidic solution with pH 4.0. How will this affect the enzyme?",
   ["The active site will be modified, reducing substrate binding", "It will catalyse reactions faster due to increased H⁺ ions",
    "It will gain additional active sites", "The substrate will become inactive in an acidic environment"], 0,
   "A pH far from the optimum changes the charges and shape of the active site.",
   "ایک انزائم ⟨pH 7.4⟩ پر بہترین کام کرتا ہے۔ اسے ⟨pH 4.0⟩ والے تیزابی محلول میں رکھا جاتا ہے۔ اس سے انزائم پر کیا اثر ہو گا؟",
   ["ایکٹو سائٹ بدل جائے گی جس سے سبسٹریٹ کا جڑنا کم ہو جائے گا", "⟨H⁺⟩ آئنز بڑھنے سے یہ ری ایکشنز تیزی سے کرے گا", "اس میں مزید ایکٹو سائٹس بن جائیں گی",
    "تیزابی ماحول میں سبسٹریٹ غیر فعال ہو جائے گا"], diff="medium"),
 M(7, "9", 118, "7.3", "Which is TRUE according to the induced fit model?",
   ["The enzyme's active site changes shape to bind the substrate", "The substrate changes shape to bind to the active site",
    "No shape changes occur in the active site or substrate", "The substrate attaches to the enzyme at a site other than the active site"], 0,
   "In the induced fit model the active site moulds itself around the substrate.",
   "انڈیوسڈ فٹ ماڈل کے مطابق کون سی بات درست ہے؟",
   ["انزائم کی ایکٹو سائٹ سبسٹریٹ سے جڑنے کے لیے اپنی شکل بدلتی ہے", "سبسٹریٹ ایکٹو سائٹ سے جڑنے کے لیے اپنی شکل بدلتا ہے",
    "ایکٹو سائٹ یا سبسٹریٹ میں کوئی تبدیلی نہیں ہوتی", "سبسٹریٹ انزائم کی ایکٹو سائٹ کے علاوہ کسی اور جگہ جڑتا ہے"]),
 M(7, "10", 118, "7.4", "Which is TRUE about the optimum pH of digestive enzymes?",
   ["Pepsin works at low pH while trypsin works at high pH", "Both work at high pH", "Both work at low pH",
    "Pepsin works at high pH while trypsin works at low pH"], 0,
   "Pepsin works in the acid of the stomach (about pH 2); trypsin works in the alkaline small intestine (about pH 8).",
   "ہاضمے کے انزائمز کے موزوں ترین ⟨pH⟩ کے بارے میں کیا درست ہے؟",
   ["پیپسن کم ⟨pH⟩ پر جبکہ ٹرپسن زیادہ ⟨pH⟩ پر کام کرتا ہے", "دونوں زیادہ ⟨pH⟩ پر کام کرتے ہیں", "دونوں کم ⟨pH⟩ پر کام کرتے ہیں",
    "پیپسن زیادہ ⟨pH⟩ پر جبکہ ٹرپسن کم ⟨pH⟩ پر کام کرتا ہے"], diff="medium"),

 S(7, "1", 118, "7.1", "Define metabolism. Differentiate between catabolism and anabolism.",
   "Metabolism is the sum of all chemical reactions in a living organism. Catabolism breaks large molecules into small ones "
   "and releases energy (e.g. respiration). Anabolism builds large molecules from small ones and uses energy (e.g. photosynthesis, "
   "protein synthesis).",
   "میٹابولزم کی تعریف کریں۔ کیٹابولزم اور اینابولزم میں فرق بیان کریں۔", board=["short|metabolism-define", "metabolism-meant"]),
 S(7, "2", 118, "7.1", "Which type of metabolism demands input of energy? Give an example.",
   "Anabolism needs energy, e.g. photosynthesis (glucose made from carbon dioxide and water) or making proteins from amino acids.",
   "کون سی قسم کے میٹابولزم میں توانائی درکار ہوتی ہے؟ ایک مثال دیں۔"),
 S(7, "3", 118, "7.2", "Define an enzyme. What is its role in metabolism?",
   "An enzyme is a biological catalyst, mostly a protein, that speeds up a chemical reaction without being used up. It lowers "
   "the activation energy, so metabolic reactions take place quickly at body temperature.",
   "انزائم کی تعریف کریں۔ میٹابولزم میں اس کا کیا کردار ہے؟", board=["enzyme-define", "enzymes-define"]),
 S(7, "4", 118, "7.2", "What is the active site of an enzyme? State its importance in enzyme specificity.",
   "The active site is the small part of the enzyme where the substrate binds and the reaction takes place. Its shape and "
   "charges fit only a particular substrate, so each enzyme acts on one substrate (specificity).",
   "انزائم کی ایکٹو سائٹ کیا ہے؟ انزائم کی مخصوصیت میں اس کی اہمیت بیان کریں۔", board=["active-site-define", "active-site-what"]),
 S(7, "5", 118, "7.2", "Provide an example of a specific enzyme-substrate pair.",
   "Amylase acts on starch; also pepsin on proteins, lipase on fats, maltase on maltose.",
   "مخصوص انزائم اور سبسٹریٹ کے ایک جوڑے کی مثال دیں۔"),
 S(7, "6", 118, "7.4", "What is the effect of substrate concentration on enzyme activity?",
   "Activity increases as substrate concentration increases, until all active sites are occupied (saturation); after that, "
   "adding more substrate does not increase the rate.",
   "سبسٹریٹ کی مقدار کا انزائم کی سرگرمی پر کیا اثر ہوتا ہے؟"),
 S(7, "7", 118, "7.4", "Provide two examples of enzymes that operate optimally at specific pH.",
   "Pepsin works best at about pH 2 (stomach); trypsin works best at about pH 8 (small intestine). Salivary amylase works at about pH 7.",
   "ایسے دو انزائمز کی مثالیں دیں جو مخصوص ⟨pH⟩ پر بہترین کام کرتے ہیں۔"),
 S(7, "8", 118, "7.4", "What do you mean by optimum temperature and pH?",
   "The optimum temperature or pH is the temperature or pH at which an enzyme works at its fastest rate, e.g. about 37 °C for "
   "most human enzymes.",
   "موزوں ترین ٹمپریچر اور ⟨pH⟩ سے کیا مراد ہے؟"),
 S(7, "9", 118, "7.5", "Which type of enzyme inhibitors inhibit the enzymes without attaching to the active site?",
   "Non-competitive inhibitors. They bind to another site of the enzyme and change the shape of the active site.",
   "کون سی قسم کے انزائم انہیبیٹرز ایکٹو سائٹ سے جڑے بغیر انزائمز کو روکتے ہیں؟", board=["noncompetitive-inhibition"]),
 S(7, "10", 118, "7.5", "Differentiate between competitive and non-competitive inhibition.",
   "A competitive inhibitor resembles the substrate and binds the active site, competing with the substrate; more substrate "
   "can overcome it. A non-competitive inhibitor binds elsewhere on the enzyme and changes the active site's shape; more substrate "
   "cannot overcome it.",
   "مسابقتی اور غیر مسابقتی انہیبیشن میں فرق کریں۔"),

 L(7, "1", 118, "7.2", "a", "Describe the characteristics of enzymes.",
   "1. Most enzymes are globular proteins (some are RNA, ribozymes). 2. They speed up reactions by lowering the activation energy. "
   "3. They are not used up and can be used again. 4. They are specific: each acts on a particular substrate because of the shape "
   "of its active site. 5. They work best at an optimum temperature and pH and are denatured by heat. 6. A small amount works on a "
   "large amount of substrate. 7. Many need cofactors (metal ions, coenzymes or prosthetic groups). 8. They can be inhibited.",
   "انزائمز کی خصوصیات بیان کریں۔", board=["long|enzyme-characteristics", "enzyme-four-char"]),
 L(7, "2", 118, "7.4", "b", "Describe how temperature extremes can inhibit enzyme activity and lead to enzyme denaturation.",
   "At low temperature molecules move slowly and collide less, so enzymes work slowly but are not damaged. As temperature rises "
   "activity increases up to the optimum (about 37 °C in humans). Above the optimum, heat breaks the weak bonds that hold the "
   "enzyme's shape; the active site changes and the substrate no longer fits. This is denaturation, and it is usually permanent.",
   "بیان کریں کہ ٹمپریچر کی انتہائیں انزائم کی سرگرمی کو کیسے روک سکتی ہیں اور انزائم کو ڈی نیچر کر سکتی ہیں۔"),
 L(7, "3", 118, "7.4", "b", "How does pH affect enzyme activity?",
   "Each enzyme works best at its optimum pH, e.g. pepsin at pH 2, salivary amylase at about pH 7, trypsin at about pH 8. A change "
   "in pH changes the charges on the amino acids of the active site, so the substrate binds less well and activity falls. A large "
   "change can denature the enzyme.",
   "⟨pH⟩ انزائم کی سرگرمی پر کیسے اثر انداز ہوتا ہے؟", board=["short|enzyme-ph"]),
 L(7, "4", 118, "7.4", "a", "Describe the factors that affect the activity of enzymes.",
   "1. Temperature: activity rises up to the optimum, then the enzyme is denatured. 2. pH: each enzyme has an optimum pH; other pH "
   "values change the active site. 3. Substrate concentration: rate increases until the active sites are saturated. 4. Enzyme "
   "concentration: more enzyme gives a faster rate if substrate is plenty. 5. Inhibitors reduce activity. 6. Cofactors are needed by "
   "some enzymes.",
   "انزائمز کی سرگرمی پر اثر انداز ہونے والے عوامل بیان کریں۔"),
 L(7, "5", 118, "7.3", "a", "Compare the Lock-and-Key and Induced Fit models of enzyme action.",
   "Lock-and-key model (Emil Fischer, 1894): the active site has a fixed, rigid shape and the substrate fits it exactly like a key in "
   "a lock. Induced fit model (Koshland, 1958): the active site is flexible; when the substrate binds, the active site changes its "
   "shape to fit it closely. Both explain specificity and the enzyme-substrate complex; the induced fit model also explains why some "
   "enzymes act on a few similar substrates.",
   "انزائم کے عمل کے لاک اینڈ کی اور انڈیوسڈ فٹ ماڈلز کا موازنہ کریں۔", board=["short|enzyme-models"]),

 # ---- Chapter 8: Bioenergetics (exercise p. 130-132)
 M(8, "1", 130, "8.1", "When we get energy from ATP, which bonds are broken?",
   ["P-P bonds", "C-H bonds", "C-N bonds", "C-O bonds"], 0,
   "Energy is released when the high-energy bond between phosphate groups breaks.",
   "جب ہم ⟨ATP⟩ سے توانائی حاصل کرتے ہیں تو کون سے بانڈز ٹوٹتے ہیں؟", ["⟨P-P⟩ بانڈز", "⟨C-H⟩ بانڈز", "⟨C-N⟩ بانڈز", "⟨C-O⟩ بانڈز"],
   board=["atp-energy-bond"]),
 M(8, "2", 130, "8.2", "The light reactions of photosynthesis occur in:",
   ["Plasma membrane of the cell", "Cytoplasm of the cell", "Stroma of chloroplasts", "Thylakoids of chloroplasts"], 3,
   "Chlorophyll in the thylakoid membranes absorbs light for the light reactions.",
   "فوٹو سنتھیسز کے لائٹ ری ایکشنز کہاں ہوتے ہیں؟", ["خلیے کی پلازما ممبرین میں", "خلیے کے سائٹوپلازم میں", "کلوروپلاسٹ کے سٹروما میں", "کلوروپلاسٹ کے تھائلا کوائڈز میں"]),
 M(8, "3", 130, "8.2", "Which type of chlorophyll is most common in plants?",
   ["Chlorophyll a", "Chlorophyll b", "Chlorophyll c", "Chlorophyll d"], 0,
   "Chlorophyll a is the main photosynthetic pigment in all plants.",
   "پودوں میں کون سی قسم کا کلوروفل سب سے عام ہے؟", ["کلوروفل ⟨a⟩", "کلوروفل ⟨b⟩", "کلوروفل ⟨c⟩", "کلوروفل ⟨d⟩"]),
 M(8, "4", 130, "8.2", "Which wavelengths are absorbed to the maximum by chlorophylls?",
   ["Green and blue", "Green and red", "Red and blue", "Only green"], 2,
   "Chlorophylls absorb red and blue light most and reflect green.",
   "کلوروفلز کون سی ویو لینتھس سب سے زیادہ جذب کرتے ہیں؟", ["سبز اور نیلی", "سبز اور سرخ", "سرخ اور نیلی", "صرف سبز"], board=["mcq|chlorophyll"]),
 M(8, "5", 131, "8.3", "When yeast ferments glucose, the products are:",
   ["Alcohol and CO₂", "Alcohol and water", "Lactic acid", "CO₂ and H₂O"], 0,
   "Alcoholic fermentation in yeast gives ethanol and carbon dioxide.",
   "جب خمیر گلوکوز کو فرمنٹ کرتا ہے تو کیا پیدا ہوتا ہے؟", ["الکحل اور ⟨CO₂⟩", "الکحل اور پانی", "لیکٹک ایسڈ", "⟨CO₂⟩ اور ⟨H₂O⟩"]),
 M(8, "6", 131, "8.2", "Where do the dark reactions of photosynthesis occur?",
   ["Stroma of chloroplast", "Thylakoids of chloroplast", "Outer membrane of chloroplast", "Cytoplasm"], 0,
   "The dark reactions (Calvin cycle) take place in the stroma.",
   "فوٹو سنتھیسز کے ڈارک ری ایکشنز کہاں ہوتے ہیں؟", ["کلوروپلاسٹ کے سٹروما میں", "کلوروپلاسٹ کے تھائلا کوائڈز میں", "کلوروپلاسٹ کی بیرونی ممبرین میں", "سائٹوپلازم میں"],
   board=["dark-reaction-site"]),
 M(8, "7", 131, "8.2", "Which molecule donates electrons in the light-dependent reactions?",
   ["NADPH", "Water", "Oxygen", "Carbon dioxide"], 1,
   "Water is split (photolysis); its electrons go to chlorophyll and oxygen is released.",
   "لائٹ پر منحصر ری ایکشنز میں کون سا مالیکیول الیکٹرانز دیتا ہے؟", ["⟨NADPH⟩", "پانی", "آکسیجن", "کاربن ڈائی آکسائیڈ"], diff="medium"),
 M(8, "8", 131, "8.3", "Which process in aerobic respiration produces the most ATP?",
   ["Glycolysis", "Krebs cycle", "Electron transport chain", "Fermentation"], 2,
   "Most ATP (about 32 of 36) is made in the electron transport chain.",
   "ہوازی تنفس کا کون سا عمل سب سے زیادہ ⟨ATP⟩ بناتا ہے؟", ["گلائیکولائسس", "کربز سائیکل", "الیکٹران ٹرانسپورٹ چین", "فرمنٹیشن"], diff="medium"),
 M(8, "9", 132, "8.3", "How many ATP are the net profit from one glucose during anaerobic respiration?",
   ["2", "4", "12", "36"], 0,
   "Glycolysis makes 4 ATP and uses 2, so the net gain is 2 ATP.",
   "غیر ہوازی تنفس میں ایک گلوکوز سے کتنے ⟨ATP⟩ خالص منافع کے طور پر ملتے ہیں؟", ["2", "4", "12", "36"]),
 M(8, "10", 132, "8.3", "A common byproduct of anaerobic respiration in animal cells is:",
   ["Oxygen", "Water", "Lactic acid", "Carbon dioxide"], 2,
   "Muscle cells short of oxygen make lactic acid.",
   "جانوروں کے خلیوں میں غیر ہوازی تنفس کی ایک عام ضمنی پیداوار کیا ہے؟", ["آکسیجن", "پانی", "لیکٹک ایسڈ", "کاربن ڈائی آکسائیڈ"]),

 S(8, "1", 132, "8.1", "Write the importance of oxidation-reduction reactions.",
   "Redox reactions transfer electrons and energy. Photosynthesis (reduction of CO₂) stores energy in glucose; respiration "
   "(oxidation of glucose) releases it to make ATP. They are the basis of energy flow in living things.",
   "آکسیڈیشن ریڈکشن ری ایکشنز کی اہمیت لکھیں۔", board=["redox-importance"]),
 S(8, "2", 132, "8.1", "What do ATP and ADP mean? What are the roles of these molecules for cellular metabolism?",
   "ATP is adenosine triphosphate, ADP is adenosine diphosphate. ATP stores energy in its phosphate bonds; when it breaks to "
   "ADP + phosphate, energy is released for cell work. ADP takes energy from respiration to form ATP again (ATP-ADP cycle).",
   "⟨ATP⟩ اور ⟨ADP⟩ سے کیا مراد ہے؟ خلوی میٹابولزم میں ان مالیکیولز کا کیا کردار ہے؟", board=["atp-define"]),
 S(8, "3", 132, "8.2", "Write down the word equation for photosynthesis.",
   "Carbon dioxide + water → (light, chlorophyll) → glucose + oxygen.", "فوٹو سنتھیسز کی لفظی مساوات لکھیں۔"),
 S(8, "4", 132, "8.2", "Why is chlorophyll important for photosynthesis?",
   "Chlorophyll absorbs light energy (red and blue) and changes it into chemical energy; without it plants cannot make food.",
   "فوٹو سنتھیسز کے لیے کلوروفل کیوں اہم ہے؟", board=["chlorophyll-importance"]),
 S(8, "5", 132, "8.2", "How is oxygen produced during photosynthesis?",
   "In the light reactions water molecules are split by light energy (photolysis): 2H₂O → 4H⁺ + 4e⁻ + O₂. The oxygen is released "
   "as a by-product.",
   "فوٹو سنتھیسز کے دوران آکسیجن کیسے پیدا ہوتی ہے؟", board=["oxygen-photosynthesis"]),
 S(8, "6", 132, "8.2", "Which organisms carry out photosynthesis? Which cell organelle is responsible for the absorption of light for photosynthesis?",
   "Plants, algae and some bacteria (cyanobacteria). Chloroplasts absorb light for photosynthesis.",
   "کون سے جاندار فوٹو سنتھیسز کرتے ہیں؟ فوٹو سنتھیسز کے لیے روشنی جذب کرنے کا ذمہ دار خلوی آرگنیل کون سا ہے؟"),
 S(8, "7", 132, "8.3", "State the main purpose of cellular respiration.",
   "To break down glucose and release its energy in the form of ATP for the activities of the cell.",
   "خلوی تنفس کا بنیادی مقصد بیان کریں۔"),
 S(8, "8", 132, "8.3", "State the equation (in words or symbols) for aerobic respiration.",
   "Glucose + oxygen → carbon dioxide + water + energy (ATP); C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O + energy.",
   "ہوازی تنفس کی مساوات (الفاظ یا علامات میں) بیان کریں۔"),
 S(8, "9", 132, "8.3", "Write a brief note on the role of oxygen in aerobic respiration.",
   "Oxygen is the final electron acceptor at the end of the electron transport chain; it combines with electrons and hydrogen "
   "ions to form water. Without it the chain stops and little ATP is made.",
   "ہوازی تنفس میں آکسیجن کے کردار پر مختصر نوٹ لکھیں۔"),
 S(8, "10", 132, "8.3", "Define anaerobic and aerobic respiration.",
   "Aerobic respiration breaks glucose completely in the presence of oxygen into CO₂ and water, giving much energy (36-38 ATP). "
   "Anaerobic respiration breaks glucose partly without oxygen into lactic acid or alcohol and CO₂, giving 2 ATP.",
   "غیر ہوازی اور ہوازی تنفس کی تعریف کریں۔", board=["short|aerobic-anaerobic", "aerobic-define", "anaerobic-define"]),
 S(8, "11", 132, "8.3", "What are the end products of anaerobic respiration in animals and yeast?",
   "Animals (muscles): lactic acid and a little energy. Yeast: ethanol (alcohol), carbon dioxide and a little energy.",
   "جانوروں اور خمیر میں غیر ہوازی تنفس کی آخری پیداوار کیا ہے؟"),
 S(8, "12", 132, "8.3", "How do muscles respond to oxygen deficiency during intense exercise?",
   "Muscle cells switch to anaerobic respiration (lactic acid fermentation) to get some ATP; lactic acid builds up and causes "
   "fatigue and cramps. Later extra oxygen is used to remove it (oxygen debt).",
   "شدید ورزش کے دوران آکسیجن کی کمی پر عضلات کیسے ردِعمل ظاہر کرتے ہیں؟", board=["hard-work"]),
 S(8, "13", 132, "8.3R", "List ways in which respiratory energy is used in the body.",
   "Muscle contraction, active transport, making proteins and other molecules (growth and repair), cell division, nerve impulses "
   "and keeping body temperature.",
   "ان طریقوں کی فہرست بنائیں جن میں تنفس سے حاصل توانائی جسم میں استعمال ہوتی ہے۔"),

 L(8, "1", 132, "8.1", "b", "Explain ATP as a molecule that is the chief energy currency of all cells.",
   "ATP (adenosine triphosphate) is made of adenine, ribose sugar and three phosphate groups; the last two are joined by "
   "high-energy bonds. When the last phosphate is removed (ATP → ADP + Pi) about 7.3 kcal per mole of energy is released for muscle "
   "work, active transport, synthesis and nerve impulses. ADP is changed back to ATP using energy from respiration. Because all cells "
   "store and spend energy in this one form, ATP is called the energy currency.",
   "وضاحت کریں کہ ⟨ATP⟩ وہ مالیکیول ہے جو تمام خلیوں کی بنیادی توانائی کی کرنسی ہے۔"),
 L(8, "2", 132, "8.2", "a", "Outline the processes involved in photosynthesis.",
   "Photosynthesis: 6CO₂ + 6H₂O → (light, chlorophyll) → C₆H₁₂O₆ + 6O₂. 1. Light reactions (thylakoids): chlorophyll absorbs light; "
   "water is split, releasing oxygen, electrons and H⁺; the energy is used to make ATP and NADPH. 2. Dark reactions or Calvin cycle "
   "(stroma): CO₂ is fixed with RuBP and reduced using ATP and NADPH to make glucose; RuBP is regenerated.",
   "فوٹو سنتھیسز میں شامل عوامل کا خاکہ پیش کریں۔", board=["long|photosynthesis"]),
 L(8, "3", 132, "8.2", "b", "Write a note on the intake of carbon dioxide and water by plants.",
   "Carbon dioxide enters leaves from the air through stomata and diffuses through air spaces of the spongy mesophyll into the "
   "mesophyll cells. Water is absorbed from the soil by root hairs by osmosis, goes up the xylem of root and stem by transpiration "
   "pull and reaches the mesophyll cells through the veins of the leaf.",
   "پودوں میں کاربن ڈائی آکسائیڈ اور پانی کے حصول پر نوٹ لکھیں۔"),
 L(8, "4", 132, "8.3", "b", "Explain the types and importance of anaerobic respiration.",
   "Anaerobic respiration breaks glucose without oxygen and gives 2 ATP. 1. Alcoholic fermentation (yeast, some bacteria): pyruvic "
   "acid → ethanol + CO₂; used in making bread and alcohol. 2. Lactic acid fermentation (muscles, some bacteria): pyruvic acid → "
   "lactic acid; gives muscles quick energy when oxygen is short and is used to make yogurt and cheese.",
   "غیر ہوازی تنفس کی اقسام اور اہمیت بیان کریں۔", board=["short|fermentation-importance"]),
 L(8, "5", 132, "8.3", "a", "Outline the mechanism of aerobic respiration.",
   "1. Glycolysis (cytoplasm): glucose is broken into 2 pyruvic acid with a net gain of 2 ATP and 2 NADH. 2. Pyruvic acid enters "
   "mitochondria and is changed to acetyl CoA, releasing CO₂. 3. Krebs cycle (matrix): acetyl CoA is broken down, releasing CO₂ and "
   "forming NADH, FADH₂ and 2 ATP. 4. Electron transport chain (cristae): electrons from NADH and FADH₂ pass along carriers, energy "
   "makes about 32 ATP, and oxygen accepts the electrons to form water. Total about 36-38 ATP per glucose.",
   "ہوازی تنفس کا طریقۂ کار بیان کریں۔", board=["long|respiration-mechanism"]),
 L(8, "6", 132, "8.3", "a", "Compare the processes of respiration and photosynthesis.",
   "Photosynthesis takes place in chloroplasts of green cells, needs light, uses CO₂ and water, makes glucose and oxygen, stores "
   "energy (anabolic) and occurs only in light. Respiration takes place in the cytoplasm and mitochondria of all living cells, needs "
   "no light, uses glucose and oxygen, gives CO₂, water and ATP, releases energy (catabolic) and occurs day and night. Each uses the "
   "products of the other.",
   "تنفس اور فوٹو سنتھیسز کے عوامل کا موازنہ کریں۔", board=["short|respiration-vs-photosynthesis"]),

 I(8, "1", 132, "8.1", "How does the structure of ATP enable it to store and release energy efficiently?",
   "Its three negatively charged phosphate groups repel each other, so the bonds between them hold much energy and break easily. "
   "Removing one phosphate gives a fixed, useful amount of energy, and ATP is quickly rebuilt from ADP.",
   "⟨ATP⟩ کی ساخت اسے مؤثر طریقے سے توانائی ذخیرہ کرنے اور خارج کرنے کے قابل کیسے بناتی ہے؟"),

 # ---- Chapter 9: Plant Physiology (exercise p. 149-150)
 M(9, "1", 149, "9.1", "Which plant nutrient is required in large amounts?",
   ["Iron", "Zinc", "Potassium", "Boron"], 2,
   "Potassium is a macronutrient; iron, zinc and boron are micronutrients.",
   "پودے کو کون سا غذائی جزو زیادہ مقدار میں درکار ہوتا ہے؟", ["آئرن", "زنک", "پوٹاشیم", "بورون"]),
 M(9, "2", 149, "9.1R", "Which element is required for the formation of chlorophyll?",
   ["Phosphorus", "Calcium", "Magnesium", "Sulphur"], 2,
   "Magnesium is at the centre of the chlorophyll molecule.",
   "کلوروفل بنانے کے لیے کون سا عنصر ضروری ہے؟", ["فاسفورس", "کیلشیم", "میگنیشیم", "سلفر"]),
 M(9, "3", 149, "9.2", "The primary function of root hairs is:",
   ["Transport of nutrients", "Storage of food", "Increase surface area for absorption", "Synthesis of proteins"], 2,
   "Root hairs give a large surface to absorb water and salts.",
   "جڑ کے بالوں کا بنیادی کام کیا ہے؟", ["غذائی اجزا کی ترسیل", "خوراک کا ذخیرہ", "جذب کرنے کے لیے سطح کا رقبہ بڑھانا", "پروٹینز کی تیاری"],
   board=["short|root-hairs"]),
 M(9, "4", 149, "9.2", "Root hairs absorb salts from the soil by:",
   ["Diffusion", "Osmosis", "Active transport", "Filtration"], 2,
   "Salts are taken in against the concentration gradient by active transport, using energy.",
   "جڑ کے بال مٹی سے نمکیات کس طریقے سے جذب کرتے ہیں؟", ["ڈفیوژن", "اوسموسس", "ایکٹو ٹرانسپورٹ", "فلٹریشن"]),
 M(9, "5", 149, "9.2", "Water moves from the soil into root cells by:",
   ["Osmosis", "Active transport", "Diffusion", "Bulk flow"], 0,
   "Cell sap of root hairs is more concentrated than soil water, so water enters by osmosis.",
   "پانی مٹی سے جڑ کے خلیوں میں کس طریقے سے جاتا ہے؟", ["اوسموسس", "ایکٹو ٹرانسپورٹ", "ڈفیوژن", "بلک فلو"]),
 M(9, "6", 149, "9.3", "Transpiration is regulated by:",
   ["Mesophyll", "Guard cells", "Xylem", "Phloem"], 1,
   "Guard cells open and close the stomata.",
   "ٹرانسپائریشن کو کون منظم کرتا ہے؟", ["میزوفل", "گارڈ سیلز", "زائلم", "فلوئم"]),
 M(9, "7", 149, "9.3", "Under which condition is there a high rate of transpiration?",
   ["High humidity", "Low light intensity", "Wind", "Waterlogged soil"], 2,
   "Wind removes moist air from around the leaves, so water evaporates faster.",
   "کس صورت میں ٹرانسپائریشن کی شرح زیادہ ہوتی ہے؟", ["زیادہ نمی", "کم روشنی", "ہوا", "پانی سے بھری مٹی"]),
 M(9, "8", 150, "9.3", "Which ion plays a role in the opening of stomata?",
   ["Sodium (Na⁺)", "Potassium (K⁺)", "Calcium (Ca²⁺)", "Magnesium (Mg²⁺)"], 1,
   "K⁺ ions enter guard cells, water follows by osmosis and the stoma opens.",
   "سٹومیٹا کے کھلنے میں کون سا آئن کردار ادا کرتا ہے؟", ["سوڈیم ⟨(Na⁺)⟩", "پوٹاشیم ⟨(K⁺)⟩", "کیلشیم ⟨(Ca²⁺)⟩", "میگنیشیم ⟨(Mg²⁺)⟩"],
   board=["mcq|stomata"]),
 M(9, "9", 150, "9.5", "In most plants food is transported in the form of:",
   ["Glucose", "Sucrose", "Starch", "Maltose"], 1,
   "Sugar is carried in phloem as sucrose.",
   "زیادہ تر پودوں میں خوراک کس شکل میں منتقل ہوتی ہے؟", ["گلوکوز", "سکروز", "نشاستہ", "مالٹوز"],
   board=["food-transport-form", "mcq|source-sink"]),
 M(9, "10", 150, "9.5", "Which is TRUE according to the pressure flow mechanism?",
   ["Water enters the source, creating pressure", "Water is pulled from the sink",
    "Movement of food in phloem is due to gravity", "Solutes move from low to high concentration"], 0,
   "Sugar loaded at the source draws in water by osmosis, building pressure that pushes sap to the sink.",
   "پریشر فلو میکانزم کے مطابق کون سی بات درست ہے؟",
   ["پانی سورس میں داخل ہو کر دباؤ پیدا کرتا ہے", "پانی سنک سے کھینچا جاتا ہے", "فلوئم میں خوراک کی حرکت کشش ثقل کی وجہ سے ہے", "حل شدہ مادے کم سے زیادہ مقدار کی طرف جاتے ہیں"], diff="medium"),
 M(9, "11", 150, "9.8", "Succulent organs are present in:",
   ["Xerophytes", "Hydrophytes", "Mesophytes", "Halophytes"], 0,
   "Desert plants (xerophytes) store water in fleshy succulent stems or leaves.",
   "رس دار (سکیولنٹ) اعضا کن پودوں میں ہوتے ہیں؟", ["زیروفائٹس", "ہائیڈروفائٹس", "میزوفائٹس", "ہیلوفائٹس"]),

 S(9, "1", 150, "9.1", "Define mineral nutrition in plants.",
   "Mineral nutrition is the absorption of mineral salts (such as nitrates, phosphates, potassium and magnesium) from the soil and "
   "their use by plants for growth and metabolism.",
   "پودوں میں معدنی غذائیت کی تعریف کریں۔"),
 S(9, "2", 150, "9.1", "Define macronutrients and micronutrients and give examples.",
   "Macronutrients are needed in large amounts, e.g. nitrogen, phosphorus, potassium, calcium, magnesium, sulphur. Micronutrients "
   "are needed in very small amounts, e.g. iron, zinc, copper, boron, manganese.",
   "میکرو نیوٹرینٹس اور مائیکرو نیوٹرینٹس کی تعریف کریں اور مثالیں دیں۔", board=["micro-macronutrients"]),
 S(9, "3", 150, "9.1R", "State the roles of nitrogen and magnesium in plants.",
   "Nitrogen is needed to make proteins, nucleic acids and chlorophyll (its lack gives yellow leaves and poor growth). Magnesium is "
   "part of chlorophyll and activates enzymes.",
   "پودوں میں نائٹروجن اور میگنیشیم کے کردار بیان کریں۔"),
 S(9, "4", 150, "9.3", "Define transpiration and its types.",
   "Transpiration is the loss of water as vapour from the aerial parts of plants. Types: stomatal (through stomata, most), "
   "cuticular (through the cuticle) and lenticular (through lenticels in bark).",
   "ٹرانسپائریشن اور اس کی اقسام کی تعریف کریں۔", board=["short|transpiration", "transpiration-define"]),
 S(9, "5", 150, "9.4", "How is the transpirational pull important in plants?",
   "Water lost from leaves pulls up the column of water in the xylem from roots to leaves (cohesion of water molecules). This is "
   "the main force that lifts water and salts in tall plants.",
   "پودوں میں ٹرانسپائریشنل پل کیسے اہم ہے؟", board=["transpiration-pull"]),
 S(9, "6", 150, "9.3", "Transpiration is the loss of water from plants. Is it a harmful phenomenon? If no, what is its importance?",
   "It is a necessary evil: water is lost, but transpiration cools the leaves, causes the transpirational pull that lifts water and "
   "minerals, and keeps cells turgid. Too much transpiration causes wilting.",
   "ٹرانسپائریشن پودوں سے پانی کا ضیاع ہے۔ کیا یہ نقصان دہ عمل ہے؟ اگر نہیں تو اس کی اہمیت کیا ہے؟", board=["transpiration-evil"]),
 S(9, "7", 150, "9.2", "Differentiate between: (i) Xylem and phloem (ii) Transpiration and guttation (iii) Hydrophytes and halophytes (iv) Hydrophytes and xerophytes (v) Lenticular transpiration and stomatal transpiration.",
   "(i) Xylem carries water and salts upwards and is mostly dead cells; phloem carries food both ways and has living sieve tubes. "
   "(ii) Transpiration is loss of water vapour through stomata; guttation is loss of liquid water drops through hydathodes at leaf "
   "edges. (iii) Hydrophytes live in fresh water; halophytes live in salty soil or water. (iv) Hydrophytes have plenty of water; "
   "xerophytes live in dry places and save water. (v) Lenticular transpiration is through lenticels in bark (small); stomatal is "
   "through stomata of leaves (most of the water).",
   "فرق بیان کریں: (i) زائلم اور فلوئم (ii) ٹرانسپائریشن اور گٹیشن (iii) ہائیڈروفائٹس اور ہیلوفائٹس (iv) ہائیڈروفائٹس اور زیروفائٹس (v) لینٹیکولر اور سٹومیٹل ٹرانسپائریشن۔",
   board=["xylem-phloem", "transpiration-guttation"], diff="medium"),
 S(9, "8", 150, "9.7", "How do the plants of rubber and keekar excrete their wastes?",
   "They store waste products as latex (rubber) and gum (keekar) in special cells or ducts, which ooze out of the bark.",
   "ربڑ اور کیکر کے پودے اپنے فاضل مادے کیسے خارج کرتے ہیں؟"),

 L(9, "1", 150, "9.3", "a", "Describe the events involved in the opening and closing of stomata.",
   "Each stoma is surrounded by two kidney-shaped guard cells with thick inner walls. Opening (light): guard cells make sugar by "
   "photosynthesis and take in K⁺ ions; water enters them by osmosis, they become turgid and bend outward, and the pore opens. "
   "Closing (dark or water shortage): K⁺ ions and sugar leave, water goes out, guard cells become flaccid and the pore closes.",
   "سٹومیٹا کے کھلنے اور بند ہونے میں شامل واقعات بیان کریں۔",
   board=["long|guard-cells", "long|stomata-open-close", "long|stomata-day-evening"]),
 L(9, "2", 150, "9.2", "a", "Explain the internal structure of root and describe the uptake of salt and water by root.",
   "From outside in: epidermis with root hairs, cortex (large cells with spaces), endodermis (one layer with Casparian strips), "
   "pericycle, and vascular tissue (xylem and phloem). Water enters root hairs by osmosis and salts by active transport. They pass "
   "through the cortex cell to cell or along cell walls, through the endodermis into the xylem, and are carried up to the stem.",
   "جڑ کی اندرونی ساخت بیان کریں اور جڑ کے ذریعے نمکیات اور پانی کے جذب کو بیان کریں۔"),
 L(9, "3", 150, "9.3", "b", "Describe temperature, wind and humidity as the factors affecting the rate of transpiration.",
   "Temperature: higher temperature increases evaporation and the rate of transpiration. Wind: removes the moist air around leaves, "
   "so transpiration increases. Humidity: humid air has much water vapour, so transpiration slows; dry air increases it.",
   "ٹمپریچر، ہوا اور نمی کو ٹرانسپائریشن کی شرح پر اثر انداز ہونے والے عوامل کے طور پر بیان کریں۔", board=["long|transpiration"]),
 L(9, "4", 150, "9.4", "a", "Describe the mechanism of transport of water and salt in plants.",
   "Water and salts enter roots and reach the xylem. They rise in xylem vessels mainly by transpirational pull: water evaporates "
   "from leaf cells, which then take water from the xylem; because water molecules stick to each other (cohesion) and to the walls "
   "(adhesion), a continuous column is pulled up from root to leaf (cohesion-tension theory). Root pressure also pushes water up a little.",
   "پودوں میں پانی اور نمکیات کی ترسیل کا طریقۂ کار بیان کریں۔",
   board=["long|water-salt-transport", "long|water-transport", "long|water-transport-explain", "long|water-transport-how"]),
 L(9, "5", 150, "9.5", "a", "Explain the mechanism of food translocation by the Pressure Flow Mechanism.",
   "Sugar (sucrose) made in leaves (source) is actively loaded into sieve tubes. Water from the xylem enters by osmosis, building high "
   "pressure. At the sink (roots, fruits, growing parts) sugar is removed and water leaves, so pressure is low. Phloem sap flows from "
   "high to low pressure, i.e. from source to sink, in either direction.",
   "پریشر فلو میکانزم کے ذریعے خوراک کی منتقلی کا طریقۂ کار بیان کریں۔", board=["long|translocation-food", "long|source-sink"]),
 L(9, "6", 150, "9.7", "b", "How do the plants excrete extra water and salts from their bodies?",
   "Extra water is lost as vapour by transpiration and as drops by guttation through hydathodes. Extra salts are stored in vacuoles or "
   "old leaves that fall, or are given out by salt glands on the leaves of halophytes.",
   "پودے اپنے جسم سے زائد پانی اور نمکیات کیسے خارج کرتے ہیں؟"),
 L(9, "7", 150, "9.6", "b", "Describe the process of gaseous exchange in plants.",
   "Gases are exchanged by diffusion through stomata in leaves, lenticels in stems and the surface of roots. In light, CO₂ enters "
   "for photosynthesis and extra O₂ goes out; in the dark, O₂ enters for respiration and CO₂ goes out. Inside, gases move through "
   "air spaces of the spongy mesophyll.",
   "پودوں میں گیسوں کے تبادلے کا عمل بیان کریں۔", board=["long|gas-exchange-plants", "long|co2-o2-plants"]),
 L(9, "8", 150, "9.7", "b", "Describe the mechanisms/adaptations in plants for excretion of wastes.",
   "Plants have few wastes. CO₂ and O₂ are given out by diffusion through stomata and lenticels; extra water by transpiration and "
   "guttation; some wastes are stored in vacuoles or in leaves and bark that are shed; others are stored as gums, resins, latex, "
   "tannins or crystals (e.g. rubber latex, keekar gum).",
   "پودوں میں فاضل مادوں کے اخراج کے طریقے/موافقتیں بیان کریں۔"),
 L(9, "9", 150, "9.8", "a", "Explain osmotic adjustments in hydrophytes, xerophytes and halophytes.",
   "Hydrophytes (fresh water) get too much water: they have little or no cuticle, few or no stomata on submerged parts and air "
   "spaces; their cells do not burst because of the cell wall. Xerophytes (deserts) save water: thick cuticle, sunken stomata, small "
   "or spiny leaves, deep roots and succulent organs that store water. Halophytes (salty soil) keep a high salt concentration in "
   "their cells so they can still absorb water, and remove extra salts by salt glands.",
   "ہائیڈروفائٹس، زیروفائٹس اور ہیلوفائٹس میں اوسموٹک ایڈجسٹمنٹس بیان کریں۔", board=["long|osmotic-adjustment"]),

 I(9, "1", 150, "9.3", "Why do plants transpire more on a windy day compared to a humid one?",
   "Wind removes the moist air near the leaf surface, keeping a steep gradient of water vapour, so water evaporates fast. In humid "
   "air the air already holds much vapour, so the gradient and transpiration are small.",
   "پودے نم دن کی نسبت ہوا والے دن زیادہ ٹرانسپائریشن کیوں کرتے ہیں؟"),

 # ---- Chapter 10: Reproduction in Plants (exercise p. 163-166)
 M(10, "1", 163, "10.1", "Which organisms commonly reproduce by binary fission?",
   ["Yeast", "Bacteria", "Rhizopus", "Plants"], 1,
   "Bacteria divide into two by binary fission.",
   "کون سے جاندار عام طور پر بائنری فشن سے تولید کرتے ہیں؟", ["خمیر (یِیسٹ)", "بیکٹیریا", "رائزوپس", "پودے"]),
 M(10, "2", 163, "10.1", "The primary method of reproduction in yeast is:",
   ["Binary fission", "Spore formation", "Budding", "Fragmentation"], 2,
   "Yeast reproduces mainly by budding.",
   "خمیر میں تولید کا بنیادی طریقہ کیا ہے؟", ["بائنری فشن", "سپور فارمیشن", "بڈنگ", "فریگمنٹیشن"], board=["yeast-reproduction"]),
 M(10, "3", 163, "10.1", "Which is true about spore formation in fungi?",
   ["Fungi produce spores during sexual reproduction", "Fungi produce two kinds of spores",
    "Spores can only grow into new fungi in dry environments", "Spores are produced to withstand harsh conditions"], 3,
   "Spores have thick walls and survive unfavourable conditions.",
   "فنجائی میں سپور فارمیشن کے بارے میں کیا درست ہے؟",
   ["فنجائی جنسی تولید کے دوران سپورز بناتی ہیں", "فنجائی دو قسم کے سپورز بناتی ہیں", "سپورز صرف خشک ماحول میں نئی فنجائی بن سکتے ہیں",
    "سپورز سخت حالات برداشت کرنے کے لیے بنتے ہیں"], diff="medium"),
 M(10, "4", 163, "10.1", "What happens in some bacteria during harsh conditions?",
   ["Creation of a bud that detaches from the cell", "Formation of thick-walled endospores",
    "Splitting of the cell into two identical daughter cells", "Fusion of two bacterial cells"], 1,
   "Some bacteria form resistant endospores in bad conditions.",
   "سخت حالات میں کچھ بیکٹیریا میں کیا ہوتا ہے؟",
   ["ایک بڈ بنتا ہے جو خلیے سے الگ ہو جاتا ہے", "موٹی دیوار والے اینڈوسپورز بنتے ہیں", "خلیہ دو یکساں ڈاٹر سیلز میں تقسیم ہو جاتا ہے", "دو بیکٹیریل خلیے مل جاتے ہیں"],
   board=["bacteria-endospores"]),
 M(10, "5", 163, "10.1", "Which is an example of vegetative propagation through runners?",
   ["Potato", "Strawberry", "Onion", "Ginger"], 1,
   "Strawberry spreads by runners (stolons) that root at the nodes.",
   "رنرز کے ذریعے ویجیٹیٹو پروپیگیشن کی مثال کون سی ہے؟", ["آلو", "سٹرابیری", "پیاز", "ادرک"], board=["mcq|vegetative-propagation"]),
 M(10, "6", 163, "10.1", "Which plant propagates through tubers?",
   ["Onion", "Potato", "Ginger", "Garlic"], 1,
   "A potato is a stem tuber with eyes (buds) that grow into new plants.",
   "کون سا پودا ٹیوبرز کے ذریعے پھیلتا ہے؟", ["پیاز", "آلو", "ادرک", "لہسن"], board=["potato-reproduce", "tuber-example"]),
 M(10, "7", 164, "10.1", "The horizontal aboveground stem which produces leaves and roots at its nodes is:",
   ["Stolon", "Bulb", "Rhizome", "Corm"], 0,
   "A stolon (runner) grows along the ground surface; a rhizome grows under the ground.",
   "زمین کے اوپر افقی تنا جو اپنی گانٹھوں پر پتے اور جڑیں بناتا ہے، کیا کہلاتا ہے؟", ["سٹولن", "بلب", "رائزوم", "کورم"]),
 M(10, "8", 164, "10.1", "Which does NOT help a plant in vegetative propagation?",
   ["Rhizome", "Corm", "Runner", "Flower"], 3,
   "The flower is for sexual reproduction, not vegetative propagation.",
   "ان میں سے کون سی چیز پودے کی ویجیٹیٹو پروپیگیشن میں مدد نہیں دیتی؟", ["رائزوم", "کورم", "رنر", "پھول"]),
 M(10, "9", 164, "10.3", "Which part of the flower is responsible for producing pollen?",
   ["Stigma", "Anther", "Ovary", "Petal"], 1,
   "Pollen grains are made in the pollen sacs of the anther.",
   "پھول کا کون سا حصہ پولن بنانے کا ذمہ دار ہے؟", ["سٹگما", "اینتھر", "اووری", "پنکھڑی"], board=["pollen-part"]),
 M(10, "10", 164, "10.3", "Which is NOT a part of the carpel?",
   ["Filament", "Style", "Stigma", "Ovary"], 0,
   "The filament is part of the stamen.",
   "ان میں سے کون سا کارپل کا حصہ نہیں ہے؟", ["فلامنٹ", "سٹائل", "سٹگما", "اووری"]),
 M(10, "11", 164, "10.3", "Which structure forms the female gametophyte in flowering plants?",
   ["Pollen grain", "Ovule", "Anther", "Sepal"], 1,
   "The embryo sac (female gametophyte) develops inside the ovule.",
   "پھول دار پودوں میں کون سی ساخت مادہ گیمیٹوفائٹ بناتی ہے؟", ["پولن گرین", "اوویول", "اینتھر", "سیپل"], diff="medium"),
 M(10, "12", 164, "10.3", "The male gametophyte in flowering plants is known as:",
   ["Pollen grain", "Embryo sac", "Ovary", "Carpel"], 0,
   "The pollen grain is the male gametophyte.",
   "پھول دار پودوں میں نر گیمیٹوفائٹ کیا کہلاتا ہے؟", ["پولن گرین", "ایمبریو سیک", "اووری", "کارپل"]),
 M(10, "13", 165, "10.3", "Which structure is triploid (3n)?",
   ["Egg", "Fusion nucleus", "Endosperm nucleus", "Sperm"], 2,
   "A sperm (n) fuses with the fusion nucleus (2n) to form the triploid endosperm nucleus.",
   "کون سی ساخت ٹرپلائیڈ ⟨(3n)⟩ ہوتی ہے؟", ["انڈا (ایگ)", "فیوژن نیوکلیئس", "اینڈوسپرم نیوکلیئس", "سپرم"], diff="medium"),
 M(10, "14", 165, "10.3", "The embryo sac is formed inside the:",
   ["Filament", "Anther", "Style", "Ovule"], 3,
   "The megaspore in the ovule develops into the embryo sac.",
   "ایمبریو سیک کس کے اندر بنتی ہے؟", ["فلامنٹ", "اینتھر", "سٹائل", "اوویول"]),
 M(10, "15", 165, "10.3", "Double fertilization involves:",
   ["Fertilization of the egg by two male gametes", "Fertilization of two eggs in the same embryo sac by two sperms",
    "Fertilization of the egg and the fusion nucleus by two sperms", "Fertilization of the egg and the tube cell by two sperms"], 2,
   "One sperm fertilizes the egg (zygote) and the other fuses with the fusion nucleus (endosperm).",
   "دوہری فرٹیلائزیشن میں کیا شامل ہے؟",
   ["دو نر گیمیٹس سے انڈے کی فرٹیلائزیشن", "ایک ہی ایمبریو سیک میں دو سپرمز سے دو انڈوں کی فرٹیلائزیشن",
    "دو سپرمز سے انڈے اور فیوژن نیوکلیئس کی فرٹیلائزیشن", "دو سپرمز سے انڈے اور ٹیوب سیل کی فرٹیلائزیشن"], board=["short|double-fertilization"], diff="medium"),

 S(10, "1", 165, "10.1", "Write a short note on budding in yeast.",
   "A small outgrowth (bud) forms on the yeast cell; the nucleus divides and one nucleus moves into the bud. The bud grows and "
   "separates, or stays attached and forms a chain of cells.",
   "خمیر میں بڈنگ پر مختصر نوٹ لکھیں۔", board=["short|yeast-budding", "long|yeast-budding"]),
 S(10, "2", 165, "10.1", "Write a short note on spore formation in fungi.",
   "Fungi such as Rhizopus form sporangia at the tips of hyphae. Many spores are made inside; when the sporangium bursts they are "
   "carried by air and each grows into a new fungus in suitable conditions.",
   "فنجائی میں سپور فارمیشن پر مختصر نوٹ لکھیں۔"),
 S(10, "3", 165, "10.1", "What are the advantages of spore formation in fungi and bacteria?",
   "Large numbers are made quickly; they are light and spread far; thick walls let them survive heat, cold and drought.",
   "فنجائی اور بیکٹیریا میں سپور فارمیشن کے فوائد کیا ہیں؟"),
 S(10, "4", 165, "10.1", "Describe how vegetative propagation occurs through runners.",
   "Runners (stolons) are thin stems growing along the soil surface from the parent plant. At their nodes they form roots and "
   "buds that grow into new plants, which separate when the runner dies, e.g. strawberry, grass.",
   "رنرز کے ذریعے ویجیٹیٹو پروپیگیشن کیسے ہوتی ہے، بیان کریں۔", board=["runners-propagation"]),
 S(10, "5", 165, "10.1", "State how potatoes reproduce through tubers.",
   "A potato tuber is a swollen underground stem with food. Its eyes are buds; when planted, each eye sprouts into a shoot and roots "
   "using the stored food, forming a new plant.",
   "بیان کریں کہ آلو ٹیوبرز کے ذریعے کیسے تولید کرتے ہیں۔", board=["potato-tuber"]),
 S(10, "6", 165, "10.1", "Describe the advantages and disadvantages of vegetative propagation.",
   "Advantages: quick and sure, new plants are identical to the parent (good qualities kept), seedless plants (banana) can be grown. "
   "Disadvantages: no variation, so all plants can be killed by the same disease; crowding near the parent.",
   "ویجیٹیٹو پروپیگیشن کے فوائد اور نقصانات بیان کریں۔", board=["long|vegetative-propagation-pros", "long|vegetative-propagation"]),
 S(10, "7", 165, "10.3", "Name the four whorls present in a flower and also tell the components of each whorl.",
   "Calyx (sepals), corolla (petals), androecium (stamens, each with anther and filament) and gynoecium (carpels, each with stigma, "
   "style and ovary).",
   "پھول میں موجود چار حلقوں کے نام لکھیں اور ہر حلقے کے اجزا بھی بتائیں۔"),
 S(10, "8", 165, "10.3", "Briefly describe the formation of egg cell and polar nuclei within the embryo sac of a flower.",
   "In the ovule a megaspore mother cell divides by meiosis; one megaspore survives and its nucleus divides three times by mitosis "
   "to form 8 nuclei. One near the micropyle becomes the egg cell (with two synergids), two in the centre are the polar nuclei that "
   "fuse into the fusion nucleus, and three at the other end are antipodals.",
   "پھول کی ایمبریو سیک میں ایگ سیل اور پولر نیوکلیائی کی تشکیل مختصراً بیان کریں۔", diff="medium"),
 S(10, "9", 166, "10.1", "Differentiate between: (i) Asexual and sexual reproduction (ii) Binary fission in bacteria and amoeba (iii) Stolon and rhizome (iv) Bulb and corm (v) Cutting and grafting (vi) Vegetative propagation and artificial propagation (vii) Male and female gametophytes (viii) Calyx and corolla (ix) Stamen and carpel.",
   "(i) Asexual: one parent, no gametes, identical offspring; sexual: gametes fuse, offspring vary. (ii) Bacteria: DNA copies and the "
   "cell splits without mitosis; Amoeba: nucleus divides by mitosis, then the cytoplasm. (iii) Stolon grows above ground; rhizome "
   "grows underground (ginger). (iv) Bulb: short stem with fleshy leaves (onion); corm: swollen solid stem (arvi). (v) Cutting: a "
   "piece of stem planted to root; grafting: a shoot (scion) joined to a rooted plant (stock). (vi) Vegetative propagation occurs "
   "naturally; artificial propagation is done by humans. (vii) Male gametophyte is the pollen grain; female is the embryo sac. "
   "(viii) Calyx is the outer whorl of sepals (protects bud); corolla is the whorl of petals (attracts insects). (ix) Stamen is the "
   "male part (anther, filament); carpel is the female part (stigma, style, ovary).",
   "فرق بیان کریں: (i) غیر جنسی اور جنسی تولید (ii) بیکٹیریا اور امیبا میں بائنری فشن (iii) سٹولن اور رائزوم (iv) بلب اور کورم (v) کٹنگ اور گرافٹنگ (vi) ویجیٹیٹو پروپیگیشن اور مصنوعی پروپیگیشن (vii) نر اور مادہ گیمیٹوفائٹس (viii) کیلکس اور کرولا (ix) سٹیمن اور کارپل۔",
   board=["sexual-asexual", "bulb-corm", "corm-bulb", "long|cutting-grafting", "natural-artificial-propagation", "calyx-corolla", "stamen-carpel"],
   diff="medium"),

 L(10, "1", 166, "10.1", "b", "Explain the process of binary fission in bacteria and describe how it leads to the formation of two daughter bacteria.",
   "The bacterium grows to about double its size. Its circular DNA, attached to the cell membrane, copies itself. The two DNA copies "
   "move apart as the cell lengthens. The cell membrane grows inward and a new cell wall forms across the middle, dividing the cell "
   "into two identical daughter bacteria, each with one DNA. Under good conditions this can happen every 20 minutes.",
   "بیکٹیریا میں بائنری فشن کا عمل بیان کریں اور بتائیں کہ اس سے دو ڈاٹر بیکٹیریا کیسے بنتے ہیں۔",
   board=["long|bacteria-binary-fission", "long|bacteria-binary-diagram"]),
 L(10, "2", 166, "10.1", "a", "What do you mean by vegetative propagation? Differentiate among different plant structures modified for vegetative propagation.",
   "Vegetative propagation is asexual reproduction in which new plants grow from vegetative parts (root, stem, leaf). Structures: "
   "Stolon/runner: horizontal stem above ground rooting at nodes (strawberry). Rhizome: horizontal underground stem with nodes and "
   "buds (ginger). Tuber: swollen tip of an underground stem with eyes (potato). Bulb: short underground stem with fleshy leaves "
   "(onion, garlic). Corm: short, swollen, solid underground stem (arvi, crocus). Suckers grow from underground stems (mint), and "
   "leaves form buds in Bryophyllum.",
   "ویجیٹیٹو پروپیگیشن سے کیا مراد ہے؟ ویجیٹیٹو پروپیگیشن کے لیے تبدیل شدہ پودوں کی مختلف ساختوں میں فرق کریں۔"),
 L(10, "3", 166, "10.2", "a", "Describe the ways by which humans can grow new plants by using the vegetative parts of the parent plants.",
   "Artificial propagation: 1. Cutting: a piece of stem with nodes is planted in moist soil and grows roots (rose, sugarcane). "
   "2. Grafting: a shoot (scion) of a good plant is joined to a rooted plant (stock) and they grow as one (mango, citrus). "
   "3. Layering: a branch is bent and covered with soil until it roots, then cut off (jasmine). 4. Tissue culture: small pieces of "
   "tissue grow into many plants on a nutrient medium.",
   "ان طریقوں کو بیان کریں جن کے ذریعے انسان والدین پودوں کے ویجیٹیٹو حصوں سے نئے پودے اگا سکتے ہیں۔"),
 L(10, "4", 166, "10.3", "b", "Define sporophyte and gametophyte. State their roles in the life cycle of plants.",
   "The sporophyte is the diploid (2n) generation that produces haploid spores by meiosis; in flowering plants it is the main plant. "
   "The gametophyte is the haploid (n) generation that grows from a spore and produces gametes by mitosis (pollen grain and embryo "
   "sac in flowering plants). Gametes fuse to form a zygote that grows into a new sporophyte, so the two generations alternate.",
   "سپوروفائٹ اور گیمیٹوفائٹ کی تعریف کریں۔ پودوں کے لائف سائیکل میں ان کے کردار بیان کریں۔"),
 L(10, "5", 166, "10.3", "a", "Explain the life cycle of flowering plants, focusing on the alternation between the gametophyte and sporophyte generations.",
   "The plant body is the sporophyte (2n). In the anther, microspore mother cells divide by meiosis into microspores, which become "
   "pollen grains (male gametophytes) with two sperms. In the ovule, a megaspore forms by meiosis and develops into the embryo sac "
   "(female gametophyte) with an egg and a fusion nucleus. After pollination the pollen tube carries sperms to the embryo sac; double "
   "fertilization forms a zygote (2n) and an endosperm (3n). The zygote grows into an embryo in the seed, which germinates into a new "
   "sporophyte. Thus sporophyte and gametophyte generations alternate.",
   "پھول دار پودوں کا لائف سائیکل بیان کریں اور گیمیٹوفائٹ اور سپوروفائٹ نسلوں کی ادلا بدلی پر توجہ دیں۔"),
 L(10, "6", 166, "10.3", "b", "Describe how the female gametophyte (embryo sac) develops within the ovule of a flower.",
   "Inside the ovule a megaspore mother cell (2n) divides by meiosis into four megaspores; three degenerate. The surviving megaspore "
   "enlarges and its nucleus divides three times by mitosis, giving eight nuclei. Walls form: three cells at the micropylar end (egg "
   "and two synergids), three antipodals at the other end, and two polar nuclei in the centre that fuse to form the fusion nucleus. "
   "This seven-celled structure is the embryo sac.",
   "پھول کے اوویول میں مادہ گیمیٹوفائٹ (ایمبریو سیک) کیسے بنتی ہے، بیان کریں۔"),

 I(10, "1", 166, "10.1", "Why are spores considered an adaptation for survival in harsh environmental conditions?",
   "Spores have thick protective walls, need little water, stay dormant for long and are made in huge numbers, so some survive heat, "
   "cold and drought and grow when conditions improve.",
   "سپورز کو سخت ماحولیاتی حالات میں بقا کے لیے موافقت کیوں سمجھا جاتا ہے؟"),
 I(10, "2", 166, "10.3", "How do asexual and sexual reproduction contribute differently to the genetic diversity of plant populations?",
   "Asexual reproduction makes identical copies, so diversity stays low. Sexual reproduction mixes genes of two parents through "
   "meiosis and fertilization, giving variation that helps the population adapt.",
   "غیر جنسی اور جنسی تولید پودوں کی آبادی کے جینیاتی تنوع میں مختلف طریقے سے کیسے حصہ ڈالتے ہیں؟"),
 I(10, "3", 166, "10.3", "How does the pollen tube facilitate the process of fertilization in flowering plants?",
   "After pollination the pollen grain grows a tube through the stigma and style into the ovule; it carries the two sperms to the "
   "embryo sac, so fertilization takes place without water.",
   "پھول دار پودوں میں پولن ٹیوب فرٹیلائزیشن کے عمل میں کیسے مدد دیتی ہے؟"),
]

globals().update(split(ITEMS))
