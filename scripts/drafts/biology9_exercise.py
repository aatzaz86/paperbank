# -*- coding: utf-8 -*-
"""Class 9 Biology (Punjab) - the book's own END-OF-CHAPTER EXERCISE, chapters 1-3. See biology9_exercise_helpers.py
for the book, the fields and how ALP removals and board-paper matches are recorded. Chapters 4-6 and 7-10 are in
biology9_exercise_b.py and biology9_exercise_c.py."""
exec(open("scripts/drafts/biology9_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 1: The Science of Biology (exercise p. 22-24)
 M(1, "1", 22, "1.1", "Which branch of biology focuses on the structure and function of cells?",
   ["Cytology", "Microbiology", "Histology", "Ecology"], 0,
   "Cytology is the study of the structure and function of cells.",
   "حیاتیات کی کون سی شاخ خلیوں کی ساخت اور افعال پر توجہ دیتی ہے؟",
   ["سائٹولوجی", "خورد حیاتیات", "بافت شناسی", "ماحولیات"], board=["cytology-branch"]),
 M(1, "2", 22, "1.1", "Which branch of biology studies the processes of heredity and variation?",
   ["Ecology", "Genetics", "Anatomy", "Embryology"], 1,
   "Genetics is the study of genes, heredity and variation.",
   "حیاتیات کی کون سی شاخ وراثت اور تغیر کے عمل کا مطالعہ کرتی ہے؟",
   ["ماحولیات", "جینیات", "تشریح (اناٹومی)", "ایمبریالوجی"]),
 M(1, "3", 22, "1.1", "Insulin made through bacteria is an example of the technique of:",
   ["Parasitology", "Biotechnology", "Biochemistry", "Histology"], 1,
   "Biotechnology uses living things such as bacteria to make useful products like insulin.",
   "بیکٹیریا کے ذریعے بنائی گئی انسولین کس تکنیک کی مثال ہے؟",
   ["پیراسائٹولوجی", "بائیو ٹیکنالوجی", "بائیو کیمسٹری", "بافت شناسی"]),
 M(1, "4", 22, "1.1", "\"The heart pumps blood, the stomach digests food and the kidneys excrete wastes.\" This statement comes from:",
   ["Physiology", "Anatomy", "Morphology", "Histology"], 0,
   "The statement describes the functions of organs, which is physiology.",
   "\"دل خون پمپ کرتا ہے، معدہ خوراک ہضم کرتا ہے اور گردے فاضل مادے خارج کرتے ہیں۔\" یہ بیان کس شاخ سے لیا گیا ہے؟",
   ["فعلیات", "تشریح (اناٹومی)", "مورفالوجی", "بافت شناسی"]),
 M(1, "5", 22, "1.1", "Which branch of biology involves the study of classification?",
   ["Taxonomy", "Physiology", "Palaeontology", "Biogeography"], 0,
   "Taxonomy is the study of the naming and classification of organisms.",
   "حیاتیات کی کون سی شاخ درجہ بندی کا مطالعہ کرتی ہے؟",
   ["درجہ بندی", "فعلیات", "پیلیونٹالوجی", "بائیو جیوگرافی"]),
 M(1, "6", 22, "1.6", "Which step comes between making a hypothesis and doing experiments?",
   ["Making deductions", "Making observations", "Summarizing results", "Analysing data"], 0,
   "After a hypothesis is made, its logical consequences (deductions) are drawn and then tested by experiments.",
   "مفروضہ بنانے اور تجربات کرنے کے درمیان کون سا قدم آتا ہے؟",
   ["نتائج اخذ کرنا (ڈیڈکشنز)", "مشاہدات کرنا", "نتائج کا خلاصہ کرنا", "ڈیٹا کا تجزیہ کرنا"], diff="medium"),
 M(1, "7", 23, "1.6", "Which is NOT a characteristic of the scientific method?",
   ["It relies on evidence", "It involves formulating hypotheses", "The hypothesis will always be correct", "It requires rigorous testing"], 2,
   "A hypothesis may be proved wrong by experiments; it is not always correct.",
   "ان میں سے کون سی سائنسی طریقے کی خصوصیت نہیں ہے؟",
   ["یہ شواہد پر انحصار کرتا ہے", "اس میں مفروضے بنانا شامل ہے", "مفروضہ ہمیشہ درست ہو گا", "اس میں سخت جانچ ضروری ہے"]),
 M(1, "8", 23, "1.6", "Which is the correct sequence of steps of the scientific method?",
   ["Observations - hypothesis - deduction - experiments", "Observations - hypothesis - law - theory",
    "Hypothesis - observations - deduction - experiments", "Law - theory - deduction - observations"], 0,
   "A scientist observes, makes a hypothesis, draws deductions and then tests them by experiments.",
   "سائنسی طریقے کے مراحل کی درست ترتیب کون سی ہے؟",
   ["مشاہدات - مفروضہ - ڈیڈکشن - تجربات", "مشاہدات - مفروضہ - قانون - نظریہ", "مفروضہ - مشاہدات - ڈیڈکشن - تجربات",
    "قانون - نظریہ - ڈیڈکشن - مشاہدات"]),
 M(1, "9", 23, "1.8", "People who slept near a smoky fire had less chance of suffering from malaria. Why?",
   ["Smoke kills Plasmodium in their blood", "Fire increases the temperature and Plasmodium are killed in the air",
    "Mosquitoes cannot tolerate smoke and are repelled", "Smoke kills Plasmodium present in mosquitoes"], 2,
   "Smoke keeps mosquitoes away, so fewer bites spread Plasmodium.",
   "جو لوگ دھوئیں والی آگ کے قریب سوتے تھے انہیں ملیریا ہونے کا امکان کم تھا۔ کیوں؟",
   ["دھواں ان کے خون میں پلازموڈیم کو مار دیتا ہے", "آگ ٹمپریچر بڑھاتی ہے اور ہوا میں پلازموڈیم مر جاتے ہیں",
    "مچھر دھواں برداشت نہیں کر سکتے اور دور بھاگ جاتے ہیں", "دھواں مچھروں میں موجود پلازموڈیم کو مار دیتا ہے"], diff="medium"),
 M(1, "10", 23, "1.6", "Experiments are very important in the scientific method because a researcher:",
   ["Always gets correct results", "Disproves many hypotheses and gets some hypothesis proved",
    "Is sure that he will prove the hypotheses", "Gets a chance to work in the laboratory"], 1,
   "Experiments test hypotheses: many are rejected and some are supported.",
   "سائنسی طریقے میں تجربات بہت اہم ہیں کیونکہ محقق:",
   ["ہمیشہ درست نتائج حاصل کرتا ہے", "بہت سے مفروضوں کو غلط ثابت کرتا ہے اور کچھ مفروضے درست ثابت ہوتے ہیں",
    "یقین رکھتا ہے کہ وہ مفروضے ثابت کر دے گا", "اسے لیبارٹری میں کام کرنے کا موقع ملتا ہے"], diff="medium"),

 S(1, "1", 23, "1.1", "Define the following branches of Biology: Genetics, Anatomy, Palaeontology, Marine Biology, Pathology.",
   "Genetics: the study of genes, heredity and variation. Anatomy: the study of the internal structure of organisms. "
   "Palaeontology: the study of fossils. Marine Biology: the study of organisms living in the sea. Pathology: the study of "
   "diseases, their causes and effects.",
   "حیاتیات کی درج ذیل شاخوں کی تعریف کریں: جینیات، اناٹومی، پیلیونٹالوجی، میرین بائیولوجی، پیتھالوجی۔",
   board=["anatomy-define", "palaeontology-define", "marine-biology-define", "pathology-define"]),
 S(1, "2", 23, "1.1", "Which branch of Biology involves the study of the development of organisms from fertilization to birth or hatching?",
   "Embryology. It studies the development of an embryo from the zygote (fertilization) until birth or hatching.",
   "حیاتیات کی کون سی شاخ فرٹیلائزیشن سے پیدائش یا انڈے سے نکلنے تک جانداروں کی نشوونما کا مطالعہ کرتی ہے؟",
   board=["embryology-branch", "embryology-define"]),
 S(1, "3", 23, "1.3", "How is the profession of medicine and surgery different from animal husbandry?",
   "Medicine and surgery deal with the diagnosis, treatment and prevention of human diseases. Animal husbandry deals with "
   "breeding, feeding and caring for farm animals to get milk, meat, eggs and wool.",
   "طب اور سرجری کا پیشہ اینیمل ہسبنڈری (مویشی پروری) سے کیسے مختلف ہے؟", diff="medium"),
 S(1, "4", 23, "1.1", "Differentiate between Morphology and Physiology.",
   "Morphology is the study of the form and structure of organisms. Physiology is the study of the functions of the parts of "
   "organisms, e.g. how the heart pumps blood.",
   "مورفالوجی اور فعلیات میں فرق بیان کریں۔", board=["morphology-physiology"]),
 S(1, "5", 23, "1.2", "What is Computational Biology?",
   "Computational biology uses computers, mathematics and statistics to collect, store and analyse biological data, e.g. "
   "DNA sequences, and to build models of living systems.",
   "کمپیوٹیشنل بائیولوجی کیا ہے؟"),
 S(1, "6", 23, "1.6", "What is the role of observation and experimentation in the scientific method?",
   "Observation is the first step: it identifies a problem and gives the facts from which a hypothesis is made. "
   "Experiments test the deductions of the hypothesis; their results prove or disprove it.",
   "سائنسی طریقے میں مشاہدے اور تجربے کا کیا کردار ہے؟", diff="medium"),

 L(1, "1", 24, "1.2", "a", "Link the study of Biology with that of Physics, Chemistry, Statistics, Geography, Economics and Computer Science.",
   "Biology uses other sciences. Physics: biophysics applies the laws of physics to living things (e.g. movement, nerve "
   "impulses, X-rays). Chemistry: biochemistry studies the chemicals and reactions of life (e.g. respiration, digestion). "
   "Statistics: biostatistics analyses biological data (e.g. results of experiments, population counts). Geography: "
   "biogeography studies the distribution of organisms in different regions. Economics: bioeconomics studies the cost and "
   "profit of biological resources (e.g. crops, fisheries). Computer science: bioinformatics and computational biology "
   "store and analyse biological data such as DNA sequences.",
   "حیاتیات کے مطالعے کو فزکس، کیمسٹری، شماریات، جغرافیہ، معاشیات اور کمپیوٹر سائنس سے جوڑیں۔", board=["biology-relation"]),
 L(1, "2", 24, "1.3", "a", "Explain how the study of Biology can lead to different professional studies.",
   "After biology students can choose many careers: medicine and surgery (doctors treat and prevent human diseases), "
   "pharmacy (preparing and testing medicines), animal husbandry and veterinary science (care of farm animals), "
   "agriculture and horticulture (growing crops, fruit and flowers), fisheries, forestry, biotechnology (making useful "
   "products with organisms), and research and teaching.",
   "وضاحت کریں کہ حیاتیات کا مطالعہ مختلف پیشہ ورانہ تعلیم تک کیسے لے جا سکتا ہے۔"),
 L(1, "3", 24, "1.5", "b", "Science is a collaborative field in which scientists work together to share knowledge. Prove this statement by giving examples.",
   "Scientists build on each other's work and share results through journals and conferences. Examples: the cause of "
   "malaria was found step by step by Laveran (Plasmodium in blood) and Ross (Plasmodium in mosquitoes); the structure of DNA "
   "was found by Watson and Crick using the X-ray pictures of Rosalind Franklin and Wilkins; the Human Genome Project was "
   "done by scientists of many countries together.",
   "سائنس ایک باہمی تعاون کا شعبہ ہے جس میں سائنس دان علم بانٹنے کے لیے مل کر کام کرتے ہیں۔ مثالیں دے کر اس بیان کو ثابت کریں۔"),
 L(1, "4", 24, "1.7", "b", "How is a hypothesis converted to theory, law and principle?",
   "A hypothesis is a tentative explanation of observations. When it is tested again and again by experiments and is "
   "supported each time, it becomes a theory. A theory that stays true after repeated tests over a long time and is "
   "accepted by scientists becomes a law or principle, a uniform and constant fact of nature (e.g. Mendel's laws, cell theory "
   "being accepted as a principle). A law can still be changed if new evidence goes against it.",
   "مفروضہ کیسے نظریے، قانون اور اصول میں تبدیل ہوتا ہے؟"),
 L(1, "5", 24, "1.6", "a", "What are the basic steps a scientist adopts in order to solve a scientific problem?",
   "The steps of the scientific method: 1. Observation and recognizing the problem (qualitative and quantitative "
   "observations). 2. Making a hypothesis: a tentative, testable explanation. 3. Deductions: logical consequences of the "
   "hypothesis in 'if-then' form. 4. Experimentation: deductions are tested with a control group and an experimental group. "
   "5. Summarizing and analysing results (tables, graphs, statistics). 6. Reporting the results so others can check them. "
   "A hypothesis supported many times becomes a theory and then a law.",
   "سائنسی مسئلہ حل کرنے کے لیے سائنس دان کون سے بنیادی مراحل اختیار کرتا ہے؟"),
 L(1, "6", 24, "1.8", "a", "Describe the work of different scientists in discovering the cause of malaria.",
   "Hippocrates described the symptoms of malaria. People thought it was caused by bad air (mal-aria) of marshes. In 1880 "
   "Laveran found Plasmodium in the blood of malaria patients. A.F.A. King (1883) observed that people who slept under nets "
   "or near smoky fires got malaria less and suggested that mosquitoes spread it. In 1897 Ronald Ross found Plasmodium in "
   "the stomach of Anopheles mosquitoes that had bitten malaria patients, and showed with sparrows that Culex mosquitoes pass "
   "bird malaria. So Plasmodium is the cause and the female Anopheles mosquito is the vector.",
   "ملیریا کی وجہ دریافت کرنے میں مختلف سائنس دانوں کے کام کو بیان کریں۔"),
 L(1, "7", 24, "1.8", "b", "Write a descriptive note on the experiments performed by Ross.",
   "Ronald Ross let Anopheles mosquitoes bite a malaria patient and found Plasmodium growing in their stomach wall. He then "
   "worked with sparrows: Culex mosquitoes that bit sparrows with bird malaria carried Plasmodium to their salivary glands, "
   "and when they bit healthy sparrows, those sparrows got malaria. This proved that mosquitoes transmit Plasmodium.",
   "راس کے کیے گئے تجربات پر ایک تفصیلی نوٹ لکھیں۔"),

 I(1, "1", 24, "1.1", "Why is it important to classify biology into different branches such as botany, zoology, and microbiology? How does specialization benefit scientific research?",
   "Living things are too many and too varied for one person to study. Branches let scientists focus on one group or one "
   "level of life, use special methods and go deep. Specialists then share results, so research is faster and more exact.",
   "حیاتیات کو مختلف شاخوں جیسے نباتات، حیوانات اور خورد حیاتیات میں تقسیم کرنا کیوں اہم ہے؟ تخصص سائنسی تحقیق کو کیسے فائدہ دیتا ہے؟"),
 I(1, "2", 24, "1.6", "How can a scientist apply the scientific method to confirm an observation that a certain plant species grows more quickly in shady places than in direct sunlight?",
   "Hypothesis: the plant grows faster in shade. Deduction: if seedlings are kept in shade, they will grow taller than those "
   "in sunlight. Experiment: grow equal seedlings in shade (experimental group) and in sunlight (control) with the same soil, "
   "water and temperature; measure height every week. Analyse the data; if shade plants grow faster each time, the "
   "hypothesis is supported.",
   "ایک سائنس دان یہ مشاہدہ ثابت کرنے کے لیے سائنسی طریقہ کیسے استعمال کر سکتا ہے کہ پودے کی ایک خاص نوع دھوپ کے بجائے سائے میں تیزی سے بڑھتی ہے؟"),

 # ---- Chapter 2: Biodiversity (exercise p. 38-40)
 M(2, "1", 38, "2.3", "Which taxonomic rank represents the broadest rank?",
   ["Species", "Genus", "Kingdom", "Domain"], 3,
   "Domain is the highest and broadest taxonomic rank.",
   "کون سا ٹیکسانومک رینک سب سے وسیع رینک ہے؟", ["نوع (اسپیشیز)", "جینس", "کنگڈم", "ڈومین"],
   board=["highest-rank", "first-rank"]),
 M(2, "2", 38, "2.5", "Which characteristic is unique to organisms in domain Archaea?",
   ["Cell walls made of peptidoglycan", "Presence of a nucleus", "Ability to live in extreme environments", "Lack of ribosomes"], 2,
   "Many archaea live in extreme places such as hot springs and very salty water.",
   "ڈومین آرکیا کے جانداروں کی منفرد خصوصیت کون سی ہے؟",
   ["پیپٹیڈوگلائکن سے بنی سیل وال", "نیوکلیئس کی موجودگی", "شدید ماحول میں رہنے کی صلاحیت", "رائبوسومز کا نہ ہونا"]),
 M(2, "3", 38, "2.5", "Which is NOT related to bacteria?",
   ["They do not have a nucleus", "Their cell wall is made of peptidoglycan", "Most are heterotrophic", "They have chlorophyll in their chloroplasts"], 3,
   "Bacteria are prokaryotes and have no chloroplasts.",
   "ان میں سے کون سی بات بیکٹیریا سے متعلق نہیں ہے؟",
   ["ان میں نیوکلیئس نہیں ہوتا", "ان کی سیل وال پیپٹیڈوگلائکن سے بنی ہوتی ہے", "زیادہ تر ہیٹروٹروفک ہوتے ہیں",
    "ان کے کلوروپلاسٹ میں کلوروفل ہوتا ہے"], diff="medium"),
 M(2, "4", 38, "2.5", "Which of these belongs to domain Eukarya?",
   ["Escherichia coli", "Yeast", "Coronavirus", "None of these"], 1,
   "Yeast is a fungus with eukaryotic cells; E. coli is a bacterium and a virus has no cells.",
   "ان میں سے کون ڈومین یوکیریا سے تعلق رکھتا ہے؟", ["ایشریکیا کولائی", "خمیر (یِیسٹ)", "کورونا وائرس", "ان میں سے کوئی نہیں"]),
 M(2, "5", 38, "2.5", "Which key characteristic distinguishes eukaryotic cells from prokaryotic cells?",
   ["Lack of a cell wall", "Presence of a nucleus", "Absence of ribosomes", "Smaller size"], 1,
   "Eukaryotic cells have a true nucleus bounded by a nuclear envelope.",
   "کون سی اہم خصوصیت یوکیریوٹک خلیوں کو پروکیریوٹک خلیوں سے ممتاز کرتی ہے؟",
   ["سیل وال کا نہ ہونا", "نیوکلیئس کی موجودگی", "رائبوسومز کی غیر موجودگی", "چھوٹا سائز"]),
 M(2, "6", 38, "2.6", "Which kingdom includes organisms that are primarily unicellular, eukaryotic and often heterotrophic?",
   ["Archaea", "Protista", "Fungi", "Plantae"], 1,
   "Protists are mostly unicellular eukaryotes; many are heterotrophs such as Amoeba.",
   "کس کنگڈم میں زیادہ تر یک خلوی، یوکیریوٹک اور اکثر ہیٹروٹروفک جاندار شامل ہیں؟",
   ["آرکیا", "پروٹسٹا", "فنجائی", "پلانٹی"]),
 M(2, "7", 39, "2.6", "Why are fungi included in heterotrophic organisms?",
   ["They have chitin in their cell wall", "They absorb nutrients", "They reproduce by spores", "They cannot prepare their food"], 3,
   "Fungi have no chlorophyll, so they cannot make their own food.",
   "فنجائی کو ہیٹروٹروفک جانداروں میں کیوں شامل کیا جاتا ہے؟",
   ["ان کی سیل وال میں کائٹن ہوتا ہے", "یہ غذائی اجزا جذب کرتے ہیں", "یہ سپورز سے تولید کرتے ہیں", "یہ اپنی خوراک خود تیار نہیں کر سکتے"],
   board=["fungi-heterotroph"], diff="medium"),
 M(2, "8", 39, "2.7", "Why is it impossible to classify viruses within the traditional biological kingdoms?",
   ["They lack cellular structure and organelles", "They cannot perform photosynthesis", "They are smaller than bacteria", "They are parasites"], 0,
   "Viruses are acellular: they have no cells or organelles.",
   "وائرسز کو روایتی حیاتیاتی کنگڈمز میں شامل کرنا کیوں ناممکن ہے؟",
   ["ان میں خلوی ساخت اور آرگنیلز نہیں ہوتے", "یہ فوٹو سنتھیسز نہیں کر سکتے", "یہ بیکٹیریا سے چھوٹے ہوتے ہیں", "یہ پیراسائٹ ہیں"]),
 M(2, "9", 39, "2.8", "Which is the correct way of writing the scientific name of humans?",
   ["Homo sapiens (in italics)", "Homo sapiens (not in italics)", "Homo Sapiens", "homo sapiens"], 0,
   "The genus starts with a capital letter, the species name is small, and the whole name is printed in italics.",
   "انسانوں کا سائنسی نام لکھنے کا درست طریقہ کون سا ہے؟",
   ["⟨Homo sapiens⟩ (اٹالک میں)", "⟨Homo sapiens⟩ (اٹالک کے بغیر)", "⟨Homo Sapiens⟩", "⟨homo sapiens⟩"]),
 M(2, "10", 39, "2.8", "Which information can you get if you know the scientific name of an organism?",
   ["Kingdom and phylum", "Phylum and genus", "Genus and species", "Class and species"], 2,
   "A scientific name has two parts: the genus name and the species name.",
   "اگر آپ کسی جاندار کا سائنسی نام جانتے ہوں تو آپ کو کون سی معلومات مل سکتی ہیں؟",
   ["کنگڈم اور فائلم", "فائلم اور جینس", "جینس اور نوع", "کلاس اور نوع"]),

 S(2, "1", 40, "2.1", "What is the term used to describe the variety of organisms in ecosystems?",
   "Biodiversity: the variety of organisms (plants, animals and microorganisms) present in different ecosystems.",
   "ماحولیاتی نظاموں میں جانداروں کی اقسام کو بیان کرنے کے لیے کون سی اصطلاح استعمال ہوتی ہے؟",
   board=["biodiversity-what", "mcq|biodiversity-define"]),
 S(2, "2", 40, "2.1", "How is biodiversity crucial for humans and for the planet Earth?",
   "Biodiversity gives humans food, medicines, wood, fibres and clean air and water. It keeps ecosystems stable: food chains, "
   "pollination, recycling of nutrients and control of pests all depend on many kinds of organisms.",
   "حیاتیاتی تنوع انسانوں اور کرۂ ارض کے لیے کیوں اہم ہے؟"),
 S(2, "3", 40, "2.3", "What are the seven taxonomic ranks used in the Linnaean system?",
   "Kingdom, phylum (division in plants), class, order, family, genus and species.",
   "لینیئن سسٹم میں استعمال ہونے والے سات ٹیکسانومک رینکس کون سے ہیں؟", board=["taxonomic-ranks-describe"]),
 S(2, "4", 40, "2.3", "Write the taxonomic ranks of lion and corn.",
   "Lion: Animalia, Chordata, Mammalia, Carnivora, Felidae, Panthera, Panthera leo. Corn: Plantae, Anthophyta, "
   "Monocotyledonae, Poales (Commelinales), Poaceae, Zea, Zea mays.",
   "شیر اور مکئی کے ٹیکسانومک رینکس لکھیں۔", diff="medium"),
 S(2, "5", 40, "2.5", "What are the basic differences between archaea and bacteria?",
   "Bacteria have a cell wall of peptidoglycan; archaea have no peptidoglycan. Archaea often live in extreme environments "
   "(hot springs, salty lakes) and their membrane lipids and ribosomes are different from those of bacteria.",
   "آرکیا اور بیکٹیریا میں بنیادی فرق کیا ہیں؟", diff="medium"),
 S(2, "6", 40, "2.4", "What are the shortcomings of the three-kingdom classification system?",
   "It put prokaryotes (bacteria) and eukaryotic unicellular organisms together in Protista, and put fungi in Plantae though "
   "fungi have no chlorophyll and have chitin in their cell wall.",
   "تین کنگڈم سسٹم کی خامیاں کیا ہیں؟", diff="medium"),
 S(2, "7", 40, "2.6", "Which kingdom includes organisms that are multicellular and heterotrophic, and lack cell walls?",
   "Kingdom Animalia.",
   "کون سی کنگڈم میں وہ جاندار شامل ہیں جو کثیر خلوی اور ہیٹروٹروفک ہیں اور ان میں سیل وال نہیں ہوتی؟"),
 S(2, "8", 40, "2.6", "Enlist the distinguishing characteristics of fungi.",
   "Fungi are eukaryotic and heterotrophic (absorb food); they have a cell wall of chitin; most are multicellular with a body "
   "of hyphae (mycelium), yeast is unicellular; they reproduce by spores; they store food as glycogen.",
   "فنجائی کی امتیازی خصوصیات لکھیں۔", board=["fungi-characteristics"]),
 S(2, "9", 40, "2.5", "List the three domains that encompass all living organisms.",
   "Archaea, Bacteria and Eukarya.", "ان تین ڈومینز کی فہرست بنائیں جن میں تمام جاندار شامل ہیں۔", board=["domains"]),
 S(2, "10", 40, "2.7", "Why cannot we classify viruses in any kingdom?",
   "Viruses are acellular: they have no cells, no organelles and no metabolism of their own. They reproduce only inside a "
   "host cell, so they are placed outside the domains and kingdoms.",
   "ہم وائرسز کو کسی کنگڈم میں کیوں شامل نہیں کر سکتے؟", board=["virus-status"]),
 S(2, "11", 40, "2.8", "How does binomial nomenclature facilitate clear communication about organisms across different languages?",
   "Each organism has one scientific name of two Latin words used all over the world, while common names differ from "
   "language to language. So scientists of any country know exactly which organism is meant, e.g. Allium cepa for onion (piaz).",
   "دو اسمی نظام (بائی نومیل نومنکلیچر) مختلف زبانوں میں جانداروں کے بارے میں واضح رابطے میں کیسے مدد دیتا ہے؟",
   board=["short|binomial-nomenclature"]),

 L(2, "1", 40, "2.1", "a", "Discuss biodiversity and its significance in maintaining the health of ecosystems.",
   "Biodiversity is the variety of organisms in different ecosystems. Significance: 1. Ecological stability: many species "
   "make many food chains, so the ecosystem recovers from changes. 2. Nutrient recycling by decomposers. 3. Pollination of "
   "crops by insects and birds. 4. Natural resources: food, wood, fibre and medicines. 5. Clean air and water: plants give "
   "oxygen and forests protect water and soil. Loss of species weakens the ecosystem.",
   "حیاتیاتی تنوع اور ماحولیاتی نظام کی صحت برقرار رکھنے میں اس کی اہمیت پر بحث کریں۔", board=["long|biodiversity-importance"]),
 L(2, "2", 40, "2.2R", "a", "Explain the importance of classification in biology and how it helps us understand the relationships between different organisms.",
   "Classification arranges organisms into groups on the basis of similarities and differences. It makes the study of "
   "millions of organisms easy, gives each organism a place and a name, helps identify new organisms, and shows evolutionary "
   "relationships: organisms in the same genus or family are more closely related than those in different classes.",
   "حیاتیات میں درجہ بندی کی اہمیت بیان کریں اور یہ کہ یہ مختلف جانداروں کے تعلقات سمجھنے میں کیسے مدد دیتی ہے۔"),
 L(2, "3", 40, "2.3", "a", "Describe the Linnaean system of classification in detail, stating the seven taxonomic ranks and their relationships.",
   "Linnaeus grouped organisms into seven ranks (taxa). Species: organisms that can interbreed and produce fertile offspring. "
   "Similar species form a genus, similar genera a family, families an order, orders a class, classes a phylum (division in "
   "plants) and phyla a kingdom. Going up from species to kingdom the number of organisms increases and their similarities "
   "decrease. Domain was later added above kingdom. Example: human - Animalia, Chordata, Mammalia, Primates, Hominidae, Homo, "
   "Homo sapiens.",
   "لینیئن نظامِ درجہ بندی کو تفصیل سے بیان کریں اور سات ٹیکسانومک رینکس اور ان کا باہمی تعلق لکھیں۔", board=["long|taxonomic-ranks"]),
 L(2, "4", 40, "2.5", "b", "Compare and contrast the domains Archaea and Bacteria, focusing on their key characteristics.",
   "Alike: both are prokaryotes (no nucleus, no membrane-bound organelles), unicellular, have 70S ribosomes and a circular DNA. "
   "Different: bacteria have peptidoglycan in the cell wall, archaea do not; archaea have different membrane lipids; many "
   "archaea live in extreme habitats (hot springs, salt lakes, swamps making methane), bacteria live almost everywhere; some "
   "bacteria cause disease, no archaea are known to.",
   "ڈومین آرکیا اور بیکٹیریا کا ان کی اہم خصوصیات کی بنیاد پر موازنہ کریں۔"),
 L(2, "5", 40, "2.6", "a", "Describe the diagnostic characteristics of the four kingdoms within the domain Eukarya.",
   "Protista: mostly unicellular eukaryotes, some simple multicellular; plant-like (algae), animal-like (protozoa) and "
   "fungus-like. Fungi: heterotrophs that absorb food, cell wall of chitin, body of hyphae, reproduce by spores. Plantae: "
   "multicellular autotrophs with chlorophyll and a cellulose cell wall; store starch. Animalia: multicellular heterotrophs "
   "that ingest food, no cell wall, most can move.",
   "ڈومین یوکیریا کی چار کنگڈمز کی تشخیصی خصوصیات بیان کریں۔"),
 L(2, "6", 40, "2.7", "b", "Discuss the challenges of classifying viruses within the traditional three domains of life.",
   "The domains are based on cell type, but viruses have no cells: only nucleic acid (DNA or RNA) in a protein coat. They have "
   "no metabolism and reproduce only inside living cells, yet they have genes and can change. Outside a host they act like "
   "non-living particles, so they fit no domain and are kept in a separate group.",
   "وائرسز کو زندگی کے روایتی تین ڈومینز میں شامل کرنے کی مشکلات پر بحث کریں۔"),
 L(2, "7", 40, "2.8", "b", "Explain the rules and guidelines for suggesting scientific names to organisms.",
   "Binomial nomenclature (Linnaeus): 1. A scientific name has two parts, the genus name and the species name. 2. The genus "
   "begins with a capital letter, the species name with a small letter. 3. The name is printed in italics or underlined when "
   "handwritten. 4. Names are in Latin or Latinized. 5. Each species has only one scientific name, e.g. Homo sapiens, Allium cepa.",
   "جانداروں کے سائنسی نام تجویز کرنے کے قواعد اور ہدایات بیان کریں۔", board=["long|binomial-nomenclature"]),

 I(2, "1", 40, "2.3", "How might placing an organism in the incorrect taxonomic group affect conservation or scientific studies?",
   "A wrong group gives wrong ideas of its relatives, its needs and how rare it is. A rare species may not be protected, "
   "research results (e.g. on medicines) may be applied to the wrong organisms, and data from different studies cannot be "
   "compared.",
   "کسی جاندار کو غلط ٹیکسانومک گروپ میں رکھنے سے تحفظ یا سائنسی مطالعات پر کیا اثر پڑ سکتا ہے؟"),
 I(2, "2", 40, "2.8", "Imagine you discover a new organism. What steps would you take to classify and name it according to the principles of binomial nomenclature?",
   "Study its cells and features (nucleus, cell wall, nutrition, body plan) and compare with known organisms to place it in a "
   "domain, kingdom and lower ranks down to genus. If no species matches, give it a new two-part Latin name: genus with a capital "
   "letter and a new species name in small letters, in italics, and publish its description.",
   "فرض کریں آپ ایک نیا جاندار دریافت کرتے ہیں۔ دو اسمی نظام کے اصولوں کے مطابق اس کی درجہ بندی اور نام رکھنے کے لیے آپ کیا اقدامات کریں گے؟"),

 # ---- Chapter 3: The Cell (exercise p. 60-62)
 M(3, "1", 60, "3.2", "The process of cellular respiration occurs in:",
   ["Nucleus", "Mitochondria", "Ribosomes", "Golgi apparatus"], 1,
   "Aerobic respiration that releases energy takes place in mitochondria.",
   "خلوی تنفس کا عمل کہاں ہوتا ہے؟", ["نیوکلیئس", "مائٹوکونڈریا", "رائبوسومز", "گالجی اپریٹس"]),
 M(3, "2", 60, "3.2", "The smooth endoplasmic reticulum is primarily involved in the synthesis of:",
   ["Proteins", "Lipids", "Carbohydrates", "Nucleic acids"], 1,
   "SER has no ribosomes and makes lipids; RER makes proteins.",
   "ہموار اینڈو پلازمک ریٹیکولم بنیادی طور پر کس کی تیاری میں حصہ لیتا ہے؟", ["پروٹینز", "لپڈز", "کاربوہائیڈریٹس", "نیوکلیک ایسڈز"]),
 M(3, "3", 60, "3.2", "Ribosomes are composed of:",
   ["RNA and protein", "DNA and protein", "Carbohydrates and lipids", "RNA and carbohydrates"], 0,
   "Ribosomes are made of ribosomal RNA and proteins.",
   "رائبوسومز کس سے مل کر بنتے ہیں؟", ["آر این اے اور پروٹین", "ڈی این اے اور پروٹین", "کاربوہائیڈریٹس اور لپڈز", "آر این اے اور کاربوہائیڈریٹس"]),
 M(3, "4", 60, "3.2", "The primary function of ribosomes is:",
   ["Energy production", "Protein synthesis", "Lipid synthesis", "DNA synthesis"], 1,
   "Ribosomes are the sites of protein synthesis.",
   "رائبوسومز کا بنیادی کام کیا ہے؟", ["توانائی پیدا کرنا", "پروٹین کی تیاری", "لپڈ کی تیاری", "ڈی این اے کی تیاری"],
   board=["protein-synthesis-site"]),
 M(3, "5", 60, "3.2", "Which organelle is involved in packaging and modifying proteins?",
   ["Nucleus", "Mitochondria", "Golgi apparatus", "Endoplasmic reticulum"], 2,
   "The Golgi apparatus modifies, packs and sends out proteins in vesicles.",
   "کون سا آرگنیل پروٹینز کی پیکنگ اور ان میں تبدیلی کا کام کرتا ہے؟", ["نیوکلیئس", "مائٹوکونڈریا", "گالجی اپریٹس", "اینڈو پلازمک ریٹیکولم"],
   board=["golgi-apparatus"]),
 M(3, "6", 60, "3.2", "Which organelle is responsible for breaking down waste materials?",
   ["Golgi apparatus", "Nucleus", "Mitochondria", "Lysosome"], 3,
   "Lysosomes contain digestive enzymes that break down wastes and worn-out parts.",
   "کون سا آرگنیل فاضل مادوں کو توڑنے کا ذمہ دار ہے؟", ["گالجی اپریٹس", "نیوکلیئس", "مائٹوکونڈریا", "لائسوسوم"],
   board=["waste-organelle"]),
 M(3, "7", 60, "3.2", "Which structure is involved in maintaining cell shape?",
   ["Cytoskeleton", "Centrioles", "Nucleus", "Lysosome"], 0,
   "The cytoskeleton (microtubules and filaments) supports the cell and keeps its shape.",
   "کون سی ساخت خلیے کی شکل برقرار رکھنے میں حصہ لیتی ہے؟", ["سائٹو سکیلیٹن", "سینٹری اولز", "نیوکلیئس", "لائسوسوم"],
   board=["cytoskeleton", "cell-shape-structure"]),
 M(3, "8", 61, "3.2", "Which specialized region of the nucleus is responsible for ribosome assembly?",
   ["Nucleoplasm", "Nucleolus", "Chromatin", "Nuclear envelope"], 1,
   "The nucleolus makes ribosomal RNA and assembles ribosome subunits. (The book prints \"Chromatin\" twice in the options.)",
   "نیوکلیئس کا کون سا خاص حصہ رائبوسومز کی تیاری کا ذمہ دار ہے؟", ["نیوکلیوپلازم", "نیوکلیولس", "کرومیٹن", "نیوکلیئر انویلپ"],
   board=["nucleolus-ribosome"]),
 M(3, "9", 61, "3.2", "The main function of nuclear pores is:",
   ["Regulation of cell division", "Control of the pH of the cell", "Protein synthesis", "Control of the transport of molecules"], 3,
   "Nuclear pores control the movement of molecules such as RNA and proteins in and out of the nucleus.",
   "نیوکلیئر مساموں کا بنیادی کام کیا ہے؟", ["خلیے کی تقسیم کو منظم کرنا", "خلیے کے ⟨pH⟩ کو کنٹرول کرنا", "پروٹین کی تیاری", "مالیکیولز کی آمد و رفت کو کنٹرول کرنا"]),
 M(3, "10", 61, "3.2", "Which is found in animal cells and helps in cell division?",
   ["Cell membrane", "Centriole", "Plasmodesma", "Vacuole"], 1,
   "Centrioles help form the spindle during cell division in animal cells.",
   "کون سی چیز جانوروں کے خلیوں میں پائی جاتی ہے اور خلیے کی تقسیم میں مدد دیتی ہے؟", ["سیل ممبرین", "سینٹری اول", "پلازموڈیسما", "ویکیول"],
   board=["short|centrioles"]),
 M(3, "11", 61, "3.2", "Which plays a crucial role in energy production?",
   ["Endoplasmic reticulum", "Golgi apparatus", "Mitochondria", "Lysosomes"], 2,
   "Mitochondria release energy (ATP) by respiration.",
   "توانائی پیدا کرنے میں کون اہم کردار ادا کرتا ہے؟", ["اینڈو پلازمک ریٹیکولم", "گالجی اپریٹس", "مائٹوکونڈریا", "لائسوسومز"]),
 M(3, "12", 61, "3.4", "In a multicellular plant, which cell type is responsible for the production of glucose?",
   ["Xylem", "Phloem", "Epidermal", "Mesophyll"], 3,
   "Mesophyll cells of the leaf have many chloroplasts and make glucose by photosynthesis.",
   "کثیر خلوی پودے میں کون سی قسم کے خلیے گلوکوز بنانے کے ذمہ دار ہیں؟", ["زائلم", "فلوئم", "ایپی ڈرمل", "میزوفل"]),
 M(3, "13", 61, "3.2", "Which organelle can double its number by itself?",
   ["Ribosomes", "Lysosomes", "Mitochondria", "Golgi apparatus"], 2,
   "Mitochondria have their own DNA and ribosomes and divide by themselves.",
   "کون سا آرگنیل خود اپنی تعداد دگنی کر سکتا ہے؟", ["رائبوسومز", "لائسوسومز", "مائٹوکونڈریا", "گالجی اپریٹس"], diff="medium"),
 M(3, "14", 61, "3.2", "Which is present on the surface of rough endoplasmic reticulum?",
   ["Ribosomes", "Lysosomes", "Mitochondria", "Vacuoles"], 0,
   "RER looks rough because ribosomes are attached to its surface.",
   "کھردرے اینڈو پلازمک ریٹیکولم کی سطح پر کیا موجود ہوتا ہے؟", ["رائبوسومز", "لائسوسومز", "مائٹوکونڈریا", "ویکیولز"]),

 S(3, "1", 61, "3.2", "What are the main functions of the cell membrane?",
   "It surrounds the cell and separates it from its surroundings, controls the movement of substances in and out (it is "
   "selectively permeable), and helps cells recognize and communicate with each other.",
   "سیل ممبرین کے اہم افعال کیا ہیں؟"),
 S(3, "2", 61, "3.2", "What key role does the Golgi apparatus play in eukaryotic cells?",
   "It receives proteins and lipids from the ER, modifies and packs them into vesicles and sends them to their place or out "
   "of the cell (secretion). It also makes lysosomes.",
   "یوکیریوٹک خلیوں میں گالجی اپریٹس کیا اہم کردار ادا کرتا ہے؟", board=["golgi-functions"]),
 S(3, "3", 61, "3.2", "How do lysosomes contribute to the cell's functioning?",
   "Lysosomes contain digestive enzymes. They digest food particles taken in by the cell, break down worn-out organelles and "
   "kill bacteria, and their products are reused by the cell.",
   "لائسوسومز خلیے کے کام میں کیسے حصہ ڈالتے ہیں؟", board=["lysosome-functions"]),
 S(3, "4", 61, "3.2", "Which organelle detoxifies harmful substances and breaks down lipids?",
   "Peroxisomes. They break down fatty acids and detoxify harmful substances such as hydrogen peroxide and alcohol (the smooth "
   "ER also detoxifies drugs in liver cells).",
   "کون سا آرگنیل نقصان دہ مادوں کو بے اثر کرتا ہے اور لپڈز کو توڑتا ہے؟"),
 S(3, "5", 61, "3.2", "What is the smooth endoplasmic reticulum responsible for?",
   "The SER has no ribosomes. It makes lipids (e.g. steroids and phospholipids), detoxifies drugs and poisons, and stores and "
   "releases calcium ions in muscle cells.",
   "ہموار اینڈو پلازمک ریٹیکولم کس کام کا ذمہ دار ہے؟", board=["smooth-er"]),
 S(3, "6", 61, "3.2", "How do the vacuoles in plant cells differ from vacuoles in animal cells?",
   "A mature plant cell has one large central vacuole filled with cell sap that keeps the cell turgid. Animal cells have many "
   "small, temporary vacuoles (e.g. food vacuoles).",
   "پودوں کے خلیوں کے ویکیولز جانوروں کے خلیوں کے ویکیولز سے کیسے مختلف ہوتے ہیں؟", board=["plant-animal-vacuole"]),
 S(3, "7", 61, "3.2", "What could happen if lysosomal enzymes stop working properly?",
   "Wastes and worn-out parts would not be digested and would pile up inside lysosomes, damaging the cell. This causes "
   "lysosomal storage diseases, e.g. Tay-Sachs disease.",
   "اگر لائسوسومل انزائمز ٹھیک کام کرنا چھوڑ دیں تو کیا ہو سکتا ہے؟", diff="medium"),
 S(3, "8", 61, "3.2", "Why are the cristae important for cellular respiration?",
   "Cristae are folds of the inner membrane of mitochondria. They give a large surface for the enzymes and electron transport "
   "chain that make ATP, so more energy is produced.",
   "خلوی تنفس کے لیے کرسٹی کیوں اہم ہیں؟"),
 S(3, "9", 61, "3.2", "How are chromatin and chromosomes related?",
   "Chromatin is the thread-like DNA with proteins in a non-dividing nucleus. When the cell divides, chromatin coils and "
   "condenses to form thick, visible chromosomes.",
   "کرومیٹن اور کروموسومز کا آپس میں کیا تعلق ہے؟", board=["chromosomes"]),
 S(3, "10", 61, "3.4", "Which type of cell is responsible for sending nerve signals?",
   "Nerve cells (neurons). Their long axons carry nerve impulses.",
   "کون سی قسم کے خلیے اعصابی پیغامات بھیجنے کے ذمہ دار ہیں؟", board=["neurons-define"]),
 S(3, "11", 62, "3.4", "What do mesophyll cells do in plant leaves?",
   "Mesophyll cells contain many chloroplasts and carry out photosynthesis; the spongy mesophyll also helps in gas exchange.",
   "پودوں کے پتوں میں میزوفل خلیے کیا کام کرتے ہیں؟"),
 S(3, "12", 62, "3.5", "How would you define a stem cell?",
   "A stem cell is an unspecialized cell that can divide again and again and can become different kinds of specialized cells.",
   "آپ اسٹیم سیل کی تعریف کیسے کریں گے؟", board=["stem-cells-define", "stem-cell-define", "stem-cells"]),
 S(3, "13", 62, "3.2", "Name the chemical compounds that make up: (a) Cell membrane (b) Fungal cell wall (c) Plant cell wall (d) Bacterial cell wall (e) Ribosomes (f) Chromosomes.",
   "(a) Lipids (phospholipids) and proteins, with some carbohydrates. (b) Chitin. (c) Cellulose. (d) Peptidoglycan. "
   "(e) RNA and proteins. (f) DNA and proteins.",
   "ان کو بنانے والے کیمیائی مرکبات کے نام لکھیں: (a) سیل ممبرین (b) فنگس کی سیل وال (c) پودے کی سیل وال (d) بیکٹیریا کی سیل وال (e) رائبوسومز (f) کروموسومز۔",
   diff="medium"),

 L(3, "1", 62, "3.2", "a", "Explain the fluid mosaic model of the cell membrane.",
   "Singer and Nicolson (1972) proposed the fluid mosaic model. The membrane is a double layer of phospholipids: their "
   "water-loving heads face outwards and the fatty tails face inwards. Proteins are scattered in it like a mosaic: some pass "
   "through the whole bilayer (channels and carriers), others lie on the surfaces. Carbohydrate chains attached to proteins "
   "and lipids form glycoproteins and glycolipids that help cells recognize each other; cholesterol keeps it stable. The "
   "lipids and proteins can move sideways, so the membrane is fluid. It is selectively permeable.",
   "سیل ممبرین کا فلوئڈ موزیک ماڈل بیان کریں۔", board=["cell-membrane-describe", "cell-membrane-note"]),
 L(3, "2", 62, "3.2", "b", "Describe the structure and functions of the cell wall.",
   "The cell wall is a non-living layer outside the cell membrane of plant, fungal and bacterial cells. In plants it is made "
   "of cellulose: the middle lamella (pectin) joins neighbouring cells, the primary wall forms first and in some cells a thick "
   "secondary wall (with lignin) is laid inside it. Plasmodesmata connect adjacent cells. Functions: gives shape, support and "
   "protection, prevents bursting when water enters, and is permeable to water and solutes.",
   "سیل وال کی ساخت اور افعال بیان کریں۔"),
 L(3, "3", 62, "3.2", "a", "Discuss the components of the nucleus.",
   "The nucleus is the control centre of the cell. 1. Nuclear envelope: double membrane with nuclear pores that control "
   "traffic of molecules. 2. Nucleoplasm: the fluid inside. 3. Chromatin: DNA with proteins; it condenses into chromosomes "
   "during division and carries genes that control the cell's activities and heredity. 4. Nucleolus: makes ribosomal RNA and "
   "assembles ribosome subunits.",
   "نیوکلیئس کے اجزا پر بحث کریں۔", board=["long|nucleus-note", "long|nucleus"]),
 L(3, "4", 62, "3.2", "a", "Describe the structure and function of lysosome and endoplasmic reticulum.",
   "Lysosomes: small sacs bounded by a single membrane, made by the Golgi apparatus, containing digestive enzymes. They digest "
   "food taken in, worn-out organelles and bacteria. Endoplasmic reticulum: a network of membranes and channels joined to the "
   "nuclear envelope. Rough ER has ribosomes and makes and transports proteins. Smooth ER has no ribosomes; it makes lipids, "
   "detoxifies drugs and stores calcium. Both form transport channels through the cytoplasm.",
   "لائسوسوم اور اینڈو پلازمک ریٹیکولم کی ساخت اور کام بیان کریں۔"),
 L(3, "5", 62, "3.2", "b", "Describe the formation and function of the Golgi complex.",
   "The Golgi complex is a stack of flat membrane sacs (cisternae). Vesicles carrying proteins and lipids bud off from the ER "
   "and fuse with its forming (cis) face. Inside, the molecules are modified (e.g. carbohydrates added) and sorted, then "
   "packed into Golgi vesicles at the maturing (trans) face. Functions: secretion of proteins such as enzymes and hormones, "
   "making lysosomes, and making cell wall material in plants.",
   "گالجی کمپلیکس کی تشکیل اور کام بیان کریں۔", board=["short|golgi-functions"]),
 L(3, "6", 62, "3.2", "a", "Describe the structure and functions of the chloroplast.",
   "A chloroplast is a plastid found in plant and algal cells. It has a double outer membrane. Inside is a fluid, the stroma, "
   "with enzymes, DNA and ribosomes. In the stroma are flat sacs, the thylakoids, stacked into grana; their membranes contain "
   "chlorophyll. Functions: absorbs light and carries out photosynthesis; the light reactions occur on the thylakoids and the "
   "dark reactions in the stroma; it makes glucose and releases oxygen.",
   "کلوروپلاسٹ کی ساخت اور افعال بیان کریں۔", board=["long|chloroplast-note"]),
 L(3, "7", 62, "3.2", "b", "How does turgor pressure develop in a plant cell?",
   "When a plant cell is in water, water enters its central vacuole by osmosis because the cell sap is more concentrated. The "
   "vacuole swells and presses the cytoplasm and cell membrane against the cell wall. This pressure is turgor pressure; the "
   "strong cell wall stops the cell from bursting, so the cell becomes firm (turgid). Turgor keeps soft parts of plants upright.",
   "پودے کے خلیے میں ٹرگر پریشر کیسے پیدا ہوتا ہے؟"),
 L(3, "8", 62, "3.3", "b", "Write any four differences between a plant cell and an animal cell.",
   "1. Plant cells have a cellulose cell wall; animal cells have none. 2. Plant cells have chloroplasts; animal cells do not. "
   "3. Plant cells have one large central vacuole; animal cells have small temporary vacuoles. 4. Animal cells have "
   "centrioles; most plant cells do not. 5. Plant cells store starch, animal cells store glycogen.",
   "پودے کے خلیے اور جانور کے خلیے میں کوئی سے چار فرق لکھیں۔"),
 L(3, "9", 62, "3.4R", "a", "Describe the concept of division of labour and how it applies in multicellular organisms. Give at least three examples.",
   "Division of labour means different parts do different jobs. In a cell each organelle has its own job. In a multicellular "
   "organism cells become specialized and form tissues and organs that each do a particular job, so the whole body works "
   "well. Examples: red blood cells carry oxygen; nerve cells carry messages; muscle cells contract for movement; root hair "
   "cells absorb water; guard cells open and close stomata.",
   "تقسیمِ کار کے تصور اور کثیر خلوی جانداروں میں اس کے اطلاق کو بیان کریں۔ کم از کم تین مثالیں دیں۔"),
 L(3, "10", 62, "3.4", "b", "Write a note on cell specialization.",
   "In multicellular organisms cells change their shape and structure to do one particular job; this is cell specialization "
   "(differentiation). Examples: red blood cells have no nucleus and are biconcave to carry more oxygen; nerve cells have long "
   "axons to carry impulses; muscle cells contract; root hair cells have long extensions to absorb water; palisade mesophyll "
   "cells have many chloroplasts for photosynthesis. Specialized cells form tissues and organs.",
   "خلیوں کی تخصیص (سیل سپیشلائزیشن) پر نوٹ لکھیں۔"),

 I(3, "1", 62, "3.2", "What impact might mitochondrial dysfunction or absence have on other organelles' ability to operate in a cell?",
   "Mitochondria make most of the cell's ATP. Without it, ribosomes cannot make proteins, the ER and Golgi cannot make and "
   "move materials, active transport by the membrane stops and the nucleus cannot copy DNA, so the cell weakens and may die.",
   "مائٹوکونڈریا کی خرابی یا غیر موجودگی خلیے کے دوسرے آرگنیلز کے کام پر کیا اثر ڈال سکتی ہے؟"),
 I(3, "2", 62, "3.2", "What may happen if the coordination between the ribosomes and the nucleus were to fail, and why is it so important?",
   "The nucleus sends instructions (mRNA) and makes ribosome subunits; ribosomes read the mRNA to make proteins. If this fails, "
   "the right enzymes and structural proteins are not made, so metabolism, growth and repair stop. It is important because "
   "proteins do almost all the work of the cell.",
   "اگر رائبوسومز اور نیوکلیئس کے درمیان ہم آہنگی ختم ہو جائے تو کیا ہو سکتا ہے، اور یہ اتنی اہم کیوں ہے؟"),
]

globals().update(split(ITEMS))
