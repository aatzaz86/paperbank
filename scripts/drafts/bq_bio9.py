# -*- coding: utf-8 -*-
"""Balochistan (BTBB) Biology 9 — bilingual (English + Urdu). Written by PaperBank in our own words from the
BTBB Biology 9 book (National Curriculum 2022-23), 8 chapters. English answer (ans) not translated;
formulas/symbols wrapped in ⟨ ⟩ for LTR in Urdu.
Format — MCQ: (sec, diff, q_en, q_ur, [en opts x4], [ur opts x4], why); SHORT/LONG: (sec, diff, q_en, q_ur, ans)."""

U = {}

# ───────── Chapter 1: Nature of Science in Biology ─────────
U[1] = dict(MCQ=[
 ("1.1", "easy", "Biology is the study of:", "حیاتیات کس کا مطالعہ ہے؟",
  ["Living organisms", "Only rocks", "Only stars", "Only machines"], ["جانداروں کا", "صرف چٹانوں کا", "صرف ستاروں کا", "صرف مشینوں کا"], "Biology is the science of life and living organisms."),
 ("1.2", "medium", "The branch of biology that deals with the study of cells is:", "حیاتیات کی وہ شاخ جو خلیوں کے مطالعے سے متعلق ہے:",
  ["Cytology", "Zoology", "Botany", "Ecology"], ["خلویات (cytology)", "علم الحیوانات", "علم النباتات", "ماحولیات"], "Cytology is the study of cells."),
 ("1.1", "medium", "The first step of the scientific method is usually:", "سائنسی طریقے کا پہلا قدم عموماً ہوتا ہے:",
  ["Observation", "Conclusion", "Law", "Theory"], ["مشاہدہ (observation)", "نتیجہ", "قانون", "نظریہ"], "The scientific method begins with observation, which leads to a question and hypothesis."),
], SHORT=[
 ("1.1", "easy", "Define biology.", "حیاتیات کی تعریف کیجیے۔",
  "Biology is the branch of science that deals with the study of living organisms, their structure, function, growth, and interactions with their environment."),
 ("1.2", "medium", "Name any three branches of biology.", "حیاتیات کی کوئی تین شاخوں کے نام لکھیے۔",
  "Botany (study of plants), zoology (study of animals) and microbiology (study of micro-organisms). Others include cytology, genetics and ecology."),
], LONG=[])

# ───────── Chapter 2: Molecular Biology ─────────
U[2] = dict(MCQ=[
 ("2.1", "easy", "The most abundant organic compound in living cells (energy source) is:", "جاندار خلیوں میں سب سے زیادہ پایا جانے والا نامیاتی مرکب (توانائی کا ذریعہ) ہے:",
  ["Carbohydrates", "Vitamins", "Minerals", "Water"], ["کاربوہائیڈریٹ", "وٹامن", "معدنیات", "پانی"], "Carbohydrates are the main and most readily available source of energy."),
 ("2.2", "medium", "The building blocks (monomers) of proteins are:", "لحمیات (proteins) کی بنیادی اکائیاں (monomers) ہیں:",
  ["Amino acids", "Glucose", "Fatty acids", "Nucleotides"], ["امینو ایسڈ", "گلوکوز", "چکنائی تیزاب", "نیوکلیوٹائیڈ"], "Proteins are polymers made of amino acids."),
 ("2.3", "medium", "The molecule that carries hereditary information is:", "موروثی معلومات لے جانے والا سالمہ ہے:",
  ["DNA", "Starch", "Cellulose", "Glycogen"], ["⟨ڈی این اے (DNA)⟩", "نشاستہ", "سلیلوز", "گلائیکوجن"], "DNA (deoxyribonucleic acid) stores and carries genetic information."),
 ("2.1", "medium", "Glucose is an example of a:", "گلوکوز کس کی مثال ہے؟",
  ["Monosaccharide", "Protein", "Lipid", "Nucleic acid"], ["یک شکری (monosaccharide)", "لحمیہ", "چکنائی", "مرکزی تیزاب"], "Glucose is a simple sugar (monosaccharide)."),
], SHORT=[
 ("2.1", "easy", "Name the four main classes of biomolecules.", "حیاتی سالمات کی چار بڑی اقسام کے نام لکھیے۔",
  "Carbohydrates, proteins, lipids and nucleic acids."),
 ("2.2", "medium", "What are proteins made of, and state one of their functions.", "لحمیات کس سے بنتے ہیں اور ان کا ایک کام بتائیے۔",
  "Proteins are made of amino acids joined by peptide bonds; they build and repair body tissues and also act as enzymes and hormones."),
 ("2.3", "medium", "What is the role of DNA in a cell?", "خلیے میں ⟨DNA⟩ کا کردار کیا ہے؟",
  "DNA stores the genetic (hereditary) information of an organism and controls the cell's activities by directing the synthesis of proteins; it is passed from parents to offspring."),
], LONG=[
 ("2.1", "hard", "Describe the three main classes of carbohydrates with one example of each.", "کاربوہائیڈریٹ کی تین بڑی اقسام کی ہر ایک کی مثال سمیت وضاحت کیجیے۔",
  "Carbohydrates are classified into three groups. Monosaccharides are the simplest single sugars, e.g. glucose. Disaccharides are formed by joining two monosaccharides, e.g. sucrose (table sugar). Polysaccharides are long chains of many monosaccharides, e.g. starch (storage in plants) and cellulose (plant cell walls)."),
])

# ───────── Chapter 3: Cell and Subcellular Organelles ─────────
U[3] = dict(MCQ=[
 ("3.1", "easy", "The basic structural and functional unit of life is the:", "زندگی کی بنیادی ساختی اور عملی اکائی ہے:",
  ["Cell", "Tissue", "Organ", "Molecule"], ["خلیہ (cell)", "نسیج", "عضو", "سالمہ"], "The cell is the basic unit of structure and function in living things."),
 ("3.2", "medium", "The organelle known as the 'powerhouse of the cell' is the:", "خلیے کا 'پاور ہاؤس' کہلانے والا خلوی عضویہ ہے:",
  ["Mitochondrion", "Ribosome", "Nucleus", "Vacuole"], ["مائٹوکونڈریا", "رائبوسوم", "مرکزہ", "ویکیول"], "The mitochondrion releases energy (ATP) through respiration."),
 ("3.2", "medium", "Photosynthesis in a plant cell takes place in the:", "پودے کے خلیے میں ضیائی تالیف کس میں ہوتی ہے؟",
  ["Chloroplast", "Nucleus", "Mitochondrion", "Ribosome"], ["کلوروپلاسٹ", "مرکزہ", "مائٹوکونڈریا", "رائبوسوم"], "Chloroplasts contain chlorophyll and carry out photosynthesis."),
 ("3.1", "medium", "Which structure is present in plant cells but absent in animal cells?", "کون سی ساخت نباتاتی خلیوں میں ہوتی ہے مگر حیوانی خلیوں میں نہیں؟",
  ["Cell wall", "Cell membrane", "Nucleus", "Cytoplasm"], ["خلوی دیوار (cell wall)", "خلوی جھلی", "مرکزہ", "خلوی مادہ"], "A rigid cell wall is found in plant cells but not in animal cells."),
], SHORT=[
 ("3.1", "easy", "State the cell theory.", "خلوی نظریہ (cell theory) بیان کیجیے۔",
  "The cell theory states that all living organisms are made of one or more cells, the cell is the basic unit of life, and all cells arise from pre-existing cells."),
 ("3.2", "medium", "Write one function each of the nucleus and the mitochondrion.", "مرکزے اور مائٹوکونڈریا کا ایک ایک کام لکھیے۔",
  "The nucleus controls all the activities of the cell and contains the genetic material (DNA); the mitochondrion produces energy (ATP) by cellular respiration."),
 ("3.1", "medium", "Differentiate between a plant cell and an animal cell (any two differences).", "نباتاتی اور حیوانی خلیے میں فرق واضح کیجیے (کوئی دو فرق)۔",
  "A plant cell has a rigid cell wall, large central vacuole and chloroplasts; an animal cell has no cell wall, only small vacuoles and no chloroplasts."),
], LONG=[
 ("3.2", "hard", "Describe the structure and function of any four cell organelles.", "کسی چار خلوی عضویات کی ساخت اور کام بیان کیجیے۔",
  "Nucleus: a membrane-bound body containing DNA; it controls cell activities. Mitochondrion: a rod-shaped organelle that releases energy (ATP) through respiration. Chloroplast: contains chlorophyll and carries out photosynthesis in plant cells. Ribosome: a tiny granule where proteins are made (protein synthesis)."),
])

# ───────── Chapter 4: Tissues, Organs and Systems ─────────
U[4] = dict(MCQ=[
 ("4.1", "easy", "A group of similar cells performing the same function is called a:", "ایک جیسے کام کرنے والے ملتے جلتے خلیوں کا گروہ کہلاتا ہے:",
  ["Tissue", "Organ", "System", "Organism"], ["نسیج (tissue)", "عضو", "نظام", "جاندار"], "A tissue is a group of similar cells carrying out a particular function."),
 ("4.2", "medium", "Xylem and phloem are examples of ... in plants:", "زائلم اور فلوئم پودوں میں کس کی مثالیں ہیں؟",
  ["Conducting (vascular) tissues", "Muscle tissues", "Nerve tissues", "Epithelial tissues"], ["ترسیلی (vascular) نسیج", "عضلاتی نسیج", "عصبی نسیج", "اپکلا نسیج"], "Xylem and phloem are the vascular (transport) tissues of plants."),
 ("4.1", "medium", "The correct order of biological organization is:", "حیاتیاتی تنظیم کی درست ترتیب ہے:",
  ["Cell → tissue → organ → system", "Organ → cell → tissue → system", "Tissue → cell → organ → system", "System → organ → cell → tissue"], ["⟨خلیہ → نسیج → عضو → نظام⟩", "⟨عضو → خلیہ → نسیج → نظام⟩", "⟨نسیج → خلیہ → عضو → نظام⟩", "⟨نظام → عضو → خلیہ → نسیج⟩"], "Cells form tissues, tissues form organs, and organs form organ systems."),
], SHORT=[
 ("4.1", "easy", "Define tissue and organ.", "نسیج اور عضو کی تعریف کیجیے۔",
  "A tissue is a group of similar cells that perform a common function; an organ is a structure made of different tissues working together to perform a specific job (e.g. the heart)."),
 ("4.2", "medium", "Name the two main conducting tissues of plants and state what each carries.", "پودوں کے دو بڑے ترسیلی نسیجوں کے نام لکھیے اور بتائیے ہر ایک کیا لے جاتا ہے۔",
  "Xylem carries water and dissolved minerals upward from the roots to the leaves; phloem carries the food (sugars) made in the leaves to the rest of the plant."),
], LONG=[
 ("4.1", "medium", "Explain the levels of biological organization from cell to organism.", "خلیے سے جاندار تک حیاتیاتی تنظیم کے درجات بیان کیجیے۔",
  "Life is organized in levels of increasing complexity. The cell is the basic unit. Similar cells group into a tissue. Different tissues combine to form an organ, which performs a specific function. Several organs working together form an organ system (e.g. the digestive system). All the organ systems together make up the complete organism."),
])

# ───────── Chapter 5: Metabolism ─────────
U[5] = dict(MCQ=[
 ("5.1", "easy", "The sum of all chemical reactions taking place in a living organism is called:", "جاندار میں ہونے والے تمام کیمیائی تعاملات کے مجموعے کو کہتے ہیں:",
  ["Metabolism", "Digestion", "Excretion", "Reproduction"], ["استحالہ (metabolism)", "ہاضمہ", "اخراج", "تولید"], "Metabolism is the sum of all chemical reactions in an organism."),
 ("5.2", "medium", "The process by which green plants make their own food is:", "وہ عمل جس سے سبز پودے اپنی خوراک خود بناتے ہیں:",
  ["Photosynthesis", "Respiration", "Transpiration", "Digestion"], ["ضیائی تالیف (photosynthesis)", "تنفس", "نتح", "ہاضمہ"], "Photosynthesis makes food (glucose) using sunlight, CO₂ and water."),
 ("5.2", "medium", "The gas released during photosynthesis is:", "ضیائی تالیف کے دوران خارج ہونے والی گیس ہے:",
  ["Oxygen", "Carbon dioxide", "Nitrogen", "Hydrogen"], ["⟨آکسیجن (O₂)⟩", "⟨کاربن ڈائی آکسائیڈ (CO₂)⟩", "⟨نائٹروجن (N₂)⟩", "⟨ہائیڈروجن (H₂)⟩"], "Oxygen is released as a by-product of photosynthesis."),
 ("5.3", "medium", "The process that releases energy from food in cells is:", "خلیوں میں خوراک سے توانائی خارج کرنے والا عمل ہے:",
  ["Respiration", "Photosynthesis", "Transpiration", "Absorption"], ["تنفس (respiration)", "ضیائی تالیف", "نتح", "جذب"], "Cellular respiration breaks down food to release energy (ATP)."),
], SHORT=[
 ("5.1", "easy", "Define metabolism and name its two types.", "استحالہ (metabolism) کی تعریف کیجیے اور اس کی دو اقسام کے نام لکھیے۔",
  "Metabolism is the total of all chemical reactions in a living organism. Its two types are anabolism (building-up reactions) and catabolism (breaking-down reactions)."),
 ("5.2", "medium", "Write the word equation for photosynthesis.", "ضیائی تالیف کی لفظی مساوات لکھیے۔",
  "Carbon dioxide + water → (in the presence of sunlight and chlorophyll) → glucose + oxygen."),
 ("5.3", "medium", "Differentiate between photosynthesis and respiration.", "ضیائی تالیف اور تنفس میں فرق واضح کیجیے۔",
  "Photosynthesis makes food and stores energy, takes in CO₂ and gives out O₂, and occurs only in the light in green cells; respiration breaks down food and releases energy, takes in O₂ and gives out CO₂, and occurs all the time in all living cells."),
], LONG=[
 ("5.2", "hard", "What is photosynthesis? Describe the raw materials, conditions and products.", "ضیائی تالیف کیا ہے؟ اس کے خام مال، شرائط اور حاصلات بیان کیجیے۔",
  "Photosynthesis is the process by which green plants make their own food. The raw materials are carbon dioxide (from the air) and water (from the soil). The conditions needed are sunlight and the green pigment chlorophyll. The products are glucose (food, which stores energy) and oxygen (released into the air). The overall equation is: carbon dioxide + water → glucose + oxygen."),
])

# ───────── Chapter 6: Biodiversity ─────────
U[6] = dict(MCQ=[
 ("6.1", "easy", "The variety of living organisms in an area is called:", "کسی علاقے میں جانداروں کی گوناگونی کہلاتی ہے:",
  ["Biodiversity", "Metabolism", "Adaptation", "Evolution"], ["حیاتیاتی تنوع (biodiversity)", "استحالہ", "موافقت", "ارتقا"], "Biodiversity is the variety of living things in an area."),
 ("6.2", "medium", "The system of naming organisms with two names (genus and species) is called:", "جانداروں کو دو ناموں (جنس اور نوع) سے نام دینے کا نظام کہلاتا ہے:",
  ["Binomial nomenclature", "Classification", "Grouping", "Identification"], ["دو نامی اصطلاح (binomial nomenclature)", "درجہ بندی", "گروہ بندی", "شناخت"], "Binomial nomenclature gives each organism a two-part scientific name."),
 ("6.2", "medium", "The largest unit of biological classification is the:", "حیاتیاتی درجہ بندی کی سب سے بڑی اکائی ہے:",
  ["Kingdom", "Species", "Genus", "Family"], ["مملکت (kingdom)", "نوع", "جنس", "خاندان"], "Kingdom is the broadest (largest) category of classification."),
], SHORT=[
 ("6.1", "easy", "What is biodiversity?", "حیاتیاتی تنوع (biodiversity) کیا ہے؟",
  "Biodiversity is the variety of all the different kinds of living organisms (plants, animals and micro-organisms) found in a particular area or on the whole Earth."),
 ("6.2", "medium", "What is binomial nomenclature? Give one example.", "دو نامی اصطلاح (binomial nomenclature) کیا ہے؟ ایک مثال دیجیے۔",
  "Binomial nomenclature is the system of giving each organism a scientific name made of two parts — the genus and the species — e.g. the human being is Homo sapiens."),
], LONG=[])

# ───────── Chapter 7: Form and Function in Plants ─────────
U[7] = dict(MCQ=[
 ("7.1", "easy", "Water and minerals are absorbed by a plant mainly through its:", "پودا پانی اور معدنیات بنیادی طور پر کس کے ذریعے جذب کرتا ہے؟",
  ["Roots", "Leaves", "Flowers", "Fruits"], ["جڑوں", "پتوں", "پھولوں", "پھلوں"], "Roots absorb water and minerals from the soil."),
 ("7.2", "medium", "The loss of water vapour from the aerial parts of a plant is called:", "پودے کے ہوائی حصوں سے آبی بخارات کا اخراج کہلاتا ہے:",
  ["Transpiration", "Respiration", "Photosynthesis", "Translocation"], ["نتح (transpiration)", "تنفس", "ضیائی تالیف", "ترسیل"], "Transpiration is the loss of water vapour, mainly through the stomata of leaves."),
 ("7.2", "medium", "The tiny pores on the surface of a leaf for gas exchange are called:", "گیسوں کے تبادلے کے لیے پتے کی سطح پر موجود باریک سوراخ کہلاتے ہیں:",
  ["Stomata", "Veins", "Roots", "Nodes"], ["مسام (stomata)", "رگیں", "جڑیں", "گرہیں"], "Stomata are pores (usually on the lower leaf surface) that allow gas exchange and transpiration."),
], SHORT=[
 ("7.1", "easy", "What is the main function of roots and of leaves in a plant?", "پودے میں جڑوں اور پتوں کا بنیادی کام کیا ہے؟",
  "Roots anchor the plant and absorb water and minerals from the soil; leaves make food by photosynthesis and carry out gas exchange and transpiration."),
 ("7.2", "medium", "Define transpiration and state one of its benefits to the plant.", "نتح (transpiration) کی تعریف کیجیے اور پودے کو اس کا ایک فائدہ بتائیے۔",
  "Transpiration is the loss of water vapour from the aerial parts of a plant, mainly through the stomata. It helps in the upward movement (transport) of water and minerals and also cools the plant."),
], LONG=[
 ("7.2", "medium", "What is transpiration? Describe the factors that affect its rate.", "نتح (transpiration) کیا ہے؟ اس کی شرح پر اثر انداز ہونے والے عوامل بیان کیجیے۔",
  "Transpiration is the loss of water vapour from the leaves and other aerial parts of a plant through the stomata. Its rate increases with higher temperature (faster evaporation), lower humidity (drier air), more light (stomata open wider), and faster air movement (wind), which carries away the water vapour."),
])

# ───────── Chapter 8: Evolution and Natural Selection ─────────
U[8] = dict(MCQ=[
 ("8.1", "easy", "The gradual change in the characteristics of a species over many generations is called:", "کئی نسلوں میں کسی نوع کی خصوصیات میں بتدریج تبدیلی کہلاتی ہے:",
  ["Evolution", "Respiration", "Digestion", "Pollination"], ["ارتقا (evolution)", "تنفس", "ہاضمہ", "زیرگی"], "Evolution is the gradual change in organisms over time."),
 ("8.2", "medium", "The theory of evolution by natural selection was proposed by:", "قدرتی چناؤ کے ذریعے ارتقا کا نظریہ کس نے پیش کیا؟",
  ["Charles Darwin", "Gregor Mendel", "Louis Pasteur", "Robert Hooke"], ["چارلس ڈارون", "گریگور مینڈل", "لوئی پاسچر", "رابرٹ ہُک"], "Charles Darwin proposed the theory of natural selection."),
 ("8.2", "medium", "The preserved remains or traces of ancient organisms are called:", "قدیم جانداروں کی محفوظ باقیات یا نشانات کہلاتے ہیں:",
  ["Fossils", "Tissues", "Organs", "Cells"], ["متحجرات (fossils)", "نسیج", "اعضاء", "خلیے"], "Fossils are the preserved remains of ancient life and are evidence of evolution."),
], SHORT=[
 ("8.1", "easy", "Define evolution.", "ارتقا (evolution) کی تعریف کیجیے۔",
  "Evolution is the slow, gradual change in the inherited characteristics of a species over many generations, which can lead to the formation of new species."),
 ("8.2", "medium", "What is natural selection?", "قدرتی چناؤ (natural selection) کیا ہے؟",
  "Natural selection is the process by which organisms with characteristics better suited to their environment are more likely to survive and reproduce, passing on those favourable traits to their offspring ('survival of the fittest')."),
], LONG=[
 ("8.2", "hard", "Explain Darwin's theory of evolution by natural selection.", "ڈارون کا قدرتی چناؤ کے ذریعے ارتقا کا نظریہ بیان کیجیے۔",
  "Darwin's theory states that individuals within a species show variation. More offspring are produced than can survive, so there is a struggle for existence. Individuals with favourable variations (better adapted to the environment) are more likely to survive and reproduce — this is natural selection, or 'survival of the fittest'. These useful traits are passed to the next generation, and over many generations the species gradually changes and new species may arise."),
])
