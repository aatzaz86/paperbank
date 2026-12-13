# -*- coding: utf-8 -*-
"""Sindh boards Biology XII (HSSC-II) — standard HSSC-II Biology content (chapters 15-25), complementing the Sindh XI
book (which covered the diversity of life and basic physiology). Chapter numbering to be verified against the ZUEB
Grade XII Biology syllabus 2025. Written in our own words; every item carries English and Urdu (⟨ ⟩ reads LTR).
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT (4 marks): (sec, diff, q, q_ur, ans)
LONGA / LONGB (8 marks each): (sec, diff, q, q_ur, ans)"""

U = {}

# ───────────── Chapter 15: Homeostasis ─────────────
U[15] = dict(MCQ=[
("15.1", "easy", "The maintenance of a stable internal environment in the body is called:", "جسم میں مستحکم داخلی ماحول کو برقرار رکھنا کہلاتا ہے:",
 ["homeostasis", "photosynthesis", "respiration", "digestion"], ["ہومیوسٹیسس", "ضیائی تالیف", "تنفس", "ہاضمہ"],
 "Homeostasis keeps internal conditions steady."),
("15.3", "easy", "The functional unit of the human kidney is the:", "انسانی گردے کی عملی اکائی ہے:",
 ["nephron", "neuron", "alveolus", "villus"], ["نیفران", "نیوران", "الویولس", "ولس"],
 "The nephron is the kidney's filtering unit."),
("15.3", "medium", "The chief nitrogenous waste excreted by the human kidney is:", "انسانی گردہ جو بنیادی نائٹروجنی فضلہ خارج کرتا ہے وہ ہے:",
 ["urea", "glucose", "oxygen", "protein"], ["یوریا", "گلوکوز", "آکسیجن", "پروٹین"],
 "Humans excrete nitrogenous waste mainly as urea."),
("15.2", "medium", "Animals that maintain a constant body temperature are called:", "جو جانور جسمانی درجہ حرارت مستقل رکھتے ہیں وہ کہلاتے ہیں:",
 ["endotherms (warm-blooded)", "ectotherms (cold-blooded)", "autotrophs", "decomposers"], ["اینڈوتھرم (گرم خون)", "ایکٹوتھرم (سرد خون)", "خود غذائی", "گلن خور"],
 "Endotherms (birds, mammals) regulate body temperature internally."),
], SHORT=[
("15.1", "easy", "Define homeostasis and give one example.", "ہومیوسٹیسس کی تعریف کیجیے اور ایک مثال دیجیے۔",
 "Homeostasis is the maintenance of a stable internal environment in an organism despite changes in the external surroundings. For example, the human body keeps its temperature near 37 °C and the amount of water and glucose in the blood within narrow limits."),
("15.3", "medium", "Name the parts of the human urinary system.", "انسانی نظامِ اخراج (یورینری سسٹم) کے حصوں کے نام لکھیے۔",
 "The human urinary system consists of two kidneys, which filter the blood and form urine; two ureters, which carry urine to the bladder; the urinary bladder, which stores urine; and the urethra, through which urine leaves the body."),
("15.3", "medium", "What is the role of the kidney in osmoregulation?", "اوسمو ریگولیشن میں گردے کا کردار کیا ہے؟",
 "The kidney controls the amount of water and salts in the body (osmoregulation). By filtering the blood and then reabsorbing the right amount of water and salts back, it removes the excess as urine, keeping the water and salt balance of the body constant. The hormone ADH helps adjust how much water is reabsorbed."),
], LONGA=[
("15.3", "medium", "Describe the structure of the human kidney and the formation of urine.", "انسانی گردے کی ساخت اور پیشاب کی تشکیل بیان کیجیے۔",
 "Each human kidney is a bean-shaped organ with an outer cortex and an inner medulla, and contains about a million tiny filtering units called nephrons. Each nephron has a cup-shaped Bowman's capsule enclosing a knot of capillaries (the glomerulus), followed by a long tubule. Urine is formed in three steps. (1) Ultrafiltration: blood under pressure in the glomerulus is filtered into the Bowman's capsule; water, salts, glucose and urea pass through, but blood cells and proteins stay in the blood. (2) Selective reabsorption: as the filtrate flows along the tubule, useful substances — all the glucose, most of the water and needed salts — are reabsorbed back into the blood. (3) Secretion and concentration: extra wastes are added, and water is adjusted under the control of the hormone ADH, leaving urine (water, urea and salts). The urine passes to the bladder and is removed. In this way the kidney excretes wastes and maintains the water and salt balance of the body."),
], LONGB=[
("15.2", "medium", "Explain thermoregulation in humans — how the body keeps its temperature constant.", "انسانوں میں تھرمو ریگولیشن بیان کیجیے — جسم اپنا درجہ حرارت کیسے مستقل رکھتا ہے۔",
 "Thermoregulation is the control of body temperature at about 37 °C, carried out mainly by the skin under the command of the hypothalamus of the brain. When the body is too hot, the blood vessels of the skin widen (vasodilation) so more heat is lost from the surface, the sweat glands produce sweat whose evaporation cools the body, and the person feels less active. When the body is too cold, the skin blood vessels narrow (vasoconstriction) to reduce heat loss, sweating stops, the hair stands up to trap air, and shivering (rapid muscle movement) and increased metabolism generate heat. The hypothalamus acts like a thermostat, detecting the blood temperature and triggering these responses so that heat gain and heat loss stay balanced. This keeps enzymes and body processes working at their best temperature."),
])

# ───────────── Chapter 16: Support and Movement ─────────────
U[16] = dict(MCQ=[
("16.2", "easy", "The hard tissue that forms the human skeleton is:", "انسانی ڈھانچہ بنانے والا سخت نسیج ہے:",
 ["bone", "cartilage only", "muscle", "skin"], ["ہڈی", "صرف کرکری ہڈی", "عضلہ", "جلد"],
 "The skeleton is mainly made of bone (with some cartilage)."),
("16.3", "easy", "The point where two bones meet is called a:", "جہاں دو ہڈیاں ملتی ہیں اسے کہتے ہیں:",
 ["joint", "tendon", "ligament", "muscle"], ["جوڑ", "پٹھے کا بندھن (ٹینڈن)", "لگامینٹ", "عضلہ"],
 "A joint is where two or more bones meet."),
("16.3", "medium", "Muscles are attached to bones by tough cords called:", "عضلات مضبوط رسیوں کے ذریعے ہڈیوں سے جڑے ہوتے ہیں جنہیں کہتے ہیں:",
 ["tendons", "ligaments", "cartilage", "nerves"], ["ٹینڈنز", "لگامینٹس", "کرکری ہڈی", "اعصاب"],
 "Tendons join muscle to bone; ligaments join bone to bone."),
("16.4", "medium", "Muscles usually work in pairs because a muscle can only:", "عضلات عموماً جوڑوں میں کام کرتے ہیں کیونکہ عضلہ صرف:",
 ["pull, not push", "push, not pull", "twist bones", "grow bones"], ["کھینچ سکتا ہے، دھکیل نہیں سکتا", "دھکیل سکتا ہے، کھینچ نہیں سکتا", "ہڈیوں کو موڑتا ہے", "ہڈیاں بناتا ہے"],
 "Muscles only contract (pull), so antagonistic pairs are needed."),
], SHORT=[
("16.2", "easy", "Write any three functions of the human skeleton.", "انسانی ڈھانچے کے کوئی تین کام لکھیے۔",
 "The skeleton gives the body shape and support; it protects delicate organs (the skull protects the brain, the ribs protect the heart and lungs); it provides places for muscles to attach so that movement is possible; it produces blood cells in the bone marrow; and it stores minerals such as calcium and phosphorus."),
("16.3", "medium", "Differentiate between tendons and ligaments.", "ٹینڈنز اور لگامینٹس میں فرق کیجیے۔",
 "Tendons are tough, slightly inelastic cords that attach muscles to bones, so that when a muscle contracts it pulls the bone and causes movement. Ligaments are strong, elastic bands that join one bone to another at a joint, holding the bones together while allowing controlled movement."),
("16.4", "medium", "Why do muscles work in antagonistic pairs? Give an example.", "عضلات مخالف جوڑوں میں کیوں کام کرتے ہیں؟ ایک مثال دیجیے۔",
 "A muscle can only do work by contracting (pulling); it cannot push or lengthen itself. So to move a bone back and forth, muscles work in antagonistic pairs — when one contracts, the other relaxes. For example, at the elbow the biceps contracts to bend the arm while the triceps relaxes, and the triceps contracts to straighten the arm while the biceps relaxes."),
], LONGA=[
("16.2", "medium", "Describe the human skeleton (axial and appendicular) and its functions.", "انسانی ڈھانچہ (محوری اور ضمیمہ وار) اور اس کے افعال بیان کیجیے۔",
 "The human skeleton is made of about 206 bones and is divided into two parts. The axial skeleton forms the central axis and includes the skull (protecting the brain), the vertebral column or backbone (protecting the spinal cord and supporting the body), and the rib cage with the sternum (protecting the heart and lungs). The appendicular skeleton includes the limbs and the girdles that join them to the axial skeleton — the pectoral (shoulder) girdle with the arms, and the pelvic (hip) girdle with the legs. The skeleton performs several functions: it supports the body and gives it shape; it protects vital organs; it provides attachment for muscles so that movement is possible; it makes blood cells in the red bone marrow; and it stores minerals such as calcium and phosphorus. Bones are living tissue, able to grow and repair, which makes the skeleton both strong and dynamic."),
], LONGB=[
("16.3", "medium", "Describe the types of joints in the human body with examples.", "انسانی جسم میں جوڑوں کی اقسام مثالوں کے ساتھ بیان کیجیے۔",
 "A joint is the place where two or more bones meet, and joints are classified by how much movement they allow. (1) Fixed (immovable) joints allow no movement; the bones are firmly locked together, as in the sutures of the skull. (2) Slightly movable joints allow limited movement; the bones are joined by cartilage, as between the vertebrae of the backbone. (3) Freely movable (synovial) joints allow a wide range of movement and are the most common; they have a cavity filled with lubricating synovial fluid and include several kinds: the hinge joint (elbow and knee, moving in one plane like a door), the ball-and-socket joint (shoulder and hip, moving in all directions), the pivot joint (between the neck vertebrae, allowing rotation), and the gliding joint (in the wrist and ankle). Ligaments hold the bones together and tendons attach the muscles that move them. These joints make the varied movements of the body possible."),
])

# ───────────── Chapter 17: Coordination and Control ─────────────
U[17] = dict(MCQ=[
("17.2", "easy", "The basic structural and functional unit of the nervous system is the:", "اعصابی نظام کی بنیادی ساختی اور عملی اکائی ہے:",
 ["neuron", "nephron", "alveolus", "neutron"], ["نیوران", "نیفران", "الویولس", "نیوٹرون"],
 "The neuron (nerve cell) is the unit of the nervous system."),
("17.2", "easy", "The central nervous system consists of the brain and the:", "مرکزی اعصابی نظام دماغ اور کس پر مشتمل ہے؟",
 ["spinal cord", "heart", "kidney", "liver"], ["حرام مغز (اسپائنل کورڈ)", "دل", "گردہ", "جگر"],
 "CNS = brain + spinal cord."),
("17.3", "medium", "Chemical messengers secreted by endocrine glands are called:", "اینڈوکرائن غدود سے خارج ہونے والے کیمیائی پیغام رساں کہلاتے ہیں:",
 ["hormones", "enzymes", "vitamins", "antibodies"], ["ہارمونز", "انزائمز", "وٹامنز", "اینٹی باڈیز"],
 "Endocrine glands secrete hormones into the blood."),
("17.3", "medium", "The hormone insulin, which lowers blood sugar, is secreted by the:", "خون میں شکر کم کرنے والا ہارمون انسولین خارج کرتا ہے:",
 ["pancreas", "thyroid gland", "liver", "kidney"], ["لبلبہ (پینکریاز)", "تھائرائیڈ غدود", "جگر", "گردہ"],
 "The pancreas (islets of Langerhans) secretes insulin."),
], SHORT=[
("17.2", "easy", "Draw and label the parts of a neuron (describe them).", "نیوران کے حصے بیان کیجیے۔",
 "A neuron has three main parts: the cell body (soma), which contains the nucleus; the dendrites, short branching fibres that receive impulses and carry them towards the cell body; and the axon, a long fibre that carries impulses away from the cell body to other neurons or to muscles. The axon is often covered by a myelin sheath that speeds up the impulse."),
("17.1", "medium", "What is a reflex action? Give an example.", "اضطراری عمل (ریفلیکس ایکشن) کیا ہے؟ ایک مثال دیجیے۔",
 "A reflex action is a rapid, automatic response to a stimulus that does not need conscious thought, controlled mainly by the spinal cord. For example, quickly pulling the hand away from a hot object, or blinking when something approaches the eye. The impulse travels along a reflex arc (receptor → sensory neuron → spinal cord → motor neuron → muscle)."),
("17.3", "medium", "Differentiate between nervous and hormonal (chemical) coordination.", "اعصابی اور ہارمونی (کیمیائی) ہم آہنگی میں فرق کیجیے۔",
 "In nervous coordination, messages travel as fast electrical impulses along nerves, the response is very quick and short-lived, and it affects a specific part. In hormonal coordination, messages travel as chemical hormones carried slowly in the blood, the response is slower but longer-lasting, and it can affect many parts of the body. The nervous and endocrine systems work together to coordinate the body."),
], LONGA=[
("17.2", "medium", "Describe the human nervous system and the structure of a neuron.", "انسانی اعصابی نظام اور نیوران کی ساخت بیان کیجیے۔",
 "The human nervous system coordinates and controls the body using electrical impulses. It has two main divisions. The central nervous system (CNS) consists of the brain and the spinal cord, which receive information, process it and send out instructions; the brain controls thought, memory and voluntary actions, while the spinal cord handles reflexes and carries impulses to and from the brain. The peripheral nervous system (PNS) consists of the nerves that connect the CNS to the rest of the body; it includes sensory nerves (carrying impulses from receptors to the CNS) and motor nerves (carrying instructions from the CNS to muscles and glands), and the autonomic system that controls involuntary actions. The working unit is the neuron, which has a cell body with the nucleus, dendrites that receive impulses, and a long axon (often myelinated) that carries impulses onward. Neurons meet at junctions called synapses, where the impulse is passed on by chemical transmitters. Together these parts let the body sense, decide and respond."),
], LONGB=[
("17.3", "medium", "Describe the endocrine system: name any three glands, their hormones and functions.", "اینڈوکرائن نظام بیان کیجیے: کوئی تین غدود، ان کے ہارمونز اور افعال لکھیے۔",
 "The endocrine system is a set of ductless glands that secrete chemical messengers called hormones directly into the blood, which carries them to target organs where they control growth, metabolism and other slow, long-lasting processes. Three important glands are: (1) the thyroid gland, in the neck, which secretes thyroxine to control the rate of metabolism and growth — too little causes goitre and sluggishness. (2) The pancreas, which secretes insulin and glucagon from its islets of Langerhans to control the level of glucose in the blood; a lack of insulin causes the disease diabetes. (3) The adrenal glands, on top of the kidneys, which secrete adrenaline, the 'fight-or-flight' hormone that prepares the body for emergencies by raising the heartbeat, breathing and blood sugar. Other glands include the pituitary (the 'master gland' that controls the others) and the sex glands (ovaries and testes). The endocrine system works with the nervous system to keep the body coordinated."),
])

# ───────────── Chapter 18: Reproduction ─────────────
U[18] = dict(MCQ=[
("18.3", "easy", "Reproduction that involves the fusion of male and female gametes is called:", "جس تولید میں نر اور مادہ گیمیٹ کا ملاپ ہو وہ کہلاتی ہے:",
 ["sexual reproduction", "asexual reproduction", "budding", "fragmentation"], ["جنسی تولید", "غیر جنسی تولید", "بڈنگ", "ٹکڑے ہونا"],
 "Sexual reproduction involves fusion of gametes (fertilization)."),
("18.1", "easy", "In flowering plants, the male gametes are produced in the:", "پھولدار پودوں میں نر گیمیٹ بنتے ہیں:",
 ["pollen grains", "ovules", "roots", "leaves"], ["زیرہ دانوں (پولن) میں", "بیضہ دانوں میں", "جڑوں میں", "پتوں میں"],
 "Pollen grains carry the male gametes in flowering plants."),
("18.2", "medium", "The female gamete in humans is the:", "انسانوں میں مادہ گیمیٹ ہے:",
 ["egg (ovum)", "sperm", "zygote", "embryo"], ["بیضہ (اووم)", "سپرم", "زائی گوٹ", "جنین"],
 "The ovum (egg) is the female gamete; sperm is the male gamete."),
("18.3", "medium", "The fusion of a sperm and an egg to form a zygote is called:", "سپرم اور بیضے کے ملاپ سے زائی گوٹ بننا کہلاتا ہے:",
 ["fertilization", "pollination", "germination", "respiration"], ["بارآوری (فرٹیلائزیشن)", "زیرہ افشانی", "اگاؤ", "تنفس"],
 "Fertilization is the fusion of gametes to form a zygote."),
], SHORT=[
("18.3", "easy", "Differentiate between sexual and asexual reproduction.", "جنسی اور غیر جنسی تولید میں فرق کیجیے۔",
 "Sexual reproduction involves two parents and the fusion of male and female gametes, producing offspring that show variation; it needs meiosis and fertilization. Asexual reproduction involves a single parent and no gametes; the offspring are genetically identical to the parent (e.g. budding in yeast, binary fission in bacteria, vegetative propagation in plants). Sexual reproduction gives variety; asexual reproduction is quick and produces identical copies."),
("18.1", "medium", "What is pollination? Name its two types.", "زیرہ افشانی (پولینیشن) کیا ہے؟ اس کی دو اقسام کے نام لکھیے۔",
 "Pollination is the transfer of pollen grains from the anther (male part) to the stigma (female part) of a flower. Its two types are self-pollination, in which pollen is transferred within the same flower or plant, and cross-pollination, in which pollen is transferred to the flower of another plant of the same kind, usually by wind, water or insects."),
("18.2", "medium", "Name the main parts of the human female reproductive system.", "انسانی مادہ تولیدی نظام کے اہم حصوں کے نام لکھیے۔",
 "The human female reproductive system consists of two ovaries, which produce egg cells and hormones; two oviducts (fallopian tubes), in which fertilization takes place and which carry the egg to the uterus; the uterus (womb), in which the embryo develops; and the vagina, the passage to the outside. The ovaries release one egg about every month."),
], LONGA=[
("18.2", "medium", "Describe the human male and female reproductive systems and the process of fertilization.", "انسانی نر اور مادہ تولیدی نظام اور بارآوری کے عمل کو بیان کیجیے۔",
 "The human male reproductive system consists of two testes, which produce sperms and the hormone testosterone; a system of ducts (epididymis and sperm duct) that carry the sperms; glands that add fluid to form semen; and the penis, which delivers the sperms. The female reproductive system consists of two ovaries, which produce eggs and hormones; two oviducts (fallopian tubes), where fertilization occurs; the uterus, where the baby develops; and the vagina. About once a month an ovary releases a mature egg (ovulation), which enters the oviduct. If sperms, deposited in the female tract, swim up and one of them fuses with the egg in the oviduct, fertilization occurs and a single-celled zygote is formed. The zygote divides repeatedly as it moves to the uterus, where it implants in the thick lining and develops into an embryo and then a foetus, nourished through the placenta until birth. Thus the two systems together produce a new human life."),
], LONGB=[
("18.1", "medium", "Describe sexual reproduction in flowering plants (pollination, fertilization and seed formation).", "پھولدار پودوں میں جنسی تولید (زیرہ افشانی، بارآوری اور بیج بننا) بیان کیجیے۔",
 "In flowering plants the flower is the organ of sexual reproduction. The male part (stamen) has anthers that produce pollen grains containing the male gametes, and the female part (carpel) has the stigma, style and ovary, the ovary containing ovules with the female gametes. First comes pollination — the transfer of pollen from the anther to the stigma, by self- or cross-pollination through wind, water or insects. The pollen grain then grows a pollen tube down the style to the ovule. Fertilization follows: the male gamete travels down the tube and fuses with the egg in the ovule to form a zygote (flowering plants show double fertilization, a second fusion forming the food-storing endosperm). After fertilization the ovule becomes the seed, which contains the embryo and stored food, and the ovary grows into the fruit that protects and helps disperse the seeds. When conditions are right, the seed germinates into a new plant, completing the cycle."),
])

# ───────────── Chapter 19: Growth and Development ─────────────
U[19] = dict(MCQ=[
("19.1", "easy", "The permanent and irreversible increase in the size of an organism is called:", "کسی جاندار کے حجم میں مستقل اور ناقابلِ واپسی اضافہ کہلاتا ہے:",
 ["growth", "respiration", "digestion", "excretion"], ["نمو (گروتھ)", "تنفس", "ہاضمہ", "اخراج"],
 "Growth is a permanent increase in size."),
("19.1", "easy", "In plants, growth in length occurs mainly at the:", "پودوں میں لمبائی میں نمو بنیادی طور پر ہوتی ہے:",
 ["root and shoot tips", "leaves", "flowers", "old stem"], ["جڑ اور تنے کے سروں پر", "پتوں پر", "پھولوں پر", "پرانے تنے پر"],
 "Apical meristems at the tips cause growth in length."),
("19.3", "medium", "The early stage of development formed after repeated division of the zygote is the:", "زائی گوٹ کی بار بار تقسیم کے بعد بننے والا ابتدائی مرحلہ ہے:",
 ["embryo", "gamete", "seed", "spore"], ["جنین (ایمبریو)", "گیمیٹ", "بیج", "اسپور"],
 "The dividing zygote develops into an embryo."),
("19.2", "medium", "The change of a larva into an adult (as in a frog or insect) is called:", "لاروا کا بالغ میں تبدیل ہونا (جیسے مینڈک یا کیڑے میں) کہلاتا ہے:",
 ["metamorphosis", "regeneration", "fertilization", "germination"], ["میٹامورفوسس (قلبِ ماہیت)", "ری جنریشن", "بارآوری", "اگاؤ"],
 "Metamorphosis is the change from larva to adult form."),
], SHORT=[
("19.1", "easy", "Differentiate between growth and development.", "نمو اور ترقی (ڈیولپمنٹ) میں فرق کیجیے۔",
 "Growth is the permanent, irreversible increase in the size, mass or number of cells of an organism. Development is the series of orderly changes by which an organism becomes more complex and mature, including the forming of different tissues, organs and functions. Growth is mainly about size; development is about the changes in form and function."),
("19.1", "medium", "What are meristems? Why are they important in plant growth?", "میرسٹیم کیا ہیں؟ پودوں کی نمو میں یہ کیوں اہم ہیں؟",
 "Meristems are regions of actively dividing cells in a plant. They are important because this is where growth takes place: apical meristems at the tips of roots and shoots cause growth in length, while lateral meristems (cambium) cause growth in thickness. The new cells formed then enlarge and specialise into the various plant tissues."),
("19.4", "medium", "What is regeneration? Give an example.", "ری جنریشن (دوبارہ نمو) کیا ہے؟ ایک مثال دیجیے۔",
 "Regeneration is the ability of an organism to regrow a lost or damaged part of its body. For example, a starfish can grow a new arm, a lizard can regrow its tail, and planaria (flatworms) can regenerate a whole body from a piece. In humans, regeneration is limited to healing of wounds and repair of tissues such as the liver and skin."),
], LONGA=[
("19.3", "medium", "Describe the main stages of embryonic development in animals.", "جانوروں میں جنینی ترقی کے بنیادی مراحل بیان کیجیے۔",
 "Embryonic development begins after fertilization, when the zygote develops into a new individual through a series of stages. (1) Cleavage: the zygote divides rapidly by mitosis into many smaller cells without growing in size, forming a solid ball of cells called the morula. (2) Blastula: the cells arrange into a hollow ball with a fluid-filled cavity. (3) Gastrulation: the cells move and fold to form a gastrula with the three primary germ layers — the ectoderm (which forms skin and the nervous system), the mesoderm (which forms muscles, bones, blood and the heart), and the endoderm (which forms the lining of the gut and lungs). (4) Organogenesis: the germ layers develop into the various tissues and organs, giving the embryo its body form. In mammals the embryo implants in the uterus and is nourished through the placenta until it develops into a foetus and is finally born. Thus a single cell gives rise to a complete, complex organism."),
], LONGB=[
("19.1", "medium", "Describe growth in plants, including the role of meristems and growth regions.", "پودوں میں نمو بیان کیجیے، بشمول میرسٹیم اور نمو کے علاقوں کا کردار۔",
 "Growth in plants is the permanent increase in size brought about by the division, enlargement and specialisation of cells, and it continues throughout the plant's life at special regions called meristems. There are three phases in a growth region: a zone of cell division (meristem) where cells multiply by mitosis; a zone of cell elongation where the new cells enlarge and take up water, causing the main increase in length; and a zone of maturation where the cells differentiate into permanent tissues such as xylem, phloem and epidermis. Apical meristems at the tips of roots and shoots cause primary growth (increase in length), while lateral meristems (the cambium) cause secondary growth (increase in thickness or girth). Plant growth is affected by factors such as water, light, temperature, minerals and growth hormones (auxins), which, for example, make shoots bend towards light. Because of meristems, plants can keep growing and can regenerate parts, unlike most animals."),
])

# ───────────── Chapter 20: Chromosomes and DNA ─────────────
U[20] = dict(MCQ=[
("20.1", "easy", "The thread-like structures in the nucleus that carry genetic information are:", "مرکزے میں دھاگہ نما ساختیں جو جینیاتی معلومات رکھتی ہیں:",
 ["chromosomes", "ribosomes", "mitochondria", "vacuoles"], ["کروموسوم", "رائبوسوم", "مائٹوکونڈریا", "ویکیولز"],
 "Chromosomes carry the genes (DNA)."),
("20.2", "easy", "DNA has the shape of a:", "⟨DNA⟩ کی شکل ہے:",
 ["double helix", "single straight chain", "sphere", "flat sheet"], ["دوہرا مرغولہ (ڈبل ہیلکس)", "واحد سیدھی زنجیر", "کرہ", "چپٹی چادر"],
 "Watson and Crick: DNA is a double helix."),
("20.2", "medium", "In DNA, the base adenine always pairs with:", "⟨DNA⟩ میں اڈینین ہمیشہ جوڑا بناتا ہے:",
 ["thymine", "guanine", "cytosine", "uracil"], ["تھائمین", "گوانین", "سائٹوسین", "یوریسل"],
 "A–T and G–C are the complementary base pairs."),
("20.4", "medium", "The process by which the information in DNA is used to make proteins is called:", "جس عمل میں ⟨DNA⟩ کی معلومات سے پروٹین بنتی ہیں وہ کہلاتا ہے:",
 ["protein synthesis", "respiration", "digestion", "photosynthesis"], ["پروٹین سنتھیسس", "تنفس", "ہاضمہ", "ضیائی تالیف"],
 "Transcription + translation make proteins from DNA."),
], SHORT=[
("20.2", "easy", "Describe the structure of DNA.", "⟨DNA⟩ کی ساخت بیان کیجیے۔",
 "DNA (deoxyribonucleic acid) is a double helix — two strands twisted around each other like a spiral ladder. Each strand is made of repeating nucleotides, each containing a deoxyribose sugar, a phosphate group and a nitrogenous base. The two strands are joined by the bases, which pair in a fixed way: adenine with thymine (A–T) and guanine with cytosine (G–C)."),
("20.1", "medium", "What is a gene? How is it related to a chromosome?", "جین کیا ہے؟ اس کا کروموسوم سے کیا تعلق ہے؟",
 "A gene is a segment of DNA that carries the instructions (code) for a particular characteristic or protein. Genes are arranged in a line along the DNA of a chromosome, so each chromosome carries many genes. Thus chromosomes are made of DNA, and genes are the units of heredity within them."),
("20.3", "medium", "What is meant by DNA replication? Why is it important?", "⟨DNA⟩ ریپلیکیشن سے کیا مراد ہے؟ یہ کیوں اہم ہے؟",
 "DNA replication is the process by which a DNA molecule makes an exact copy of itself. The two strands unwind and separate, and each acts as a template on which a new complementary strand is built, giving two identical DNA molecules. It is important because it allows the genetic information to be passed on unchanged to new cells during cell division and to offspring during reproduction."),
], LONGA=[
("20.2", "medium", "Describe the structure of DNA and explain the base-pairing rule.", "⟨DNA⟩ کی ساخت بیان کیجیے اور بیس پیئرنگ کے اصول کی وضاحت کیجیے۔",
 "DNA (deoxyribonucleic acid) is the molecule that stores the genetic information of a cell. According to the model of Watson and Crick, it is a double helix made of two long strands coiled around each other like a twisted ladder. Each strand is a chain of nucleotides; every nucleotide has three parts — a deoxyribose sugar, a phosphate group, and one of four nitrogenous bases: adenine (A), thymine (T), guanine (G) or cytosine (C). The sugar and phosphate groups form the 'uprights' of the ladder, and the bases form the 'rungs'. The two strands are held together by hydrogen bonds between the bases, which pair in a fixed, complementary way — adenine always pairs with thymine (A–T), and guanine always pairs with cytosine (G–C). This base-pairing rule means the two strands carry matching information, which is the key to how DNA copies itself accurately during replication and how it passes on hereditary information."),
], LONGB=[
("20.4", "medium", "Describe how proteins are synthesised from the information in DNA (transcription and translation).", "⟨DNA⟩ کی معلومات سے پروٹین کس طرح بنتی ہیں (ٹرانسکرپشن اور ٹرانسلیشن) بیان کیجیے۔",
 "Proteins are made from the instructions coded in DNA in two main steps. (1) Transcription takes place in the nucleus: a section of DNA (a gene) unwinds, and a complementary strand of messenger RNA (mRNA) is made from it, copying the base sequence (with uracil in place of thymine). The mRNA then leaves the nucleus and moves to a ribosome in the cytoplasm. (2) Translation takes place at the ribosome: the mRNA is read three bases at a time, each triplet (codon) coding for one amino acid. Transfer RNA (tRNA) molecules bring the matching amino acids, which are joined one by one in the order set by the codons, forming a polypeptide chain. The chain then folds into a functional protein. In this way the sequence of bases in DNA determines the sequence of amino acids in a protein, and hence the characteristics of the organism. This flow of information (DNA → RNA → protein) is central to molecular biology."),
])

# ───────────── Chapter 21: Cell Cycle and Inheritance ─────────────
U[21] = dict(MCQ=[
("21.1", "easy", "The type of cell division that produces two identical daughter cells is:", "جس قسم کی خلیاتی تقسیم سے دو یکساں دختر خلیے بنتے ہیں وہ ہے:",
 ["mitosis", "meiosis", "fertilization", "budding"], ["مائٹوسس", "میوسس", "بارآوری", "بڈنگ"],
 "Mitosis gives two genetically identical cells."),
("21.1", "medium", "Meiosis is important because it produces gametes with:", "میوسس اہم ہے کیونکہ یہ ایسے گیمیٹ بناتا ہے جن میں:",
 ["half the number of chromosomes", "double the chromosomes", "no chromosomes", "the same number"], ["کروموسوم کی نصف تعداد ہوتی ہے", "کروموسوم دگنے ہوتے ہیں", "کوئی کروموسوم نہیں", "اتنی ہی تعداد ہوتی ہے"],
 "Meiosis halves the chromosome number (diploid → haploid)."),
("21.2", "easy", "The scientist known as the 'father of genetics' is:", "جینیات کا باپ کس سائنسدان کو کہا جاتا ہے؟",
 ["Gregor Mendel", "Charles Darwin", "Robert Hooke", "Louis Pasteur"], ["گریگر مینڈل", "چارلس ڈارون", "رابرٹ ہُک", "لوئی پاسچر"],
 "Mendel's pea experiments founded genetics."),
("21.2", "medium", "An allele that expresses itself even in the presence of another allele is called:", "جو ایلیل دوسرے ایلیل کی موجودگی میں بھی ظاہر ہو وہ کہلاتا ہے:",
 ["dominant", "recessive", "mutant", "linked"], ["غالب (ڈومیننٹ)", "مغلوب (ریسیسو)", "میوٹنٹ", "لنکڈ"],
 "A dominant allele masks the recessive one."),
], SHORT=[
("21.1", "easy", "Differentiate between mitosis and meiosis.", "مائٹوسس اور میوسس میں فرق کیجیے۔",
 "Mitosis is cell division that produces two daughter cells identical to the parent, with the same (diploid) chromosome number; it is used for growth and repair. Meiosis produces four daughter cells (gametes) with half (haploid) the chromosome number and some genetic variation; it occurs in the reproductive organs to form gametes. Mitosis keeps the chromosome number constant; meiosis halves it."),
("21.2", "medium", "State Mendel's law of segregation.", "مینڈل کا قانونِ علیحدگی (لا آف سیگریگیشن) بیان کیجیے۔",
 "Mendel's law of segregation states that the two alleles of a gene, which are present together in a parent, separate (segregate) from each other during the formation of gametes, so that each gamete receives only one allele of each gene. The two alleles come together again at fertilization."),
("21.4", "medium", "Name any two genetic disorders in humans.", "انسانوں میں کوئی دو جینیاتی بیماریوں کے نام لکھیے۔",
 "Two genetic disorders in humans are: colour blindness (a sex-linked recessive disorder of distinguishing colours), haemophilia (a sex-linked disorder in which blood does not clot properly), sickle-cell anaemia, and Down's syndrome (caused by an extra chromosome 21). These are caused by faults in the genes or chromosomes and are inherited."),
], LONGA=[
("21.2", "medium", "State Mendel's laws of inheritance and explain a monohybrid cross.", "مینڈل کے قوانینِ وراثت بیان کیجیے اور مونوہائبرڈ کراس کی وضاحت کیجیے۔",
 "Gregor Mendel, the father of genetics, worked out the basic laws of inheritance from his experiments on pea plants. (1) The law of segregation states that the two alleles of a character separate during gamete formation, so each gamete carries only one allele. (2) The law of independent assortment states that the alleles of different characters are inherited independently of one another. A monohybrid cross follows a single character. For example, crossing a pure tall pea plant (TT) with a pure short one (tt): all the first-generation (F1) plants are tall (Tt), because tall (T) is dominant over short (t). When these F1 plants are self-crossed, the second generation (F2) shows both tall and short plants in a ratio of about 3 tall : 1 short, and the genotype ratio is 1 TT : 2 Tt : 1 tt. This shows how dominant and recessive alleles are passed on and how a hidden recessive trait can reappear."),
], LONGB=[
("21.1", "medium", "Describe the cell cycle and the significance of mitosis and meiosis.", "خلیاتی چکر اور مائٹوسس و میوسس کی اہمیت بیان کیجیے۔",
 "The cell cycle is the sequence of events by which a cell grows and divides. It has two main phases: interphase, the longer phase in which the cell grows, carries out its functions and copies (replicates) its DNA; and the division phase (M phase), in which the nucleus and then the cytoplasm divide. There are two kinds of nuclear division. Mitosis produces two daughter cells that are genetically identical to the parent and have the same diploid chromosome number; it takes place in body (somatic) cells and is essential for growth, repair and replacement of worn-out cells, and for asexual reproduction. Meiosis produces four daughter cells (gametes) that have half the chromosome number (haploid) and show genetic variation because of crossing over and the random assortment of chromosomes; it takes place in the reproductive organs. The significance of mitosis is that it keeps the chromosome number constant and allows organisms to grow and heal, while the significance of meiosis is that it halves the chromosome number so that it is restored at fertilization and that it creates the variation on which evolution depends."),
])

# ───────────── Chapter 22: Biotechnology ─────────────
U[22] = dict(MCQ=[
("22.1", "easy", "The use of living organisms or their products for human benefit is called:", "انسانی فائدے کے لیے جانداروں یا ان کی پیداوار کا استعمال کہلاتا ہے:",
 ["biotechnology", "biochemistry", "ecology", "taxonomy"], ["بایوٹیکنالوجی", "بایوکیمسٹری", "ایکولوجی", "ٹیکسونومی"],
 "Biotechnology uses organisms/their products for our benefit."),
("22.2", "easy", "Cutting and joining DNA from different sources to make new combinations is called:", "مختلف ذرائع سے ⟨DNA⟩ کو کاٹ کر جوڑنا تاکہ نئے امتزاج بنیں، کہلاتا ہے:",
 ["genetic engineering", "fermentation", "pollination", "digestion"], ["جینیٹک انجینئرنگ", "تخمیر", "زیرہ افشانی", "ہاضمہ"],
 "Genetic engineering (recombinant DNA) makes new gene combinations."),
("22.4", "easy", "The breakdown of sugars by microorganisms, as used to make bread and alcohol, is called:", "روٹی اور الکوحل بنانے میں استعمال ہونے والا جراثیم کے ذریعے شکر کا انحطاط کہلاتا ہے:",
 ["fermentation", "respiration", "transpiration", "excretion"], ["تخمیر (فرمینٹیشن)", "تنفس", "ٹرانسپیریشن", "اخراج"],
 "Fermentation by yeast makes bread rise and produces alcohol."),
("22.3", "medium", "The human hormone insulin is now produced on a large scale using:", "انسانی ہارمون انسولین اب بڑے پیمانے پر کس کے ذریعے بنایا جاتا ہے؟",
 ["genetically engineered bacteria", "cow's milk", "plant leaves", "sea water"], ["جینیاتی طور پر تبدیل شدہ بیکٹیریا", "گائے کے دودھ", "پودوں کے پتوں", "سمندری پانی"],
 "The human insulin gene is inserted into bacteria to make insulin."),
], SHORT=[
("22.1", "easy", "What is biotechnology? Give two examples.", "بایوٹیکنالوجی کیا ہے؟ دو مثالیں دیجیے۔",
 "Biotechnology is the use of living organisms, or substances obtained from them, to make useful products or carry out useful processes for the benefit of mankind. Examples include making bread, cheese, yoghurt and alcohol using microbes; producing antibiotics, vaccines and insulin; and improving crops and animals through genetic methods."),
("22.2", "medium", "What is genetic engineering?", "جینیٹک انجینئرنگ کیا ہے؟",
 "Genetic engineering is the technique of changing the genetic material (DNA) of an organism by cutting out a desired gene from one organism and inserting it into another, so that the second organism gains a new, useful characteristic. For example, the human gene for insulin is inserted into bacteria so that they produce human insulin. It is also called recombinant DNA technology."),
("22.3", "medium", "Write two uses of biotechnology in medicine.", "طب میں بایوٹیکنالوجی کے دو استعمال لکھیے۔",
 "In medicine, biotechnology is used to produce human insulin, growth hormone and other medicines using genetically engineered bacteria; to make vaccines and antibiotics; to diagnose and treat genetic diseases (gene therapy); and in DNA fingerprinting for identification. It has made many life-saving drugs cheaper and widely available."),
], LONGA=[
("22.2", "medium", "Describe the main steps of genetic engineering and give its applications.", "جینیٹک انجینئرنگ کے بنیادی مراحل اور اس کے استعمال بیان کیجیے۔",
 "Genetic engineering changes an organism's DNA to give it a useful new trait. Its main steps are: (1) the desired gene (for example the human insulin gene) is cut out of the source DNA using special 'molecular scissors' called restriction enzymes; (2) a carrier of DNA called a vector, usually a bacterial plasmid, is cut with the same enzyme; (3) the gene is joined (spliced) into the plasmid using the enzyme DNA ligase, forming recombinant DNA; (4) the recombinant plasmid is put into a host cell, usually a bacterium; and (5) the host multiplies, and as it grows it reads the new gene and produces the desired protein, which is then collected and purified. Applications are wide: in medicine, making human insulin, growth hormone, vaccines and medicines; in agriculture, producing genetically modified crops that resist pests, disease or drought and give higher yields; in industry, making enzymes and chemicals; and in research and forensic science (DNA fingerprinting). Genetic engineering is one of the most powerful tools of modern biology, though it also raises ethical and safety concerns."),
], LONGB=[
("22.4", "medium", "What is fermentation? Describe its importance and some products made by it.", "تخمیر (فرمینٹیشن) کیا ہے؟ اس کی اہمیت اور اس سے بننے والی چند پیداوار بیان کیجیے۔",
 "Fermentation is the breakdown of sugars and other organic substances by microorganisms (such as yeasts and bacteria) in the absence of oxygen (anaerobically), releasing energy and producing useful substances. It has been used for thousands of years and is now the basis of a large biotechnology industry. In baking, yeast ferments the sugars in dough, producing carbon dioxide that makes the bread rise, and a little alcohol that evaporates on baking. In brewing, yeast ferments sugars to produce alcohol. Bacteria ferment milk to make yoghurt and cheese, and others produce vinegar (acetic acid). On an industrial scale, fermentation in large vessels (fermenters) is used to make antibiotics such as penicillin, organic acids such as citric acid, enzymes, vitamins, and single-cell protein for food. Fermentation is important because it turns cheap raw materials into valuable foods and medicines using living microbes, and it is a clean, renewable process central to modern biotechnology."),
])

# ───────────── Chapter 23: Evolution ─────────────
U[23] = dict(MCQ=[
("23.1", "easy", "The gradual change in living organisms over a very long period of time is called:", "بہت طویل عرصے میں جانداروں میں بتدریج تبدیلی کہلاتی ہے:",
 ["evolution", "respiration", "digestion", "homeostasis"], ["ارتقا (ایولوشن)", "تنفس", "ہاضمہ", "ہومیوسٹیسس"],
 "Evolution is gradual change in organisms over time."),
("23.3", "easy", "The theory of evolution by natural selection was proposed by:", "قدرتی انتخاب کے ذریعے ارتقا کا نظریہ کس نے پیش کیا؟",
 ["Charles Darwin", "Gregor Mendel", "Lamarck", "Aristotle"], ["چارلس ڈارون", "گریگر مینڈل", "لامارک", "ارسطو"],
 "Darwin proposed natural selection; Lamarck proposed an earlier idea."),
("23.2", "medium", "The preserved remains or impressions of ancient organisms are called:", "قدیم جانداروں کے محفوظ بقایا یا نشانات کہلاتے ہیں:",
 ["fossils", "cells", "genes", "spores"], ["فوسلز (رکازات)", "خلیے", "جینز", "اسپورز"],
 "Fossils provide direct evidence for evolution."),
("23.3", "medium", "According to natural selection, the organisms that survive and reproduce are the ones that are:", "قدرتی انتخاب کے مطابق زندہ رہ کر تولید کرنے والے وہ جاندار ہوتے ہیں جو:",
 ["best adapted to the environment", "largest in size", "oldest", "fewest in number"], ["ماحول سے بہترین ہم آہنگ ہوں", "سب سے بڑے ہوں", "سب سے پرانے ہوں", "سب سے کم تعداد میں ہوں"],
 "'Survival of the fittest' — the best adapted survive."),
], SHORT=[
("23.1", "easy", "What is meant by evolution?", "ارتقا سے کیا مراد ہے؟",
 "Evolution is the slow, gradual change in the inherited characteristics of populations of living organisms over many generations and very long periods of time. Through evolution, new species arise from earlier ones, and the great variety of life on Earth has developed from simple common ancestors."),
("23.2", "medium", "How do fossils provide evidence for evolution?", "فوسلز ارتقا کا ثبوت کیسے فراہم کرتے ہیں؟",
 "Fossils are the preserved remains or impressions of organisms that lived long ago. By studying fossils in rock layers of different ages, scientists can see how living things have changed over time — simpler forms appear in older rocks and more complex forms in newer ones — and can trace lines of descent (for example, the evolution of the horse). Fossils thus give direct, dated evidence that organisms have evolved."),
("23.3", "medium", "State the main points of Darwin's theory of natural selection.", "ڈارون کے نظریۂ قدرتی انتخاب کے اہم نکات بیان کیجیے۔",
 "Darwin's theory of natural selection has these main points: organisms produce more offspring than can survive; there is variation among individuals; individuals must struggle for limited resources (struggle for existence); those with favourable variations are better adapted and more likely to survive and reproduce (survival of the fittest); and these useful variations are passed on to the offspring, so that over many generations the population changes and new species may arise."),
], LONGA=[
("23.3", "medium", "Explain Darwin's theory of evolution by natural selection.", "ڈارون کے نظریۂ ارتقا بذریعہ قدرتی انتخاب کی وضاحت کیجیے۔",
 "Charles Darwin, in his book 'On the Origin of Species', explained how living things evolve by the process of natural selection. His reasoning runs as follows. (1) Overproduction: every kind of organism produces far more offspring than can possibly survive. (2) Variation: the individuals of a species are not identical but show small inherited differences. (3) Struggle for existence: because food, space and other resources are limited, the individuals must compete to survive. (4) Survival of the fittest: those individuals whose variations make them better suited (adapted) to their environment are more likely to survive and reproduce, while the less fit tend to die out. (5) Inheritance of useful variations: the survivors pass their favourable characteristics to their offspring. Over very many generations these small changes accumulate, the population gradually changes, and eventually new species are formed. Natural selection, acting on inherited variation over long periods, is therefore the main mechanism of evolution, and it explains why organisms are so well adapted to their surroundings."),
], LONGB=[
("23.2", "medium", "Describe the different lines of evidence that support the theory of evolution.", "ارتقا کے نظریے کی تائید کرنے والے مختلف شواہد بیان کیجیے۔",
 "Several independent lines of evidence support evolution. (1) Fossil evidence: fossils in rock layers of increasing age show a sequence from simpler to more complex organisms and reveal transitional forms, tracing the descent of modern species. (2) Comparative anatomy: many animals share the same basic structure; for example, the forelimbs of humans, whales, bats and horses have the same arrangement of bones (homologous organs), suggesting a common ancestor. Vestigial organs (such as the human appendix) are remains of structures useful in ancestors. (3) Embryological evidence: the early embryos of different vertebrates look remarkably alike, suggesting shared ancestry. (4) Evidence from cells and molecules: all living things use the same kind of DNA code and similar proteins, and the more closely related two species are, the more similar their DNA — strong evidence of common descent. (5) Evidence from artificial selection and observed changes, such as the development of pesticide-resistant insects and antibiotic-resistant bacteria, shows evolution happening in short times. Together these different and agreeing lines of evidence strongly support the theory that living things have evolved from common ancestors."),
])

# ───────────── Chapter 24: Ecosystem and Ecology ─────────────
U[24] = dict(MCQ=[
("24.1", "easy", "A community of living organisms together with their non-living environment is called a/an:", "جانداروں کی جماعت اپنے غیر جاندار ماحول سمیت کہلاتی ہے:",
 ["ecosystem", "population", "species", "biome only"], ["ایکوسسٹم (ماحولی نظام)", "آبادی", "نوع", "صرف بایوم"],
 "An ecosystem = living community + its physical environment."),
("24.2", "easy", "Green plants in a food chain are called:", "فوڈ چین میں سبز پودے کہلاتے ہیں:",
 ["producers", "consumers", "decomposers", "predators"], ["پیدا کنندہ (پروڈیوسرز)", "صارفین", "گلن خور", "شکاری"],
 "Producers (green plants) make food by photosynthesis."),
("24.2", "medium", "Organisms that break down dead matter and recycle nutrients are called:", "مردہ مادے کو توڑ کر غذائی اجزا دوبارہ گردش میں لانے والے جاندار کہلاتے ہیں:",
 ["decomposers", "producers", "herbivores", "carnivores"], ["گلن خور (ڈی کمپوزرز)", "پیدا کنندہ", "سبزی خور", "گوشت خور"],
 "Decomposers (bacteria, fungi) recycle nutrients."),
("24.2", "medium", "At each step of a food chain, the amount of energy available:", "فوڈ چین کے ہر مرحلے پر دستیاب توانائی کی مقدار:",
 ["decreases", "increases", "stays the same", "becomes zero at once"], ["کم ہوتی ہے", "بڑھتی ہے", "یکساں رہتی ہے", "فوراً صفر ہو جاتی ہے"],
 "Energy is lost (mostly as heat) at each trophic level."),
], SHORT=[
("24.1", "easy", "Define ecosystem and name its two main components.", "ایکوسسٹم کی تعریف کیجیے اور اس کے دو بنیادی اجزا کے نام لکھیے۔",
 "An ecosystem is a natural unit in which living organisms (the community) interact with one another and with their non-living (physical) environment. Its two main components are the biotic (living) component — producers, consumers and decomposers — and the abiotic (non-living) component — such as light, water, air, soil and temperature."),
("24.2", "medium", "What is a food chain? Give an example.", "فوڈ چین کیا ہے؟ ایک مثال دیجیے۔",
 "A food chain is a sequence that shows how food energy passes from one organism to the next in an ecosystem, each feeding on the one before it. For example: grass → grasshopper → frog → snake → hawk. Here grass is the producer, and the animals are consumers at successive levels; energy flows from the Sun through the producers to the consumers."),
("24.3", "medium", "Why is the carbon cycle important?", "کاربن سائیکل کیوں اہم ہے؟",
 "The carbon cycle keeps the amount of carbon circulating between the air, living things and the soil roughly balanced. Carbon dioxide is taken from the air by plants in photosynthesis and returned by respiration, decay and the burning of fuels. This cycle provides the carbon that all living things are made of and keeps the level of carbon dioxide (a greenhouse gas) in balance, which affects the climate."),
], LONGA=[
("24.2", "medium", "Describe the flow of energy through an ecosystem (food chains, food webs and trophic levels).", "ایکوسسٹم میں توانائی کا بہاؤ (فوڈ چین، فوڈ ویب اور ٹرافک لیول) بیان کیجیے۔",
 "The ultimate source of energy for almost every ecosystem is the Sun. Green plants (producers) capture a small part of the sunlight and store it as chemical energy in food during photosynthesis. This energy then passes to other organisms along a food chain: producers → primary consumers (herbivores) → secondary consumers (carnivores) → top consumers. Each feeding step is called a trophic level. In nature, organisms usually have several food sources, so many food chains cross and interconnect to form a food web, which makes the ecosystem more stable. The flow of energy is one-way: at each trophic level most of the energy (about 90%) is lost as heat through respiration and life activities, and only about 10% is passed on to the next level. This is why food chains are usually short and why there are far fewer top consumers than producers (shown by the pyramid of energy). Decomposers break down dead organisms and release the stored energy and nutrients back to the environment. Thus energy flows through and is gradually lost from the ecosystem, while nutrients are recycled."),
], LONGB=[
("24.3", "medium", "Describe the carbon cycle and the nitrogen cycle in nature.", "فطرت میں کاربن سائیکل اور نائٹروجن سائیکل بیان کیجیے۔",
 "Nutrients are used again and again in nature through biogeochemical cycles. In the carbon cycle, carbon dioxide from the air is taken in by green plants during photosynthesis and built into food (carbon compounds); animals get this carbon by eating plants. Carbon dioxide is returned to the air by the respiration of plants and animals, by the decay of dead organisms (through decomposers), and by the burning of wood and fossil fuels. This keeps the carbon circulating between the air, living things and the earth. In the nitrogen cycle, the plentiful nitrogen gas of the air cannot be used directly by most organisms. Nitrogen-fixing bacteria (in the soil and in the root nodules of legumes) and lightning convert it into nitrates, which plants absorb to make proteins; animals get nitrogen by eating plants. When organisms die or excrete waste, decomposers return the nitrogen to the soil as ammonia, which nitrifying bacteria change back to nitrates, while denitrifying bacteria release some nitrogen gas back to the air. Both cycles are essential because they keep recycling the carbon and nitrogen that all living things need, so that these elements are never used up."),
])

# ───────────── Chapter 25: Man and his Environment ─────────────
U[25] = dict(MCQ=[
("25.2", "easy", "The addition of harmful substances to the environment is called:", "ماحول میں مضر مادوں کی شمولیت کہلاتی ہے:",
 ["pollution", "conservation", "recycling", "respiration"], ["آلودگی (پولوشن)", "تحفظ", "ری سائیکلنگ", "تنفس"],
 "Pollution is the addition of harmful substances to the environment."),
("25.3", "easy", "The cutting down of forests on a large scale is called:", "بڑے پیمانے پر جنگلات کی کٹائی کہلاتی ہے:",
 ["deforestation", "afforestation", "irrigation", "fertilization"], ["جنگلات کی کٹائی (ڈیفارسٹیشن)", "شجرکاری", "آبپاشی", "کھاد ڈالنا"],
 "Deforestation is large-scale clearing of forests."),
("25.3", "medium", "The variety of all living species in an area is called its:", "کسی علاقے میں تمام جانداروں کی اقسام کی کثرت کہلاتی ہے:",
 ["biodiversity", "population", "community", "ecosystem"], ["حیاتیاتی تنوع (بایوڈائیورسٹی)", "آبادی", "جماعت", "ایکوسسٹم"],
 "Biodiversity = the variety of living species."),
("25.2", "medium", "A major gas responsible for global warming is:", "عالمی حدت (گلوبل وارمنگ) کے لیے ذمہ دار ایک بڑی گیس ہے:",
 ["carbon dioxide", "oxygen", "nitrogen", "helium"], ["کاربن ڈائی آکسائیڈ", "آکسیجن", "نائٹروجن", "ہیلیم"],
 "CO₂ is the main greenhouse gas driving global warming."),
], SHORT=[
("25.1", "easy", "How does a rapidly growing human population affect the environment?", "تیزی سے بڑھتی انسانی آبادی ماحول کو کیسے متاثر کرتی ہے؟",
 "A rapidly growing population needs more food, water, land, energy and housing. This leads to over-use of natural resources, cutting of forests for farmland and fuel, more waste and pollution, loss of wildlife habitats and biodiversity, and greater pressure on water and food supplies. If growth is not controlled, it damages the environment and lowers the quality of life."),
("25.2", "medium", "Write two effects of air pollution and one way to control it.", "ہوا کی آلودگی کے دو اثرات اور اس پر قابو پانے کا ایک طریقہ لکھیے۔",
 "Air pollution causes breathing and lung diseases in people, acid rain that damages buildings, forests and lakes, and the build-up of greenhouse gases that leads to global warming and climate change. It can be controlled by using cleaner and renewable energy, fitting filters and catalytic converters to factories and vehicles, planting trees, and reducing the burning of fossil fuels."),
("25.3", "medium", "What is conservation? Why is it important?", "تحفظ (کنزرویشن) کیا ہے؟ یہ کیوں اہم ہے؟",
 "Conservation is the careful protection, wise use and management of natural resources — such as forests, water, soil, wildlife and energy — so that they are not wasted or destroyed and remain available for the future. It is important because it preserves biodiversity, keeps ecosystems and the climate in balance, prevents the extinction of species, and ensures that future generations have the resources they need."),
], LONGA=[
("25.2", "medium", "Describe the main types of environmental pollution, their causes and effects.", "ماحولیاتی آلودگی کی بڑی اقسام، ان کے اسباب اور اثرات بیان کیجیے۔",
 "Environmental pollution is the addition of harmful substances to the environment, and it is of several kinds. Air pollution is caused by smoke and gases from vehicles, factories and the burning of fuels; it causes breathing diseases, acid rain, and global warming through greenhouse gases. Water pollution is caused by sewage, industrial waste, fertilizers, pesticides and oil spills; it spreads water-borne diseases, kills fish and aquatic life, and contaminates drinking water. Land (soil) pollution is caused by solid waste, plastics, chemicals and excessive use of fertilizers and pesticides; it reduces soil fertility and harms crops and health. Noise pollution from traffic, machines and loudspeakers causes stress, sleeplessness and hearing problems. The common effects of pollution are harm to human health, destruction of plants and wildlife, loss of biodiversity, and damage to the climate and natural balance. Pollution can be reduced by treating waste, using clean energy, recycling, planting trees and enforcing environmental laws. Controlling pollution is essential for a healthy environment and the survival of life."),
], LONGB=[
("25.4", "medium", "Explain the importance of biodiversity and the ways to conserve the environment.", "حیاتیاتی تنوع کی اہمیت اور ماحول کے تحفظ کے طریقے بیان کیجیے۔",
 "Biodiversity is the variety of all the different species of living things in an area or on the Earth. It is important because every species has a role in its ecosystem; biodiversity keeps food webs and natural cycles working, provides us with food, medicines, timber, fibres and many raw materials, keeps the soil, water and climate in balance, and gives nature its beauty and stability. The loss of biodiversity, through the extinction of species, weakens ecosystems and removes resources we may need in future. Human activities such as deforestation, pollution, over-hunting, over-fishing and the destruction of habitats are reducing biodiversity rapidly. The environment can be conserved by: protecting forests and planting new trees (afforestation); setting up national parks and wildlife sanctuaries to protect endangered species; controlling pollution and treating waste; using resources wisely and recycling; controlling population growth; and making and enforcing laws to protect nature. Education and public awareness are also vital. Conserving biodiversity and the environment ensures a healthy planet for ourselves and for future generations."),
])
