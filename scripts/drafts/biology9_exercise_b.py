# -*- coding: utf-8 -*-
"""Class 9 Biology (Punjab) - the book's own END-OF-CHAPTER EXERCISE, chapters 4-6. See biology9_exercise_helpers.py."""
exec(open("scripts/drafts/biology9_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 4: Cell Cycle (exercise p. 77-78)
 M(4, "1", 77, "4.1", "In which phase of the cell cycle does maximum growth occur in the cell?",
   ["M phase", "S phase", "G1 phase", "G2 phase"], 2,
   "In G1 the cell grows the most and makes proteins and organelles.",
   "خلیاتی چکر کے کس مرحلے میں خلیے میں سب سے زیادہ نشوونما ہوتی ہے؟",
   ["⟨M⟩ فیز", "⟨S⟩ فیز", "⟨G1⟩ فیز", "⟨G2⟩ فیز"], board=["most-growth-phase"]),
 M(4, "2", 77, "4.1", "In which phase of the cell cycle do the chromosomes duplicate?",
   ["Mitosis", "G1 phase", "G2 phase", "S phase"], 3,
   "DNA is copied in the S (synthesis) phase, so each chromosome gets two chromatids.",
   "خلیاتی چکر کے کس مرحلے میں کروموسومز دگنے ہوتے ہیں؟",
   ["مائٹوسس", "⟨G1⟩ فیز", "⟨G2⟩ فیز", "⟨S⟩ فیز"], board=["dna-replication-phase", "dna-copy-phase"]),
 M(4, "3", 77, "4.2", "Which is NOT a characteristic of mitosis?",
   ["It occurs in somatic cells", "It results in genetically identical daughter cells",
    "The chromosome number is halved in daughter cells", "It results in the formation of two daughter cells"], 2,
   "Mitosis keeps the chromosome number the same; meiosis halves it.",
   "ان میں سے کون سی مائٹوسس کی خصوصیت نہیں ہے؟",
   ["یہ سومیٹک خلیوں میں ہوتا ہے", "اس سے جینیاتی طور پر یکساں ڈاٹر سیلز بنتے ہیں", "ڈاٹر سیلز میں کروموسومز کی تعداد آدھی رہ جاتی ہے",
    "اس سے دو ڈاٹر سیلز بنتے ہیں"]),
 M(4, "4", 77, "4.2", "At which stage of mitosis do chromosomes line up in the centre?",
   ["Prophase", "Metaphase", "Anaphase", "Telophase"], 1,
   "In metaphase the chromosomes line up at the equator (metaphase plate).",
   "مائٹوسس کے کس مرحلے میں کروموسومز مرکز میں قطار بناتے ہیں؟", ["پروفیز", "میٹافیز", "اینافیز", "ٹیلوفیز"]),
 M(4, "5", 77, "4.2", "If you observe a cell in which the nuclear membrane is reforming around two sets of chromosomes, which stage is it?",
   ["Anaphase", "Telophase", "Prophase", "Metaphase"], 1,
   "In telophase a nuclear envelope forms again around each set of chromosomes.",
   "اگر آپ ایسا خلیہ دیکھیں جس میں کروموسومز کے دو سیٹوں کے گرد نیوکلیئر ممبرین دوبارہ بن رہی ہو تو یہ کون سا مرحلہ ہے؟",
   ["اینافیز", "ٹیلوفیز", "پروفیز", "میٹافیز"]),
 M(4, "6", 77, "4.2", "How does the centrosome contribute to mitosis?",
   ["It initiates DNA replication", "It makes the mitotic spindle", "It forms the nuclear envelope", "It duplicates organelles"], 1,
   "The centrosome (with centrioles) organizes the spindle fibres.",
   "سینٹروسوم مائٹوسس میں کیسے حصہ لیتا ہے؟",
   ["یہ ڈی این اے کی نقل شروع کرتا ہے", "یہ مائٹوٹک سپنڈل بناتا ہے", "یہ نیوکلیئر انویلپ بناتا ہے", "یہ آرگنیلز کو دگنا کرتا ہے"]),
 M(4, "7", 77, "4.2", "Centrosomes make the mitotic spindle in:",
   ["Animal cells", "Plant cells", "Prokaryotic cells", "All of these"], 0,
   "Animal cells have centrosomes with centrioles; plant cells form the spindle without them.",
   "سینٹروسومز کن خلیوں میں مائٹوٹک سپنڈل بناتے ہیں؟", ["جانوروں کے خلیے", "پودوں کے خلیے", "پروکیریوٹک خلیے", "یہ سب"], diff="medium"),
 M(4, "8", 78, "4.3", "An organism has 4 pairs of chromosomes. After meiosis-I, how many chromosomes and chromatids will each daughter cell have?",
   ["8 chromosomes and 16 chromatids", "4 chromosomes and 8 chromatids", "4 chromosomes and 4 chromatids", "8 chromosomes and 8 chromatids"], 1,
   "Meiosis-I separates homologous pairs: 8 become 4 chromosomes, each still with two chromatids, so 8 chromatids.",
   "ایک جاندار میں کروموسومز کے 4 جوڑے ہیں۔ میوسس-I کے بعد ہر ڈاٹر سیل میں کتنے کروموسومز اور کرومیٹڈز ہوں گے؟",
   ["8 کروموسومز اور 16 کرومیٹڈز", "4 کروموسومز اور 8 کرومیٹڈز", "4 کروموسومز اور 4 کرومیٹڈز", "8 کروموسومز اور 8 کرومیٹڈز"], diff="hard"),
 M(4, "9", 78, "4.3", "Which event is unique to meiosis but not mitosis?",
   ["DNA replication", "Chromosome alignment", "Crossing over", "Nuclear division"], 2,
   "Crossing over between homologous chromosomes happens only in prophase-I of meiosis.",
   "کون سا واقعہ صرف میوسس میں ہوتا ہے، مائٹوسس میں نہیں؟", ["ڈی این اے کی نقل", "کروموسومز کی صف بندی", "کراسنگ اوور", "نیوکلیئس کی تقسیم"]),
 M(4, "10", 78, "4.3", "Why is meiosis-II necessary after meiosis-I?",
   ["To replicate chromosomes", "To reduce the chromosome number", "To separate sister chromatids", "To ensure genetic recombination"], 2,
   "Meiosis-II separates the sister chromatids of each chromosome, like mitosis.",
   "میوسس-I کے بعد میوسس-II کیوں ضروری ہے؟",
   ["کروموسومز کی نقل کے لیے", "کروموسومز کی تعداد کم کرنے کے لیے", "سسٹر کرومیٹڈز کو الگ کرنے کے لیے", "جینیاتی ری کومبی نیشن یقینی بنانے کے لیے"], diff="medium"),

 S(4, "1", 78, "4.1", "Enlist the events that occur during the G1 phase of interphase.",
   "The cell grows in size, makes new proteins, enzymes and organelles, makes RNA, and prepares for DNA replication.",
   "انٹرفیز کے ⟨G1⟩ فیز میں ہونے والے واقعات کی فہرست بنائیں۔", board=["g1-phase"]),
 S(4, "2", 78, "4.1", "What is the main purpose of the S phase in the cell cycle?",
   "DNA replication: each chromosome makes a copy of its DNA, so it has two identical sister chromatids before division.",
   "خلیاتی چکر میں ⟨S⟩ فیز کا بنیادی مقصد کیا ہے؟", board=["s-phase"]),
 S(4, "3", 78, "4.2", "During which phase of mitosis do sister chromatids separate?",
   "Anaphase. The centromeres split and the spindle fibres pull the sister chromatids to opposite poles.",
   "مائٹوسس کے کس مرحلے میں سسٹر کرومیٹڈز الگ ہوتے ہیں؟", board=["chromatid-separation", "mcq|anaphase-chromatids"]),
 S(4, "4", 78, "4.3", "How does crossing over contribute to genetic variation in meiosis?",
   "In prophase-I homologous chromosomes exchange segments of chromatids at chiasmata. This makes new combinations of genes, "
   "so the gametes and the offspring are genetically different.",
   "میوسس میں کراسنگ اوور جینیاتی تغیر میں کیسے حصہ ڈالتا ہے؟", board=["short|crossing-over"]),
 S(4, "5", 78, "4.2", "What is the role of spindle fibres in mitosis?",
   "Spindle fibres attach to the centromeres (kinetochores) of chromosomes, line them up at the equator in metaphase and pull "
   "the chromatids to opposite poles in anaphase.",
   "مائٹوسس میں سپنڈل فائبرز کا کیا کردار ہے؟"),
 S(4, "6", 78, "4.2", "How is cytokinesis in an animal cell different from a plant cell?",
   "In an animal cell the membrane pinches in to form a cleavage furrow that divides the cytoplasm. In a plant cell vesicles "
   "from the Golgi form a phragmoplast and a cell plate in the middle, which grows outward to make the new wall.",
   "جانور کے خلیے میں سائٹو کائنیسس پودے کے خلیے سے کیسے مختلف ہے؟", board=["short|cytokinesis"]),
 S(4, "7", 78, "4.3", "What is the difference between prophase of mitosis and prophase-I of meiosis-I?",
   "In prophase of mitosis chromosomes condense but homologues do not pair. In prophase-I homologous chromosomes pair "
   "(synapsis) to form bivalents and crossing over takes place.",
   "مائٹوسس کے پروفیز اور میوسس-I کے پروفیز-I میں کیا فرق ہے؟", diff="medium"),
 S(4, "8", 78, "4.4", "How does meiosis differ from mitosis in terms of chromosome number?",
   "Mitosis keeps the chromosome number the same (2n to 2n). Meiosis halves it (2n to n), forming haploid cells.",
   "کروموسومز کی تعداد کے لحاظ سے میوسس مائٹوسس سے کیسے مختلف ہے؟"),
 S(4, "9", 78, "4.2", "What are the key events of anaphase in mitosis?",
   "The centromere of each chromosome divides, sister chromatids separate and are pulled by spindle fibres to opposite poles, "
   "and the cell lengthens.",
   "مائٹوسس میں اینافیز کے اہم واقعات کیا ہیں؟", board=["anaphase-events"]),
 S(4, "10", 78, "4.2", "What is the function of the centrosome during cell division?",
   "In animal cells the centrosome duplicates, the two move to opposite poles and organize the spindle fibres (aster and "
   "spindle) that move the chromosomes.",
   "خلیے کی تقسیم کے دوران سینٹروسوم کا کیا کام ہے؟"),
 S(4, "11", 78, "4.3", "What are sister chromatids, and when do they separate in meiosis?",
   "Sister chromatids are the two identical copies of a chromosome joined at the centromere, made in the S phase. In meiosis "
   "they separate in anaphase-II.",
   "سسٹر کرومیٹڈز کیا ہیں اور میوسس میں یہ کب الگ ہوتے ہیں؟"),
 S(4, "12", 78, "4.2", "How is mitosis related to the process of regeneration?",
   "Regeneration is the regrowth of lost or damaged parts, e.g. the tail of a lizard. The new cells are made by mitosis, which "
   "gives identical cells to rebuild the part.",
   "مائٹوسس کا ری جنریشن کے عمل سے کیا تعلق ہے؟", board=["short|mitosis-significance"]),

 L(4, "1", 78, "4.2", "a", "Describe the events that occur during the phases of mitosis.",
   "Prophase: chromatin condenses into chromosomes with two chromatids; the nucleolus and nuclear envelope disappear; the "
   "spindle forms (centrioles move to poles in animal cells). Metaphase: chromosomes line up at the equator; spindle fibres "
   "attach to their centromeres. Anaphase: centromeres divide; sister chromatids move to opposite poles. Telophase: "
   "chromosomes reach the poles and uncoil; a nuclear envelope and nucleolus form around each set; the spindle disappears. "
   "Two nuclei with the same number of chromosomes are formed, followed by cytokinesis.",
   "مائٹوسس کے مراحل کے دوران ہونے والے واقعات بیان کریں۔"),
 L(4, "2", 78, "4.2", "b", "Describe cytokinesis in animal and plant cells.",
   "Cytokinesis is the division of the cytoplasm after the nucleus divides. Animal cell: a ring of actin filaments contracts "
   "under the cell membrane at the equator, forming a cleavage furrow that deepens until the cell is pinched into two. Plant "
   "cell: the rigid wall cannot pinch, so Golgi vesicles collect at the equator to form a phragmoplast; they fuse into a cell "
   "plate that grows outward and joins the old wall, and cellulose is laid down to make the new walls.",
   "جانوروں اور پودوں کے خلیوں میں سائٹو کائنیسس بیان کریں۔", board=["short|cytokinesis"]),
 L(4, "3", 78, "4.2", "b", "Describe the significance of mitosis.",
   "Mitosis makes two cells genetically identical to the parent cell. It is needed for: 1. growth of multicellular organisms, "
   "2. repair and replacement of worn-out cells (skin, blood cells), 3. regeneration of lost parts, 4. asexual reproduction "
   "(e.g. budding, vegetative propagation), 5. keeping the chromosome number constant. Uncontrolled mitosis causes tumours and "
   "cancer.",
   "مائٹوسس کی اہمیت بیان کریں۔"),
 L(4, "4", 78, "4.3", "a", "Describe the events that occur during the phases of meiosis-I.",
   "Prophase-I: chromosomes condense; homologous chromosomes pair (synapsis) to form bivalents (tetrads); crossing over occurs at "
   "chiasmata; the nuclear envelope and nucleolus disappear and the spindle forms. Metaphase-I: bivalents line up at the "
   "equator. Anaphase-I: homologous chromosomes (each still with two chromatids) separate and move to opposite poles. "
   "Telophase-I: two haploid nuclei form and cytokinesis gives two cells, each with half the chromosome number.",
   "میوسس-I کے مراحل کے دوران ہونے والے واقعات بیان کریں۔"),
 L(4, "5", 78, "4.3", "b", "Describe the significance of meiosis.",
   "1. Meiosis forms haploid gametes (or spores), so the chromosome number stays constant from generation to generation after "
   "fertilization. 2. Crossing over and random assortment of chromosomes give genetic variation. 3. Variation helps species "
   "adapt and evolve. 4. It makes sexual reproduction possible.",
   "میوسس کی اہمیت بیان کریں۔", board=["short|meiosis-significance"]),

 I(4, "1", 78, "4.1", "What role might mistakes in the cell cycle checkpoints play in the emergence of cancer?",
   "Checkpoints stop a cell with damaged DNA from dividing. If they fail, damaged cells keep dividing without control, form a "
   "tumour and may spread (cancer).",
   "خلیاتی چکر کے چیک پوائنٹس میں غلطیاں کینسر پیدا ہونے میں کیا کردار ادا کر سکتی ہیں؟"),
 I(4, "2", 78, "4.1", "Why do skin cells divide continuously throughout an organism's existence, but nerve and muscle cells permanently exit the cell cycle?",
   "Skin cells are lost and damaged all the time, so they must be replaced by mitosis. Nerve and muscle cells are highly "
   "specialized; they enter G0 and stop dividing so that their structure and connections stay stable.",
   "جلد کے خلیے پوری زندگی مسلسل تقسیم کیوں ہوتے رہتے ہیں جبکہ اعصابی اور عضلاتی خلیے مستقل طور پر خلیاتی چکر سے نکل جاتے ہیں؟"),

 # ---- Chapter 5: Tissues, Organs, and Organ Systems (exercise p. 90-92)
 M(5, "1", 90, "5.1R", "A higher level of organization exhibits emergent properties when:",
   ["Its parts function independently", "The sum of its parts is greater than the whole",
    "The individual parts are more important than the whole", "Its parts interact to perform more functions"], 3,
   "Emergent properties arise when parts interact and can do more together than separately.",
   "تنظیم کی ایک بلند سطح ایمرجنٹ خصوصیات کب ظاہر کرتی ہے؟",
   ["جب اس کے حصے آزادانہ کام کریں", "جب اس کے حصوں کا مجموعہ کل سے بڑا ہو", "جب انفرادی حصے کل سے زیادہ اہم ہوں",
    "جب اس کے حصے مل کر زیادہ کام کریں"], diff="medium"),
 M(5, "2", 90, "5.1", "Which shows the levels of organization from simplest to most complex?",
   ["Cell → Organ → Tissue → Organelle → Organ system", "Organelle → Cell → Tissue → Organ → Organ system",
    "Tissue → Cell → Organelle → Organ → Organ system", "Organ system → Tissue → Cell → Organelle → Organ"], 1,
   "Organelles make cells, cells make tissues, tissues make organs and organs make organ systems.",
   "تنظیم کی سطحیں سادہ سے پیچیدہ ترین تک کس میں درست دکھائی گئی ہیں؟",
   ["خلیہ ← عضو ← بافت ← آرگنیل ← نظامِ اعضا", "آرگنیل ← خلیہ ← بافت ← عضو ← نظامِ اعضا",
    "بافت ← خلیہ ← آرگنیل ← عضو ← نظامِ اعضا", "نظامِ اعضا ← بافت ← خلیہ ← آرگنیل ← عضو"]),
 M(5, "3", 90, "5.1", "At which level does gas exchange occur between the body and the environment?",
   ["Organelle level in mitochondria", "Cellular level in alveolar cells", "Tissue level in epithelial tissues",
    "Organ system level in the respiratory system"], 3,
   "Gas exchange with the environment is the job of the respiratory system as a whole.",
   "جسم اور ماحول کے درمیان گیسوں کا تبادلہ کس سطح پر ہوتا ہے؟",
   ["مائٹوکونڈریا میں آرگنیل کی سطح پر", "الویولر خلیوں میں خلوی سطح پر", "ایپی تھیلیل بافتوں میں بافتی سطح پر",
    "نظامِ تنفس میں نظامِ اعضا کی سطح پر"], diff="medium"),
 M(5, "4", 90, "5.3", "The epithelial tissue in the stomach wall is responsible for producing:",
   ["Mucus", "Pepsinogen", "Hydrochloric acid", "All of these"], 3,
   "Gastric glands in the epithelium secrete mucus, pepsinogen and hydrochloric acid.",
   "معدے کی دیوار میں ایپی تھیلیل بافت کیا بنانے کی ذمہ دار ہے؟", ["میوکس", "پیپسینوجن", "ہائیڈروکلورک ایسڈ", "یہ سب"]),
 M(5, "5", 90, "5.3", "In the wall of the stomach, which tissue also contains blood vessels and nerves?",
   ["Epithelial tissue", "Muscle tissue", "Inner connective tissue", "Outer connective tissue"], 2,
   "The inner connective tissue (submucosa) carries blood vessels and nerves.",
   "معدے کی دیوار میں کون سی بافت خون کی نالیاں اور اعصاب بھی رکھتی ہے؟",
   ["ایپی تھیلیل بافت", "عضلاتی بافت", "اندرونی کنیکٹو بافت", "بیرونی کنیکٹو بافت"], diff="medium"),
 M(5, "6", 90, "5.2", "In a leaf, which tissue is responsible for photosynthesis?",
   ["Xylem", "Mesophyll", "Epidermis", "Phloem"], 1,
   "Mesophyll cells have many chloroplasts.",
   "پتے میں کون سی بافت فوٹو سنتھیسز کی ذمہ دار ہے؟", ["زائلم", "میزوفل", "ایپی ڈرمس", "فلوئم"]),
 M(5, "7", 91, "5.2", "The primary function of xylem tissue in a leaf is to:",
   ["transport sugars to other parts of the plant", "transport water to the parts of the leaf", "synthesize chlorophyll",
    "control the opening and closing of stomata"], 1,
   "Xylem carries water and minerals; phloem carries sugars.",
   "پتے میں زائلم بافت کا بنیادی کام کیا ہے؟",
   ["پودے کے دوسرے حصوں تک شکر پہنچانا", "پتے کے حصوں تک پانی پہنچانا", "کلوروفل بنانا", "سٹومیٹا کے کھلنے اور بند ہونے کو کنٹرول کرنا"]),
 M(5, "8", 91, "5.3", "Which is a function of the human skeletal system?",
   ["Storing minerals and producing blood cells", "Removing carbon dioxide from the blood",
    "Filtering blood to remove waste products", "Breaking down food for energy"], 0,
   "Bones store calcium and phosphorus, and bone marrow makes blood cells.",
   "انسانی نظامِ ڈھانچہ کا کون سا کام ہے؟",
   ["معدنیات ذخیرہ کرنا اور خون کے خلیے بنانا", "خون سے کاربن ڈائی آکسائیڈ نکالنا", "فاضل مادے نکالنے کے لیے خون کو صاف کرنا",
    "توانائی کے لیے خوراک کو توڑنا"]),
 M(5, "9", 91, "5.2", "Which structures are responsible for the transport of food in the plant body?",
   ["Xylem tissue", "Palisade mesophyll", "Phloem tissue", "Spongy mesophyll"], 2,
   "Phloem carries food (sugar) from leaves to other parts.",
   "پودے کے جسم میں خوراک کی ترسیل کی ذمہ دار ساختیں کون سی ہیں؟", ["زائلم بافت", "پیلیسیڈ میزوفل", "فلوئم بافت", "سپنجی میزوفل"]),
 M(5, "10", 91, "5.2", "In a plant, the primary function of the flower is:",
   ["Transporting water and minerals", "Supporting leaf growth", "Facilitating reproduction through pollination", "Regulating gas exchange"], 2,
   "The flower is the reproductive organ of a flowering plant.",
   "پودے میں پھول کا بنیادی کام کیا ہے؟",
   ["پانی اور معدنیات کی ترسیل", "پتوں کی نشوونما میں مدد", "پولی نیشن کے ذریعے تولید میں مدد", "گیسوں کے تبادلے کو منظم کرنا"]),

 S(5, "1", 92, "5.1", "Enlist the levels of organization from cells to organ systems.",
   "Cell → tissue → organ → organ system (and organ systems make the organism).",
   "خلیوں سے نظامِ اعضا تک تنظیم کی سطحوں کی فہرست بنائیں۔"),
 S(5, "2", 92, "5.3", "What are the major roles of the epithelial tissue present in the stomach?",
   "It lines the stomach, protects it, and its gastric glands secrete mucus (protects the wall), hydrochloric acid (kills "
   "germs, activates pepsin) and pepsinogen (digests proteins).",
   "معدے میں موجود ایپی تھیلیل بافت کے اہم کردار کیا ہیں؟"),
 S(5, "3", 92, "5.3", "How do the smooth muscles contribute to the stomach's function?",
   "Layers of smooth muscle contract and relax to churn and mix food with gastric juice and push it into the small intestine.",
   "ہموار عضلات معدے کے کام میں کیسے حصہ ڈالتے ہیں؟"),
 S(5, "4", 92, "5.2", "What is the function of the palisade mesophyll in the leaf?",
   "The palisade mesophyll cells are column-shaped, lie under the upper epidermis and have many chloroplasts; they are the "
   "main site of photosynthesis.",
   "پتے میں پیلیسیڈ میزوفل کا کیا کام ہے؟"),
 S(5, "5", 92, "5.2", "What is the role of the shoot system in plants?",
   "The shoot system (stem, leaves, flowers, fruits) supports the plant, makes food by photosynthesis, carries water and food, "
   "and carries out reproduction.",
   "پودوں میں شوٹ سسٹم کا کیا کردار ہے؟", board=["shoot-system"]),
 S(5, "6", 92, "5.4", "What is homeostasis, and why is it important for organisms?",
   "Homeostasis is keeping the internal environment (temperature, water, glucose, pH) constant. It is important because cells "
   "and enzymes work properly only within narrow limits.",
   "ہومیو سٹیسس کیا ہے اور یہ جانداروں کے لیے کیوں اہم ہے؟", board=["homeostasis-define", "homeostasis-what"]),
 S(5, "7", 92, "5.4", "How does the human body maintain a stable internal temperature?",
   "When hot, we sweat and skin blood vessels widen to lose heat. When cold, we shiver and skin blood vessels narrow to keep "
   "heat. The brain (hypothalamus) controls this.",
   "انسانی جسم اپنا اندرونی ٹمپریچر کیسے مستحکم رکھتا ہے؟"),
 S(5, "8", 92, "5.2", "Differentiate between the following: (i) Tissue and organ (ii) Root system and shoot system (iii) Epidermal and mesophyll tissue (iv) Palisade and spongy mesophyll.",
   "(i) A tissue is a group of similar cells doing one job; an organ is made of different tissues doing a particular function. "
   "(ii) The root system is underground and absorbs water and anchors; the shoot system is above ground (stem, leaves, flowers). "
   "(iii) Epidermal tissue covers and protects the leaf; mesophyll tissue inside does photosynthesis. (iv) Palisade cells are "
   "column-shaped, tightly packed with many chloroplasts; spongy cells are round, loosely packed with air spaces for gas exchange.",
   "درج ذیل میں فرق کریں: (i) بافت اور عضو (ii) روٹ سسٹم اور شوٹ سسٹم (iii) ایپی ڈرمل اور میزوفل بافت (iv) پیلیسیڈ اور سپنجی میزوفل۔",
   board=["root-shoot-system"], diff="medium"),

 L(5, "1", 92, "5.1", "a", "Explain the levels of organization in a multicellular organism. How does each level contribute to the overall functioning of an organism?",
   "1. Subatomic and atomic level: atoms make up matter. 2. Molecular level: atoms join to form biomolecules (proteins, DNA). "
   "3. Organelle level: molecules form organelles, each with a job. 4. Cellular level: the cell is the basic unit of life. "
   "5. Tissue level: similar cells form tissues (e.g. muscle). 6. Organ level: tissues form organs (heart, leaf). 7. Organ "
   "system level: organs work together (digestive system, shoot system). 8. Organism: all systems together. Each level does "
   "its own job and supports the next, so the organism works as a whole.",
   "کثیر خلوی جاندار میں تنظیم کی سطحیں بیان کریں۔ ہر سطح جاندار کے مجموعی کام میں کیسے حصہ ڈالتی ہے؟", board=["long|levels-of-organization"]),
 L(5, "2", 92, "5.1", "b", "What is a tissue level? Explain plant and animal tissues.",
   "A tissue is a group of similar cells that work together for one function. Plant tissues: meristematic tissue (dividing "
   "cells for growth) and permanent tissues such as epidermal (protection), ground tissue/mesophyll (food making and storage) "
   "and vascular tissues xylem (water) and phloem (food). Animal tissues: epithelial (covering, glands), connective (support "
   "and binding, e.g. bone, blood), muscle (movement) and nervous tissue (messages).",
   "بافتی سطح کیا ہے؟ پودوں اور جانوروں کی بافتیں بیان کریں۔"),
 L(5, "3", 92, "5.3", "a", "Describe the tissue composition of the stomach. How does each tissue contribute to the digestive function of the stomach?",
   "1. Epithelial tissue lines the inside; its gastric glands secrete mucus, hydrochloric acid and pepsinogen for protein "
   "digestion and protection. 2. Inner connective tissue has blood vessels that bring oxygen and nutrients and take away "
   "absorbed materials, and nerves that control secretion. 3. Muscle tissue (layers of smooth muscle) churns and mixes food and "
   "moves it on. 4. Outer connective tissue covers and protects the stomach and joins it to nearby organs.",
   "معدے کی بافتی ساخت بیان کریں۔ ہر بافت معدے کے ہاضمے کے کام میں کیسے حصہ ڈالتی ہے؟"),
 L(5, "4", 92, "5.2", "a", "Describe the tissue composition of the leaf. How does each tissue contribute to the functions of the leaf?",
   "1. Epidermis (upper and lower) with waxy cuticle protects and reduces water loss; the lower epidermis has stomata with guard "
   "cells for gas exchange and transpiration. 2. Palisade mesophyll: tightly packed column cells with many chloroplasts, main "
   "site of photosynthesis. 3. Spongy mesophyll: loose cells with air spaces for gas exchange and some photosynthesis. "
   "4. Vascular tissue in veins: xylem brings water and minerals, phloem carries the food made to other parts.",
   "پتے کی بافتی ساخت بیان کریں۔ ہر بافت پتے کے افعال میں کیسے حصہ ڈالتی ہے؟"),
 L(5, "5", 92, "5.3", "b", "How do the organ systems come together to form the human body?",
   "Each system does a main job: digestive (food), respiratory (gas exchange), circulatory (transport), excretory (removing "
   "wastes), nervous and endocrine (control), skeletal and muscular (support and movement), reproductive. They depend on each "
   "other, e.g. the circulatory system carries oxygen from the lungs and food from the intestine to all cells, while the "
   "nervous system controls them all; together they make one working body.",
   "نظامِ اعضا مل کر انسانی جسم کیسے بناتے ہیں؟"),
 L(5, "6", 92, "5.4R", "b", "Describe the roles of the digestive system and the excretory system in homeostasis.",
   "Digestive system: breaks down food and absorbs nutrients and water so that glucose and other substances in the blood stay "
   "at the right level; the liver stores extra glucose as glycogen. Excretory system: kidneys filter blood, remove urea and "
   "extra salts and control the amount of water in the body; skin and lungs also remove wastes.",
   "ہومیو سٹیسس میں نظامِ انہضام اور نظامِ اخراج کے کردار بیان کریں۔"),
 L(5, "7", 92, "5.2", "b", "Explain the functions of various plant organs.",
   "Root: anchors the plant, absorbs water and minerals, sometimes stores food. Stem: supports leaves and flowers, carries water "
   "and food, may store food. Leaf: photosynthesis, gas exchange and transpiration. Flower: reproduction (pollination and "
   "fertilization). Fruit: protects seeds and helps their dispersal. Seed: grows into a new plant.",
   "پودوں کے مختلف اعضا کے افعال بیان کریں۔"),
 L(5, "8", 92, "5.2", "b", "Describe the structure and function of the plant root system.",
   "The root system is the underground part. It may be a tap root system (one main root with branches, dicots) or a fibrous "
   "root system (many thin roots, monocots). Root tips have a root cap and root hairs that give a large surface. Functions: "
   "anchoring the plant, absorbing water and minerals, conducting them to the stem, storing food (carrot, radish).",
   "پودے کے روٹ سسٹم کی ساخت اور کام بیان کریں۔"),
 L(5, "9", 92, "5.4", "a", "Define homeostasis and explain its importance. Discuss how different organ systems work together to maintain homeostasis.",
   "Homeostasis is the maintenance of a stable internal environment. Importance: enzymes and cells work only at suitable "
   "temperature, pH, water and glucose levels. Organ systems: nervous and endocrine systems detect changes and send messages; "
   "respiratory system keeps oxygen and carbon dioxide balanced; circulatory system carries materials and heat; excretory "
   "system removes wastes and controls water and salts; skin controls temperature by sweating; liver and pancreas control glucose.",
   "ہومیو سٹیسس کی تعریف کریں اور اس کی اہمیت بیان کریں۔ مختلف نظامِ اعضا ہومیو سٹیسس برقرار رکھنے کے لیے کیسے مل کر کام کرتے ہیں؟"),
 L(5, "10", 92, "5.4R", "a", "Describe how the respiratory and circulatory systems work together to maintain homeostasis of oxygen and carbon dioxide levels in the body.",
   "In the lungs oxygen diffuses from the alveoli into the blood and carbon dioxide from the blood into the alveoli. The heart "
   "pumps oxygen-rich blood to all tissues, where oxygen enters the cells and carbon dioxide enters the blood, which returns "
   "to the lungs. When carbon dioxide rises (e.g. exercise) the brain increases the rate of breathing and heartbeat.",
   "بیان کریں کہ نظامِ تنفس اور نظامِ دورانِ خون جسم میں آکسیجن اور کاربن ڈائی آکسائیڈ کی سطح کے ہومیو سٹیسس کے لیے کیسے مل کر کام کرتے ہیں۔"),

 I(5, "1", 92, "5.3", "How does the structure of epithelial tissue relate to its function in different parts of the body?",
   "Thin flat (squamous) cells in alveoli and capillaries allow fast diffusion; column cells with glands in the stomach and "
   "intestine secrete and absorb; many layers in the skin protect; ciliated cells in the trachea move mucus.",
   "اپی تھیلیل بافت کی ساخت جسم کے مختلف حصوں میں اس کے کام سے کیسے تعلق رکھتی ہے؟"),
 I(5, "2", 92, "5.4", "Evaluate the importance of organ systems working in harmony and predict the consequences of a failure in one system on the others.",
   "Systems depend on each other. If the kidneys fail, wastes and water build up and damage the heart and nerves; if the heart "
   "fails, no organ gets oxygen; if the lungs fail, blood carries too little oxygen and too much carbon dioxide. So harmony "
   "keeps the body alive.",
   "نظامِ اعضا کے ہم آہنگی سے کام کرنے کی اہمیت کا جائزہ لیں اور ایک نظام کی ناکامی کے دوسروں پر اثرات کی پیشگوئی کریں۔"),

 # ---- Chapter 6: Biomolecules (exercise p. 106-108)
 M(6, "1", 106, "6.2", "The primary function of carbohydrates is to:",
   ["Provide energy", "Act as enzymes", "Regulate processes", "Make membranes"], 0,
   "Carbohydrates such as glucose are the main source of energy.",
   "کاربوہائیڈریٹس کا بنیادی کام کیا ہے؟", ["توانائی فراہم کرنا", "انزائمز کے طور پر کام کرنا", "عوامل کو منظم کرنا", "ممبرینز بنانا"]),
 M(6, "2", 106, "6.2", "How will you differentiate between monosaccharides and polysaccharides?",
   ["Monosaccharides are single sugars", "Polysaccharides are sweet in taste", "Monosaccharides are present in the plant cell wall",
    "Polysaccharides dissolve easily"], 0,
   "Monosaccharides are single sugar units; polysaccharides are long chains, not sweet and mostly insoluble.",
   "آپ مونو سیکرائیڈز اور پولی سیکرائیڈز میں کیسے فرق کریں گے؟",
   ["مونو سیکرائیڈز واحد شکر ہیں", "پولی سیکرائیڈز ذائقے میں میٹھے ہوتے ہیں", "مونو سیکرائیڈز پودے کی سیل وال میں ہوتے ہیں", "پولی سیکرائیڈز آسانی سے حل ہو جاتے ہیں"]),
 M(6, "3", 106, "6.2", "What is true about cellulose?",
   ["It is sweet in taste", "It is digestible by the human digestive system", "It provides structural support in plants", "It is soluble in water"], 2,
   "Cellulose forms the plant cell wall; humans cannot digest it.",
   "سیلولوز کے بارے میں کیا درست ہے؟",
   ["یہ ذائقے میں میٹھا ہے", "یہ انسانی نظامِ انہضام میں ہضم ہو جاتا ہے", "یہ پودوں کو ساختی سہارا دیتا ہے", "یہ پانی میں حل پذیر ہے"]),
 M(6, "4", 107, "6.3", "Which protein is involved in oxygen transport?",
   ["Insulin", "Haemoglobin", "Collagen", "Keratin"], 1,
   "Haemoglobin in red blood cells carries oxygen.",
   "کون سی پروٹین آکسیجن کی ترسیل میں حصہ لیتی ہے؟", ["انسولین", "ہیموگلوبن", "کولیجن", "کیراٹن"], board=["oxygen-protein"]),
 M(6, "5", 107, "6.3", "Which component of an amino acid determines its unique properties?",
   ["Amino group", "Carboxyl group", "R group (side group)", "Hydrogen group"], 2,
   "All amino acids share the amino and carboxyl groups; the R group differs.",
   "امینو ایسڈ کا کون سا جزو اس کی منفرد خصوصیات طے کرتا ہے؟", ["امینو گروپ", "کاربوکسل گروپ", "⟨R⟩ گروپ (سائیڈ گروپ)", "ہائیڈروجن گروپ"]),
 M(6, "6", 107, "6.3", "Which proteins are involved in defence against pathogens?",
   ["Antibodies", "Myosin", "Fibrinogen", "Haemoglobin"], 0,
   "Antibodies recognize and destroy germs.",
   "کون سی پروٹینز جراثیم کے خلاف دفاع میں حصہ لیتی ہیں؟", ["اینٹی باڈیز", "مایوسن", "فائبرینوجن", "ہیموگلوبن"], board=["antibodies-proteins"]),
 M(6, "7", 107, "6.4", "What are the units of most lipids?",
   ["Amino acids", "Fatty acids and glycerol", "Nucleotides", "Simple sugars"], 1,
   "Fats and oils are made of glycerol and fatty acids.",
   "زیادہ تر لپڈز کی اکائیاں کیا ہیں؟", ["امینو ایسڈز", "فیٹی ایسڈز اور گلیسرول", "نیوکلیوٹائیڈز", "سادہ شکر"], board=["lipid-units"]),
 M(6, "8", 107, "6.4", "How do unsaturated fatty acids differ from saturated fatty acids?",
   ["They have more hydrogen atoms", "They contain double bonds in their hydrocarbon chains", "They are solid at room temperature",
    "They are found only in animal fats"], 1,
   "Unsaturated fatty acids have one or more C=C double bonds.",
   "غیر سیر شدہ فیٹی ایسڈز سیر شدہ فیٹی ایسڈز سے کیسے مختلف ہیں؟",
   ["ان میں زیادہ ہائیڈروجن ایٹم ہوتے ہیں", "ان کی ہائیڈروکاربن زنجیروں میں ڈبل بانڈز ہوتے ہیں", "یہ کمرے کے ٹمپریچر پر ٹھوس ہوتے ہیں",
    "یہ صرف جانوروں کی چربی میں ملتے ہیں"]),
 M(6, "9", 107, "6.3", "Which is NOT a function of proteins?",
   ["Transport oxygen in the blood", "Carry genetic information", "Help in digesting food", "Fight against pathogens"], 1,
   "Genetic information is carried by nucleic acids (DNA), not proteins.",
   "ان میں سے کون سا پروٹینز کا کام نہیں ہے؟",
   ["خون میں آکسیجن کی ترسیل", "جینیاتی معلومات لے جانا", "خوراک ہضم کرنے میں مدد", "جراثیم کے خلاف لڑنا"], diff="medium"),
 M(6, "10", 108, "6.5", "Which components make up a nucleotide?",
   ["Sugar, phosphate, nitrogenous base", "Amino acid, sugar, base", "Fatty acid, phosphate, base", "Protein, sugar, base"], 0,
   "A nucleotide = a pentose sugar + a phosphate group + a nitrogenous base.",
   "نیوکلیوٹائیڈ کن اجزا سے مل کر بنتا ہے؟",
   ["شکر، فاسفیٹ، نائٹروجنی بیس", "امینو ایسڈ، شکر، بیس", "فیٹی ایسڈ، فاسفیٹ، بیس", "پروٹین، شکر، بیس"], board=["short|nucleotide-parts"]),
 M(6, "11", 108, "6.5", "Which nitrogenous base is found in RNA but not in DNA?",
   ["Adenine", "Thymine", "Uracil", "Guanine"], 2,
   "RNA has uracil in place of thymine.",
   "کون سی نائٹروجنی بیس آر این اے میں ہوتی ہے لیکن ڈی این اے میں نہیں؟", ["ایڈینین", "تھائمین", "یوراسل", "گوانین"],
   board=["mcq|nucleic-acids", "rna-base"]),

 S(6, "1", 108, "6.2", "What are the main functions of carbohydrates in the body?",
   "They are the main source of energy (glucose), store energy (glycogen in animals, starch in plants), form structures "
   "(cellulose cell wall), and are parts of other molecules such as DNA, RNA and ATP (ribose, deoxyribose).",
   "جسم میں کاربوہائیڈریٹس کے اہم افعال کیا ہیں؟", board=["long|carbohydrate-functions"]),
 S(6, "2", 108, "6.2", "How do the three groups of carbohydrates differ in taste?",
   "Monosaccharides and disaccharides (sugars) are sweet, monosaccharides being sweetest, e.g. fructose; polysaccharides "
   "such as starch and cellulose are not sweet (tasteless).",
   "کاربوہائیڈریٹس کے تینوں گروہ ذائقے میں کیسے مختلف ہیں؟"),
 S(6, "3", 108, "6.2", "Name two common monosaccharides and two disaccharides.",
   "Monosaccharides: glucose and fructose (also galactose). Disaccharides: sucrose and maltose (also lactose).",
   "دو عام مونو سیکرائیڈز اور دو ڈائی سیکرائیڈز کے نام لکھیں۔"),
 S(6, "4", 108, "6.2", "Which monosaccharides make a sucrose molecule?",
   "Glucose and fructose. One glucose and one fructose join by a glycosidic bond (with the loss of water) to form sucrose.",
   "کون سے مونو سیکرائیڈز مل کر سکروز کا مالیکیول بناتے ہیں؟"),
 S(6, "5", 108, "6.2", "Give an example of a storage polysaccharide in plants.",
   "Starch (stored in potatoes, wheat, rice).", "پودوں میں ذخیرہ کرنے والے پولی سیکرائیڈ کی ایک مثال دیں۔"),
 S(6, "6", 108, "6.3", "Define amino acid and draw its structure.",
   "An amino acid is the building unit of proteins. It has a central carbon joined to an amino group (-NH₂), a carboxyl group "
   "(-COOH), a hydrogen atom and an R group: H₂N-CH(R)-COOH.",
   "امینو ایسڈ کی تعریف کریں اور اس کی ساخت بنائیں۔", board=["amino-acid-draw", "amino-acid-define", "amino-general-structure"]),
 S(6, "7", 108, "6.4", "What are the basic components of lipids? Draw their structures.",
   "Glycerol and fatty acids. Glycerol: CH₂OH-CHOH-CH₂OH (an alcohol with three carbons). Fatty acid: a hydrocarbon chain with a "
   "carboxyl group, R-COOH, e.g. CH₃(CH₂)₁₄COOH. Three fatty acids join glycerol to form a triglyceride.",
   "لپڈز کے بنیادی اجزا کیا ہیں؟ ان کی ساختیں بنائیں۔", board=["lipids-structure"]),
 S(6, "8", 108, "6.5", "What are the types of RNA? Write their functions.",
   "mRNA (messenger RNA) carries the genetic code from DNA to ribosomes; tRNA (transfer RNA) brings amino acids to the "
   "ribosomes; rRNA (ribosomal RNA) forms ribosomes with proteins.",
   "آر این اے کی اقسام کیا ہیں؟ ان کے افعال لکھیں۔", board=["long|rna-types", "long|nucleic-acids"]),
 S(6, "9", 108, "6.5", "Briefly describe the function of DNA.",
   "DNA is the hereditary material. It stores genetic information in genes, passes it to the next generation by copying "
   "itself, and controls the making of proteins (through RNA) and so all activities of the cell.",
   "ڈی این اے کے کام کو مختصراً بیان کریں۔"),

 L(6, "1", 108, "6.2", "a", "Write a comprehensive note on the structures and roles of the three classes of carbohydrates.",
   "Carbohydrates are made of C, H and O, (CH₂O)n. 1. Monosaccharides: single sugar units, sweet and soluble, e.g. glucose, "
   "fructose (6C), ribose (5C); glucose is the main energy source. 2. Disaccharides: two monosaccharides joined by a glycosidic "
   "bond, sweet and soluble, e.g. sucrose (glucose + fructose, cane sugar), maltose (glucose + glucose), lactose (milk sugar); "
   "they are carried and digested to give energy. 3. Polysaccharides: long chains of many glucose units, not sweet, mostly "
   "insoluble: starch (food store in plants), glycogen (store in liver and muscles), cellulose (plant cell wall), chitin (fungal "
   "wall and insect skeleton).",
   "کاربوہائیڈریٹس کی تین اقسام کی ساخت اور کردار پر جامع نوٹ لکھیں۔"),
 L(6, "2", 108, "6.3", "b", "Discuss the functions of proteins.",
   "1. Structural: keratin (hair, nails), collagen (bones, skin). 2. Enzymes speed up reactions (amylase, pepsin). 3. Transport: "
   "haemoglobin carries oxygen. 4. Hormones: insulin controls blood glucose. 5. Defence: antibodies fight germs. 6. Movement: "
   "actin and myosin in muscles. 7. Blood clotting: fibrinogen. 8. Energy source when needed.",
   "پروٹینز کے افعال پر بحث کریں۔", board=["long|protein-functions", "long|proteins"]),
 L(6, "3", 108, "6.4", "b", "What are fatty acids? Explain their types.",
   "Fatty acids are long hydrocarbon chains with a carboxyl group (R-COOH); they join with glycerol to form fats and oils. "
   "Saturated fatty acids have only single C-C bonds, are solid at room temperature and are found mostly in animal fats "
   "(butter, ghee); too much raises the risk of heart disease. Unsaturated fatty acids have one or more C=C double bonds, are "
   "liquid at room temperature and are found in plant oils (sunflower, olive) and fish oils.",
   "فیٹی ایسڈز کیا ہیں؟ ان کی اقسام بیان کریں۔"),
 L(6, "4", 108, "6.4", "a", "Describe the basic structure of fats and oils. Explain how lipids play a role in energy storage.",
   "Fats and oils are triglycerides: one glycerol molecule joined to three fatty acids by ester bonds, with the loss of three "
   "water molecules. Fats (saturated fatty acids) are solid; oils (unsaturated) are liquid. Energy storage: one gram of fat "
   "gives about twice the energy of a gram of carbohydrate (about 38 kJ against 17 kJ); fat is stored in adipose tissue under "
   "the skin and around organs and in seeds; it is insoluble, so it stores much energy in little space, and also insulates the body.",
   "چربی اور تیل کی بنیادی ساخت بیان کریں۔ وضاحت کریں کہ لپڈز توانائی کے ذخیرے میں کیسے کردار ادا کرتے ہیں۔"),
 L(6, "5", 108, "6.5", "a", "Explain the double helix structure of DNA, and discuss the base pairing in this structure.",
   "Watson and Crick (1953) proposed that DNA has two long strands of nucleotides twisted around each other like a spiral "
   "ladder (double helix). Each nucleotide has deoxyribose sugar, a phosphate and a base (A, T, G or C). Sugar and phosphate "
   "form the sides of the ladder; bases form the steps. The two strands are joined by hydrogen bonds between bases: adenine "
   "always pairs with thymine (two bonds) and guanine with cytosine (three bonds). This complementary pairing lets DNA copy "
   "itself exactly.",
   "ڈی این اے کی ڈبل ہیلکس ساخت بیان کریں اور اس میں بیس پیئرنگ پر بحث کریں۔"),
 L(6, "6", 108, "6.6", "a", "Explain how the information in DNA is converted to RNA and then to proteins.",
   "This is the central dogma: DNA → RNA → protein. Transcription: in the nucleus a gene of DNA is copied into mRNA using the "
   "base-pairing rule (U in place of T). The mRNA goes out to the ribosome. Translation: the ribosome reads the mRNA three bases "
   "(a codon) at a time; tRNA molecules bring the matching amino acids, which are joined by peptide bonds in the order of the "
   "codons to make a protein.",
   "وضاحت کریں کہ ڈی این اے میں موجود معلومات پہلے آر این اے اور پھر پروٹینز میں کیسے تبدیل ہوتی ہیں۔"),

 I(6, "1", 108, "6.1", "Evaluate the importance of water in the functioning of biomolecules.",
   "Water is the medium in which biomolecules dissolve and react; it takes part in hydrolysis and condensation, gives shape to "
   "proteins and DNA, carries substances and keeps temperature stable.",
   "حیاتیاتی مالیکیولز کے کام میں پانی کی اہمیت کا جائزہ لیں۔"),
 I(6, "2", 108, "6.1", "Find the amount/percentage of carbohydrates, proteins, fats and water in the following food products and compare them with each other: Roti (40 g), Burger, Cucumber, Egg, Rice (100 g), Potato fries (100 g), Carrot.",
   "Answers depend on the food labels used. Roughly: roti and rice are rich in carbohydrates; egg is rich in protein and fat; "
   "fries and burger are high in fat and carbohydrate; cucumber and carrot are mostly water (above 85 to 95%) with little "
   "carbohydrate.",
   "درج ذیل غذاؤں میں کاربوہائیڈریٹس، پروٹینز، چربی اور پانی کی مقدار/فیصد معلوم کریں اور ان کا موازنہ کریں: روٹی (40 گرام)، برگر، کھیرا، انڈا، چاول (100 گرام)، آلو کے فرائز (100 گرام)، گاجر۔"),
]

globals().update(split(ITEMS))
