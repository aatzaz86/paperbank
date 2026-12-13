# -*- coding: utf-8 -*-
"""Sindh boards Chemistry XII (HSSC-II) — standard HSSC-II Chemistry content (chapters 13-24), complementing the Sindh XI
book (which covered physical chemistry). Chapter numbering to be verified against the ZUEB Grade XII Chemistry syllabus
2025. Written in our own words; every item carries English and Urdu (⟨ ⟩ = text that reads LTR).
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT (4 marks): (sec, diff, q, q_ur, ans)
LONGA / LONGB (8 marks each): (sec, diff, q, q_ur, ans)"""

U = {}

# ───────────── Chapter 13: Periodic Classification and Periodicity ─────────────
U[13] = dict(MCQ=[
("13.1", "easy", "The modern periodic law states that the properties of elements are a periodic function of their:", "جدید دوری قانون کے مطابق عناصر کی خصوصیات کس کا دوری تفاعل ہیں؟",
 ["atomic number", "atomic mass", "number of neutrons", "density"], ["جوہری نمبر", "جوہری کمیت", "نیوٹرونوں کی تعداد", "کثافت"],
 "Modern periodic law: properties are a periodic function of atomic number."),
("13.1", "easy", "The horizontal rows of the periodic table are called:", "جدول کی افقی قطاریں کہلاتی ہیں:",
 ["periods", "groups", "blocks", "families"], ["پیریڈ", "گروپ", "بلاک", "خاندان"],
 "Rows are periods; vertical columns are groups."),
("13.3", "medium", "Across a period from left to right, the atomic radius generally:", "پیریڈ میں بائیں سے دائیں جوہری رداس عموماً:",
 ["decreases", "increases", "stays the same", "first increases then decreases"], ["کم ہوتا ہے", "بڑھتا ہے", "یکساں رہتا ہے", "پہلے بڑھتا پھر کم"],
 "Increasing nuclear charge pulls electrons in, so radius decreases."),
("13.4", "medium", "Down a group, the ionization energy generally:", "گروپ میں نیچے کی طرف آئنائزیشن انرجی عموماً:",
 ["decreases", "increases", "stays constant", "becomes zero"], ["کم ہوتی ہے", "بڑھتی ہے", "مستقل رہتی ہے", "صفر ہو جاتی ہے"],
 "Outer electrons get farther and more shielded, so easier to remove."),
], SHORT=[
("13.1", "easy", "State the modern periodic law.", "جدید دوری قانون بیان کیجیے۔",
 "The modern periodic law states that the physical and chemical properties of elements are a periodic function of their atomic numbers. When elements are arranged in order of increasing atomic number, elements with similar properties recur at regular intervals."),
("13.3", "medium", "Define atomic radius and state how it varies in a period and a group.", "جوہری رداس کی تعریف کیجیے اور بتائیے کہ یہ پیریڈ اور گروپ میں کیسے بدلتا ہے۔",
 "Atomic radius is the distance from the centre of the nucleus to the outermost shell of electrons. Across a period (left to right) it decreases because the increasing nuclear charge pulls the electrons closer. Down a group it increases because new shells are added, so the outer electrons are farther from the nucleus."),
("13.4", "medium", "Define ionization energy and electronegativity.", "آئنائزیشن انرجی اور برقی منفیت کی تعریف کیجیے۔",
 "Ionization energy is the minimum energy needed to remove the most loosely bound electron from an isolated gaseous atom. Electronegativity is the tendency of an atom to attract the shared pair of electrons towards itself in a covalent bond. Both generally increase across a period and decrease down a group."),
], LONGA=[
("13.2", "medium", "Discuss the periodic trends in atomic radius, ionization energy and electronegativity across a period and down a group, with reasons.", "پیریڈ میں اور گروپ میں جوہری رداس، آئنائزیشن انرجی اور برقی منفیت کے دوری رجحانات وجوہات کے ساتھ بیان کیجیے۔",
 "Periodic properties change in a regular way. (1) Atomic radius: across a period it decreases, because the nuclear charge increases while electrons are added to the same shell, pulling them in; down a group it increases, because each element has an extra shell. (2) Ionization energy: across a period it increases, as the stronger nuclear pull and smaller size make electron removal harder; down a group it decreases, as the outer electron is farther and more shielded. (3) Electronegativity: across a period it increases (smaller size, greater pull on bonding electrons); down a group it decreases (larger size, more shielding). These trends arise from the balance between nuclear charge, distance and shielding, and they explain why metals (low IE, low electronegativity) are on the left and non-metals on the right."),
], LONGB=[
("13.1", "medium", "Describe the main features of the long form of the periodic table and the division into s, p, d and f blocks.", "دوری جدول کی طویل صورت کی اہم خصوصیات اور ⟨s, p, d, f⟩ بلاکس میں تقسیم بیان کیجیے۔",
 "The long form of the periodic table arranges elements in order of increasing atomic number in seven horizontal periods and eighteen vertical groups. Elements in the same group have the same number of valence electrons and similar chemical properties. The table is divided into four blocks according to the subshell in which the last electron enters: the s-block (Groups IA and IIA), whose elements are reactive metals; the p-block (Groups IIIA to VIIIA), containing metals, metalloids and non-metals; the d-block (the transition elements between s- and p-blocks), which are metals with variable valency and coloured ions; and the f-block (the lanthanides and actinides placed at the bottom). Metals lie on the left, non-metals on the upper right, with metalloids along the dividing line. This arrangement groups elements with similar electronic configurations and properties together."),
])

# ───────────── Chapter 14: s-Block Elements ─────────────
U[14] = dict(MCQ=[
("14.2", "easy", "The alkali metals belong to group:", "الکلائی دھاتیں کس گروپ سے تعلق رکھتی ہیں؟",
 ["IA", "IIA", "VIIA", "VIIIA"], ["⟨IA⟩", "⟨IIA⟩", "⟨VIIA⟩", "⟨VIIIA⟩"],
 "Group IA = alkali metals (Li, Na, K...)."),
("14.1", "easy", "The s-block elements are generally:", "⟨s⟩ بلاک کے عناصر عموماً ہوتے ہیں:",
 ["reactive metals", "non-metals", "noble gases", "metalloids"], ["فعال دھاتیں", "غیر دھاتیں", "نوبل گیسیں", "میٹلائیڈز"],
 "s-block elements are soft, reactive metals."),
("14.2", "medium", "When an alkali metal reacts with water, it produces:", "جب الکلائی دھات پانی سے تعامل کرے تو پیدا ہوتی ہے:",
 ["hydrogen gas and a hydroxide", "oxygen gas", "a carbonate", "chlorine gas"], ["ہائیڈروجن گیس اور ہائیڈرو آکسائیڈ", "آکسیجن گیس", "کاربونیٹ", "کلورین گیس"],
 "2Na + 2H₂O → 2NaOH + H₂."),
("14.3", "medium", "The element responsible for the hardness of water (along with magnesium) is:", "پانی کی سختی کے لیے (میگنیشیم کے ساتھ) ذمہ دار عنصر ہے:",
 ["calcium", "sodium", "potassium", "lithium"], ["کیلشیم", "سوڈیم", "پوٹاشیم", "لیتھیم"],
 "Ca²⁺ and Mg²⁺ ions cause hardness of water."),
], SHORT=[
("14.1", "easy", "Write any three general characteristics of the alkali metals.", "الکلائی دھاتوں کی کوئی تین عمومی خصوصیات لکھیے۔",
 "Alkali metals (Group IA) are soft, silvery metals that can be cut with a knife; they have low melting points and densities; they have one valence electron and show +1 valency; they are highly reactive, especially with water and air, and are therefore stored under kerosene oil; and they give characteristic flame colours."),
("14.3", "medium", "Why are Group IIA elements called alkaline earth metals?", "گروپ ⟨IIA⟩ عناصر کو الکلائن ارتھ دھاتیں کیوں کہتے ہیں؟",
 "They are called alkaline earth metals because their oxides and hydroxides are alkaline (basic) in nature, like the alkalis, and these oxides were historically called 'earths' because they are found in the earth's crust and are stable to heat. Examples are calcium, magnesium and barium."),
("14.2", "medium", "Why are alkali metals stored under kerosene oil?", "الکلائی دھاتوں کو مٹی کے تیل میں کیوں رکھا جاتا ہے؟",
 "Alkali metals are extremely reactive and react vigorously with the moisture and oxygen of the air, and violently with water. To protect them from reacting with air and moisture, they are stored under kerosene oil, with which they do not react."),
], LONGA=[
("14.2", "medium", "Compare the general properties of Group IA (alkali metals) and Group IIA (alkaline earth metals).", "گروپ ⟨IA⟩ (الکلائی دھاتیں) اور گروپ ⟨IIA⟩ (الکلائن ارتھ دھاتیں) کی عمومی خصوصیات کا موازنہ کیجیے۔",
 "Group IA (alkali metals) have one valence electron and show +1 valency, while Group IIA (alkaline earth metals) have two valence electrons and show +2 valency. Alkali metals are softer, have lower melting points and densities, and are more reactive than the corresponding alkaline earth metals, because losing one electron is easier than losing two and their atoms are larger. Both form basic oxides and hydroxides, but those of Group IIA are less soluble and less strongly basic. Both react with water to give hydrogen, but alkali metals react more violently. Both give flame colours. Down each group, reactivity increases as ionization energy falls. Overall, alkali metals are the most reactive metals, and alkaline earth metals are reactive but somewhat less so."),
], LONGB=[
("14.4", "medium", "Describe the preparation and uses of any one important s-block compound (e.g. sodium hydroxide or calcium carbonate).", "⟨s⟩ بلاک کے کسی ایک اہم مرکب (مثلاً سوڈیم ہائیڈرو آکسائیڈ یا کیلشیم کاربونیٹ) کی تیاری اور استعمال بیان کیجیے۔",
 "Sodium hydroxide (caustic soda, NaOH) is an important s-block compound. It is prepared on a large scale by the electrolysis of concentrated sodium chloride solution (brine) in a Nelson or diaphragm cell: at the cathode hydrogen is released and sodium hydroxide is formed in solution, while chlorine is released at the anode. The overall change is 2NaCl + 2H₂O → 2NaOH + H₂ + Cl₂. Sodium hydroxide is a white, deliquescent solid, very soluble in water, giving a strongly alkaline solution. Its uses include the manufacture of soap and detergents, paper, rayon and textiles, the refining of petroleum, the purification of bauxite for aluminium, and as a common laboratory base. Calcium carbonate (limestone) is another key compound, used in making cement, glass and quicklime, and in the extraction of iron."),
])

# ───────────── Chapter 15: p-Block Elements ─────────────
U[15] = dict(MCQ=[
("15.4", "easy", "The halogens belong to group:", "ہیلوجنز کا تعلق کس گروپ سے ہے؟",
 ["VIIA", "IA", "IIA", "VIIIA"], ["⟨VIIA⟩", "⟨IA⟩", "⟨IIA⟩", "⟨VIIIA⟩"],
 "Group VIIA = halogens (F, Cl, Br, I)."),
("15.4", "easy", "The noble gases are chemically:", "نوبل گیسیں کیمیائی طور پر ہیں:",
 ["very unreactive", "highly reactive", "strong acids", "strong bases"], ["انتہائی غیر فعال", "انتہائی فعال", "مضبوط تیزاب", "مضبوط باز"],
 "Noble gases have complete octets, so they are inert."),
("15.3", "medium", "The gas that turns moist litmus paper and is used in fertilizers, containing nitrogen, is:", "نم لٹمس کو متاثر کرنے والی اور کھادوں میں استعمال ہونے والی نائٹروجن پر مشتمل گیس ہے:",
 ["ammonia", "carbon dioxide", "chlorine", "oxygen"], ["امونیا", "کاربن ڈائی آکسائیڈ", "کلورین", "آکسیجن"],
 "Ammonia (NH₃) is basic and used to make fertilizers."),
("15.2", "medium", "The most abundant element of group IVA, essential to all living things, is:", "گروپ ⟨IVA⟩ کا سب سے وافر عنصر، جو تمام جانداروں کے لیے ضروری ہے:",
 ["carbon", "silicon", "tin", "lead"], ["کاربن", "سلیکون", "ٹن", "لیڈ"],
 "Carbon is the basis of all organic (living) matter."),
], SHORT=[
("15.4", "easy", "Why do noble gases show little chemical reactivity?", "نوبل گیسیں کم کیمیائی فعالیت کیوں دکھاتی ہیں؟",
 "Noble gases have completely filled outermost electron shells (a stable octet, or duplet for helium). Because their electronic configuration is already stable, they have little tendency to gain, lose or share electrons, so they are chemically very unreactive (inert)."),
("15.4", "medium", "Write any two properties of the halogens.", "ہیلوجنز کی کوئی دو خصوصیات لکھیے۔",
 "Halogens (Group VIIA) have seven valence electrons and show a valency of 1; they are highly reactive non-metals and strong oxidising agents; they exist as diatomic molecules (F₂, Cl₂, Br₂, I₂); their reactivity decreases down the group; and they react with metals to form salts (halides)."),
("15.3", "medium", "Write two uses of ammonia.", "امونیا کے دو استعمال لکھیے۔",
 "Ammonia is used mainly in the manufacture of nitrogenous fertilizers such as urea and ammonium sulphate; it is also used to make nitric acid, in refrigeration, in the manufacture of explosives and dyes, and as a cleaning agent."),
], LONGA=[
("15.1", "medium", "Describe the general characteristics and trends of the p-block elements.", "⟨p⟩ بلاک عناصر کی عمومی خصوصیات اور رجحانات بیان کیجیے۔",
 "The p-block consists of Groups IIIA to VIIIA, in which the last electron enters a p-subshell. It contains the widest variety of elements: metals (e.g. aluminium, tin, lead), metalloids (e.g. silicon, germanium) and non-metals (e.g. carbon, nitrogen, oxygen, the halogens and the noble gases). Across each period the metallic character decreases and non-metallic character increases, while down each group metallic character increases. These elements show variable oxidation states, and many form both covalent and ionic compounds. The group valency equals the number of valence electrons or eight minus it. The p-block includes life-essential non-metals and the inert noble gases, making it the most diverse block. Trends in atomic size, ionization energy and electronegativity follow the usual periodic pattern."),
], LONGB=[
("15.3", "medium", "Describe the industrial preparation of ammonia by the Haber process and its uses.", "ہیبر طریقے سے امونیا کی صنعتی تیاری اور اس کے استعمال بیان کیجیے۔",
 "Ammonia is made industrially by the Haber process, in which nitrogen (from air) and hydrogen (from natural gas) combine directly: N₂ + 3H₂ ⇌ 2NH₃ + heat. Because the reaction is reversible and exothermic with a decrease in the number of gas molecules, the best yield is obtained by using a moderately high temperature (about 400–450 °C, a compromise for a good rate), a high pressure (about 200 atmospheres, which favours the forward reaction), and a finely divided iron catalyst to speed up equilibrium. The ammonia formed is cooled and liquefied, and the unreacted gases are recycled. Ammonia is used mainly to make nitrogenous fertilizers (urea, ammonium nitrate and sulphate), to manufacture nitric acid, explosives, dyes and plastics, as a refrigerant, and as a cleaning agent. The Haber process is one of the most important industrial processes because it provides the fertilizers that feed much of the world."),
])

# ───────────── Chapter 16: Transition Elements ─────────────
U[16] = dict(MCQ=[
("16.1", "easy", "Transition elements are found in the ____ of the periodic table.", "عبوری عناصر دوری جدول کے کس حصے میں پائے جاتے ہیں؟",
 ["d-block", "s-block", "p-block", "f-block"], ["⟨d⟩ بلاک", "⟨s⟩ بلاک", "⟨p⟩ بلاک", "⟨f⟩ بلاک"],
 "Transition elements are the d-block metals."),
("16.2", "easy", "A characteristic property of transition metals is that they show:", "عبوری دھاتوں کی ایک خاص خصوصیت یہ ہے کہ وہ دکھاتی ہیں:",
 ["variable oxidation states", "only +1 valency", "no colour", "non-metallic behaviour"], ["متغیر تکسیدی حالتیں", "صرف ⟨+1⟩ ویلنسی", "بے رنگی", "غیر دھاتی رویہ"],
 "Variable oxidation states are typical of transition metals."),
("16.2", "medium", "Transition metal compounds are often coloured because of:", "عبوری دھاتوں کے مرکبات اکثر رنگین ہوتے ہیں کیونکہ:",
 ["partially filled d-orbitals", "complete octets", "high atomic mass", "low density"], ["جزوی طور پر بھرے ⟨d⟩ آربیٹلز", "مکمل آکٹیٹ", "زیادہ جوہری کمیت", "کم کثافت"],
 "d-d electronic transitions give colour."),
("16.3", "medium", "A compound in which a central metal ion is surrounded by ligands is called a:", "جس مرکب میں مرکزی دھاتی آئن کے گرد لیگنڈز ہوں وہ کہلاتا ہے:",
 ["complex (coordination) compound", "salt", "oxide", "hydride"], ["کمپلیکس (کوآرڈینیشن) مرکب", "نمک", "آکسائیڈ", "ہائیڈرائیڈ"],
 "Coordination compounds have ligands bonded to a central metal."),
], SHORT=[
("16.1", "easy", "What are transition elements?", "عبوری عناصر کیا ہیں؟",
 "Transition elements are the d-block metals in which the last electron enters a d-subshell, lying between the s-block and p-block of the periodic table. They are hard, dense metals with high melting points, and they typically show variable oxidation states, form coloured ions and complexes, and act as catalysts."),
("16.2", "medium", "Give any two characteristic properties of transition metals with reasons.", "عبوری دھاتوں کی کوئی دو خاص خصوصیات وجوہات کے ساتھ لکھیے۔",
 "Transition metals show variable oxidation states because, after the 4s electrons, the 3d electrons are also close in energy and can take part in bonding. Their compounds are usually coloured because of electronic transitions between partially filled d-orbitals (d-d transitions). They also act as good catalysts and form complex ions, both linked to their available d-orbitals."),
("16.4", "medium", "Write two uses of transition elements.", "عبوری عناصر کے دو استعمال لکھیے۔",
 "Transition elements and their compounds have many uses: iron is used to make steel and in construction; copper is used in electrical wiring; many transition metals (iron, nickel, platinum, vanadium) are used as catalysts in industry (e.g. iron in the Haber process); and their coloured compounds are used as pigments and dyes."),
], LONGA=[
("16.2", "medium", "Explain the characteristic properties of transition elements: variable oxidation states, colour and catalytic activity.", "عبوری عناصر کی خاص خصوصیات: متغیر تکسیدی حالتیں، رنگ اور محرکی فعالیت بیان کیجیے۔",
 "Transition elements show several characteristic properties arising from their partly filled d-orbitals. (1) Variable oxidation states: because the energies of the (n−1)d and ns electrons are close, a varying number of electrons can take part in bonding, so a transition metal can show several oxidation states (for example iron shows +2 and +3, manganese up to +7). (2) Colour: many transition metal ions are coloured because the d-orbitals are split into two energy levels in the presence of ligands, and electrons jumping between these levels (d-d transitions) absorb visible light, giving the complementary colour. Ions with empty or full d-orbitals (such as Zn²⁺) are colourless. (3) Catalytic activity: transition metals and their compounds act as good catalysts because they can provide a surface and can change oxidation state easily, offering an alternative path with lower activation energy (for example iron in the Haber process and vanadium(V) oxide in the Contact process). These properties make transition elements industrially very important."),
], LONGB=[
("16.3", "medium", "What are coordination (complex) compounds? Explain with examples the terms central metal ion, ligand and coordination number.", "کوآرڈینیشن (کمپلیکس) مرکبات کیا ہیں؟ مرکزی دھاتی آئن، لیگنڈ اور کوآرڈینیشن نمبر کی مثالوں سے وضاحت کیجیے۔",
 "A coordination (complex) compound is one in which a central metal atom or ion is bonded to a number of surrounding molecules or ions by coordinate (dative) bonds. The central metal ion is usually a transition metal ion that accepts electron pairs, for example Cu²⁺ in [Cu(NH₃)₄]²⁺. The groups that donate the electron pairs and surround the metal are called ligands; they may be neutral molecules (such as H₂O or NH₃) or ions (such as Cl⁻ or CN⁻). The coordination number is the total number of coordinate bonds the central metal ion forms with the ligands — for example, it is 4 in [Cu(NH₃)₄]²⁺ and 6 in [Fe(CN)₆]³⁻. Coordination compounds are often brightly coloured and are important in biology (haemoglobin, chlorophyll), in analysis and in industry. Their formation is a typical property of transition metals because of their available d-orbitals."),
])

# ───────────── Chapter 17: Fundamental Principles of Organic Chemistry ─────────────
U[17] = dict(MCQ=[
("17.1", "easy", "Organic chemistry is mainly the study of the compounds of:", "عضوی کیمیا بنیادی طور پر کس عنصر کے مرکبات کا مطالعہ ہے؟",
 ["carbon", "nitrogen", "oxygen", "silicon"], ["کاربن", "نائٹروجن", "آکسیجن", "سلیکون"],
 "Organic chemistry = chemistry of carbon compounds."),
("17.2", "easy", "The functional group present in alcohols is:", "الکوحلز میں موجود فنکشنل گروپ ہے:",
 ["–OH (hydroxyl)", "–COOH", "–CHO", "–NH₂"], ["⟨–OH⟩ (ہائیڈروکسل)", "⟨–COOH⟩", "⟨–CHO⟩", "⟨–NH₂⟩"],
 "Alcohols contain the hydroxyl (–OH) group."),
("17.3", "medium", "Compounds having the same molecular formula but different structures are called:", "جن مرکبات کا سالماتی فارمولا ایک جیسا مگر ساخت مختلف ہو وہ کہلاتے ہیں:",
 ["isomers", "isotopes", "allotropes", "homologues"], ["آئسومرز", "آئسوٹوپس", "ایلوٹروپس", "ہومولوگز"],
 "Isomers share a formula but differ in structure."),
("17.4", "medium", "A species having a carbon atom with a positive charge is called a:", "جس نوع میں کاربن پر مثبت چارج ہو وہ کہلاتی ہے:",
 ["carbocation", "carbanion", "free radical", "nucleophile"], ["کاربوکیٹائن", "کارب اینائن", "آزاد ریڈیکل", "نیوکلیوفائل"],
 "A carbocation is a positively charged carbon intermediate."),
], SHORT=[
("17.2", "easy", "What is a functional group? Give two examples.", "فنکشنل گروپ کیا ہے؟ دو مثالیں دیجیے۔",
 "A functional group is an atom or group of atoms that gives an organic compound its characteristic chemical properties. Examples include the hydroxyl group (–OH) in alcohols and the carboxyl group (–COOH) in carboxylic acids; others are –CHO (aldehydes) and –NH₂ (amines)."),
("17.3", "medium", "What is isomerism? Name any two types.", "آئسومریت کیا ہے؟ اس کی کوئی دو اقسام کے نام لکھیے۔",
 "Isomerism is the phenomenon in which two or more compounds have the same molecular formula but different structures or arrangements of atoms, and hence different properties. Types include chain (skeletal) isomerism, position isomerism, functional group isomerism, and (for 3D arrangement) geometric and optical isomerism."),
("17.4", "medium", "Differentiate between a nucleophile and an electrophile.", "نیوکلیوفائل اور الیکٹروفائل میں فرق کیجیے۔",
 "A nucleophile is a species that is electron-rich and seeks a positive centre; it donates an electron pair (e.g. OH⁻, NH₃, CN⁻). An electrophile is electron-deficient and seeks a negative centre; it accepts an electron pair (e.g. H⁺, NO₂⁺, carbocations). Nucleophiles attack positive carbon, electrophiles attack electron-rich sites."),
], LONGA=[
("17.1", "medium", "Why is carbon able to form a very large number of organic compounds? Explain catenation and tetravalency.", "کاربن اتنی بڑی تعداد میں عضوی مرکبات کیوں بناتا ہے؟ کیٹینیشن اور چار ویلنسی کی وضاحت کیجیے۔",
 "Carbon forms an enormous number of compounds because of two special features of its atom. First, carbon is tetravalent: it has four valence electrons and forms four strong covalent bonds, which lets it bond to four other atoms, including hydrogen, oxygen, nitrogen and halogens, in many combinations. Second, carbon shows catenation, the ability of its atoms to link with one another through strong C–C bonds to form long straight chains, branched chains and rings of almost any length. Carbon can also form single, double and triple bonds with itself and with other atoms. Because of tetravalency, catenation and the stability of C–C and C–H bonds, carbon gives rise to millions of organic compounds, including the complex molecules of living things — far more than any other element. Isomerism adds further variety, as one formula can represent several different compounds."),
], LONGB=[
("17.4", "medium", "Describe the common reaction intermediates in organic chemistry: carbocations, carbanions and free radicals.", "عضوی کیمیا کے عام تعاملی وسائط: کاربوکیٹائنز، کارب اینائنز اور آزاد ریڈیکلز بیان کیجیے۔",
 "During many organic reactions a covalent bond breaks and short-lived species called reaction intermediates are formed. A bond can break in two ways. In heterolytic fission both bonding electrons go to one atom, forming ions: if carbon keeps the electrons it becomes a negatively charged carbanion, and if it loses them it becomes a positively charged carbocation. A carbocation is electron-deficient and behaves as an electrophile, while a carbanion is electron-rich and behaves as a nucleophile; their stability depends on the attached groups. In homolytic fission the bond breaks evenly, each atom taking one electron, forming free radicals — species with an unpaired electron that are very reactive and take part in chain reactions (for example the chlorination of alkanes in sunlight). Recognising these intermediates helps explain the mechanisms and products of organic reactions."),
])

# ───────────── Chapter 18: Hydrocarbons ─────────────
U[18] = dict(MCQ=[
("18.1", "easy", "Saturated hydrocarbons containing only single bonds are called:", "صرف واحد بندھ رکھنے والے سیر شدہ ہائیڈروکاربن کہلاتے ہیں:",
 ["alkanes", "alkenes", "alkynes", "arenes"], ["الکینز", "الکینز (ایلکینز)", "الکائنز", "ایرینز"],
 "Alkanes (CₙH₂ₙ₊₂) have only single C–C bonds."),
("18.2", "easy", "The general formula of alkenes is:", "الکینز کا عمومی فارمولا ہے:",
 ["CₙH₂ₙ", "CₙH₂ₙ₊₂", "CₙH₂ₙ₋₂", "CₙHₙ"], ["⟨CₙH₂ₙ⟩", "⟨CₙH₂ₙ₊₂⟩", "⟨CₙH₂ₙ₋₂⟩", "⟨CₙHₙ⟩"],
 "Alkenes have one C=C double bond, formula CₙH₂ₙ."),
("18.3", "medium", "The simplest alkyne is:", "سادہ ترین الکائن ہے:",
 ["ethyne (acetylene)", "methane", "ethene", "benzene"], ["ایتھائن (ایسٹیلین)", "میتھین", "ایتھین", "بینزین"],
 "Ethyne (C₂H₂) has a C≡C triple bond."),
("18.1", "medium", "Alkanes mainly undergo which type of reaction?", "الکینز بنیادی طور پر کس قسم کے تعامل سے گزرتے ہیں؟",
 ["substitution", "addition", "elimination", "polymerization only"], ["استبدالی (سبسٹی ٹیوشن)", "اضافی (ایڈیشن)", "خارجی (ایلیمی نیشن)", "صرف پولیمرائزیشن"],
 "Being saturated, alkanes undergo substitution (e.g. halogenation)."),
], SHORT=[
("18.1", "easy", "Differentiate between saturated and unsaturated hydrocarbons.", "سیر شدہ اور غیر سیر شدہ ہائیڈروکاربن میں فرق کیجیے۔",
 "Saturated hydrocarbons (alkanes) contain only single C–C bonds and have the maximum number of hydrogen atoms; they are relatively unreactive and undergo substitution. Unsaturated hydrocarbons (alkenes and alkynes) contain at least one C=C double or C≡C triple bond, have fewer hydrogen atoms, and are more reactive, undergoing addition reactions."),
("18.2", "medium", "Why are alkenes more reactive than alkanes?", "الکینز، الکینز (ایلکینز) سے زیادہ فعال کیوں ہیں؟",
 "Alkenes are more reactive than alkanes because they contain a carbon–carbon double bond (C=C). The double bond has a weaker, more exposed pi (π) electron cloud that is readily attacked by electrophiles, so alkenes easily undergo addition reactions. Alkanes have only strong single bonds and are saturated, so they are much less reactive."),
("18.4", "medium", "What is meant by an aromatic hydrocarbon? Give an example.", "خوشبودار (ایرومیٹک) ہائیڈروکاربن سے کیا مراد ہے؟ ایک مثال دیجیے۔",
 "An aromatic hydrocarbon is a cyclic hydrocarbon containing a special stable ring of delocalised electrons, the best known example being benzene (C₆H₆). Such compounds are unusually stable and tend to undergo substitution rather than addition, despite being unsaturated."),
], LONGA=[
("18.2", "medium", "Describe the addition reactions of alkenes (with hydrogen, halogen, hydrogen halide and water).", "الکینز کے اضافی تعاملات (ہائیڈروجن، ہیلوجن، ہائیڈروجن ہیلائیڈ اور پانی کے ساتھ) بیان کیجیے۔",
 "Because of their reactive C=C double bond, alkenes readily undergo addition reactions in which the double bond opens and atoms add to the two carbons. (1) Addition of hydrogen (hydrogenation): in the presence of a nickel catalyst, an alkene adds hydrogen to give an alkane, e.g. CH₂=CH₂ + H₂ → CH₃–CH₃. (2) Addition of halogen: an alkene adds bromine or chlorine to give a dihalide, e.g. CH₂=CH₂ + Br₂ → CH₂Br–CH₂Br; the decolourising of bromine water is a test for unsaturation. (3) Addition of a hydrogen halide: e.g. CH₂=CH₂ + HBr → CH₃–CH₂Br, following Markownikov's rule for unsymmetrical alkenes. (4) Addition of water (hydration): in the presence of an acid catalyst, an alkene adds water to give an alcohol, e.g. CH₂=CH₂ + H₂O → CH₃CH₂OH. These addition reactions make alkenes important starting materials in industry."),
], LONGB=[
("18.1", "medium", "Describe the preparation and substitution (halogenation) reaction of alkanes.", "الکینز کی تیاری اور استبدالی (ہیلوجنیشن) تعامل بیان کیجیے۔",
 "Alkanes are saturated hydrocarbons. They can be prepared by: hydrogenation of alkenes or alkynes with a nickel catalyst (e.g. ethene + H₂ → ethane); reduction of alkyl halides (e.g. with zinc and acid); and in the laboratory by heating a sodium salt of a carboxylic acid with soda lime (decarboxylation), e.g. CH₃COONa + NaOH → CH₄ + Na₂CO₃. Because they have only strong single bonds, alkanes are fairly unreactive and mainly undergo substitution reactions. The most important is halogenation: in the presence of sunlight or UV light, an alkane reacts with chlorine or bromine, and hydrogen atoms are replaced one by one by halogen atoms through a free-radical chain mechanism, e.g. CH₄ + Cl₂ → CH₃Cl + HCl, and further to CH₂Cl₂, CHCl₃ and CCl₄. Alkanes also burn in excess oxygen (combustion) to give carbon dioxide and water with much heat, which makes them valuable fuels."),
])

# ───────────── Chapter 19: Alkyl Halides ─────────────
U[19] = dict(MCQ=[
("19.1", "easy", "An alkyl halide contains a halogen atom bonded to a/an:", "الکائل ہیلائیڈ میں ہیلوجن ایٹم جڑا ہوتا ہے:",
 ["saturated carbon", "double bond", "triple bond", "benzene ring only"], ["سیر شدہ کاربن سے", "دہری بندھ سے", "تہری بندھ سے", "صرف بینزین رِنگ سے"],
 "Alkyl halides: R–X, halogen on an sp³ (saturated) carbon."),
("19.3", "medium", "The replacement of a halogen by a nucleophile (e.g. OH⁻) in an alkyl halide is called:", "الکائل ہیلائیڈ میں ہیلوجن کی جگہ نیوکلیوفائل (مثلاً ⟨OH⁻⟩) کا آنا کہلاتا ہے:",
 ["nucleophilic substitution", "electrophilic addition", "elimination", "polymerization"], ["نیوکلیوفلک استبدال", "الیکٹروفلک اضافہ", "خارجی تعامل", "پولیمرائزیشن"],
 "R–X + OH⁻ → R–OH + X⁻ is nucleophilic substitution."),
("19.4", "medium", "Heating an alkyl halide with alcoholic KOH mainly produces a/an:", "الکائل ہیلائیڈ کو الکوحلی ⟨KOH⟩ کے ساتھ گرم کرنے پر بنتا ہے:",
 ["alkene", "alcohol", "alkane", "acid"], ["الکین", "الکوحل", "الکین (ایلکین)", "تیزاب"],
 "Alcoholic KOH causes elimination to give an alkene."),
("19.1", "easy", "The general formula of an alkyl halide is:", "الکائل ہیلائیڈ کا عمومی فارمولا ہے:",
 ["R–X", "R–OH", "R–CHO", "R–COOH"], ["⟨R–X⟩", "⟨R–OH⟩", "⟨R–CHO⟩", "⟨R–COOH⟩"],
 "R = alkyl group, X = halogen."),
], SHORT=[
("19.3", "easy", "What is a nucleophilic substitution reaction? Give an example.", "نیوکلیوفلک استبدالی تعامل کیا ہے؟ ایک مثال دیجیے۔",
 "In a nucleophilic substitution reaction an electron-rich nucleophile replaces a halogen (or other leaving group) attached to a carbon atom. For example, when bromoethane is warmed with aqueous KOH, the OH⁻ ion replaces Br⁻: CH₃CH₂Br + OH⁻ → CH₃CH₂OH + Br⁻, giving ethanol."),
("19.4", "medium", "Differentiate between substitution and elimination reactions of alkyl halides.", "الکائل ہیلائیڈز کے استبدالی اور خارجی تعاملات میں فرق کیجیے۔",
 "In substitution, a nucleophile replaces the halogen and the carbon skeleton is unchanged (e.g. with aqueous KOH an alkyl halide gives an alcohol). In elimination, a small molecule (HX) is removed and a double bond is formed (e.g. with alcoholic KOH an alkyl halide gives an alkene). Aqueous KOH favours substitution; alcoholic KOH favours elimination."),
("19.2", "medium", "How can an alkyl halide be prepared from an alcohol?", "الکوحل سے الکائل ہیلائیڈ کیسے تیار کیا جا سکتا ہے؟",
 "An alkyl halide can be prepared from an alcohol by replacing the –OH group with a halogen, for example by treating the alcohol with a hydrogen halide (HCl, HBr), or with reagents such as PCl₃, PCl₅ or SOCl₂: e.g. C₂H₅OH + HBr → C₂H₅Br + H₂O."),
], LONGA=[
("19.3", "medium", "Describe the nucleophilic substitution reactions of alkyl halides with examples.", "الکائل ہیلائیڈز کے نیوکلیوفلک استبدالی تعاملات مثالوں سے بیان کیجیے۔",
 "Alkyl halides (R–X) readily undergo nucleophilic substitution, because the carbon bonded to the halogen carries a partial positive charge (the halogen being more electronegative) and is attacked by electron-rich nucleophiles, which replace the halogen. Important examples are: with aqueous KOH or water, an alcohol is formed (R–X + OH⁻ → R–OH + X⁻); with alcoholic ammonia, an amine is formed (R–X + NH₃ → R–NH₂ + HX); with KCN, a nitrile is formed (R–X + CN⁻ → R–CN + X⁻), which adds a carbon to the chain; with alkoxides, an ether is formed (Williamson synthesis). The halogen leaves as a halide ion (the leaving group). These substitution reactions make alkyl halides very useful for converting one functional group into another in organic synthesis."),
], LONGB=[
("19.4", "medium", "Explain the elimination reaction of alkyl halides and compare it with substitution.", "الکائل ہیلائیڈز کے خارجی تعامل کی وضاحت کیجیے اور استبدال سے موازنہ کیجیے۔",
 "In an elimination reaction an alkyl halide loses a hydrogen halide (HX) and forms an alkene (C=C). This happens when an alkyl halide is heated with a strong base dissolved in alcohol (alcoholic KOH): the base removes a hydrogen from the carbon next to the one bearing the halogen, the halogen leaves as X⁻, and a double bond forms, e.g. CH₃CH₂Br + KOH(alc) → CH₂=CH₂ + KBr + H₂O. The same alkyl halide can instead undergo substitution if treated with aqueous KOH, giving an alcohol. The two reactions compete: substitution replaces the halogen with a nucleophile and keeps the skeleton saturated, while elimination removes HX and makes an unsaturated alkene. Conditions decide the main product — aqueous medium, weaker base and lower temperature favour substitution, whereas alcoholic medium, strong base and higher temperature favour elimination."),
])

# ───────────── Chapter 20: Alcohols, Phenols and Ethers ─────────────
U[20] = dict(MCQ=[
("20.1", "easy", "The functional group of alcohols is:", "الکوحلز کا فنکشنل گروپ ہے:",
 ["–OH", "–COOH", "–O–", "–CHO"], ["⟨–OH⟩", "⟨–COOH⟩", "⟨–O–⟩", "⟨–CHO⟩"],
 "Alcohols contain the hydroxyl (–OH) group."),
("20.1", "easy", "The alcohol present in alcoholic drinks is:", "الکوحلی مشروبات میں موجود الکوحل ہے:",
 ["ethanol", "methanol", "glycerol", "phenol"], ["ایتھانول", "میتھانول", "گلسرول", "فینول"],
 "Ethanol (C₂H₅OH) is the alcohol in beverages."),
("20.2", "medium", "Phenol consists of an –OH group attached directly to a:", "فینول میں ⟨–OH⟩ گروپ براہ راست جڑا ہوتا ہے:",
 ["benzene ring", "double bond", "triple bond", "carbonyl group"], ["بینزین رِنگ سے", "دہری بندھ سے", "تہری بندھ سے", "کاربونل گروپ سے"],
 "Phenol = C₆H₅OH, –OH on a benzene ring."),
("20.3", "medium", "The general formula of an ether is:", "ایتھر کا عمومی فارمولا ہے:",
 ["R–O–R'", "R–OH", "R–COOH", "R–CHO"], ["⟨R–O–R'⟩", "⟨R–OH⟩", "⟨R–COOH⟩", "⟨R–CHO⟩"],
 "Ethers have two alkyl/aryl groups joined by an oxygen (R–O–R')."),
], SHORT=[
("20.1", "easy", "Classify alcohols as primary, secondary and tertiary with an example of each.", "الکوحلز کو ابتدائی، ثانوی اور ثلاثی میں تقسیم کیجیے اور ہر ایک کی مثال دیجیے۔",
 "In a primary (1°) alcohol the –OH carbon is attached to one other carbon (e.g. ethanol, CH₃CH₂OH); in a secondary (2°) alcohol it is attached to two carbons (e.g. propan-2-ol); in a tertiary (3°) alcohol it is attached to three carbons (e.g. 2-methylpropan-2-ol). They differ in their ease of oxidation."),
("20.2", "medium", "Why is phenol acidic while alcohols are nearly neutral?", "فینول تیزابی کیوں ہے جبکہ الکوحلز تقریباً غیر جانبدار ہیں؟",
 "In phenol the –OH group is attached to a benzene ring, which draws electrons away and stabilises the phenoxide ion (C₆H₅O⁻) formed when the H⁺ is released; so phenol can donate a proton and is weakly acidic. In simple alcohols the –OH is attached to an alkyl group, which pushes electrons and does not stabilise the alkoxide ion, so alcohols are essentially neutral."),
("20.3", "medium", "Write two uses of ethanol.", "ایتھانول کے دو استعمال لکھیے۔",
 "Ethanol is used as a solvent for paints, varnishes, perfumes and medicines; as a fuel and fuel additive; as an antiseptic and in the preparation of other chemicals; and in alcoholic beverages. Methylated (denatured) ethanol is used industrially."),
], LONGA=[
("20.1", "medium", "Describe the important reactions of alcohols (with sodium, oxidation and dehydration).", "الکوحلز کے اہم تعاملات (سوڈیم کے ساتھ، تکسید اور آب کشی) بیان کیجیے۔",
 "Alcohols react through their –OH group. (1) Reaction with sodium: alcohols react with sodium metal to liberate hydrogen and form a sodium alkoxide, e.g. 2C₂H₅OH + 2Na → 2C₂H₅ONa + H₂; this shows the slightly acidic hydrogen of –OH. (2) Oxidation: primary alcohols are oxidised by acidified potassium dichromate first to aldehydes and then to carboxylic acids (e.g. ethanol → ethanal → ethanoic acid); secondary alcohols give ketones; tertiary alcohols resist oxidation. (3) Dehydration: when heated with concentrated sulphuric acid or passed over hot alumina, alcohols lose water to form alkenes, e.g. C₂H₅OH → CH₂=CH₂ + H₂O. Alcohols also react with carboxylic acids to form sweet-smelling esters (esterification). These reactions make alcohols key intermediates in organic chemistry."),
], LONGB=[
("20.2", "medium", "Compare alcohols, phenols and ethers in structure, and give the preparation and uses of phenol.", "الکوحلز، فینولز اور ایتھرز کی ساخت کا موازنہ کیجیے اور فینول کی تیاری اور استعمال بیان کیجیے۔",
 "Alcohols have an –OH group attached to an alkyl carbon (R–OH); phenols have an –OH group attached directly to a benzene ring (Ar–OH); ethers have an oxygen linking two alkyl or aryl groups (R–O–R'). Alcohols are nearly neutral, phenols are weakly acidic because the ring stabilises the phenoxide ion, and ethers are fairly unreactive and used as solvents. Phenol can be prepared by the fusion of sodium benzene-sulphonate with sodium hydroxide, by hydrolysis of chlorobenzene under pressure, or industrially by the cumene process. Phenol is a white crystalline solid, mildly acidic and corrosive. Its uses include the manufacture of plastics (phenol-formaldehyde resins such as Bakelite), dyes, drugs (aspirin) and explosives, and as a disinfectant and antiseptic (the original 'carbolic acid')."),
])

# ───────────── Chapter 21: Aldehydes and Ketones ─────────────
U[21] = dict(MCQ=[
("21.1", "easy", "Aldehydes and ketones both contain the ____ group.", "ایلڈیہائیڈز اور کیٹونز دونوں میں ____ گروپ ہوتا ہے۔",
 ["carbonyl (C=O)", "hydroxyl (–OH)", "carboxyl (–COOH)", "amino (–NH₂)"], ["کاربونل (⟨C=O⟩)", "ہائیڈروکسل (⟨–OH⟩)", "کاربوکسل (⟨–COOH⟩)", "امینو (⟨–NH₂⟩)"],
 "Both have the carbonyl group C=O."),
("21.1", "easy", "In an aldehyde, the carbonyl group is attached to:", "ایلڈیہائیڈ میں کاربونل گروپ جڑا ہوتا ہے:",
 ["at least one hydrogen atom", "two alkyl groups", "an –OH group", "a halogen"], ["کم از کم ایک ہائیڈروجن ایٹم سے", "دو الکائل گروپس سے", "ایک ⟨–OH⟩ گروپ سے", "ایک ہیلوجن سے"],
 "Aldehyde: R–CHO (carbonyl bears an H); ketone: R–CO–R'."),
("21.4", "medium", "Which reagent is commonly used to distinguish an aldehyde from a ketone?", "ایلڈیہائیڈ کو کیٹون سے پہچاننے کے لیے عام طور پر کون سا ری ایجنٹ استعمال ہوتا ہے؟",
 ["Tollen's reagent", "bromine water", "sodium chloride", "limewater"], ["ٹولن ری ایجنٹ", "بروم واٹر", "سوڈیم کلورائیڈ", "چونے کا پانی"],
 "Aldehydes reduce Tollen's reagent (silver mirror); ketones do not."),
("21.2", "medium", "The oxidation of a primary alcohol gives an:", "ابتدائی الکوحل کی تکسید سے بنتا ہے:",
 ["aldehyde", "ketone", "ether", "ester"], ["ایلڈیہائیڈ", "کیٹون", "ایتھر", "ایسٹر"],
 "1° alcohol → aldehyde → acid; 2° alcohol → ketone."),
], SHORT=[
("21.1", "easy", "Differentiate between aldehydes and ketones.", "ایلڈیہائیڈز اور کیٹونز میں فرق کیجیے۔",
 "Both contain the carbonyl group (C=O). In an aldehyde the carbonyl carbon is bonded to at least one hydrogen atom (general form R–CHO), so the group is at the end of the chain. In a ketone the carbonyl carbon is bonded to two carbon (alkyl/aryl) groups (R–CO–R'), so the group is within the chain. Aldehydes are more easily oxidised than ketones."),
("21.4", "medium", "How can you distinguish an aldehyde from a ketone in the laboratory?", "تجربہ گاہ میں ایلڈیہائیڈ کو کیٹون سے کیسے پہچانا جا سکتا ہے؟",
 "Aldehydes are reducing agents and are easily oxidised, so they give positive tests that ketones do not: with Tollen's reagent an aldehyde gives a bright silver mirror, and with Fehling's or Benedict's solution it gives a brick-red precipitate. Ketones do not react with these reagents. Both, however, react with 2,4-DNPH to give an orange precipitate, showing the carbonyl group."),
("21.3", "medium", "What is the product when an aldehyde or ketone reacts with HCN?", "جب ایلڈیہائیڈ یا کیٹون ⟨HCN⟩ سے تعامل کرے تو پیداوار کیا ہوتی ہے؟",
 "When an aldehyde or ketone reacts with hydrogen cyanide (HCN), the HCN adds across the carbonyl double bond (nucleophilic addition) to form a cyanohydrin (a hydroxynitrile), in which an –OH and a –CN group are added to the carbonyl carbon. This reaction increases the carbon chain by one carbon."),
], LONGA=[
("21.3", "medium", "Describe the important addition and oxidation reactions of aldehydes and ketones.", "ایلڈیہائیڈز اور کیٹونز کے اہم اضافی اور تکسیدی تعاملات بیان کیجیے۔",
 "The carbonyl group (C=O) of aldehydes and ketones is polar, so its carbon is attacked by nucleophiles, giving addition reactions. (1) Addition of HCN gives cyanohydrins (adding one carbon). (2) Addition of sodium bisulphite gives crystalline bisulphite compounds, used for purification. (3) Reduction (addition of hydrogen) with H₂/Ni or NaBH₄ converts aldehydes to primary alcohols and ketones to secondary alcohols. (4) Reaction with 2,4-DNPH gives orange crystalline derivatives used to identify carbonyl compounds. Oxidation differs between the two: aldehydes are easily oxidised to carboxylic acids and give a silver mirror with Tollen's reagent and a red precipitate with Fehling's solution, whereas ketones resist mild oxidation and do not give these tests. These reactions make aldehydes and ketones versatile in synthesis and allow them to be told apart."),
], LONGB=[
("21.2", "medium", "Describe the methods of preparation of aldehydes and ketones and give their uses.", "ایلڈیہائیڈز اور کیٹونز کی تیاری کے طریقے اور ان کے استعمال بیان کیجیے۔",
 "Aldehydes and ketones are mainly prepared by the oxidation of alcohols: controlled oxidation of a primary alcohol with acidified potassium dichromate gives an aldehyde (which must be distilled off before it is further oxidised to an acid), while oxidation of a secondary alcohol gives a ketone. They can also be made by the dehydrogenation of alcohols over hot copper, and ketones by the dry distillation of calcium salts of carboxylic acids. Formaldehyde (methanal) is made industrially by the oxidation of methanol, and acetone (propanone) by the cumene process. Their uses: formaldehyde is used to make plastics (Bakelite, melamine), as the preservative formalin, and as a disinfectant; acetaldehyde is used to make acetic acid and other chemicals; acetone is an important solvent for paints, varnishes and nail-polish removers and a raw material for plastics and drugs. Thus aldehydes and ketones are valuable both as solvents and as industrial intermediates."),
])

# ───────────── Chapter 22: Carboxylic Acids ─────────────
U[22] = dict(MCQ=[
("22.1", "easy", "The functional group of carboxylic acids is:", "کاربوکسلک تیزابوں کا فنکشنل گروپ ہے:",
 ["–COOH", "–OH", "–CHO", "–CO–"], ["⟨–COOH⟩", "⟨–OH⟩", "⟨–CHO⟩", "⟨–CO–⟩"],
 "Carboxyl group = –COOH."),
("22.1", "easy", "The common name of ethanoic acid is:", "ایتھانوک ایسڈ کا عام نام ہے:",
 ["acetic acid", "formic acid", "citric acid", "lactic acid"], ["ایسیٹک ایسڈ", "فارمک ایسڈ", "سٹرک ایسڈ", "لیکٹک ایسڈ"],
 "Ethanoic acid (CH₃COOH) is acetic acid, present in vinegar."),
("22.3", "medium", "When a carboxylic acid reacts with an alcohol (acid catalyst), it forms a/an:", "جب کاربوکسلک تیزاب الکوحل سے (تیزابی محرک کے ساتھ) تعامل کرے تو بنتا ہے:",
 ["ester", "ether", "aldehyde", "amine"], ["ایسٹر", "ایتھر", "ایلڈیہائیڈ", "امین"],
 "Acid + alcohol → ester + water (esterification)."),
("22.3", "medium", "A carboxylic acid reacts with sodium carbonate to release:", "کاربوکسلک تیزاب سوڈیم کاربونیٹ سے تعامل کر کے خارج کرتا ہے:",
 ["carbon dioxide", "hydrogen", "oxygen", "chlorine"], ["کاربن ڈائی آکسائیڈ", "ہائیڈروجن", "آکسیجن", "کلورین"],
 "Acid + carbonate → salt + water + CO₂ (effervescence)."),
], SHORT=[
("22.3", "easy", "What is esterification? Write an example.", "ایسٹریفیکیشن کیا ہے؟ ایک مثال لکھیے۔",
 "Esterification is the reaction of a carboxylic acid with an alcohol, in the presence of a little concentrated sulphuric acid, to form a sweet-smelling ester and water. For example, CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O (ethyl ethanoate). It is a reversible reaction."),
("22.3", "medium", "Give any two reactions that show the acidic nature of carboxylic acids.", "کوئی دو تعاملات لکھیے جو کاربوکسلک تیزابوں کی تیزابی فطرت ظاہر کریں۔",
 "Carboxylic acids turn blue litmus red; they react with reactive metals (e.g. sodium) to give a salt and hydrogen; they react with bases/alkalis to give a salt and water (neutralisation); and they react with carbonates and bicarbonates to give a salt, water and carbon dioxide (effervescence). These show they can donate H⁺ ions."),
("22.4", "medium", "Name two important derivatives of carboxylic acids.", "کاربوکسلک تیزابوں کے دو اہم مشتقات کے نام لکھیے۔",
 "Important derivatives of carboxylic acids include esters (R–COO–R'), acid chlorides (R–COCl), acid anhydrides ((RCO)₂O) and amides (R–CONH₂). They are formed by replacing the –OH of the carboxyl group and can be converted back to the acid by hydrolysis."),
], LONGA=[
("22.3", "medium", "Describe the acidic character and important reactions of carboxylic acids.", "کاربوکسلک تیزابوں کی تیزابی فطرت اور اہم تعاملات بیان کیجیے۔",
 "Carboxylic acids are weak acids: in water they partly ionise to give a carboxylate ion and a hydrogen ion (RCOOH ⇌ RCOO⁻ + H⁺), the carboxylate ion being stabilised by resonance, which is why they are more acidic than alcohols. Their reactions include: turning blue litmus red; reacting with reactive metals such as sodium to give a salt and hydrogen gas; reacting with alkalis (NaOH) to give a salt and water (neutralisation); reacting with carbonates and bicarbonates to give a salt, water and carbon dioxide (brisk effervescence, a test for the acid); reacting with alcohols in the presence of an acid catalyst to form sweet-smelling esters (esterification); and being reduced by strong reducing agents to primary alcohols. These reactions make carboxylic acids an important and easily recognised class of organic compounds."),
], LONGB=[
("22.2", "medium", "Describe the methods of preparation of carboxylic acids and give the uses of acetic acid.", "کاربوکسلک تیزابوں کی تیاری کے طریقے بیان کیجیے اور ایسیٹک ایسڈ کے استعمال لکھیے۔",
 "Carboxylic acids can be prepared in several ways: by the oxidation of primary alcohols or aldehydes with acidified potassium dichromate or potassium permanganate (e.g. ethanol → ethanoic acid); by the hydrolysis of nitriles (R–CN + 2H₂O → R–COOH + NH₃); by the hydrolysis of esters; and (for acetic acid industrially) by the oxidation or fermentation of ethanol, or by carbonylation of methanol. Acetic acid (ethanoic acid) has many uses: a dilute solution (vinegar) is used in food and pickling; it is used to make esters (solvents and flavours), cellulose acetate for rayon and film, acetic anhydride, drugs such as aspirin, and many other chemicals; and it is an important laboratory reagent. Thus carboxylic acids, especially acetic acid, are of great industrial importance."),
])

# ───────────── Chapter 23: Macromolecules and Biochemistry ─────────────
U[23] = dict(MCQ=[
("23.1", "easy", "A very large molecule made of many repeating units is called a:", "بہت سے دہرائے جانے والے اکائیوں سے بنا بہت بڑا سالمہ کہلاتا ہے:",
 ["polymer", "monomer", "isomer", "catalyst"], ["پولیمر", "مونومر", "آئسومر", "محرک"],
 "Polymers are macromolecules of many repeating monomer units."),
("23.2", "easy", "Glucose, starch and cellulose are examples of:", "گلوکوز، نشاستہ اور سیلولوز مثالیں ہیں:",
 ["carbohydrates", "proteins", "lipids", "nucleic acids"], ["کاربوہائیڈریٹس", "پروٹینز", "لپڈز", "نیوکلیک ایسڈز"],
 "These are all carbohydrates."),
("23.3", "medium", "The building blocks (monomers) of proteins are:", "پروٹینز کی بنیادی اکائیاں (مونومر) ہیں:",
 ["amino acids", "glucose units", "fatty acids", "nucleotides"], ["امائنو ایسڈز", "گلوکوز اکائیاں", "فیٹی ایسڈز", "نیوکلیوٹائیڈز"],
 "Proteins are polymers of amino acids."),
("23.1", "medium", "The polymer formed from the monomer ethene is:", "مونومر ایتھین سے بننے والا پولیمر ہے:",
 ["polythene", "PVC", "nylon", "starch"], ["پولی تھین", "⟨PVC⟩", "نائلون", "نشاستہ"],
 "Ethene polymerises to polythene (polyethene)."),
], SHORT=[
("23.1", "easy", "What is polymerization? Name its two main types.", "پولیمرائزیشن کیا ہے؟ اس کی دو بڑی اقسام کے نام لکھیے۔",
 "Polymerization is the chemical process in which many small molecules (monomers) join together to form a very large molecule called a polymer. Its two main types are addition polymerization (monomers with double bonds add together without losing any atoms, e.g. ethene → polythene) and condensation polymerization (monomers join with the loss of small molecules such as water, e.g. nylon, polyester)."),
("23.2", "medium", "Classify carbohydrates with an example of each.", "کاربوہائیڈریٹس کی درجہ بندی ہر ایک کی مثال کے ساتھ کیجیے۔",
 "Carbohydrates are classified as: monosaccharides (single sugar units, e.g. glucose, fructose); disaccharides (two units joined, e.g. sucrose, lactose); and polysaccharides (many units joined, e.g. starch, cellulose, glycogen). Monosaccharides are the simplest and are the units from which the others are built."),
("23.3", "medium", "What is a peptide bond?", "پیپٹائیڈ بانڈ کیا ہے؟",
 "A peptide bond is the amide linkage (–CO–NH–) that joins the carboxyl group (–COOH) of one amino acid to the amino group (–NH₂) of another, with the loss of a water molecule. Many amino acids linked by peptide bonds form a polypeptide chain, and one or more polypeptide chains make up a protein."),
], LONGA=[
("23.1", "medium", "What are polymers? Explain addition and condensation polymerization with examples and give the uses of polymers.", "پولیمرز کیا ہیں؟ اضافی اور کنڈنسیشن پولیمرائزیشن مثالوں سے بیان کیجیے اور پولیمرز کے استعمال لکھیے۔",
 "Polymers are very large molecules (macromolecules) built by joining many small repeating units called monomers. In addition polymerization, unsaturated monomers (with C=C double bonds) add to one another without losing any atoms; for example, many ethene molecules join to form polythene (nCH₂=CH₂ → (–CH₂–CH₂–)ₙ), and similarly vinyl chloride gives PVC and styrene gives polystyrene. In condensation polymerization, monomers with two functional groups join with the loss of small molecules such as water; for example, a diacid and a diamine form nylon, and a diacid and a diol form polyester (terylene); proteins and starch are natural condensation polymers. Polymers are enormously useful: plastics (polythene, PVC, polystyrene) for packaging, pipes and containers; synthetic fibres (nylon, polyester) for clothing; rubber for tyres; and resins (Bakelite) for electrical fittings. Both synthetic and natural polymers are central to modern life."),
], LONGB=[
("23.3", "medium", "Write a note on the biologically important macromolecules: carbohydrates, proteins and lipids.", "حیاتیاتی طور پر اہم میکرو مالیکیولز: کاربوہائیڈریٹس، پروٹینز اور لپڈز پر نوٹ لکھیے۔",
 "Living things are built from three main kinds of biological macromolecules. Carbohydrates (sugars and starches) are made of carbon, hydrogen and oxygen; their units are monosaccharides such as glucose, which join to form disaccharides (sucrose) and polysaccharides (starch, glycogen, cellulose). They are the main source of quick energy and also provide structure (cellulose in plants). Proteins are polymers of about twenty kinds of amino acids joined by peptide bonds into polypeptide chains that fold into definite shapes; they build and repair tissues, act as enzymes (biological catalysts), hormones and antibodies, and are essential to all life processes. Lipids (fats and oils) are esters of fatty acids and glycerol; they store energy in a concentrated form, form the membranes of cells, insulate and protect the body, and act as some hormones. Together these macromolecules carry out the structure, energy supply and control of living organisms, which links chemistry to biology."),
])

# ───────────── Chapter 24: Environmental and Industrial Chemistry ─────────────
U[24] = dict(MCQ=[
("24.1", "easy", "The layer of the atmosphere that protects us from the sun's harmful ultraviolet radiation is the:", "فضا کی وہ تہہ جو سورج کی مضر بالائے بنفشی شعاعوں سے بچاتی ہے کہلاتی ہے:",
 ["ozone layer", "carbon layer", "water layer", "nitrogen layer"], ["اوزون کی تہہ", "کاربن کی تہہ", "پانی کی تہہ", "نائٹروجن کی تہہ"],
 "The ozone layer in the stratosphere absorbs harmful UV."),
("24.1", "easy", "A major gas responsible for acid rain is:", "تیزابی بارش کے لیے ذمہ دار ایک بڑی گیس ہے:",
 ["sulphur dioxide", "oxygen", "nitrogen", "helium"], ["سلفر ڈائی آکسائیڈ", "آکسیجن", "نائٹروجن", "ہیلیم"],
 "SO₂ (and NOₓ) dissolve to form acids, causing acid rain."),
("24.2", "medium", "The presence of excess nutrients causing algal growth and oxygen loss in water is called:", "پانی میں زائد غذائی اجزا کی وجہ سے کائی کی افزائش اور آکسیجن کی کمی کہلاتی ہے:",
 ["eutrophication", "evaporation", "distillation", "filtration"], ["یوٹروفیکیشن", "بخارات بننا", "تقطیر", "چھاننا"],
 "Eutrophication: nutrient overload depletes dissolved oxygen."),
("24.3", "easy", "Designing chemical processes that reduce or eliminate pollution is called:", "ایسے کیمیائی عوامل بنانا جو آلودگی کم یا ختم کریں کہلاتا ہے:",
 ["green chemistry", "heavy chemistry", "organic chemistry", "nuclear chemistry"], ["گرین کیمسٹری", "ہیوی کیمسٹری", "عضوی کیمیا", "نیوکلیائی کیمیا"],
 "Green chemistry aims at environment-friendly processes."),
], SHORT=[
("24.1", "easy", "What is acid rain and how is it caused?", "تیزابی بارش کیا ہے اور کیسے پیدا ہوتی ہے؟",
 "Acid rain is rain that has become unusually acidic. It is caused when gases such as sulphur dioxide and oxides of nitrogen, released by burning fossil fuels and from vehicles and factories, dissolve in rainwater to form sulphuric and nitric acids. Acid rain damages buildings, forests, soils and aquatic life."),
("24.2", "medium", "Write two causes and two effects of water pollution.", "پانی کی آلودگی کے دو اسباب اور دو اثرات لکھیے۔",
 "Causes of water pollution include the discharge of untreated sewage and industrial waste, agricultural run-off of fertilizers and pesticides, and oil spills. Its effects include the spread of water-borne diseases, the death of fish and aquatic life due to lack of oxygen (eutrophication) or toxins, and the contamination of drinking water, which harms human health."),
("24.3", "medium", "What is meant by green chemistry?", "گرین کیمسٹری سے کیا مراد ہے؟",
 "Green chemistry is the design of chemical products and processes that reduce or eliminate the use and production of hazardous and polluting substances. It aims to use safer raw materials and solvents, reduce waste and energy use, and make processes more efficient and environment-friendly, so that industry does less harm to health and nature."),
], LONGA=[
("24.1", "medium", "Describe the major types of air pollution, their causes and effects, and ways to control them.", "ہوا کی آلودگی کی بڑی اقسام، ان کے اسباب و اثرات اور ان پر قابو پانے کے طریقے بیان کیجیے۔",
 "Air pollution is the presence of harmful substances in the air. Major pollutants and their causes: carbon monoxide and carbon dioxide from the incomplete and complete burning of fuels; sulphur dioxide and oxides of nitrogen from power stations, factories and vehicles; smoke and particulates from combustion; and chlorofluorocarbons (CFCs) from refrigerants and sprays. Their effects: carbon dioxide adds to the greenhouse effect and global warming; sulphur and nitrogen oxides cause acid rain, which damages buildings, forests and lakes; carbon monoxide is poisonous; smog and particulates cause breathing diseases; and CFCs destroy the protective ozone layer, letting in harmful ultraviolet radiation. Control measures include using cleaner fuels and renewable energy, fitting catalytic converters to vehicles and scrubbers and filters to factory chimneys, banning CFCs, planting trees, and enforcing environmental laws. Reducing air pollution protects both human health and the global climate."),
], LONGB=[
("24.4", "medium", "Write a note on any one important industrial process (e.g. the manufacture of sulphuric acid by the Contact process).", "کسی ایک اہم صنعتی عمل (مثلاً کنٹیکٹ طریقے سے سلفیورک ایسڈ کی تیاری) پر نوٹ لکھیے۔",
 "Sulphuric acid is manufactured on a large scale by the Contact process in three main steps. First, sulphur (or a sulphide ore) is burnt in air to form sulphur dioxide: S + O₂ → SO₂. Second, the sulphur dioxide is mixed with excess air and passed over a vanadium(V) oxide (V₂O₅) catalyst at about 450 °C and moderate pressure, where it is oxidised to sulphur trioxide in a reversible, exothermic reaction: 2SO₂ + O₂ ⇌ 2SO₃. The conditions are chosen to give a good yield and rate. Third, the sulphur trioxide is absorbed not in water (which would form a mist) but in concentrated sulphuric acid to form oleum (H₂S₂O₇), which is then diluted carefully with water to give concentrated sulphuric acid: SO₃ + H₂SO₄ → H₂S₂O₇, then H₂S₂O₇ + H₂O → 2H₂SO₄. Sulphuric acid, 'the king of chemicals', is used to make fertilizers, detergents, paints, dyes, explosives and batteries, and in refining petroleum, showing the importance of industrial chemistry to the economy."),
])
