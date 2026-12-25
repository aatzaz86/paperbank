# -*- coding: utf-8 -*-
"""Balochistan (BTBB) Pakistan Studies 10 — bilingual (English + Urdu). Written by PaperBank in our own words
from the BTBB Pakistan Studies 10 book (National Curriculum 2006 edition — currently prescribed for Class 10 in
Balochistan; English-medium book). 5 chapters. Dates/numbers/English names in ⟨ ⟩ for LTR in Urdu; answers English.
Format — MCQ: (sec, diff, q_en, q_ur, [en opts x4], [ur opts x4], why); SHORT/LONG: (sec, diff, q_en, q_ur, ans)."""

U = {}

# ───────── Chapter 1: History of Pakistan (Period-II) ─────────
U[1] = dict(MCQ=[
 ("1.1", "easy", "Zulfiqar Ali Bhutto became Prime Minister of Pakistan in:", "ذوالفقار علی بھٹو کس سال پاکستان کے وزیرِ اعظم بنے؟",
  ["1973", "1971", "1977", "1988"], ["⟨1973⟩", "⟨1971⟩", "⟨1977⟩", "⟨1988⟩"], "Under the 1973 Constitution, Bhutto became Prime Minister in 1973."),
 ("1.1", "medium", "The present (1973) Constitution of Pakistan was passed during the government of:", "پاکستان کا موجودہ (1973) آئین کس کی حکومت میں منظور ہوا؟",
  ["Zulfiqar Ali Bhutto", "Zia-ul-Haq", "Pervez Musharraf", "Ayub Khan"], ["ذوالفقار علی بھٹو", "ضیاء الحق", "پرویز مشرف", "ایوب خان"], "The 1973 Constitution was passed under Bhutto."),
 ("1.5", "medium", "Pakistan carried out its nuclear tests in:", "پاکستان نے ایٹمی دھماکے کس سال کیے؟",
  ["1998", "1988", "1974", "2004"], ["⟨1998⟩", "⟨1988⟩", "⟨1974⟩", "⟨2004⟩"], "Pakistan conducted its nuclear tests in May 1998."),
 ("1.2", "medium", "General Zia-ul-Haq came into power in:", "جنرل ضیاء الحق کس سال اقتدار میں آئے؟",
  ["1977", "1971", "1988", "1999"], ["⟨1977⟩", "⟨1971⟩", "⟨1988⟩", "⟨1999⟩"], "Zia took power in July 1977."),
], SHORT=[
 ("1.1", "easy", "When and under whom was the 1973 Constitution of Pakistan enforced?", "پاکستان کا 1973 کا آئین کب اور کس کے دور میں نافذ ہوا؟",
  "The 1973 Constitution was passed by the National Assembly and enforced on 14 August 1973 during the government of Zulfiqar Ali Bhutto; it is the present constitution of Pakistan."),
 ("1.5", "medium", "Why are Pakistan's 1998 nuclear tests important?", "پاکستان کے 1998 کے ایٹمی دھماکے کیوں اہم ہیں؟",
  "In May 1998 Pakistan became the first Muslim nuclear power by conducting successful nuclear tests in response to India's tests; this strengthened Pakistan's defence and restored the balance of power in the region."),
 ("1.4", "medium", "What is meant by the restoration of democracy (1988-99)?", "جمہوریت کی بحالی (1988-99) سے کیا مراد ہے؟",
  "After General Zia's era, democratic governments returned to Pakistan from 1988 to 1999, with elected prime ministers (Benazir Bhutto and Nawaz Sharif) alternating in power until the military take-over of 1999."),
], LONG=[
 ("1.5", "medium", "Write a note on the nuclear programme of Pakistan and the importance of the 1998 tests.", "پاکستان کے ایٹمی پروگرام اور 1998 کے دھماکوں کی اہمیت پر نوٹ لکھیے۔",
  "Pakistan started its nuclear programme to ensure its security and survival against a much larger neighbour. After India's nuclear tests in May 1998, Pakistan carried out its own successful nuclear tests on 28 May 1998 in the Chaghi hills of Balochistan, becoming the first Muslim nuclear power. The tests gave Pakistan a credible defence deterrent, restored the balance of power in South Asia, and raised national morale, though they also brought temporary economic sanctions."),
 ("1.1", "medium", "Write a short note on the government of Zulfiqar Ali Bhutto (1971-77).", "ذوالفقار علی بھٹو کی حکومت (1971-77) پر مختصر نوٹ لکھیے۔",
  "Zulfiqar Ali Bhutto took charge after the 1971 separation of East Pakistan. His major achievements include giving the country its unanimous 1973 Constitution, nationalising industries and banks, launching the nuclear programme, holding the 1974 Islamic Summit in Lahore, and strengthening ties with Muslim and Third World countries. His government ended in 1977 after political unrest and a military take-over by General Zia-ul-Haq."),
])

# ───────── Chapter 2: Pakistan in World Affairs ─────────
U[2] = dict(MCQ=[
 ("2.1", "easy", "Pakistan's geo-political location gives it importance as a link between South Asia, Central Asia, China and:", "پاکستان کا جیو پولیٹیکل محلِ وقوع اسے جنوبی ایشیا، وسطی ایشیا، چین اور ... کے درمیان رابطے کی اہمیت دیتا ہے:",
  ["The Middle East", "Europe", "Africa", "America"], ["مشرقِ وسطیٰ", "یورپ", "افریقہ", "امریکہ"], "Pakistan links South/Central Asia, China and the Middle East."),
 ("2.7", "medium", "Pakistan became a member of the UNO in:", "پاکستان اقوامِ متحدہ کا رکن کس سال بنا؟",
  ["1947", "1950", "1945", "1956"], ["⟨1947⟩", "⟨1950⟩", "⟨1945⟩", "⟨1956⟩"], "Pakistan joined the UNO in September 1947."),
 ("2.5", "medium", "The main unresolved dispute between Pakistan and India is the issue of:", "پاکستان اور بھارت کے درمیان بنیادی حل طلب تنازع ہے:",
  ["Kashmir", "Trade", "Language", "Sports"], ["کشمیر", "تجارت", "زبان", "کھیل"], "Kashmir is the core dispute between Pakistan and India."),
 ("2.2", "medium", "The basic aim of Pakistan's foreign policy is to:", "پاکستان کی خارجہ پالیسی کا بنیادی مقصد ہے:",
  ["Protect national interests and sovereignty", "Interfere in other countries", "Wage wars", "Isolate itself"], ["قومی مفادات اور خودمختاری کا تحفظ", "دوسرے ممالک میں مداخلت", "جنگیں لڑنا", "خود کو الگ تھلگ کرنا"], "Foreign policy aims to protect national interests, sovereignty and friendly relations."),
], SHORT=[
 ("2.1", "easy", "Why is the geographical location of Pakistan important?", "پاکستان کا جغرافیائی محلِ وقوع کیوں اہم ہے؟",
  "Pakistan lies at the meeting point of South Asia, Central Asia, China and the Middle East; its Arabian Sea ports (Karachi, Gwadar) give landlocked Central Asian states access to the sea, making it strategically and commercially very important."),
 ("2.2", "medium", "State any three objectives of Pakistan's foreign policy.", "پاکستان کی خارجہ پالیسی کے کوئی تین مقاصد بیان کیجیے۔",
  "To protect national sovereignty and territorial integrity; to maintain friendly relations with all countries, especially neighbours and the Muslim world; to support the right of self-determination (as in Kashmir); and to promote world peace through the UNO."),
 ("2.5", "medium", "What is the Kashmir issue?", "مسئلہ کشمیر کیا ہے؟",
  "The Kashmir issue is the dispute between Pakistan and India over the Muslim-majority state of Jammu and Kashmir, which was not given its right of accession at partition; Pakistan supports the Kashmiris' right of self-determination through a UN-backed plebiscite."),
], LONG=[
 ("2.2", "medium", "Discuss the main objectives and principles of Pakistan's foreign policy.", "پاکستان کی خارجہ پالیسی کے بنیادی مقاصد اور اصول بیان کیجیے۔",
  "Pakistan's foreign policy aims to safeguard its independence, sovereignty and territorial integrity, and to promote the welfare of its people. Its guiding principles include friendly and peaceful relations with all nations, special brotherhood with the Muslim world, good relations with neighbours, support for oppressed peoples and their right of self-determination (notably Kashmir), non-interference in the internal affairs of others, and active participation in the UNO and other international organisations for world peace."),
 ("2.7", "medium", "Write a note on Pakistan's role in the United Nations (UNO).", "اقوامِ متحدہ (UNO) میں پاکستان کے کردار پر نوٹ لکھیے۔",
  "Pakistan became a member of the UNO in 1947 and has been an active and responsible member. It supports the UN's aims of world peace and security, has contributed troops to many UN peacekeeping missions around the world, raises the Kashmir issue and the cause of oppressed Muslims at international forums, and works for disarmament and the rights of developing nations."),
])

# ───────── Chapter 3: Economic Developments (Part-I) ─────────
U[3] = dict(MCQ=[
 ("3.3", "easy", "The backbone of Pakistan's economy is:", "پاکستان کی معیشت کی ریڑھ کی ہڈی ہے:",
  ["Agriculture", "Tourism", "Mining", "Banking"], ["زراعت", "سیاحت", "کان کنی", "بینکاری"], "Agriculture is the backbone of Pakistan's economy."),
 ("3.5", "medium", "Which of the following is a major cash crop of Pakistan?", "درج ذیل میں سے کون سی پاکستان کی بڑی نقد آور فصل ہے؟",
  ["Cotton", "Onion", "Potato", "Tomato"], ["کپاس", "پیاز", "آلو", "ٹماٹر"], "Cotton is a major cash crop of Pakistan."),
 ("3.4", "medium", "The largest source of irrigation in Pakistan is the system of:", "پاکستان میں آبپاشی کا سب سے بڑا ذریعہ ہے:",
  ["Canals", "Wells", "Tube wells", "Rain"], ["نہریں", "کنویں", "ٹیوب ویل", "بارش"], "Pakistan has one of the largest canal irrigation systems in the world."),
], SHORT=[
 ("3.3", "easy", "Why is agriculture important for Pakistan's economy?", "پاکستان کی معیشت کے لیے زراعت کیوں اہم ہے؟",
  "Agriculture provides food, raw materials for industry (such as cotton), employment for most of the rural population, and foreign exchange through exports; it is the backbone of the national economy."),
 ("3.9", "medium", "State any three problems of agriculture in Pakistan.", "پاکستان میں زراعت کے کوئی تین مسائل بیان کیجیے۔",
  "Shortage of water, waterlogging and salinity, old farming methods, poor-quality seeds, small land holdings, plant diseases and pests, and lack of credit for farmers are major problems."),
 ("3.10", "medium", "Differentiate between agriculture and industry.", "زراعت اور صنعت میں فرق واضح کیجیے۔",
  "Agriculture is the growing of crops and raising of animals to produce food and raw materials; industry is the processing of these raw materials and other resources into finished or manufactured goods using machines and labour."),
], LONG=[
 ("3.9", "medium", "What are the main problems of agriculture in Pakistan and how can they be solved?", "پاکستان میں زراعت کے بڑے مسائل کیا ہیں اور انھیں کیسے حل کیا جا سکتا ہے؟",
  "The main problems include shortage of irrigation water, waterlogging and salinity, old methods of farming, poor seeds, small and fragmented land holdings, pests and plant diseases, and lack of credit. These can be solved by building more dams and using modern irrigation, reclaiming waterlogged and saline land, providing improved seeds, fertilizers and machinery, giving farmers easy loans and training, and controlling pests, so that crop yields increase."),
 ("3.3", "medium", "Describe the main sectors of Pakistan's economy.", "پاکستان کی معیشت کے بڑے شعبے بیان کیجیے۔",
  "Pakistan's economy has three main sectors. The agricultural sector grows crops and raises livestock, feeds the people and supplies raw materials. The industrial sector manufactures goods such as textiles, cement, sugar and fertilizers from these raw materials. The services sector includes trade, transport, banking, education and health. Together these sectors provide employment and income and determine the country's economic growth."),
])

# ───────── Chapter 4: Economic Developments (Part-II) ─────────
U[4] = dict(MCQ=[
 ("4.2", "easy", "Goods sold to other countries are called:", "دوسرے ممالک کو فروخت کیا جانے والا سامان کہلاتا ہے:",
  ["Exports", "Imports", "Tariffs", "Smuggling"], ["برآمدات (exports)", "درآمدات (imports)", "محصولات", "اسمگلنگ"], "Goods sold abroad are exports."),
 ("4.4", "medium", "When a country's imports are greater than its exports, the trade balance is:", "جب کسی ملک کی درآمدات برآمدات سے زیادہ ہوں تو توازنِ تجارت ہوتا ہے:",
  ["Unfavourable (deficit)", "Favourable (surplus)", "Balanced", "Zero"], ["ناموافق (خسارہ)", "موافق (فاضل)", "متوازن", "صفر"], "Imports greater than exports means an unfavourable (deficit) trade balance."),
 ("4.5", "medium", "The deep-sea port developed in Balochistan is:", "بلوچستان میں تعمیر کی گئی گہرے سمندر کی بندرگاہ ہے:",
  ["Gwadar", "Karachi", "Port Qasim", "Pasni"], ["گوادر", "کراچی", "پورٹ قاسم", "پسنی"], "Gwadar is the deep-sea port in Balochistan."),
], SHORT=[
 ("4.2", "easy", "Differentiate between imports and exports.", "درآمدات اور برآمدات میں فرق واضح کیجیے۔",
  "Imports are goods and services a country buys from other countries (paying foreign exchange); exports are goods and services a country sells to other countries (earning foreign exchange)."),
 ("4.4", "medium", "What is meant by balance of trade?", "توازنِ تجارت (balance of trade) سے کیا مراد ہے؟",
  "Balance of trade is the difference between the value of a country's exports and imports. It is favourable (surplus) when exports exceed imports and unfavourable (deficit) when imports exceed exports."),
 ("4.1", "medium", "Name any two energy resources of Pakistan.", "پاکستان کے کوئی دو توانائی کے وسائل کے نام لکھیے۔",
  "Natural gas and hydroelectric power; oil, coal, and renewable sources such as solar and wind are also energy resources."),
], LONG=[
 ("4.6", "medium", "What is poverty? Discuss its main causes in Pakistan and ways to reduce it.", "غربت کیا ہے؟ پاکستان میں اس کے بڑے اسباب اور کمی کے طریقے بیان کیجیے۔",
  "Poverty is a condition in which people cannot meet their basic needs such as food, clothing, shelter, education and health. In Pakistan its main causes are unemployment, rapid population growth, low literacy, lack of skills, inflation, and unequal distribution of wealth. It can be reduced by creating jobs, promoting education and technical training, controlling population growth, supporting small businesses and agriculture, and running welfare and social-safety programmes."),
])

# ───────── Chapter 5: Population, Society and Culture ─────────
U[5] = dict(MCQ=[
 ("5.1", "easy", "The official counting of a country's population is called:", "کسی ملک کی آبادی کی سرکاری گنتی کہلاتی ہے:",
  ["Census", "Election", "Survey", "Poll"], ["مردم شماری", "انتخابات", "سروے", "رائے شماری"], "A census is the official counting of population."),
 ("5.1", "medium", "A rapid increase in population mainly puts pressure on a country's:", "آبادی میں تیز اضافہ بنیادی طور پر کس چیز پر دباؤ ڈالتا ہے؟",
  ["Resources and services", "Rainfall", "Mountains", "History"], ["وسائل اور خدمات", "بارش", "پہاڑوں", "تاریخ"], "Rapid population growth strains resources, jobs and services."),
 ("5.3", "medium", "The non-Muslim citizens of Pakistan are referred to as:", "پاکستان کے غیر مسلم شہریوں کو کہا جاتا ہے:",
  ["Minorities", "Foreigners", "Refugees", "Migrants"], ["اقلیتیں (minorities)", "غیر ملکی", "پناہ گزین", "مہاجرین"], "Non-Muslim citizens are called minorities."),
], SHORT=[
 ("5.1", "easy", "What problems are caused by the rapid growth of population?", "آبادی میں تیز اضافے سے کون سے مسائل پیدا ہوتے ہیں؟",
  "Rapid population growth causes shortage of food, water, housing, jobs, schools and hospitals; it increases poverty, unemployment and pressure on resources and the environment."),
 ("5.3", "medium", "What is the role of minorities in nation building?", "تعمیرِ وطن میں اقلیتوں کا کردار کیا ہے؟",
  "Minorities are equal citizens of Pakistan and contribute to nation building through their work in education, health, defence, trade, sports and other fields; the Constitution guarantees them equal rights and freedom to practise their religion."),
], LONG=[
 ("5.2", "medium", "Write a note on the society and culture of Pakistan.", "پاکستان کے معاشرے اور ثقافت پر نوٹ لکھیے۔",
  "Pakistani society is based on the teachings of Islam and shared values of brotherhood, hospitality and respect for elders. Its culture is rich and diverse, reflecting the traditions of its provinces — Punjab, Sindh, Balochistan and Khyber Pakhtunkhwa — in language, dress, food, music, festivals and crafts. Urdu is the national language that unites the people, while regional languages and customs add variety. Religious festivals such as Eid, and national days, are celebrated with unity, giving Pakistanis a strong common identity."),
])
