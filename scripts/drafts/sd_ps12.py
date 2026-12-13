# -*- coding: utf-8 -*-
"""Sindh boards Pakistan Studies XII (HSSC-II) — standard HSSC Pakistan Studies content (Sindh revised curriculum).
Written in our own words; every item carries English and Urdu. Chapter engine, prints in Urdu and English medium.
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT: (sec, diff, q, q_ur, ans)
LONG (whole question): (sec, diff, q, q_ur, ans)"""

U = {}

# ───────────── Chapter 1: Ideology of Pakistan ─────────────
U[1] = dict(MCQ=[
("1.2", "easy", "The Two-Nation Theory states that the Muslims and Hindus of the subcontinent were two separate:", "نظریۂ دو قومی کے مطابق برصغیر کے مسلمان اور ہندو دو الگ کیا تھے؟",
 ["nations", "families", "provinces", "parties"], ["قومیں", "خاندان", "صوبے", "جماعتیں"],
 "The Two-Nation Theory held Muslims and Hindus to be two distinct nations."),
("1.3", "easy", "The idea of a separate Muslim state in the north-west of India was presented by:", "ہندوستان کے شمال مغرب میں الگ مسلم ریاست کا خیال کس نے پیش کیا؟",
 ["Allama Iqbal", "Sir Syed", "Liaquat Ali Khan", "Maulana Hali"], ["علامہ اقبال", "سر سید", "لیاقت علی خان", "مولانا حالی"],
 "Iqbal presented it in his 1930 Allahabad Address."),
("1.1", "medium", "The ideology of Pakistan is based mainly on:", "نظریۂ پاکستان بنیادی طور پر کس پر مبنی ہے؟",
 ["Islam", "geography", "language", "economy"], ["اسلام", "جغرافیہ", "زبان", "معیشت"],
 "The ideology of Pakistan is based on Islam."),
], SHORT=[
("1.2", "easy", "What is the Two-Nation Theory?", "نظریۂ دو قومی کیا ہے؟",
 "The Two-Nation Theory is the idea that the Muslims and Hindus of the subcontinent were two separate nations with their own religion, culture, language, history and way of life, and therefore the Muslims needed a separate homeland where they could live according to Islam. It is the basis of the ideology of Pakistan."),
("1.3", "medium", "What was the contribution of Allama Iqbal to the ideology of Pakistan?", "نظریۂ پاکستان میں علامہ اقبال کا کیا کردار تھا؟",
 "Allama Iqbal awakened the Muslims through his poetry and, in his 1930 Allahabad Address, gave the clear idea of a separate Muslim state in the north-west of India. He gave the Muslims a sense of their distinct identity and provided the intellectual basis for Pakistan."),
], LONG=[
("1.1", "medium", "Explain the ideology of Pakistan and its basis.", "نظریۂ پاکستان اور اس کی بنیاد بیان کیجیے۔",
 "The ideology of Pakistan means that the Muslims of the subcontinent were a separate nation on the basis of Islam and had the right to a separate homeland where they could live their lives according to the teachings of Islam. Its basis is Islam and the Two-Nation Theory, which holds that Muslims and Hindus differed completely in religion, culture, customs, language, history and social values, and so could not live together as one nation. The Muslims feared that in a united India they would be dominated by the Hindu majority and lose their identity. Great leaders gave this ideology its shape: Sir Syed Ahmad Khan first spoke of the Muslims as a separate nation; Allama Iqbal gave the idea of a separate Muslim state in his Allahabad Address of 1930; and Quaid-e-Azam Muhammad Ali Jinnah turned the idea into reality through constitutional struggle. Thus the ideology of Pakistan is rooted in Islam and the belief that the Muslims were a distinct nation deserving their own country."),
("1.4", "medium", "Describe the role of Quaid-e-Azam Muhammad Ali Jinnah in the creation of Pakistan.", "قیامِ پاکستان میں قائدِ اعظم محمد علی جناح کے کردار کو بیان کیجیے۔",
 "Quaid-e-Azam Muhammad Ali Jinnah was the chief architect of Pakistan. He joined the Muslim League and reorganised it into a powerful, disciplined party that truly represented the Muslims. Through his honesty, firmness and great skill in constitutional and political struggle, he united the Muslims under one platform and won their trust, earning the title Quaid-e-Azam (the Great Leader). He put forward the Muslims' demands, presented the Fourteen Points, and led the movement that resulted in the Pakistan Resolution of 1940. By his tireless leadership and negotiation with the British and the Congress, he achieved an independent Pakistan on 14 August 1947 by peaceful, constitutional means, and became its first Governor-General. His determination and principled leadership make him the founder of the nation."),
])

# ───────────── Chapter 2: The Pakistan Movement ─────────────
U[2] = dict(MCQ=[
("2.3", "easy", "The Pakistan Resolution was passed in the year:", "قراردادِ پاکستان کس سال منظور ہوئی؟",
 ["1940", "1947", "1930", "1906"], ["⟨1940⟩", "⟨1947⟩", "⟨1930⟩", "⟨1906⟩"],
 "The Pakistan Resolution was passed on 23 March 1940 at Lahore."),
("2.2", "easy", "The All-India Muslim League was founded in:", "آل انڈیا مسلم لیگ کس سال قائم ہوئی؟",
 ["1906", "1885", "1947", "1930"], ["⟨1906⟩", "⟨1885⟩", "⟨1947⟩", "⟨1930⟩"],
 "The Muslim League was founded at Dhaka in 1906."),
("2.4", "medium", "Pakistan came into being on:", "پاکستان کب معرضِ وجود میں آیا؟",
 ["14 August 1947", "23 March 1940", "25 December 1947", "1 January 1948"], ["⟨14 اگست 1947⟩", "⟨23 مارچ 1940⟩", "⟨25 دسمبر 1947⟩", "⟨1 جنوری 1948⟩"],
 "Pakistan became independent on 14 August 1947."),
], SHORT=[
("2.3", "easy", "When and where was the Pakistan Resolution passed, and what did it demand?", "قراردادِ پاکستان کب اور کہاں منظور ہوئی اور اس میں کیا مطالبہ کیا گیا؟",
 "The Pakistan Resolution was passed on 23 March 1940 at the annual session of the Muslim League in Lahore (Minar-e-Pakistan). It demanded that the areas where the Muslims were in a majority, in the north-west and east of India, should be grouped to form independent Muslim states. It gave the Pakistan Movement a clear goal."),
("2.1", "medium", "Write any two causes of the demand for a separate Muslim homeland.", "الگ مسلم وطن کے مطالبے کے کوئی دو اسباب لکھیے۔",
 "The Muslims feared Hindu and Congress domination in a united India; the two communities differed completely in religion, culture and way of life (Two-Nation Theory); incidents such as the Congress Ministries (1937-39) showed the Muslims they would be treated unfairly; and they wanted to live according to Islam. These led to the demand for a separate homeland."),
], LONG=[
("2.2", "medium", "Describe the main stages (milestones) of the Pakistan Movement.", "تحریکِ پاکستان کے اہم مراحل بیان کیجیے۔",
 "The Pakistan Movement passed through several important stages. The War of Independence (1857) and its failure made the Muslims realise their changed position. Sir Syed Ahmad Khan then started the Aligarh Movement for the educational and political awakening of the Muslims. In 1906 the All-India Muslim League was founded to protect Muslim rights, and in the same period separate electorates were won (1909). The Lucknow Pact (1916), the Khilafat Movement, Quaid-e-Azam's Fourteen Points (1929) and Iqbal's Allahabad Address (1930), which gave the idea of a separate state, were further milestones. The decisive step was the Pakistan Resolution of 23 March 1940, which made the creation of Pakistan the clear aim. After the 1945-46 elections, which the Muslim League won overwhelmingly, and the 3rd June Plan of 1947, Pakistan finally came into being on 14 August 1947. Each stage built the unity and determination that led to independence."),
("2.4", "medium", "Explain the importance of the 23rd March 1940 Resolution in the achievement of Pakistan.", "قیامِ پاکستان میں 23 مارچ 1940 کی قرارداد کی اہمیت بیان کیجیے۔",
 "The Resolution of 23 March 1940, passed at Lahore, is a turning point in the history of the subcontinent and is rightly called the Pakistan Resolution. Before it, the Muslims had been demanding safeguards and rights within India; with this Resolution they set a clear and definite goal — a separate, independent homeland in the Muslim-majority areas of the north-west and east. Its importance is great: it gave the Pakistan Movement a single, clear aim around which all Muslims could unite; it turned the Two-Nation Theory into a political demand; it filled the Muslims with new hope and enthusiasm; and it became the foundation of all the later struggle. Because of the unity and determination it created, the Muslim League won the 1945-46 elections decisively, and within just seven years the dream of the Resolution was fulfilled with the creation of Pakistan on 14 August 1947. For this reason 23rd March is celebrated every year as Pakistan Day."),
])

# ───────────── Chapter 3: Land and Geography of Pakistan ─────────────
U[3] = dict(MCQ=[
("3.2", "easy", "The highest mountain peak in Pakistan is:", "پاکستان کی سب سے اونچی چوٹی ہے:",
 ["K-2", "Nanga Parbat", "Tirich Mir", "Rakaposhi"], ["⟨K-2⟩", "نانگا پربت", "ترچ میر", "راکاپوشی"],
 "K-2 (8,611 m) is the highest in Pakistan, 2nd in the world."),
("3.3", "easy", "The longest river of Pakistan is the:", "پاکستان کا سب سے طویل دریا ہے:",
 ["Indus", "Chenab", "Jhelum", "Ravi"], ["دریائے سندھ", "دریائے چناب", "دریائے جہلم", "دریائے راوی"],
 "The Indus (Sindh) is the longest river of Pakistan."),
("3.1", "medium", "Pakistan is located in which part of Asia?", "پاکستان ایشیا کے کس حصے میں واقع ہے؟",
 ["South Asia", "East Asia", "Central Europe", "North Africa"], ["جنوبی ایشیا", "مشرقی ایشیا", "وسطی یورپ", "شمالی افریقہ"],
 "Pakistan lies in South Asia."),
], SHORT=[
("3.1", "easy", "Describe the geographical importance (location) of Pakistan.", "پاکستان کی جغرافیائی اہمیت (محلِ وقوع) بیان کیجیے۔",
 "Pakistan is located in South Asia at the crossroads of South Asia, Central Asia, West Asia and China. It borders India, Afghanistan, Iran and China, and has a long coastline on the Arabian Sea. This position makes it important for trade routes and energy corridors (such as CPEC) and gives it great strategic significance."),
("3.4", "medium", "Name any four natural resources of Pakistan.", "پاکستان کے کوئی چار قدرتی وسائل کے نام لکھیے۔",
 "Pakistan's natural resources include natural gas (Sui), coal (Thar), rock salt (Khewra), oil, and minerals such as copper, chromite and gypsum. It also has fertile land, rivers for water and hydel power, and a long coastline. These resources are important for its economy."),
], LONG=[
("3.3", "medium", "Describe the physical features (regions) of Pakistan.", "پاکستان کی طبعی خصوصیات (خطے) بیان کیجیے۔",
 "Pakistan has a varied physical geography that can be divided into several regions. In the north are the lofty mountain ranges — the Himalayas, Karakoram and Hindu Kush — which contain some of the world's highest peaks, including K-2, and great glaciers that feed the rivers. To the west are the rugged Balochistan and Sulaiman mountain plateaus and the Potohar Plateau. The heart of the country is the great Indus Plain, a vast fertile plain formed by the Indus and its tributaries, where most of the farming and population are found. In the south-east lies the Thar Desert, and in the south a long coastline on the Arabian Sea. This variety of mountains, plateaus, plains, deserts and coast gives Pakistan different climates, abundant water from the northern snows, and rich agricultural land, all of which shape its economy and life."),
("3.4", "medium", "Explain the importance of the rivers of Pakistan.", "پاکستان کے دریاؤں کی اہمیت بیان کیجیے۔",
 "The rivers of Pakistan — the Indus and its tributaries the Jhelum, Chenab, Ravi and Sutlej — are the lifeline of the country. Their importance is enormous: they provide water for irrigation through one of the largest canal systems in the world, which makes the Indus Plain highly fertile and supports the agriculture on which the economy depends; they fill great dams such as Tarbela and Mangla, which generate cheap hydroelectric power and store water; they provide drinking water for people and animals and water for industry; and they support fisheries and inland transport. Because so much of the country is dry, these rivers, fed by the snows and glaciers of the northern mountains, make settled life and farming possible. Their proper management through dams, canals and water treaties (such as the Indus Waters Treaty) is therefore vital for Pakistan's survival and progress."),
])

# ───────────── Chapter 4: Constitutional Development ─────────────
U[4] = dict(MCQ=[
("4.3", "easy", "The present constitution of Pakistan was enforced in the year:", "پاکستان کا موجودہ آئین کس سال نافذ ہوا؟",
 ["1973", "1956", "1962", "1947"], ["⟨1973⟩", "⟨1956⟩", "⟨1962⟩", "⟨1947⟩"],
 "The 1973 Constitution is the present constitution."),
("4.4", "easy", "According to the 1973 Constitution, Pakistan is a/an:", "آئینِ 1973 کے مطابق پاکستان ایک ____ مملکت ہے۔",
 ["Islamic Republic", "monarchy", "secular state", "dictatorship"], ["اسلامی جمہوریہ", "بادشاہت", "سیکولر ریاست", "آمریت"],
 "Pakistan is the Islamic Republic of Pakistan."),
("4.4", "medium", "The legislature (parliament) of Pakistan is called the:", "پاکستان کی مقننہ (پارلیمنٹ) کہلاتی ہے:",
 ["Majlis-e-Shura", "Supreme Court", "Cabinet", "Election Commission"], ["مجلسِ شوریٰ", "سپریم کورٹ", "کابینہ", "الیکشن کمیشن"],
 "The Parliament of Pakistan is the Majlis-e-Shura."),
], SHORT=[
("4.3", "easy", "When was the 1973 Constitution enforced and what form of government does it give?", "آئینِ 1973 کب نافذ ہوا اور یہ کس طرزِ حکومت کا تعین کرتا ہے؟",
 "The 1973 Constitution was enforced on 14 August 1973. It declares Pakistan an Islamic Republic and establishes a federal parliamentary form of government, with a bicameral legislature (the National Assembly and the Senate), a Prime Minister as head of government and a President as head of state."),
("4.4", "medium", "Write any three features of the 1973 Constitution.", "آئینِ 1973 کی کوئی تین خصوصیات لکھیے۔",
 "Features of the 1973 Constitution include: it declares Pakistan an Islamic Republic and Islam the state religion; it provides a federal and parliamentary system; it has a bicameral legislature (National Assembly and Senate); it guarantees fundamental rights and an independent judiciary; and it makes the Prime Minister the chief executive. It was framed by consensus of all parties."),
], LONG=[
("4.4", "medium", "Describe the salient features of the 1973 Constitution of Pakistan.", "پاکستان کے آئینِ 1973 کی نمایاں خصوصیات بیان کیجیے۔",
 "The Constitution of 1973 is the present constitution of Pakistan, framed by the agreement of all political parties and enforced on 14 August 1973. Its salient features are: (1) it declares Pakistan an Islamic Republic and Islam the state religion, and requires that no law shall be against the teachings of the Quran and Sunnah; (2) it establishes a federal system, dividing powers between the centre and the provinces; (3) it provides a parliamentary form of government in which the Prime Minister is the chief executive responsible to the Parliament, and the President is the head of state; (4) it sets up a bicameral legislature — the National Assembly (lower house) and the Senate (upper house) — together called the Majlis-e-Shura; (5) it guarantees fundamental rights to all citizens and provides for an independent judiciary headed by the Supreme Court; (6) it makes Urdu the national language. Thus the 1973 Constitution is Islamic, federal, democratic and parliamentary, and it remains the supreme law of the country."),
("4.2", "medium", "Give a brief account of the constitutional development of Pakistan up to 1973.", "1973 تک پاکستان کے دستوری ارتقا کا مختصر جائزہ لیجیے۔",
 "After independence in 1947, Pakistan at first ran under the amended Government of India Act 1935 as an interim constitution. Framing a permanent constitution proved difficult because of differences between the two wings of the country and political instability. The first constitution was passed in 1956, which declared Pakistan an Islamic Republic with a parliamentary system, but it was abrogated in 1958 when martial law was imposed. The second constitution came in 1962, introducing a presidential system, but it too was abrogated in 1969. After the separation of East Pakistan in 1971, the elected Assembly framed the 1973 Constitution, which was passed unanimously and enforced on 14 August 1973. It established an Islamic, federal and parliamentary system and, despite later amendments and suspensions, remains in force as the country's permanent constitution. This long and difficult journey shows the struggle for a stable, agreed constitution in Pakistan."),
])

# ───────────── Chapter 5: Economy of Pakistan ─────────────
U[5] = dict(MCQ=[
("5.1", "easy", "The backbone of Pakistan's economy is:", "پاکستان کی معیشت کی ریڑھ کی ہڈی ہے:",
 ["agriculture", "tourism", "mining", "fishing"], ["زراعت", "سیاحت", "کان کنی", "ماہی گیری"],
 "Agriculture is the backbone of Pakistan's economy."),
("5.2", "easy", "The largest industry of Pakistan is the:", "پاکستان کی سب سے بڑی صنعت ہے:",
 ["textile industry", "steel industry", "sugar industry", "cement industry"], ["ٹیکسٹائل (کپڑا) کی صنعت", "فولاد کی صنعت", "چینی کی صنعت", "سیمنٹ کی صنعت"],
 "The textile (cotton) industry is Pakistan's largest."),
("5.1", "medium", "Which of the following is a major cash crop of Pakistan?", "درج ذیل میں سے پاکستان کی اہم نقد آور فصل کون سی ہے؟",
 ["cotton", "spinach", "onion", "garlic"], ["کپاس", "پالک", "پیاز", "لہسن"],
 "Cotton is a major cash crop; wheat is the main food crop."),
], SHORT=[
("5.1", "easy", "Why is agriculture important for Pakistan's economy?", "پاکستان کی معیشت کے لیے زراعت کیوں اہم ہے؟",
 "Agriculture is the backbone of Pakistan's economy: it provides food for the people, employs a large part of the labour force, supplies raw materials such as cotton to industries, and earns foreign exchange through the export of crops like cotton and rice. A large share of the national income comes from agriculture."),
("5.4", "medium", "Write any two problems faced by Pakistan's economy.", "پاکستان کی معیشت کو درپیش کوئی دو مسائل لکھیے۔",
 "Pakistan's economy faces problems such as low agricultural and industrial productivity, shortage of energy (electricity and gas), a growing population that increases demand, dependence on imports and foreign loans, trade deficit, inflation, and lack of modern technology and capital. These slow down economic growth."),
], LONG=[
("5.2", "medium", "Discuss the importance of industry in the economy of Pakistan.", "پاکستان کی معیشت میں صنعت کی اہمیت پر بحث کیجیے۔",
 "Industry plays a vital role in the economy of Pakistan. It increases national income and wealth, provides employment to millions of people, and reduces dependence on agriculture alone. Industries process the raw materials produced by agriculture — for example the textile industry uses cotton — adding value and earning large amounts of foreign exchange through exports. Industries also produce goods needed at home, reducing imports, and support other sectors such as transport and trade. The main industries of Pakistan include textiles (the largest), sugar, cement, fertilizers, leather, sports goods and surgical instruments. Industrial growth brings new technology, skills and modernisation to the country. However, industry in Pakistan faces difficulties such as energy shortages, lack of capital and modern machinery, and competition. By removing these problems and promoting industrialisation, Pakistan can create jobs, increase exports and achieve faster economic development."),
("5.1", "medium", "Describe the importance and problems of agriculture in Pakistan.", "پاکستان میں زراعت کی اہمیت اور مسائل بیان کیجیے۔",
 "Agriculture is the most important sector of Pakistan's economy. Its importance lies in the fact that it feeds the whole population, employs nearly half the labour force, provides raw materials such as cotton and sugarcane to industries, and earns valuable foreign exchange through the export of cotton, rice and other products; a large part of the national income comes from it. The main crops are wheat (the chief food crop), cotton, rice, sugarcane and maize, supported by the great canal system of the Indus. However, agriculture faces many problems: old and traditional methods and low per-acre yields; shortage and uneven supply of water, with waterlogging and salinity damaging the soil; fragmentation of landholdings; lack of good seeds, fertilizers and credit for small farmers; and losses from pests, floods and droughts. By providing modern methods, better water management, good seeds and credit, Pakistan can greatly increase its agricultural output and strengthen its economy."),
])

# ───────────── Chapter 6: Society and Culture of Pakistan ─────────────
U[6] = dict(MCQ=[
("6.1", "easy", "The national language of Pakistan is:", "پاکستان کی قومی زبان ہے:",
 ["Urdu", "English", "Punjabi", "Sindhi"], ["اردو", "انگریزی", "پنجابی", "سندھی"],
 "Urdu is the national language of Pakistan."),
("6.2", "easy", "The national dress, food and festivals of a people are part of their:", "کسی قوم کا قومی لباس، کھانا اور تہوار اس کے کس کا حصہ ہیں؟",
 ["culture", "constitution", "economy", "geography"], ["ثقافت", "آئین", "معیشت", "جغرافیہ"],
 "Dress, food and festivals are part of culture."),
("6.4", "medium", "Unity among the different peoples and provinces of Pakistan is called:", "پاکستان کے مختلف لوگوں اور صوبوں میں اتحاد کہلاتا ہے:",
 ["national integration", "foreign policy", "privatization", "urbanization"], ["قومی یکجہتی (نیشنل انٹیگریشن)", "خارجہ پالیسی", "نجکاری", "شہری کاری"],
 "National integration is unity among the people."),
], SHORT=[
("6.1", "easy", "Why was Urdu chosen as the national language of Pakistan?", "اردو کو پاکستان کی قومی زبان کیوں چنا گیا؟",
 "Urdu was chosen as the national language because it was understood and spoken across all the regions of Pakistan, it was closely linked with the Pakistan Movement and Muslim culture, and it was not the language of only one province, so it could serve as a common link language to unite the whole nation."),
("6.2", "medium", "Write any two features of the culture of Pakistan.", "پاکستان کی ثقافت کی کوئی دو خصوصیات لکھیے۔",
 "The culture of Pakistan is based on Islam, which shapes its values, festivals (Eid) and way of life. It is rich and varied, with different regional dress, food, music, crafts and languages (Punjabi, Sindhi, Pashto, Balochi) blending into one national culture. Hospitality, respect for elders and family ties are also important features."),
], LONG=[
("6.4", "medium", "What is national integration? Explain its importance and the ways to promote it in Pakistan.", "قومی یکجہتی کیا ہے؟ پاکستان میں اس کی اہمیت اور فروغ کے طریقے بیان کیجیے۔",
 "National integration means the sense of unity and brotherhood among all the people of a country, rising above differences of province, language, caste or sect, so that they feel and act as one nation. Its importance for Pakistan is very great: the country is made up of several provinces and many language and ethnic groups, and only unity among them can ensure peace, stability, progress and strong defence; disunity, on the other hand, weakens the country and was one cause of the separation of East Pakistan in 1971. National integration can be promoted in several ways: by stressing the common bond of Islam and the ideology of Pakistan; by giving all provinces and groups equal rights, justice and a fair share in resources and government; by promoting Urdu as a common language while respecting regional languages; through a common system of education that teaches national unity; by improving communication, trade and movement between regions; and by removing the sense of deprivation through balanced development. In this way the people of Pakistan can be bound together into one strong nation."),
("6.3", "medium", "Discuss the importance of education for the development of Pakistan.", "پاکستان کی ترقی کے لیے تعلیم کی اہمیت پر بحث کیجیے۔",
 "Education is the key to the development of any nation, and especially for Pakistan. Its importance is many-sided: education removes ignorance and produces aware, responsible citizens; it creates the skilled manpower — doctors, engineers, teachers, technicians — needed to run the economy and the state; it increases productivity in agriculture and industry and helps in the use of modern technology; it promotes good character, tolerance and national unity; and it enables people to understand their rights and duties, strengthening democracy. An educated nation can solve its problems, compete in the modern world and raise its standard of living. Unfortunately, Pakistan's literacy rate is still low, and the education system faces problems such as shortage of funds, poor facilities, and a gap between different kinds of schooling. By spending more on education, building schools, training teachers, and spreading technical and female education, Pakistan can make rapid progress. Therefore education must be given the highest priority for national development."),
])

# ───────────── Chapter 7: Pakistan and the World ─────────────
U[7] = dict(MCQ=[
("7.4", "easy", "Pakistan is a member of the United Nations and also of the OIC, which represents the:", "پاکستان اقوامِ متحدہ اور ⟨OIC⟩ کا رکن ہے، جو کس کی نمائندگی کرتی ہے؟",
 ["Muslim world", "European Union", "African states", "Latin America"], ["عالمِ اسلام", "یورپی یونین", "افریقی ریاستوں", "لاطینی امریکہ"],
 "The OIC is the Organization of Islamic Cooperation."),
("7.2", "easy", "The China-Pakistan Economic Corridor is commonly known as:", "پاک چین اقتصادی راہداری عام طور پر کس نام سے معروف ہے؟",
 ["CPEC", "SAARC", "NATO", "ECO"], ["⟨CPEC⟩", "⟨SAARC⟩", "⟨NATO⟩", "⟨ECO⟩"],
 "CPEC links Pakistan and China economically."),
("7.1", "medium", "A basic principle of Pakistan's foreign policy is:", "پاکستان کی خارجہ پالیسی کا ایک بنیادی اصول ہے:",
 ["friendship and peace with all nations", "interference in others", "isolation", "aggression"], ["تمام اقوام سے دوستی اور امن", "دوسروں میں مداخلت", "تنہائی", "جارحیت"],
 "Pakistan seeks friendly, peaceful relations with all states."),
], SHORT=[
("7.1", "easy", "Write any two basic principles of Pakistan's foreign policy.", "پاکستان کی خارجہ پالیسی کے کوئی دو بنیادی اصول لکھیے۔",
 "The basic principles of Pakistan's foreign policy include: friendship and peaceful relations with all countries; protection of the country's independence, sovereignty and territorial integrity; support for the Muslim world and the cause of oppressed peoples (such as Kashmir and Palestine); non-interference in the internal affairs of other states; and support for the United Nations and world peace."),
("7.2", "medium", "Describe Pakistan's relations with China.", "چین کے ساتھ پاکستان کے تعلقات بیان کیجیے۔",
 "Pakistan and China enjoy a long and deep friendship often called 'all-weather' and 'higher than the mountains, deeper than the sea'. The two countries cooperate closely in trade, defence and technology; China has helped Pakistan in building roads, dams and industries; and the China-Pakistan Economic Corridor (CPEC) linking Gwthe Gwadar port with China is a major project for the economic development of both. This friendship is a cornerstone of Pakistan's foreign policy."),
], LONG=[
("7.1", "medium", "Explain the basic principles and objectives of Pakistan's foreign policy.", "پاکستان کی خارجہ پالیسی کے بنیادی اصول اور مقاصد بیان کیجیے۔",
 "Foreign policy is the set of principles by which a country conducts its relations with other states. The main objectives of Pakistan's foreign policy are to protect its independence, sovereignty and territorial integrity, to ensure its security, and to promote its economic development and good name in the world. Its basic principles are: (1) friendship and peaceful relations with all nations, especially its neighbours; (2) support for the unity and causes of the Muslim world (the Ummah), including Kashmir and Palestine; (3) non-interference in the internal affairs of other countries and respect for their sovereignty; (4) support for the right of self-determination of oppressed peoples; (5) faith in the United Nations and other international organisations and in the peaceful settlement of disputes; and (6) seeking cooperation and mutual benefit in trade, economy and defence, for example close friendship with China and relations with the USA and other states. Guided by these principles, Pakistan tries to safeguard its interests while working for regional and world peace."),
("7.3", "medium", "Discuss Pakistan's role in the Muslim world (Ummah).", "عالمِ اسلام (امت) میں پاکستان کے کردار پر بحث کیجیے۔",
 "Pakistan was founded in the name of Islam, and so unity with and service to the Muslim world (Ummah) is a central part of its foreign policy. Pakistan has always worked for the unity, strength and welfare of Muslim countries. It is an active and founding member of the Organization of Islamic Cooperation (OIC) and has hosted and supported many of its efforts. Pakistan has stood firmly for the rights of oppressed Muslims, especially the people of Kashmir and Palestine, raising their cause on every international forum. It has built strong ties of brotherhood, trade and defence with Muslim countries such as Saudi Arabia, Turkey, Iran and the Gulf states, and many Pakistanis work in these countries, strengthening the bonds further. Pakistan has also provided skilled manpower, military training and help to several Muslim states. As the only Muslim nuclear power, Pakistan is seen as a source of strength for the Ummah. Thus Pakistan plays an important and respected role in promoting the unity and interests of the Muslim world."),
])
