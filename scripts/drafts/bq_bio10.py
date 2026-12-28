# -*- coding: utf-8 -*-
"""Balochistan (BTBB) Biology 10 — bilingual (English + Urdu). Written by PaperBank in our own words from the
BTBB Biology 10 book (National Curriculum 2006 edition, the edition prescribed for Class 10 in Balochistan;
chapters 10-18). Answers English only.
MCQ: (sec, diff, q_en, q_ur, [en x4], [ur x4], why). TERM: "define the term" (2 marks, kind "term").
SHORT: 3-mark short questions (kind "short"). LONG: 5-mark detailed questions. (sec, diff, q_en, q_ur, ans)."""

U = {}

# ───────── Chapter 10: Gaseous Exchange ─────────
U[10] = dict(MCQ=[
 ("10.2", "easy", "The exchange of gases in the lungs takes place in the:", "پھیپھڑوں میں گیسوں کا تبادلہ کہاں ہوتا ہے؟",
  ["Alveoli", "Bronchi", "Bronchioles", "Trachea"], ["ایلویولائی (ہوائی تھیلیاں)", "برونکائی", "برونکیولز", "ٹریکیا"], "Alveoli have thin walls and many capillaries for diffusion."),
 ("10.1", "medium", "In plants, gases are exchanged mainly through the:", "پودوں میں گیسوں کا تبادلہ زیادہ تر کس کے ذریعے ہوتا ہے؟",
  ["Stomata", "Xylem", "Root hairs", "Phloem"], ["مساموں (اسٹومیٹا)", "زائلم", "جڑ کے بالوں", "فلوئم"], "Stomata in leaves let gases in and out."),
 ("10.3", "medium", "During inspiration, the diaphragm:", "سانس اندر لیتے وقت ڈایافرام:",
  ["Contracts and becomes flat", "Relaxes and becomes dome-shaped", "Does not move", "Moves upward"], ["سکڑ کر چپٹا ہو جاتا ہے", "ڈھیلا ہو کر گنبد نما ہو جاتا ہے", "حرکت نہیں کرتا", "اوپر کی طرف جاتا ہے"], "Contraction flattens the diaphragm and enlarges the chest cavity."),
 ("10.4", "medium", "Emphysema mainly damages the:", "ایمفیسیما زیادہ تر کس کو نقصان پہنچاتا ہے؟",
  ["Walls of the alveoli", "Trachea", "Diaphragm", "Nasal cavity"], ["ہوائی تھیلیوں کی دیواریں", "ٹریکیا", "ڈایافرام", "ناک کی گہا"], "In emphysema alveolar walls break down and the surface for exchange falls."),
], TERM=[
 ("10.2", "easy", "Alveoli", "ایلویولائی (ہوائی تھیلیاں)", "Alveoli are tiny thin-walled air sacs at the ends of the bronchioles in the lungs, where oxygen and carbon dioxide are exchanged with the blood."),
 ("10.4", "medium", "Emphysema", "ایمفیسیما", "Emphysema is a lung disease in which the walls of the alveoli break down, so the surface for gas exchange becomes smaller and breathing becomes difficult."),
], SHORT=[
 ("10.3", "medium", "Differentiate between breathing and cellular respiration.", "سانس لینے اور خلوی تنفس میں فرق بیان کیجیے۔",
  "Breathing is the physical process of taking air into the lungs and giving it out (inspiration and expiration). Cellular respiration is the chemical breakdown of food (glucose) inside cells with the release of energy; it takes place in the mitochondria."),
 ("10.1", "medium", "How does gaseous exchange take place in plants?", "پودوں میں گیسوں کا تبادلہ کیسے ہوتا ہے؟",
  "Plants exchange gases by diffusion through the stomata of leaves, the lenticels of stems and the surface of roots. In light they take in carbon dioxide and give out oxygen (photosynthesis); in respiration they take in oxygen and give out carbon dioxide."),
 ("10.4", "easy", "Write the causes of lung cancer.", "پھیپھڑوں کے کینسر کی وجوہات لکھیے۔",
  "The main cause is smoking; other causes are breathing in polluted air, dust, asbestos and harmful chemicals over a long time."),
], LONG=[
 ("10.4", "medium", "Define emphysema. Describe its causes and the measures to prevent it.", "ایمفیسیما کی تعریف کیجیے۔ اس کی وجوہات اور بچاؤ کی تدابیر بیان کیجیے۔",
  "Emphysema is a disease in which the walls of the alveoli are destroyed, reducing the surface for gas exchange, so the patient feels short of breath. Causes: smoking (the main cause), polluted air, dust and chemical fumes, and repeated lung infections. Prevention: do not smoke and avoid others' smoke, avoid dusty and polluted places or wear masks, keep homes well ventilated and get early treatment for chest infections."),
 ("10.3", "medium", "Describe the mechanism of breathing in man (inspiration and expiration).", "انسان میں سانس لینے کے طریقۂ کار (سانس اندر اور باہر) کی وضاحت کیجیے۔",
  "Inspiration: the diaphragm contracts and becomes flat, and the external intercostal muscles contract, raising the ribs upward and outward. The chest cavity becomes larger, the pressure in the lungs falls and air rushes in. Expiration: the diaphragm relaxes and becomes dome-shaped, the rib muscles relax and the ribs move down and in. The chest cavity becomes smaller, the pressure rises and air is pushed out."),
])

# ───────── Chapter 11: Homeostasis ─────────
U[11] = dict(MCQ=[
 ("11.3", "easy", "The structural and functional unit of the kidney is the:", "گردے کی ساختی اور عملی اکائی ہے:",
  ["Nephron", "Neuron", "Alveolus", "Glomerulus"], ["نیفران", "نیوران", "ایلویولس", "گلومیرولس"], "Each kidney has about a million nephrons."),
 ("11.1", "medium", "Plants that grow in dry places with little water are called:", "وہ پودے جو کم پانی والی خشک جگہوں پر اُگتے ہیں، کہلاتے ہیں:",
  ["Xerophytes", "Hydrophytes", "Mesophytes", "Halophytes"], ["زیروفائٹس", "ہائیڈروفائٹس", "میزوفائٹس", "ہیلوفائٹس"], "Xerophytes are adapted to save water."),
 ("11.1", "medium", "Plants that live completely or partly submerged in fresh water are:", "وہ پودے جو مکمل یا جزوی طور پر میٹھے پانی میں ڈوبے رہتے ہیں:",
  ["Hydrophytes", "Xerophytes", "Mesophytes", "Halophytes"], ["ہائیڈروفائٹس", "زیروفائٹس", "میزوفائٹس", "ہیلوفائٹس"], "Hydro = water: hydrophytes are water plants."),
 ("11.5", "easy", "The organ that helps keep body temperature constant by sweating is the:", "وہ عضو جو پسینے کے ذریعے جسم کا درجۂ حرارت مستقل رکھنے میں مدد دیتا ہے:",
  ["Skin", "Liver", "Kidney", "Lungs"], ["جلد", "جگر", "گردہ", "پھیپھڑے"], "Evaporation of sweat from the skin cools the body."),
], TERM=[
 ("11.0", "easy", "Homeostasis", "ہومیوسٹیسس", "Homeostasis is the keeping of a constant internal environment in the body, such as temperature, water and salt levels, despite changes outside."),
 ("11.3", "medium", "Nephron", "نیفران", "A nephron is the structural and functional unit of the kidney that filters blood and forms urine."),
], SHORT=[
 ("11.1", "medium", "Differentiate between xerophytes and mesophytes.", "زیروفائٹس اور میزوفائٹس میں فرق بیان کیجیے۔",
  "Xerophytes live in dry places with very little water and have adaptations to save water (thick cuticle, fewer stomata, deep roots), e.g. cactus. Mesophytes live where water is moderately available and have no special adaptations, e.g. most crop plants."),
 ("11.4", "easy", "What are kidney stones? How can they be removed?", "گردے کی پتھری کیا ہے؟ اسے کیسے نکالا جاتا ہے؟",
  "Kidney stones are hard deposits of salts such as calcium oxalate that form in the kidney. Small stones pass out with plenty of water; larger ones are broken by lithotripsy (shock waves) or removed by surgery."),
 ("11.5", "medium", "How does the skin help in regulating body temperature?", "جلد جسم کے درجۂ حرارت کو کیسے کنٹرول کرتی ہے؟",
  "When the body is hot, sweat glands produce sweat whose evaporation cools the body, and skin blood vessels widen to lose heat. When it is cold, sweating stops, the vessels narrow and hairs stand up to trap air."),
], LONG=[
 ("11.3", "hard", "Describe the structure of a nephron and how urine is formed.", "نیفران کی ساخت اور پیشاب بننے کا عمل بیان کیجیے۔",
  "A nephron has a cup-like Bowman's capsule enclosing a ball of capillaries (glomerulus), followed by the proximal tubule, the loop of Henle, the distal tubule and a collecting duct. Urine forms in three steps: (1) filtration: blood pressure forces water, salts, glucose, urea and other small molecules from the glomerulus into Bowman's capsule; (2) reabsorption: useful substances such as glucose, most water and salts are taken back into the blood from the tubules; (3) tubular secretion: some extra substances are added to the filtrate. The remaining fluid is urine, which passes to the collecting duct, ureter and bladder."),
 ("11.1", "medium", "How do hydrophytes and xerophytes keep their water balance?", "ہائیڈروفائٹس اور زیروفائٹس اپنے پانی کا توازن کیسے برقرار رکھتے ہیں؟",
  "Hydrophytes have plenty of water; they have broad leaves with many stomata on the upper surface, a thin or no cuticle and air spaces for floating, and they get rid of extra water by transpiration and guttation. Xerophytes live with little water; they have thick waxy cuticles, few and sunken stomata, small or needle-like leaves, water-storing tissues and deep or wide roots, which reduce water loss and increase intake."),
])

# ───────── Chapter 12: Coordination and Control ─────────
U[12] = dict(MCQ=[
 ("12.2", "easy", "The structural unit of the nervous system is the:", "اعصابی نظام کی ساختی اکائی ہے:",
  ["Neuron", "Nephron", "Glomerulus", "Schwann cell"], ["نیوران", "نیفران", "گلومیرولس", "شوان خلیہ"], "Neurons are nerve cells."),
 ("12.3", "medium", "The middle ear bone attached to the eardrum (tympanum) is the:", "درمیانی کان کی وہ ہڈی جو کان کے پردے سے جڑی ہوتی ہے:",
  ["Malleus", "Incus", "Stapes", "Cochlea"], ["میلیس (ہتھوڑی)", "انکس (نہائی)", "اسٹیپیز (رکاب)", "کوکلیا"], "Malleus touches the tympanum, then incus, then stapes."),
 ("12.4", "medium", "Insulin is secreted by the:", "انسولین کون خارج کرتا ہے؟",
  ["Pancreas", "Thyroid gland", "Adrenal gland", "Pituitary gland"], ["لبلبہ", "تھائیرائیڈ غدود", "ایڈرینل غدود", "پچوٹری غدود"], "Islets of Langerhans in the pancreas make insulin."),
 ("12.4", "medium", "The 'master gland' of the body is the:", "جسم کا 'ماسٹر غدود' کہلاتا ہے:",
  ["Pituitary gland", "Thyroid gland", "Adrenal gland", "Pancreas"], ["پچوٹری غدود", "تھائیرائیڈ غدود", "ایڈرینل غدود", "لبلبہ"], "The pituitary controls many other glands."),
 ("12.1", "easy", "The part of the brain that controls balance of the body is the:", "دماغ کا وہ حصہ جو جسم کا توازن قائم رکھتا ہے:",
  ["Cerebellum", "Cerebrum", "Medulla", "Thalamus"], ["سیریبیلم (چھوٹا دماغ)", "سیریبرم", "میڈولا", "تھیلیمس"], "The cerebellum coordinates movement and balance."),
], TERM=[
 ("12.2", "easy", "Neuron", "نیوران", "A neuron (nerve cell) is the structural and functional unit of the nervous system that carries nerve impulses."),
 ("12.1", "medium", "Reflex action", "اضطراری عمل", "A reflex action is a quick, automatic response to a stimulus that takes place without thinking, e.g. pulling the hand away from a hot object."),
 ("12.4", "medium", "Glucagon", "گلوکاگون", "Glucagon is a hormone made by the pancreas that raises the blood glucose level by changing glycogen into glucose in the liver."),
], SHORT=[
 ("12.3", "medium", "Write the balancing role of the ear.", "کان کا توازن قائم رکھنے میں کردار لکھیے۔",
  "The inner ear has semicircular canals and a vestibule filled with fluid. When the head moves, the fluid moves and stimulates sensory hairs; nerve impulses go to the cerebellum, which helps keep the body balanced."),
 ("12.4", "medium", "What is diabetes mellitus? Give its cause.", "ذیابیطس کیا ہے؟ اس کی وجہ لکھیے۔",
  "Diabetes mellitus is a disease in which the blood glucose level stays high. It is caused when the pancreas makes too little insulin or the body cells do not respond to insulin."),
 ("12.1", "easy", "Name the three parts of the human brain and give one function of each.", "انسانی دماغ کے تین حصوں کے نام لکھیے اور ہر ایک کا ایک کام بتائیے۔",
  "Forebrain (cerebrum): thinking, memory and voluntary actions. Midbrain: reflexes of sight and hearing. Hindbrain: the cerebellum keeps balance and the medulla controls breathing and heartbeat."),
], LONG=[
 ("12.2", "medium", "Describe the structure of a typical neuron with a labelled diagram.", "نامزد خاکے کے ساتھ ایک عام نیوران کی ساخت بیان کیجیے۔",
  "A neuron has three parts: (1) cell body (cyton) with a nucleus and cytoplasm containing Nissl's granules; (2) dendrites, short branched fibres that carry impulses towards the cell body; (3) axon, a single long fibre that carries impulses away from the cell body; it is covered by a myelin sheath made by Schwann cells, with gaps called nodes of Ranvier, and ends in branched terminals that form synapses with other cells. (Labelled diagram: dendrites, cell body, nucleus, axon, myelin sheath, node of Ranvier, axon terminals.)"),
 ("12.3", "hard", "Describe the structure of the human eye and how an image is formed.", "انسانی آنکھ کی ساخت اور عکس بننے کے عمل کو بیان کیجیے۔",
  "The eye has three layers: sclera (outer white layer, with the transparent cornea in front), choroid (middle layer with blood vessels, the coloured iris and its opening the pupil) and retina (inner layer with light-sensitive rods and cones). Behind the pupil is the lens held by ciliary muscles. Light enters through the cornea and pupil; the cornea and lens focus it on the retina, forming a real, inverted image. Rods and cones change light into impulses that the optic nerve carries to the brain, which sees the image upright."),
])

# ───────── Chapter 13: Support and Movement ─────────
U[13] = dict(MCQ=[
 ("13.1", "easy", "The soft, elastic skeletal tissue is called:", "نرم اور لچکدار ڈھانچے کا بافت کہلاتا ہے:",
  ["Cartilage", "Bone", "Muscle", "Ligament"], ["کرکری ہڈی (کارٹلیج)", "ہڈی", "عضلہ", "لگامنٹ"], "Cartilage is flexible connective tissue."),
 ("13.4", "medium", "Osteoporosis is most common in:", "اوسٹیوپوروسس سب سے زیادہ کن میں ہوتا ہے؟",
  ["Elderly women", "Children", "Young men", "Newborns"], ["عمر رسیدہ خواتین", "بچوں", "نوجوان مردوں", "نومولود"], "After menopause bone loss is fastest in women."),
 ("13.2", "medium", "The knee joint is an example of a:", "گھٹنے کا جوڑ مثال ہے:",
  ["Hinge joint", "Ball and socket joint", "Fixed joint", "Gliding joint"], ["قبضہ نما جوڑ", "گیند اور پیالہ جوڑ", "غیر متحرک جوڑ", "سرکنے والا جوڑ"], "The knee bends in one plane like a door hinge."),
 ("13.2", "easy", "Bones are joined to other bones by:", "ہڈیاں دوسری ہڈیوں سے کس کے ذریعے جڑتی ہیں؟",
  ["Ligaments", "Tendons", "Cartilage only", "Muscles"], ["لگامنٹس", "ٹینڈنز", "صرف کارٹلیج", "عضلات"], "Ligaments join bone to bone; tendons join muscle to bone."),
], TERM=[
 ("13.2", "easy", "Ligament", "لگامنٹ", "A ligament is a tough band of connective tissue that joins one bone to another at a joint."),
 ("13.3", "medium", "Antagonistic muscles", "مخالف عضلات", "Antagonistic muscles are pairs of muscles that work against each other; when one contracts the other relaxes, e.g. biceps and triceps."),
], SHORT=[
 ("13.3", "medium", "Differentiate between extensor and flexor muscles.", "ایکسٹینسر اور فلیکسر عضلات میں فرق بیان کیجیے۔",
  "A flexor muscle bends a joint when it contracts, e.g. the biceps bends the elbow. An extensor muscle straightens a joint when it contracts, e.g. the triceps straightens the elbow."),
 ("13.4", "easy", "What is arthritis? Name its two types.", "جوڑوں کا درد (آرتھرائٹس) کیا ہے؟ اس کی دو اقسام کے نام لکھیے۔",
  "Arthritis is inflammation of joints, causing pain, swelling and stiffness. Its types include osteoarthritis and rheumatoid arthritis."),
 ("13.1", "medium", "Differentiate between bone and cartilage.", "ہڈی اور کارٹلیج میں فرق بیان کیجیے۔",
  "Bone is hard and rigid because its matrix contains calcium salts; it has blood vessels. Cartilage is soft and flexible, its matrix has no calcium salts, and it has no blood vessels."),
], LONG=[
 ("13.1", "medium", "Describe the axial skeleton of man.", "انسان کے محوری ڈھانچے کی وضاحت کیجیے۔",
  "The axial skeleton forms the central axis of the body and has 80 bones: (1) skull: cranium bones that protect the brain and facial bones including the jaws; (2) vertebral column: 33 vertebrae (cervical, thoracic, lumbar, sacral and coccygeal), which supports the body and protects the spinal cord; (3) rib cage: 12 pairs of ribs joined to the thoracic vertebrae and most of them to the sternum in front; it protects the heart and lungs and helps in breathing."),
 ("13.2", "medium", "What is a joint? Describe the types of joints with examples.", "جوڑ کیا ہے؟ جوڑوں کی اقسام مثالوں کے ساتھ بیان کیجیے۔",
  "A joint is a place where two or more bones meet. Fixed (immovable) joints allow no movement, e.g. joints between skull bones. Slightly movable joints allow a little movement, e.g. between vertebrae. Freely movable (synovial) joints have a fluid-filled cavity: hinge joints move in one plane (elbow, knee); ball-and-socket joints move in all directions (shoulder, hip); gliding joints let bones slide (wrist); pivot joints allow rotation (between the first two neck vertebrae)."),
])

# ───────── Chapter 14: Reproduction ─────────
U[14] = dict(MCQ=[
 ("14.3", "medium", "Which part belongs to the male reproductive system?", "کون سا حصہ مردانہ تولیدی نظام کا ہے؟",
  ["Prostate gland", "Ovary", "Cervix", "Oviduct"], ["پروسٹیٹ غدود", "اووری (بیضہ دانی)", "سروکس", "اووی ڈکٹ"], "The prostate adds fluid to semen."),
 ("14.1", "medium", "Reproduction by a bulb, corm or rhizome is an example of:", "بلب، کورم یا رائزوم سے تولید مثال ہے:",
  ["Vegetative propagation", "Pollination", "Seed formation", "Spore formation"], ["نباتاتی افزائش", "زیرگی (پولینیشن)", "بیج بننا", "تخمک (اسپور) بننا"], "New plants grow from stems or roots, without seeds."),
 ("14.2", "easy", "The transfer of pollen from anther to stigma is called:", "پولن کا اینتھر سے اسٹگما تک منتقل ہونا کہلاتا ہے:",
  ["Pollination", "Fertilization", "Germination", "Budding"], ["زیرگی (پولینیشن)", "باروری", "اُگاؤ (جرمینیشن)", "کلیوں سے تولید (بڈنگ)"], "Pollination comes before fertilization."),
 ("14.1", "easy", "Yeast reproduces asexually by:", "خمیر (یِیسٹ) غیر جنسی طور پر کس طریقے سے تولید کرتا ہے؟",
  ["Budding", "Binary fission only", "Pollination", "Seeds"], ["کلیوں سے تولید (بڈنگ)", "صرف دو حصوں میں تقسیم", "زیرگی (پولینیشن)", "بیج"], "A small bud grows out and separates."),
], TERM=[
 ("14.2", "easy", "Pollination", "زیرگی (پولینیشن)", "Pollination is the transfer of pollen grains from the anther to the stigma of a flower."),
 ("14.4", "medium", "Germination", "اُگاؤ (جرمینیشن)", "Germination is the process in which the embryo of a seed starts to grow into a young plant when it gets water, oxygen and a suitable temperature."),
], SHORT=[
 ("14.1", "medium", "Differentiate between fragmentation and binary fission.", "فریگمنٹیشن اور دو حصوں میں تقسیم (بائنری فشن) میں فرق بیان کیجیے۔",
  "In binary fission a single-celled organism divides into two equal daughter cells, e.g. bacteria and Amoeba. In fragmentation the body of a many-celled organism breaks into pieces and each piece grows into a new organism, e.g. Spirogyra."),
 ("14.2", "medium", "Differentiate between self-pollination and cross-pollination.", "خود زیرگی اور غیر زیرگی (کراس پولینیشن) میں فرق بیان کیجیے۔",
  "In self-pollination pollen reaches the stigma of the same flower or another flower of the same plant. In cross-pollination pollen goes to the stigma of a flower on another plant of the same kind, by wind, insects or water."),
 ("14.1", "easy", "What is vegetative propagation? Give two examples.", "نباتاتی افزائش کیا ہے؟ دو مثالیں دیجیے۔",
  "Vegetative propagation is the growth of new plants from parts such as stems, roots or leaves, without seeds; e.g. potato from tubers and onion from bulbs (also sugarcane from stem cuttings)."),
 ("14.4", "medium", "What conditions are necessary for seed germination?", "بیج کے اُگنے کے لیے کون سی شرائط ضروری ہیں؟",
  "A seed needs water, oxygen and a suitable temperature to germinate; the embryo must also be alive (not dormant)."),
], LONG=[
 ("14.1", "medium", "What are the different methods of asexual reproduction in plants? Explain with examples.", "پودوں میں غیر جنسی تولید کے مختلف طریقے کون سے ہیں؟ مثالوں کے ساتھ وضاحت کیجیے۔",
  "Asexual reproduction needs only one parent. Methods: (1) vegetative propagation from stems (potato tubers, ginger rhizomes, onion bulbs, runners of grass), roots (sweet potato) and leaves (Bryophyllum); (2) artificial methods such as cuttings (rose, sugarcane), grafting (mango, citrus) and layering; (3) spore formation in mosses and ferns; (4) tissue culture, in which new plants are grown from small pieces of tissue in a nutrient medium. Offspring are identical to the parent."),
 ("14.2", "hard", "Describe the structure of a flower and the process of double fertilization.", "پھول کی ساخت اور دوہری باروری کا عمل بیان کیجیے۔",
  "A flower has sepals (calyx), petals (corolla), stamens (anther and filament, which make pollen) and carpels (stigma, style and ovary with ovules). After pollination a pollen tube grows from the stigma through the style into an ovule and carries two male nuclei. One male nucleus fuses with the egg to form the zygote (which becomes the embryo); the other fuses with the two polar nuclei to form the endosperm nucleus (food store). This is double fertilization. The ovule becomes the seed and the ovary becomes the fruit."),
])

# ───────── Chapter 15: Inheritance ─────────
U[15] = dict(MCQ=[
 ("15.1", "easy", "The alternative form of a gene is called:", "جین کی متبادل شکل کہلاتی ہے:",
  ["Allele", "Genome", "Chromosome", "Gene pool"], ["ایلیل", "جینوم", "کروموسوم", "جین پول"], "Alleles are different forms of the same gene."),
 ("15.2", "medium", "When a tall (TT) pea plant is crossed with a short (tt) plant, the F1 plants are:", "جب لمبے ⟨(TT)⟩ مٹر کے پودے کا ملاپ چھوٹے ⟨(tt)⟩ پودے سے کیا جائے تو ⟨F1⟩ پودے ہوں گے:",
  ["All tall", "All short", "Half tall, half short", "3 tall : 1 short"], ["سب لمبے", "سب چھوٹے", "آدھے لمبے، آدھے چھوٹے", "⟨3⟩ لمبے : ⟨1⟩ چھوٹا"], "All F1 are Tt, and T is dominant."),
 ("15.1", "medium", "The location of a gene on a chromosome is called its:", "کروموسوم پر جین کا مقام کہلاتا ہے:",
  ["Locus", "Allele", "Genotype", "Phenotype"], ["لوکس", "ایلیل", "جینوٹائپ", "فینوٹائپ"], "Locus = position of a gene."),
], TERM=[
 ("15.1", "easy", "Recessive trait", "مغلوب خصلت", "A recessive trait is one that shows only when both alleles for it are recessive; it is hidden when a dominant allele is present."),
 ("15.1", "medium", "Genotype", "جینوٹائپ", "Genotype is the genetic make-up of an organism, i.e. the pair of alleles it has for a trait, e.g. TT, Tt or tt."),
 ("15.1", "medium", "Phenotype", "فینوٹائپ", "Phenotype is the visible character of an organism produced by its genotype, e.g. tall or short."),
], SHORT=[
 ("15.1", "medium", "Define gene locus and genome.", "جین لوکس اور جینوم کی تعریف کیجیے۔",
  "Gene locus is the fixed position of a gene on a chromosome. Genome is the complete set of genetic material (all the genes) of an organism."),
 ("15.1", "medium", "Differentiate between homozygous and heterozygous.", "ہوموزائیگس اور ہیٹروزائیگس میں فرق بیان کیجیے۔",
  "Homozygous means having two identical alleles for a trait (TT or tt). Heterozygous means having two different alleles for a trait (Tt)."),
 ("15.2", "medium", "State Mendel's law of segregation.", "مینڈل کا قانونِ علیحدگی بیان کیجیے۔",
  "The two alleles of a gene separate from each other during gamete formation, so each gamete receives only one allele of each gene."),
], LONG=[
 ("15.2", "hard", "Explain Mendel's law of independent assortment with a dihybrid cross.", "دو خصلتی ملاپ کی مدد سے مینڈل کے آزادانہ تقسیم کے قانون کی وضاحت کیجیے۔",
  "Law: alleles of different genes separate into gametes independently of each other. Mendel crossed pea plants with round yellow seeds (RRYY) and wrinkled green seeds (rryy). All F1 were round yellow (RrYy). F1 plants make four kinds of gametes equally: RY, Ry, rY and ry. In F2 (a 4 × 4 Punnett square) the result is 9 round yellow : 3 round green : 3 wrinkled yellow : 1 wrinkled green. New combinations (round green, wrinkled yellow) appear, which shows that seed shape and colour are inherited independently."),
 ("15.3", "medium", "What are variations? Describe their types and importance in evolution.", "تغیرات کیا ہیں؟ ان کی اقسام اور ارتقا میں اہمیت بیان کیجیے۔",
  "Variations are differences between individuals of the same species. Continuous variations show a range of small differences, e.g. height and weight. Discontinuous variations fall into clear groups, e.g. blood groups and the ability to roll the tongue. Causes include mixing of genes in sexual reproduction, mutations and the environment. Importance: variations give some individuals features that help them survive and reproduce better; through natural selection these features spread, so species change over time (evolution)."),
])

# ───────── Chapter 16: Man and His Environment ─────────
U[16] = dict(MCQ=[
 ("16.1", "easy", "A large natural area with a particular climate, plants and animals is called a:", "ایک خاص آب و ہوا، پودوں اور جانوروں والا بڑا قدرتی علاقہ کہلاتا ہے:",
  ["Biome", "Population", "Community", "Niche"], ["بایوم", "آبادی", "کمیونٹی", "نیش"], "Deserts and forests are biomes."),
 ("16.2", "medium", "In a food chain, green plants are:", "غذائی زنجیر میں سبز پودے ہوتے ہیں:",
  ["Producers", "Primary consumers", "Decomposers", "Secondary consumers"], ["پیدا کرنے والے", "ابتدائی صارف", "تحلیل کرنے والے", "ثانوی صارف"], "Plants make food by photosynthesis."),
 ("16.5", "medium", "The main gas responsible for the greenhouse effect is:", "گرین ہاؤس اثر کی ذمہ دار بڑی گیس ہے:",
  ["Carbon dioxide", "Oxygen", "Nitrogen", "Hydrogen"], ["کاربن ڈائی آکسائیڈ", "آکسیجن", "نائٹروجن", "ہائیڈروجن"], "CO₂ traps heat in the atmosphere."),
 ("16.3", "medium", "Free nitrogen of the air is changed into nitrates by:", "ہوا کی آزاد نائٹروجن کو نائٹریٹس میں کون بدلتا ہے؟",
  ["Nitrogen-fixing bacteria", "Denitrifying bacteria", "Fungi only", "Animals"], ["نائٹروجن کو جذب کرنے والے بیکٹیریا", "ڈی نائٹریفائنگ بیکٹیریا", "صرف فنجائی", "جانور"], "Rhizobium in root nodules fixes nitrogen."),
], TERM=[
 ("16.1", "easy", "Biome", "بایوم", "A biome is a large natural region of the Earth with a particular climate and its own kinds of plants and animals, e.g. desert or grassland."),
 ("16.1", "medium", "Ecosystem", "ماحولی نظام (ایکو سسٹم)", "An ecosystem is a community of living organisms together with their non-living environment, interacting with each other."),
 ("16.5", "medium", "Pollution", "آلودگی", "Pollution is the addition of harmful substances to air, water or soil that make the environment unsafe for living things."),
], SHORT=[
 ("16.2", "easy", "Define food chain and food web.", "غذائی زنجیر اور غذائی جال کی تعریف کیجیے۔",
  "A food chain is a series of organisms in which each one eats the one before it, e.g. grass → goat → man. A food web is a network of many food chains linked together in an ecosystem."),
 ("16.1", "medium", "Write the importance of temperature for an ecosystem.", "ماحولی نظام کے لیے درجۂ حرارت کی اہمیت لکھیے۔",
  "Temperature controls the rate of life processes such as photosynthesis, respiration and growth; it decides which plants and animals can live in an area, and it affects the availability of water through evaporation."),
 ("16.5", "medium", "What is acid rain? Write two harmful effects.", "تیزابی بارش کیا ہے؟ دو نقصانات لکھیے۔",
  "Acid rain is rain made acidic by oxides of sulphur and nitrogen from burning fuels. It damages plants and forests and makes lakes acidic so fish die; it also corrodes buildings."),
], LONG=[
 ("16.3", "medium", "Explain the nitrogen cycle in detail.", "نائٹروجن چکر کی تفصیل سے وضاحت کیجیے۔",
  "Nitrogen moves between air, soil and living things: (1) nitrogen fixation: nitrogen-fixing bacteria (e.g. Rhizobium in root nodules) and lightning change N₂ into nitrates/ammonia; (2) assimilation: plants absorb nitrates and make proteins; animals get nitrogen by eating plants; (3) ammonification: decomposers turn dead bodies and wastes into ammonia; (4) nitrification: nitrifying bacteria change ammonia into nitrites and then nitrates; (5) denitrification: denitrifying bacteria change nitrates back into free nitrogen gas, which returns to the air."),
 ("16.5", "medium", "Describe the causes and effects of air pollution and the ways to control it.", "فضائی آلودگی کی وجوہات، اثرات اور اسے کنٹرول کرنے کے طریقے بیان کیجیے۔",
  "Causes: smoke from vehicles, factories and burning of fuels and wastes, which adds carbon monoxide, oxides of sulphur and nitrogen, and dust. Effects: breathing diseases, acid rain, smog, ozone damage and global warming. Control: use cleaner fuels and well-maintained vehicles, filters on factory chimneys, public transport, planting trees, and not burning rubbish."),
])

# ───────── Chapter 17: Biotechnology ─────────
U[17] = dict(MCQ=[
 ("17.2", "easy", "Fermentation of sugar by yeast produces:", "خمیر کے ذریعے شکر کی تخمیر سے بنتا ہے:",
  ["Ethanol and carbon dioxide", "Lactic acid only", "Oxygen and water", "Starch"], ["ایتھنول اور کاربن ڈائی آکسائیڈ", "صرف لیکٹک ایسڈ", "آکسیجن اور پانی", "نشاستہ"], "Alcoholic fermentation: glucose → ethanol + CO₂."),
 ("17.3", "medium", "Human insulin is now made in large amounts by:", "انسانی انسولین اب بڑی مقدار میں کس کے ذریعے بنائی جاتی ہے؟",
  ["Genetically engineered bacteria", "Fermentation by yeast for bread", "Cooking", "Pollination"], ["جینیاتی طور پر تبدیل شدہ بیکٹیریا", "روٹی کے لیے خمیر کی تخمیر", "پکانا", "زیرگی (پولینیشن)"], "The human insulin gene is put into bacteria."),
 ("17.4", "medium", "Single cell protein (SCP) is obtained from:", "سنگل سیل پروٹین کس سے حاصل کی جاتی ہے؟",
  ["Microorganisms", "Meat", "Eggs", "Pulses"], ["خورد بینی جانداروں سے", "گوشت سے", "انڈوں سے", "دالوں سے"], "SCP is protein from bacteria, yeast or algae."),
], TERM=[
 ("17.1", "easy", "Biotechnology", "بائیوٹیکنالوجی", "Biotechnology is the use of living organisms or their parts to make useful products, such as bread, yoghurt, medicines and vaccines."),
 ("17.2", "medium", "Fermentation", "تخمیر (فرمنٹیشن)", "Fermentation is the breakdown of sugars by microorganisms such as yeast and bacteria without oxygen, giving products like alcohol or lactic acid."),
], SHORT=[
 ("17.2", "medium", "Write a short note on alcoholic fermentation.", "الکحلی تخمیر پر مختصر نوٹ لکھیے۔",
  "In alcoholic fermentation yeast breaks down glucose without oxygen into ethanol and carbon dioxide with a little energy. It is used in baking (the CO₂ makes dough rise) and in making industrial alcohol."),
 ("17.3", "medium", "What is genetic engineering? Give one use.", "جینیاتی انجینئرنگ کیا ہے؟ ایک استعمال لکھیے۔",
  "Genetic engineering is changing the genes of an organism, for example by moving a useful gene from one organism into another. It is used to make human insulin in bacteria."),
], LONG=[
 ("17.2", "medium", "Define fermentation. Explain its two basic types.", "تخمیر کی تعریف کیجیے۔ اس کی دو بنیادی اقسام کی وضاحت کیجیے۔",
  "Fermentation is the anaerobic breakdown of sugars by microorganisms into simpler products with the release of energy. (1) Alcoholic fermentation: yeast changes glucose into ethanol and carbon dioxide; used in baking and making alcohol. (2) Lactic acid fermentation: bacteria (e.g. Lactobacillus) change glucose or lactose into lactic acid; used in making yoghurt and cheese. It also takes place in our muscles during hard exercise when oxygen is short."),
 ("17.3", "hard", "What is genetic engineering? Describe the steps of making human insulin by bacteria.", "جینیاتی انجینئرنگ کیا ہے؟ بیکٹیریا کے ذریعے انسانی انسولین بنانے کے مراحل بیان کیجیے۔",
  "Genetic engineering is the transfer of a gene from one organism to another to get a useful product. Steps: (1) the human insulin gene is cut out using restriction enzymes; (2) a plasmid is taken from a bacterium and cut with the same enzyme; (3) the insulin gene is joined into the plasmid with the enzyme ligase, making recombinant DNA; (4) the plasmid is put back into bacteria; (5) the bacteria multiply in fermenters and make human insulin, which is separated and purified for diabetic patients."),
])

# ───────── Chapter 18: Pharmacology ─────────
U[18] = dict(MCQ=[
 ("18.1", "easy", "Pharmacology is the study of:", "فارماکولوجی کس کا مطالعہ ہے؟",
  ["Drugs and their effects", "Plants", "Genes", "Bones"], ["ادویات اور ان کے اثرات", "پودوں", "جینز", "ہڈیوں"], "Pharmacology deals with drugs."),
 ("18.3", "medium", "Penicillin was discovered by:", "پینسلین کس نے دریافت کی؟",
  ["Alexander Fleming", "Louis Pasteur", "Gregor Mendel", "Edward Jenner"], ["الیگزینڈر فلیمنگ", "لوئی پاسچر", "گریگر مینڈل", "ایڈورڈ جینر"], "Fleming discovered penicillin in 1928."),
 ("18.3", "medium", "Vaccines protect the body by:", "ویکسین جسم کو کیسے محفوظ رکھتی ہے؟",
  ["Making it produce antibodies", "Killing all bacteria directly", "Lowering body temperature", "Increasing blood sugar"], ["اسے اینٹی باڈیز بنانے پر آمادہ کر کے", "تمام بیکٹیریا کو براہِ راست مار کر", "جسم کا درجۂ حرارت کم کر کے", "خون میں شکر بڑھا کر"], "A vaccine trains the immune system."),
], TERM=[
 ("18.3", "easy", "Antibiotic", "اینٹی بایوٹک", "An antibiotic is a medicine, first obtained from microorganisms, that kills bacteria or stops their growth, e.g. penicillin."),
 ("18.2", "medium", "Drug addiction", "منشیات کی عادت", "Drug addiction is the condition in which a person cannot stop using a drug and suffers when it is not taken."),
], SHORT=[
 ("18.3", "medium", "Differentiate between antibiotics and vaccines.", "اینٹی بایوٹکس اور ویکسینز میں فرق بیان کیجیے۔",
  "Antibiotics are medicines that kill or stop the growth of bacteria in an infected person. Vaccines are given to healthy people to make the body produce antibodies, so they become immune to a disease in future."),
 ("18.2", "medium", "What are narcotics? Give two harmful effects.", "نشہ آور ادویات (نارکوٹکس) کیا ہیں؟ دو نقصانات لکھیے۔",
  "Narcotics are drugs such as opium, morphine and heroin that relieve pain and cause sleep and addiction. They damage the nervous system and health, and addiction ruins family and social life."),
], LONG=[
 ("18.3", "medium", "What are antibiotics? How do they work? Describe the problem of antibiotic resistance.", "اینٹی بایوٹکس کیا ہیں؟ یہ کیسے کام کرتی ہیں؟ اینٹی بایوٹک مزاحمت کا مسئلہ بیان کیجیے۔",
  "Antibiotics are medicines, first obtained from fungi and bacteria, that kill bacteria or stop their growth, e.g. penicillin and streptomycin. They work by damaging the bacterial cell wall, or stopping the bacteria from making proteins or DNA. They do not act on viruses. Resistance: when antibiotics are overused or the course is not completed, some bacteria survive and multiply, giving strains that the medicine cannot kill. To prevent it, antibiotics should be taken only on a doctor's advice and the full course completed."),
 ("18.2", "easy", "What are addictive drugs? Describe the harmful effects of drug addiction and how it can be prevented.", "نشہ آور ادویات کیا ہیں؟ منشیات کی عادت کے نقصانات اور اس سے بچاؤ کے طریقے بیان کیجیے۔",
  "Addictive drugs are substances such as heroin, opium, hashish and alcohol that a person becomes dependent on. Effects: damage to the brain, liver and lungs, weak immunity, poor memory, loss of studies and work, crime and broken families. Prevention: awareness in schools and homes, good company, sports and healthy activities, strict laws against drug selling, and treatment and rehabilitation of addicts."),
])
