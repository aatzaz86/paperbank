# -*- coding: utf-8 -*-
"""PCTB (SNC) General Science Grade 6 — 12 chapters. Grade-6 level, in our own words from the standard SNC General
Science 6 curriculum. Every item carries English and Urdu (⟨ ⟩ reads LTR). Prints in English and Urdu medium.
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT: (sec, diff, q, q_ur, ans)
LONG (whole question, 6 marks): (sec, diff, q, q_ur, ans)"""

U = {}

# ───────────── Chapter 1: Cellular Organization ─────────────
U[1] = dict(MCQ=[
("1.1", "easy", "The basic structural and functional unit of life is the:", "زندگی کی بنیادی ساختی اور عملی اکائی ہے:",
 ["cell", "tissue", "organ", "atom"], ["خلیہ", "نسیج", "عضو", "ایٹم"], "All living things are made of cells."),
("1.1", "easy", "The cell was discovered with the help of a:", "خلیہ کس آلے کی مدد سے دریافت ہوا؟",
 ["microscope", "telescope", "barometer", "thermometer"], ["خوردبین", "دوربین", "بیرومیٹر", "تھرمامیٹر"], "A microscope magnifies tiny cells."),
("1.2", "medium", "The part of the cell that controls all its activities is the:", "خلیے کی تمام سرگرمیوں کو کنٹرول کرنے والا حصہ ہے:",
 ["nucleus", "cell wall", "vacuole", "cytoplasm"], ["مرکزہ", "خلیاتی دیوار", "ویکیول", "سائٹوپلازم"], "The nucleus is the control centre."),
("1.2", "medium", "A structure found in a plant cell but not in an animal cell is the:", "پودے کے خلیے میں پایا جانے والا مگر جانور کے خلیے میں نہ پایا جانے والا حصہ ہے:",
 ["cell wall", "nucleus", "cell membrane", "cytoplasm"], ["خلیاتی دیوار", "مرکزہ", "خلیاتی جھلی", "سائٹوپلازم"], "Plant cells have a cell wall; animal cells do not."),
], SHORT=[
("1.1", "easy", "What is a cell?", "خلیہ کیا ہے؟",
 "A cell is the basic structural and functional unit of all living things. Every living organism is made of one or more cells. Some organisms have a single cell, while others have billions of cells."),
("1.2", "medium", "Write any two differences between a plant cell and an animal cell.", "پودے اور جانور کے خلیے میں کوئی دو فرق لکھیے۔",
 "A plant cell has a rigid cell wall and large vacuoles, and contains chloroplasts for making food; an animal cell has no cell wall, has smaller vacuoles, and has no chloroplasts. Plant cells are usually regular in shape, while animal cells are irregular."),
], LONG=[
("1.2", "medium", "Describe the main parts of a cell and their functions.", "خلیے کے اہم حصوں اور ان کے افعال بیان کیجیے۔",
 "A typical cell has three main parts. (1) The cell membrane is a thin covering that surrounds the cell, controls what enters and leaves, and gives the cell its shape. (2) The cytoplasm is a jelly-like material inside the cell where most of the cell's activities and reactions take place; it holds the tiny structures called organelles. (3) The nucleus is the rounded, dense body that acts as the control centre of the cell and directs all its activities, including growth and reproduction. In addition, a plant cell has a rigid cell wall outside the membrane for support, large vacuoles for storage, and green chloroplasts that make food by photosynthesis. Together these parts keep the cell alive and working."),
])

# ───────────── Chapter 2: Reproduction in Plants ─────────────
U[2] = dict(MCQ=[
("2.1", "easy", "The reproductive part of a plant is the:", "پودے کا تولیدی حصہ ہے:",
 ["flower", "root", "stem", "leaf"], ["پھول", "جڑ", "تنا", "پتا"], "Flowers contain the reproductive organs."),
("2.1", "easy", "The male part of a flower that produces pollen is the:", "پھول کا نر حصہ جو زیرہ پیدا کرتا ہے:",
 ["stamen", "pistil", "petal", "sepal"], ["اسٹیمن (زیرہ دان)", "پسٹل", "پنکھڑی", "سیپل"], "The stamen (anther) produces pollen."),
("2.2", "medium", "The transfer of pollen from the anther to the stigma is called:", "زیرہ کا اینتھر سے اسٹگما تک منتقل ہونا کہلاتا ہے:",
 ["pollination", "germination", "respiration", "digestion"], ["زیرہ افشانی (پولینیشن)", "اگاؤ", "تنفس", "ہاضمہ"], "Pollination is the transfer of pollen."),
("2.2", "medium", "After fertilization, the ovule of a flower develops into a:", "بارآوری کے بعد پھول کا بیضہ بن جاتا ہے:",
 ["seed", "petal", "root", "leaf"], ["بیج", "پنکھڑی", "جڑ", "پتا"], "The ovule becomes the seed; the ovary becomes the fruit."),
], SHORT=[
("2.1", "easy", "Name the main parts of a flower.", "پھول کے اہم حصوں کے نام لکھیے۔",
 "The main parts of a flower are the sepals (which protect the bud), the petals (which are coloured and attract insects), the stamens (the male parts that make pollen), and the pistil or carpel (the female part with the stigma, style and ovary)."),
("2.2", "medium", "What is pollination? Name its two types.", "زیرہ افشانی کیا ہے؟ اس کی دو اقسام کے نام لکھیے۔",
 "Pollination is the transfer of pollen grains from the anther (male part) to the stigma (female part) of a flower. Its two types are self-pollination (within the same flower or plant) and cross-pollination (to the flower of another plant, usually by wind or insects)."),
], LONG=[
("2.2", "medium", "Explain sexual reproduction in flowering plants (pollination, fertilization and seed formation).", "پھولدار پودوں میں جنسی تولید (زیرہ افشانی، بارآوری اور بیج بننا) بیان کیجیے۔",
 "In flowering plants, reproduction takes place in the flower. The stamens produce pollen grains that contain the male gametes, and the pistil contains ovules with the female gametes. First, pollination occurs: pollen is carried from the anther to the stigma by wind, water or insects. The pollen grain then grows a tube down to the ovule, and the male gamete joins with the female gamete inside the ovule — this is fertilization. After fertilization, the ovule becomes the seed, which holds a tiny baby plant (embryo) and stored food, and the ovary grows into the fruit that protects the seeds. When a seed gets water, air and warmth, it germinates and grows into a new plant, completing the life cycle."),
])

# ───────────── Chapter 3: Balanced Diet ─────────────
U[3] = dict(MCQ=[
("3.1", "easy", "The nutrients that give us the most energy are:", "سب سے زیادہ توانائی دینے والے غذائی اجزا ہیں:",
 ["carbohydrates and fats", "vitamins", "minerals", "water"], ["کاربوہائیڈریٹس اور چکنائیاں", "وٹامنز", "معدنیات", "پانی"], "Carbohydrates and fats are energy foods."),
("3.1", "easy", "Foods that help the body grow and repair tissues are rich in:", "جسم کی نشوونما اور مرمت میں مدد دینے والی غذائیں کس سے بھرپور ہوتی ہیں؟",
 ["proteins", "sugars", "fats", "water"], ["پروٹین", "شکر", "چکنائی", "پانی"], "Proteins build and repair the body."),
("3.2", "medium", "A diet that contains all nutrients in the right amounts is called a:", "جس غذا میں تمام اجزا مناسب مقدار میں ہوں وہ کہلاتی ہے:",
 ["balanced diet", "junk diet", "liquid diet", "fast"], ["متوازن غذا", "جنک غذا", "مائع غذا", "روزہ"], "A balanced diet has all nutrients in correct amounts."),
("3.2", "medium", "A lack of vitamin C in the diet causes the disease:", "غذا میں وٹامن ⟨C⟩ کی کمی سے کون سی بیماری ہوتی ہے؟",
 ["scurvy", "rickets", "night blindness", "goitre"], ["اسکروی", "ریکٹس", "رتوندھی", "گلھڑ"], "Vitamin C deficiency causes scurvy."),
], SHORT=[
("3.1", "easy", "Name the main components of food.", "غذا کے اہم اجزا کے نام لکھیے۔",
 "The main components of food are carbohydrates, proteins, fats, vitamins, minerals, water and roughage (dietary fibre). Each is needed by the body for a different purpose."),
("3.2", "medium", "What is a balanced diet? Why is it important?", "متوازن غذا کیا ہے؟ یہ کیوں ضروری ہے؟",
 "A balanced diet is one that contains all the nutrients — carbohydrates, proteins, fats, vitamins, minerals, water and roughage — in the right amounts needed by the body. It is important because it provides energy, helps the body grow and repair, protects against diseases, and keeps us healthy and active."),
], LONG=[
("3.1", "medium", "Describe the main nutrients in our food and the function of each.", "ہماری غذا کے اہم اجزا اور ہر ایک کا کام بیان کیجیے۔",
 "Our food contains several nutrients, each with its own job. (1) Carbohydrates (in bread, rice, potatoes and sugar) are the main source of energy. (2) Fats (in oil, butter and nuts) give a large amount of stored energy and keep the body warm. (3) Proteins (in meat, eggs, milk and pulses) build new cells and repair the body, so they are needed for growth. (4) Vitamins (in fruits and vegetables) protect the body from diseases; for example, vitamin C prevents scurvy and vitamin D helps bones. (5) Minerals such as calcium and iron make bones and blood strong. (6) Water is needed for digestion, blood and removing wastes. (7) Roughage (fibre) helps the food move through the gut and prevents constipation. A healthy person needs all these in a balanced diet."),
])

# ───────────── Chapter 4: Human Digestive System ─────────────
U[4] = dict(MCQ=[
("4.1", "easy", "Digestion of food begins in the:", "غذا کا ہاضمہ شروع ہوتا ہے:",
 ["mouth", "stomach", "small intestine", "large intestine"], ["منہ میں", "معدے میں", "چھوٹی آنت میں", "بڑی آنت میں"], "Chewing and saliva begin digestion in the mouth."),
("4.1", "easy", "The muscular bag where food is churned with digestive juices is the:", "جس عضلاتی تھیلی میں غذا ہاضمی رطوبتوں سے ملائی جاتی ہے وہ ہے:",
 ["stomach", "liver", "kidney", "lung"], ["معدہ", "جگر", "گردہ", "پھیپھڑا"], "The stomach churns food with gastric juice."),
("4.2", "medium", "Most of the digested food is absorbed into the blood in the:", "ہضم شدہ غذا کا زیادہ تر حصہ خون میں جذب ہوتا ہے:",
 ["small intestine", "stomach", "mouth", "large intestine"], ["چھوٹی آنت میں", "معدے میں", "منہ میں", "بڑی آنت میں"], "The small intestine absorbs digested food."),
("4.2", "medium", "The main job of the large intestine is to absorb:", "بڑی آنت کا بنیادی کام کس کو جذب کرنا ہے؟",
 ["water", "proteins", "fats", "oxygen"], ["پانی", "پروٹین", "چکنائی", "آکسیجن"], "The large intestine absorbs water from undigested food."),
], SHORT=[
("4.1", "easy", "Name the organs of the human digestive system in order.", "انسانی نظامِ ہضم کے اعضا ترتیب سے لکھیے۔",
 "The organs of the digestive system, in order, are the mouth, oesophagus (food pipe), stomach, small intestine, large intestine and anus. The liver and pancreas help by sending digestive juices."),
("4.2", "medium", "What is digestion? Why is it necessary?", "ہاضمہ کیا ہے؟ یہ کیوں ضروری ہے؟",
 "Digestion is the process of breaking down the food we eat into small, soluble substances that the body can absorb and use. It is necessary because large pieces of food cannot pass into the blood; only after digestion can the nutrients be absorbed to give energy and build the body."),
], LONG=[
("4.1", "medium", "Describe how food is digested as it passes through the human digestive system.", "انسانی نظامِ ہضم میں سے گزرتے ہوئے غذا کس طرح ہضم ہوتی ہے بیان کیجیے۔",
 "Food is digested step by step as it moves through the digestive system. In the mouth, the teeth chew the food into small pieces and saliva mixes with it and begins to break down starch. The food then passes down the oesophagus to the stomach, where muscular walls churn it and gastric juice (with acid and enzymes) breaks down proteins, turning the food into a paste. Next it enters the small intestine, where juices from the liver (bile) and pancreas, and the intestine itself, complete the digestion; the digested food is then absorbed through the walls of the small intestine into the blood. The undigested material passes into the large intestine, where water is absorbed, and the remaining waste is removed from the body through the anus. In this way the body gets the nutrients it needs."),
])

# ───────────── Chapter 5: Matter as Particles ─────────────
U[5] = dict(MCQ=[
("5.1", "easy", "Anything that has mass and occupies space is called:", "جس چیز میں کمیت ہو اور وہ جگہ گھیرے، کہلاتی ہے:",
 ["matter", "energy", "force", "light"], ["مادہ", "توانائی", "قوت", "روشنی"], "Matter has mass and takes up space."),
("5.1", "easy", "The three states of matter are:", "مادے کی تین حالتیں ہیں:",
 ["solid, liquid and gas", "hot, cold and warm", "big, small and tiny", "red, green and blue"], ["ٹھوس، مائع اور گیس", "گرم، سرد اور نیم گرم", "بڑا، چھوٹا اور ننھا", "سرخ، سبز اور نیلا"], "Solid, liquid and gas are the states of matter."),
("5.2", "medium", "In which state of matter are the particles packed most closely together?", "مادے کی کس حالت میں ذرات سب سے زیادہ قریب قریب ہوتے ہیں؟",
 ["solid", "liquid", "gas", "vapour"], ["ٹھوس میں", "مائع میں", "گیس میں", "بخارات میں"], "Solid particles are closely packed in fixed positions."),
("5.2", "medium", "When a solid is heated and turns into a liquid, the process is called:", "جب ٹھوس کو گرم کر کے مائع بنایا جائے تو یہ عمل کہلاتا ہے:",
 ["melting", "freezing", "evaporation", "condensation"], ["پگھلنا (میلٹنگ)", "جمنا", "بخارات بننا", "تکثیف"], "Melting is solid turning to liquid on heating."),
], SHORT=[
("5.1", "easy", "What is matter? Name its three states.", "مادہ کیا ہے؟ اس کی تین حالتوں کے نام لکھیے۔",
 "Matter is anything that has mass and takes up space (occupies volume). Everything around us is made of matter. Its three states are solid, liquid and gas."),
("5.2", "medium", "Describe the arrangement of particles in solids, liquids and gases.", "ٹھوس، مائع اور گیس میں ذرات کی ترتیب بیان کیجیے۔",
 "In a solid, the particles are packed very closely in fixed positions and only vibrate, so a solid has a fixed shape and volume. In a liquid, the particles are close but can move past one another, so a liquid has a fixed volume but takes the shape of its container. In a gas, the particles are far apart and move freely and fast, so a gas has neither a fixed shape nor a fixed volume and fills its container."),
], LONG=[
("5.2", "medium", "Explain the particle model of matter and use it to describe the three states of matter.", "مادے کے ذراتی ماڈل کی وضاحت کیجیے اور اس سے مادے کی تین حالتیں بیان کیجیے۔",
 "The particle model says that all matter is made up of tiny particles that are too small to see, and that these particles are always moving. The way the particles are arranged and how much they move decides the state of the matter. In a solid, the particles are tightly packed in a regular pattern and can only vibrate in their places, so solids are hard and keep a fixed shape and volume. In a liquid, the particles are still close together but can slide over one another, so a liquid keeps a fixed volume but flows and takes the shape of its container. In a gas, the particles are far apart and move quickly in all directions, so a gas has no fixed shape or volume and spreads out to fill any space. When matter is heated, its particles gain energy and move more, which is why solids melt into liquids and liquids evaporate into gases."),
])

# ───────────── Chapter 6: Elements and Compounds ─────────────
U[6] = dict(MCQ=[
("6.1", "easy", "A pure substance made of only one kind of atom is called an:", "صرف ایک قسم کے ایٹم سے بنا خالص مادہ کہلاتا ہے:",
 ["element", "compound", "mixture", "solution"], ["عنصر (ایلیمنٹ)", "مرکب", "آمیزہ", "محلول"], "An element contains only one kind of atom."),
("6.1", "easy", "The symbol of the element oxygen is:", "عنصر آکسیجن کی علامت ہے:",
 ["O", "Ox", "Og", "On"], ["⟨O⟩", "⟨Ox⟩", "⟨Og⟩", "⟨On⟩"], "Oxygen's symbol is O."),
("6.2", "medium", "Water is an example of a:", "پانی کس کی مثال ہے؟",
 ["compound", "element", "mixture", "metal"], ["مرکب", "عنصر", "آمیزہ", "دھات"], "Water (H₂O) is a compound of hydrogen and oxygen."),
("6.2", "medium", "When two or more elements combine chemically, they form a:", "جب دو یا زیادہ عناصر کیمیائی طور پر ملیں تو بنتا ہے:",
 ["compound", "mixture", "solution", "new element"], ["مرکب", "آمیزہ", "محلول", "نیا عنصر"], "A chemical combination of elements is a compound."),
], SHORT=[
("6.1", "easy", "What is an element? Give two examples.", "عنصر کیا ہے؟ دو مثالیں دیجیے۔",
 "An element is a pure substance made up of only one kind of atom, which cannot be broken down into simpler substances by chemical means. Examples are oxygen, hydrogen, iron, gold and carbon."),
("6.2", "medium", "Differentiate between an element and a compound.", "عنصر اور مرکب میں فرق کیجیے۔",
 "An element is made of only one kind of atom and cannot be broken down into simpler substances (e.g. oxygen, iron). A compound is formed when two or more elements combine chemically in a fixed ratio, and it has properties different from its elements (e.g. water, which is made of hydrogen and oxygen)."),
], LONG=[
("6.2", "medium", "Explain elements and compounds with examples, and state how they differ.", "عناصر اور مرکبات کو مثالوں سے بیان کیجیے اور ان کا فرق بتائیے۔",
 "All matter is made of pure substances or mixtures. A pure substance can be an element or a compound. An element is a substance made of only one kind of atom; it cannot be split into anything simpler by chemical means. There are over a hundred elements, such as oxygen (O), hydrogen (H), carbon (C), iron (Fe) and gold (Au), and each has its own symbol. A compound is formed when two or more elements join together chemically in a fixed proportion, and the compound has new properties that are different from the elements that made it. For example, water (H₂O) is a compound of the gases hydrogen and oxygen, and common salt (NaCl) is a compound of the metal sodium and the gas chlorine. The main difference is that an element contains one kind of atom and cannot be broken down, while a compound contains two or more elements chemically joined and can be broken down into them. Compounds always have a fixed composition."),
])

# ───────────── Chapter 7: Mixtures ─────────────
U[7] = dict(MCQ=[
("7.1", "easy", "When two or more substances are mixed without a chemical reaction, they form a:", "جب دو یا زیادہ مادے بغیر کیمیائی تعامل کے ملائے جائیں تو بنتا ہے:",
 ["mixture", "compound", "element", "atom"], ["آمیزہ (مکسچر)", "مرکب", "عنصر", "ایٹم"], "A mixture has no chemical combination."),
("7.1", "easy", "A mixture of salt dissolved in water is called a:", "پانی میں حل شدہ نمک کا آمیزہ کہلاتا ہے:",
 ["solution", "compound", "element", "suspension"], ["محلول (سولیوشن)", "مرکب", "عنصر", "معلق"], "Salt in water is a solution."),
("7.2", "medium", "Which method is used to separate sand from water?", "ریت کو پانی سے الگ کرنے کے لیے کون سا طریقہ استعمال ہوتا ہے؟",
 ["filtration", "evaporation", "distillation", "magnet"], ["چھاننا (فلٹریشن)", "بخارات بنانا", "تقطیر", "مقناطیس"], "Filtration separates insoluble sand from water."),
("7.2", "medium", "To get salt back from salt water, we use:", "نمکین پانی سے نمک واپس حاصل کرنے کے لیے استعمال کرتے ہیں:",
 ["evaporation", "filtration", "a magnet", "a sieve"], ["بخارات بنانا (ایواپوریشن)", "چھاننا", "مقناطیس", "چھلنی"], "Evaporation leaves the dissolved salt behind."),
], SHORT=[
("7.1", "easy", "What is a mixture? Give two examples.", "آمیزہ (مکسچر) کیا ہے؟ دو مثالیں دیجیے۔",
 "A mixture is formed when two or more substances are mixed together without any chemical reaction, so each keeps its own properties and they can be separated by physical methods. Examples are a mixture of sand and water, salt and water, and air (a mixture of gases)."),
("7.2", "medium", "Name any three methods used to separate mixtures.", "آمیزوں کو الگ کرنے کے کوئی تین طریقے لکھیے۔",
 "Mixtures can be separated by physical methods such as: filtration (to separate an insoluble solid from a liquid, e.g. sand from water); evaporation (to get a dissolved solid back, e.g. salt from salt water); a magnet (to separate magnetic materials like iron); picking by hand; sieving; and distillation (to get pure liquid)."),
], LONG=[
("7.2", "medium", "Explain, with examples, the common methods of separating mixtures.", "آمیزوں کو الگ کرنے کے عام طریقے مثالوں کے ساتھ بیان کیجیے۔",
 "The substances in a mixture keep their own properties, so they can be separated by simple physical methods. (1) Hand picking is used to remove large, visible impurities, such as stones from rice. (2) Sieving separates particles of different sizes, such as flour from bran. (3) A magnet is used to separate magnetic materials, such as iron filings from sand. (4) Filtration separates an insoluble solid from a liquid by passing the mixture through filter paper, such as sand from water. (5) Evaporation is used to get back a dissolved solid by heating the solution so the water escapes as vapour, leaving the solid, such as salt from salt water. (6) Distillation is used to get pure water from a solution by evaporating and then condensing the vapour. The method chosen depends on the properties of the substances in the mixture."),
])

# ───────────── Chapter 8: Energy ─────────────
U[8] = dict(MCQ=[
("8.1", "easy", "The ability to do work is called:", "کام کرنے کی صلاحیت کہلاتی ہے:",
 ["energy", "force", "matter", "mass"], ["توانائی", "قوت", "مادہ", "کمیت"], "Energy is the capacity to do work."),
("8.1", "easy", "The energy stored in food and fuels is a form of:", "غذا اور ایندھن میں ذخیرہ توانائی کس قسم کی ہے؟",
 ["chemical energy", "sound energy", "light energy", "electrical energy"], ["کیمیائی توانائی", "صوتی توانائی", "روشنی کی توانائی", "برقی توانائی"], "Food and fuels store chemical energy."),
("8.2", "medium", "Energy from the Sun is called:", "سورج سے آنے والی توانائی کہلاتی ہے:",
 ["solar energy", "wind energy", "nuclear energy", "chemical energy"], ["شمسی توانائی (سولر انرجی)", "ہوائی توانائی", "نیوکلیائی توانائی", "کیمیائی توانائی"], "Solar energy comes from the Sun."),
("8.2", "medium", "A moving object possesses:", "حرکت کرتی ہوئی چیز میں ہوتی ہے:",
 ["kinetic energy", "potential energy", "chemical energy", "no energy"], ["حرکی توانائی (کائنیٹک)", "مخفی توانائی", "کیمیائی توانائی", "کوئی توانائی نہیں"], "A moving body has kinetic energy."),
], SHORT=[
("8.1", "easy", "What is energy? Name any four of its forms.", "توانائی کیا ہے؟ اس کی کوئی چار صورتیں لکھیے۔",
 "Energy is the ability (capacity) to do work. Its forms include heat, light, sound, electrical, chemical, mechanical (kinetic and potential), and nuclear energy."),
("8.2", "medium", "What is meant by renewable and non-renewable sources of energy? Give one example of each.", "قابلِ تجدید اور ناقابلِ تجدید توانائی کے ذرائع سے کیا مراد ہے؟ ہر ایک کی ایک مثال دیجیے۔",
 "Renewable sources of energy can be used again and again and do not run out, such as sunlight (solar), wind and water (hydel). Non-renewable sources are limited and will run out one day, such as coal, oil and natural gas (fossil fuels)."),
], LONG=[
("8.2", "medium", "Explain that energy can change from one form to another, with examples.", "اس بات کی وضاحت کیجیے کہ توانائی ایک صورت سے دوسری صورت میں بدل سکتی ہے، مثالوں کے ساتھ۔",
 "Energy cannot be created or destroyed, but it can change (be converted) from one form to another; this is called energy transformation. Many everyday examples show this. In an electric bulb, electrical energy changes into light and heat energy. In a radio or speaker, electrical energy changes into sound energy. When we eat food, the chemical energy stored in it is changed into movement (kinetic) and heat energy in our bodies. A moving fan changes electrical energy into mechanical (kinetic) energy. In a torch, chemical energy in the cells changes into electrical and then light energy. Plants change the Sun's light energy into chemical energy stored in food during photosynthesis. In all these changes, the total amount of energy stays the same; it only changes its form. Understanding these changes helps us use energy wisely."),
])

# ───────────── Chapter 9: Electricity ─────────────
U[9] = dict(MCQ=[
("9.1", "easy", "The flow of electric charge is called:", "برقی چارج کے بہاؤ کو کہتے ہیں:",
 ["electric current", "pressure", "sound", "heat"], ["برقی رو (کرنٹ)", "دباؤ", "آواز", "حرارت"], "Electric current is the flow of charge."),
("9.1", "easy", "A complete path through which electric current flows is called an electric:", "وہ مکمل راستہ جس سے برقی رو گزرے کہلاتا ہے:",
 ["circuit", "switch", "wire", "cell"], ["سرکٹ", "سوئچ", "تار", "سیل"], "A circuit is a complete path for current."),
("9.2", "medium", "A material that allows electric current to pass through it easily is a:", "جو مادہ برقی رو کو آسانی سے گزرنے دے وہ ہے:",
 ["conductor", "insulator", "magnet", "mirror"], ["موصل (کنڈکٹر)", "عازل (انسولیٹر)", "مقناطیس", "آئینہ"], "Conductors allow current to flow; insulators do not."),
("9.2", "medium", "Which of the following is a good insulator?", "درج ذیل میں سے اچھا عازل (انسولیٹر) کون سا ہے؟",
 ["rubber", "copper", "iron", "silver"], ["ربڑ", "تانبا", "لوہا", "چاندی"], "Rubber does not let current pass; metals conduct."),
], SHORT=[
("9.1", "easy", "What is an electric circuit? Name its main parts.", "برقی سرکٹ کیا ہے؟ اس کے اہم حصے لکھیے۔",
 "An electric circuit is a complete path through which electric current flows. Its main parts are a source of electricity (such as a cell or battery), connecting wires, a switch to turn it on or off, and a device such as a bulb that uses the current."),
("9.2", "medium", "Differentiate between conductors and insulators with examples.", "موصل اور عازل میں مثالوں سے فرق کیجیے۔",
 "Conductors are materials that allow electric current to pass through them easily, such as copper, iron, silver and other metals; they are used to make wires. Insulators are materials that do not allow current to pass through them, such as rubber, plastic, wood and glass; they are used to cover wires and for safety."),
], LONG=[
("9.1", "medium", "Describe a simple electric circuit and the function of each of its parts.", "ایک سادہ برقی سرکٹ اور اس کے ہر حصے کا کام بیان کیجیے۔",
 "A simple electric circuit is a complete path that lets electric current flow and do useful work, such as lighting a bulb. Its main parts and their functions are: (1) a cell or battery, which is the source that pushes the current around the circuit; (2) connecting wires, usually of copper, which carry the current from one part to another; (3) a switch, which is used to complete the circuit (on) or break it (off), so we can control the current; and (4) a device such as a bulb or motor, which uses the electrical energy, for example changing it into light. When the switch is closed, the circuit is complete and current flows from the cell through the wires and the bulb and back to the cell, so the bulb lights up. If the circuit is broken anywhere, the current stops. The wires are covered with an insulator such as plastic for safety."),
])

# ───────────── Chapter 10: Magnetism ─────────────
U[10] = dict(MCQ=[
("10.1", "easy", "A material that attracts iron and nickel is called a:", "جو مادہ لوہے اور نکل کو اپنی طرف کھینچے وہ کہلاتا ہے:",
 ["magnet", "conductor", "insulator", "mirror"], ["مقناطیس", "موصل", "عازل", "آئینہ"], "A magnet attracts magnetic materials like iron."),
("10.1", "easy", "A freely hanging magnet always comes to rest pointing:", "آزادانہ لٹکا ہوا مقناطیس ہمیشہ کس سمت رک جاتا ہے؟",
 ["north-south", "east-west", "up-down", "randomly"], ["شمال-جنوب", "مشرق-مغرب", "اوپر-نیچے", "بے ترتیب"], "A magnet's poles point north-south (used in a compass)."),
("10.1", "medium", "Like poles of two magnets:", "دو مقناطیسوں کے ہم نام قطب:",
 ["repel each other", "attract each other", "stick together", "do nothing"], ["ایک دوسرے کو دھکیلتے ہیں", "ایک دوسرے کو کھینچتے ہیں", "چپک جاتے ہیں", "کچھ نہیں کرتے"], "Like poles repel; unlike poles attract."),
("10.2", "medium", "A magnet that works only when electric current flows is called a/an:", "جو مقناطیس صرف برقی رو کے بہنے پر کام کرے کہلاتا ہے:",
 ["electromagnet", "bar magnet", "compass", "horseshoe magnet"], ["برقی مقناطیس (الیکٹرو میگنیٹ)", "سلاخی مقناطیس", "قطب نما", "نعل نما مقناطیس"], "An electromagnet works only with current."),
], SHORT=[
("10.1", "easy", "Write any two properties of a magnet.", "مقناطیس کی کوئی دو خصوصیات لکھیے۔",
 "A magnet attracts magnetic materials such as iron, nickel and cobalt; it has two poles, north and south; a freely suspended magnet points north-south; like poles repel each other while unlike poles attract; and its pulling power is strongest at the poles."),
("10.2", "medium", "Write any two uses of magnets.", "مقناطیس کے کوئی دو استعمال لکھیے۔",
 "Magnets are used in a compass to find directions; in electric motors, generators, loudspeakers and electric bells; to separate magnetic materials like iron from mixtures; to hold things such as fridge doors and pin holders; and in computers and many machines."),
], LONG=[
("10.1", "medium", "Describe the main properties of magnets and give some of their uses.", "مقناطیسوں کی اہم خصوصیات بیان کیجیے اور ان کے چند استعمال لکھیے۔",
 "A magnet is a material that can attract magnetic substances such as iron, nickel and cobalt. Its main properties are: (1) it attracts magnetic materials, and its pull is strongest at its two ends, called the north and south poles; (2) a freely hanging or floating magnet always comes to rest pointing in the north-south direction, which is why it is used in a compass; (3) when two magnets are brought near, like poles (north-north or south-south) push each other away (repel), while unlike poles (north-south) pull each other together (attract); and (4) a magnet can make a piece of iron into a magnet (magnetic induction). Magnets have many uses: in a compass for finding directions, in electric motors, generators, loudspeakers and electric bells, in separating iron from mixtures and scrap, in holding fridge doors and notice boards, and in computers and data storage. An electromagnet, made by passing current through a coil around iron, is a strong magnet that can be switched on and off and is used in cranes to lift heavy iron."),
])

# ───────────── Chapter 11: Technology in Everyday Life ─────────────
U[11] = dict(MCQ=[
("11.1", "easy", "A device that makes work easier is called a:", "جو آلہ کام کو آسان بنائے کہلاتا ہے:",
 ["machine", "mixture", "molecule", "circuit"], ["مشین", "آمیزہ", "سالمہ", "سرکٹ"], "Machines make work easier."),
("11.2", "easy", "The electronic device used to store, process and display information is a:", "معلومات کو محفوظ، پروسیس اور ظاہر کرنے والا برقی آلہ ہے:",
 ["computer", "magnet", "barometer", "lever"], ["کمپیوٹر", "مقناطیس", "بیرومیٹر", "لیور"], "A computer stores and processes information."),
("11.2", "medium", "The global network that links computers all over the world is the:", "دنیا بھر کے کمپیوٹرز کو جوڑنے والا عالمی نیٹ ورک ہے:",
 ["Internet", "battery", "circuit", "compass"], ["انٹرنیٹ", "بیٹری", "سرکٹ", "قطب نما"], "The Internet connects computers worldwide."),
("11.1", "medium", "A simple machine used to lift a load with less effort using a bar and a pivot is a:", "ایک سلاخ اور محور سے کم زور لگا کر وزن اٹھانے والی سادہ مشین ہے:",
 ["lever", "wheel", "screw", "pulley"], ["لیور (اہمّہ)", "پہیہ", "پیچ", "پلی"], "A lever turns about a pivot to lift loads."),
], SHORT=[
("11.1", "easy", "What is technology? How does it help us?", "ٹیکنالوجی کیا ہے؟ یہ ہماری کیسے مدد کرتی ہے؟",
 "Technology is the use of scientific knowledge to make tools, machines and methods that solve problems and make our lives easier. It helps us by saving time and effort, improving communication and transport, treating diseases, producing more food, and making work in homes, farms, factories and offices faster and better."),
("11.2", "medium", "Write any three uses of a computer in everyday life.", "روزمرہ زندگی میں کمپیوٹر کے کوئی تین استعمال لکھیے۔",
 "Computers are used in everyday life for education and learning; for communication through email and the Internet; for keeping records in banks, hospitals and offices; for designing and controlling machines in factories; for entertainment such as games, music and films; and for shopping, booking and many other tasks."),
], LONG=[
("11.2", "medium", "Describe how information technology (computers and the Internet) has changed everyday life.", "معلوماتی ٹیکنالوجی (کمپیوٹر اور انٹرنیٹ) نے روزمرہ زندگی کو کیسے بدلا ہے بیان کیجیے۔",
 "Information technology means the use of computers and the Internet to store, process and share information, and it has changed almost every part of our daily life. In education, students can learn online, watch video lessons and find information quickly. In communication, email, messaging and video calls let people talk to anyone in the world in seconds. In business and offices, computers keep records, handle accounts and run banks and online shopping. In medicine, computers help doctors to diagnose and treat diseases and to keep patients' records. In transport and industry, computers control machines, trains and aeroplanes. They are also a source of entertainment through games, music and films. The Internet joins all these computers into one global network, giving us a huge store of information at our fingertips. However, information technology must be used carefully and responsibly, because too much screen time and misuse can be harmful. Overall, it has made life faster, easier and more connected."),
])

# ───────────── Chapter 12: Solar System ─────────────
U[12] = dict(MCQ=[
("12.1", "easy", "The Sun and the objects that move around it make up the:", "سورج اور اس کے گرد گھومنے والے اجسام مل کر بناتے ہیں:",
 ["Solar System", "galaxy", "atmosphere", "continent"], ["نظامِ شمسی", "کہکشاں", "فضا", "براعظم"], "The Solar System is the Sun and its orbiting bodies."),
("12.1", "easy", "The number of planets in the Solar System is:", "نظامِ شمسی میں سیاروں کی تعداد ہے:",
 ["8", "9", "7", "10"], ["⟨8⟩", "⟨9⟩", "⟨7⟩", "⟨10⟩"], "There are eight planets (Mercury to Neptune)."),
("12.1", "medium", "The planet on which we live is:", "جس سیارے پر ہم رہتے ہیں وہ ہے:",
 ["Earth", "Mars", "Venus", "Jupiter"], ["زمین", "مریخ", "زہرہ", "مشتری"], "We live on planet Earth."),
("12.2", "medium", "Day and night are caused by the Earth's:", "دن اور رات زمین کی کس حرکت سے ہوتے ہیں؟",
 ["rotation on its axis", "revolution around the Sun", "size", "atmosphere"], ["اپنے محور پر گردش (روٹیشن)", "سورج کے گرد چکر (ریوولیوشن)", "حجم", "فضا"], "Earth's rotation causes day and night."),
], SHORT=[
("12.1", "easy", "What is the Solar System? Name any four planets.", "نظامِ شمسی کیا ہے؟ کوئی چار سیاروں کے نام لکھیے۔",
 "The Solar System is made up of the Sun and all the objects that move around it, including the eight planets, their moons, and smaller bodies such as asteroids and comets. Four of the planets are Mercury, Venus, Earth and Mars (the others are Jupiter, Saturn, Uranus and Neptune)."),
("12.2", "medium", "What causes day and night, and the seasons?", "دن رات اور موسم کس وجہ سے بنتے ہیں؟",
 "Day and night are caused by the rotation of the Earth on its axis once every 24 hours: the side facing the Sun has day, and the side away from it has night. The seasons are caused by the revolution of the tilted Earth around the Sun once a year, which changes how directly different parts receive the Sun's heat."),
], LONG=[
("12.1", "medium", "Describe the Solar System, naming the Sun, the planets and other members.", "نظامِ شمسی بیان کیجیے، سورج، سیاروں اور دیگر ارکان کے نام لکھیے۔",
 "The Solar System is the family of the Sun and all the objects that move around it held by its gravity. At the centre is the Sun, a huge ball of hot, glowing gases that gives the Solar System its light and heat. Moving around the Sun in fixed paths (orbits) are eight planets. In order from the Sun they are Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus and Neptune. Mercury is the closest and smallest of the inner planets, Earth is the only planet known to have life, and Jupiter is the largest planet. Many planets have moons that go around them; the Earth has one moon. The Solar System also contains smaller members such as asteroids (rocky bodies mostly between Mars and Jupiter), comets (icy bodies with glowing tails), and meteoroids. All these bodies move around the Sun, which keeps them in their orbits by its strong gravity, making one great system."),
])
