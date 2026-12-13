# -*- coding: utf-8 -*-
"""Sindh boards Islamiat (Compulsory) XI (HSSC-I) — Sindh revised curriculum.
Standard HSSC-I Islamiat content (Quran, Hadith, Aqaid, Ibadaat, Seerah, Akhlaq, personalities). Written in our own
words; every item carries English and Urdu. Chapter engine, prints in Urdu and English medium.
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT: (sec, diff, q, q_ur, ans)
LONG (whole question): (sec, diff, q, q_ur, ans)"""

U = {}

# ───────────── Unit 1: Holy Quran ─────────────
U[1] = dict(MCQ=[
("1.1", "easy", "The Holy Quran was revealed over a period of about:", "قرآنِ کریم تقریباً کتنی مدت میں نازل ہوا؟",
 ["23 years", "10 years", "40 years", "5 years"], ["۲۳ سال", "۱۰ سال", "۴۰ سال", "۵ سال"],
 "Revelation continued for about 23 years of the Prophet's mission."),
("1.1", "easy", "The first revelation to the Holy Prophet (PBUH) began with the word:", "نبی کریم ﷺ پر پہلی وحی کا آغاز کس لفظ سے ہوا؟",
 ["Iqra", "Alhamd", "Qul", "Ya-Sin"], ["اقرأ", "الحمد", "قل", "یٰسٓ"],
 "The first revealed words were 'Iqra' (Read) of Surah Al-Alaq."),
("1.2", "medium", "The longest surah of the Holy Quran is:", "قرآنِ کریم کی سب سے طویل سورت کون سی ہے؟",
 ["Al-Baqarah", "Al-Fatihah", "Al-Ikhlas", "An-Nas"], ["البقرہ", "الفاتحہ", "الاخلاص", "الناس"],
 "Surah Al-Baqarah is the longest surah."),
], SHORT=[
("1.1", "easy", "What is meant by Wahi (revelation)?", "وحی سے کیا مراد ہے؟",
 "Wahi is the word of Allah revealed to His prophets through the angel Jibrail (AS). The Holy Quran is the final and complete Wahi, revealed to the Holy Prophet Muhammad (PBUH) for the guidance of all mankind."),
("1.2", "medium", "Write two teachings of the Holy Quran about the rights of other people.", "دوسروں کے حقوق کے بارے میں قرآنِ کریم کی دو تعلیمات لکھیے۔",
 "The Quran teaches us to be just and truthful, to fulfil trusts and promises, to be kind to parents, relatives, neighbours and the poor, to give the orphan and the needy their rights, and not to usurp anyone's wealth or harm anyone. It makes the rights of people (Huquq-ul-Ibad) a part of faith."),
], LONG=[
("1.1", "medium", "Describe the importance and virtues of the Holy Quran in the life of a Muslim.", "ایک مسلمان کی زندگی میں قرآنِ کریم کی اہمیت اور فضیلت بیان کیجیے۔",
 "The Holy Quran is the final and complete book of Allah, revealed to the Holy Prophet Muhammad (PBUH). It is a source of guidance for all human beings until the Day of Judgement. Its importance and virtues are many: it is the word of Allah, free from every kind of change or error, as Allah Himself has promised to protect it; it guides us in matters of faith, worship, morals and dealings; reciting and acting upon it is a source of great reward and blessing; it is a healing (shifa) and mercy for the believers; and it will intercede for its reader on the Day of Judgement. A Muslim should recite the Quran regularly, understand its meaning and follow its teachings in daily life."),
("1.2", "medium", "What guidance does the Holy Quran give about belief in Tawheed and the Hereafter?", "قرآنِ کریم توحید اور آخرت پر ایمان کے بارے میں کیا رہنمائی دیتا ہے؟",
 "The Holy Quran repeatedly invites people to Tawheed — the belief that Allah is One, has no partner, and is the Creator and Sustainer of all. It teaches that only Allah deserves worship and that associating partners with Him (Shirk) is the greatest sin. The Quran also makes clear the reality of the Hereafter: that this life is temporary, that everyone will die and be raised again on the Day of Judgement, and that each person will be rewarded for good deeds with Paradise and punished for evil with Hell. Belief in Tawheed and the Hereafter keeps a Muslim honest, responsible and conscious of Allah in all actions."),
])

# ───────────── Unit 2: Hadith ─────────────
U[2] = dict(MCQ=[
("2.1", "easy", "The sayings, actions and approvals of the Holy Prophet (PBUH) are called:", "نبی کریم ﷺ کے اقوال، افعال اور تقریرات کو کہتے ہیں:",
 ["Hadith", "Ijma", "Qiyas", "Tafsir"], ["حدیث", "اجماع", "قیاس", "تفسیر"],
 "Hadith is the record of the Prophet's words, deeds and approvals."),
("2.1", "medium", "The Hadith is the ____ source of Islamic law after the Holy Quran.", "قرآنِ کریم کے بعد حدیث اسلامی قانون کا کون سا ماخذ ہے؟",
 ["second", "first", "third", "fourth"], ["دوسرا", "پہلا", "تیسرا", "چوتھا"],
 "After the Quran, Hadith/Sunnah is the second source of Shariah."),
], SHORT=[
("2.1", "easy", "What is the difference between Hadith and Sunnah?", "حدیث اور سنت میں کیا فرق ہے؟",
 "Hadith is the recorded words, actions and approvals of the Holy Prophet (PBUH). Sunnah is the practice and way of life of the Prophet (PBUH) — what he regularly did and taught. In short, Hadith is the report, and Sunnah is the practice it describes; both are a source of guidance after the Quran."),
("2.2", "medium", "Write the teaching of any one Hadith about good character.", "اچھے اخلاق کے بارے میں کسی ایک حدیث کی تعلیم لکھیے۔",
 "The Holy Prophet (PBUH) said that the best among people are those who have the best character, and that a true believer is one from whose hand and tongue other people are safe. These ahadith teach us to be gentle, honest and kind, and never to harm others by word or deed."),
], LONG=[
("2.1", "medium", "Explain the importance of Hadith as a source of guidance in Islam.", "اسلام میں ماخذِ ہدایت کی حیثیت سے حدیث کی اہمیت بیان کیجیے۔",
 "Hadith is the second source of guidance in Islam after the Holy Quran. Its importance lies in the fact that the Quran gives principles while the Hadith and Sunnah of the Prophet (PBUH) explain and apply them in detail. For example, the Quran commands us to pray and give zakat, but the number, method and times of prayer and the rules of zakat are learnt from the Hadith. Allah commands the believers in the Quran to obey the Prophet and to follow him, which makes the Hadith binding. The Companions preserved the ahadith with great care, and scholars later collected them in books such as Sahih Bukhari and Sahih Muslim. Thus the Hadith explains the Quran, completes the law, and gives Muslims a practical model to follow."),
("2.2", "medium", "Describe the teachings of the Holy Prophet (PBUH) about the rights of neighbours and kindness.", "پڑوسیوں کے حقوق اور حسنِ سلوک کے بارے میں نبی کریم ﷺ کی تعلیمات بیان کیجیے۔",
 "The Holy Prophet (PBUH) laid great stress on kindness and good dealings. About neighbours he said that Jibrail (AS) kept advising him about the neighbour so much that he thought the neighbour would be made an heir. He taught that a person is not a true believer if his neighbour is not safe from his harm, and that one should share food and help a neighbour in need, whether Muslim or non-Muslim. More generally, he taught mercy to all creation — being kind to the young, respectful to elders, caring to the poor and orphans, and gentle even to animals. These teachings build a peaceful, caring society in which everyone's rights are respected."),
])

# ───────────── Unit 3: Tawheed and Aqaid (Faith) ─────────────
U[3] = dict(MCQ=[
("3.1", "easy", "The belief in the Oneness of Allah is called:", "اللہ تعالیٰ کی وحدانیت پر ایمان کہلاتا ہے:",
 ["Tawheed", "Risalat", "Aakhirat", "Shirk"], ["توحید", "رسالت", "آخرت", "شرک"],
 "Tawheed is belief in the absolute Oneness of Allah."),
("3.2", "easy", "Belief that Muhammad (PBUH) is the last of the prophets is called:", "یہ عقیدہ کہ محمد ﷺ آخری نبی ہیں کہلاتا ہے:",
 ["Khatm-e-Nubuwwat", "Tawheed", "Ijma", "Hijrat"], ["ختمِ نبوت", "توحید", "اجماع", "ہجرت"],
 "Khatm-e-Nubuwwat: the Prophet (PBUH) is the final prophet."),
("3.3", "medium", "The Day of Judgement and life after death is referred to as belief in:", "روزِ قیامت اور مرنے کے بعد کی زندگی کس عقیدے سے متعلق ہے؟",
 ["Aakhirat", "Risalat", "Tawheed", "Jihad"], ["آخرت", "رسالت", "توحید", "جہاد"],
 "Aakhirat is belief in the Hereafter."),
], SHORT=[
("3.1", "easy", "What is Tawheed? Why is it the foundation of Islam?", "توحید کیا ہے؟ یہ اسلام کی بنیاد کیوں ہے؟",
 "Tawheed is the belief that Allah is One, without any partner, and that He alone is the Creator, Owner and the One worthy of worship. It is the foundation of Islam because the whole religion rests on it: all worship, obedience and hope are directed to Allah alone, and accepting Tawheed is the first step of faith (declared in the Kalima)."),
("3.3", "medium", "Write two effects of belief in the Hereafter on a person's life.", "آخرت پر ایمان کے انسان کی زندگی پر دو اثرات لکھیے۔",
 "Belief in the Hereafter makes a person responsible and God-conscious: he does good and avoids evil, knowing he will be answerable to Allah. It gives patience in hardship and hope of reward, keeps him honest and just in dealings, and stops him from oppression and sin even when no one is watching."),
], LONG=[
("3.2", "medium", "Explain the belief in Risalat (Prophethood) and the finality of Prophethood (Khatm-e-Nubuwwat).", "رسالت اور ختمِ نبوت کے عقیدے کی وضاحت کیجیے۔",
 "Risalat is the belief that Allah sent prophets and messengers to guide mankind, from Hazrat Adam (AS) to the last Prophet Hazrat Muhammad (PBUH). The prophets conveyed Allah's message, taught people Tawheed and good conduct, and were the best examples for their people. Belief in all the prophets is a part of faith. Khatm-e-Nubuwwat is the belief that Hazrat Muhammad (PBUH) is the last of the prophets and that no prophet will come after him, as the Quran calls him 'Khatam-un-Nabiyyin' (the Seal of the Prophets). With him the message of Islam was completed and perfected for all time. Anyone who claims prophethood after him is a false claimant, and denying this belief takes a person out of Islam. This belief protects the completeness and finality of Islam."),
("3.1", "medium", "What is Shirk? Describe its kinds and why Islam forbids it so strongly.", "شرک کیا ہے؟ اس کی اقسام اور اسلام میں اس کی سخت ممانعت کی وجہ بیان کیجیے۔",
 "Shirk means associating partners with Allah in His being, attributes or worship. Its kinds include: Shirk in worship (praying or prostrating to others, seeking help from them as one would from Allah), Shirk in attributes (believing someone else shares Allah's knowledge or power), and hidden Shirk such as showing off (riya) in worship. Islam forbids Shirk most strongly because it is against Tawheed, the very foundation of faith; the Quran calls it the greatest wrong (zulm) and the one sin that will not be forgiven if a person dies upon it without repentance. Shirk lowers the dignity of man by making him bow to created things, and it destroys the purity of faith. Therefore a Muslim must worship and ask only from Allah."),
])

# ───────────── Unit 4: Ibadaat (Worship) ─────────────
U[4] = dict(MCQ=[
("4.1", "easy", "The number of obligatory (fard) prayers in a day and night is:", "دن رات میں فرض نمازوں کی تعداد ہے:",
 ["five", "three", "seven", "two"], ["پانچ", "تین", "سات", "دو"],
 "There are five obligatory prayers each day and night."),
("4.2", "medium", "The rate of Zakat on wealth (after conditions are met) is:", "مال پر زکوٰۃ کی شرح (شرائط پوری ہونے پر) ہے:",
 ["2.5%", "5%", "10%", "1%"], ["۲.۵ فیصد", "۵ فیصد", "۱۰ فیصد", "۱ فیصد"],
 "Zakat is 2.5% (one-fortieth) of saved wealth held for a year."),
("4.3", "easy", "Fasting in the month of Ramadan is called:", "رمضان کے مہینے کے روزے کہلاتے ہیں:",
 ["Sawm", "Hajj", "Zakat", "Salah"], ["صوم (روزہ)", "حج", "زکوٰۃ", "نماز"],
 "Sawm is the fast of Ramadan, the fourth pillar of Islam."),
], SHORT=[
("4.1", "easy", "What is the importance of Salah (prayer) in Islam?", "اسلام میں نماز کی اہمیت کیا ہے؟",
 "Salah is the second pillar of Islam and the most important form of worship after faith. It is a direct link between a servant and Allah, offered five times a day. It reminds a Muslim of Allah, keeps him away from indecency and evil, teaches discipline, punctuality and equality, and will be the first deed to be questioned on the Day of Judgement."),
("4.2", "medium", "What is Zakat? State two of its benefits for society.", "زکوٰۃ کیا ہے؟ معاشرے کے لیے اس کے دو فائدے بیان کیجیے۔",
 "Zakat is the obligatory giving of a fixed share (2.5%) of one's saved wealth to the poor and needy; it is the third pillar of Islam. Its benefits for society: it reduces poverty and the gap between rich and poor, purifies wealth and the giver's heart from greed, helps the needy, orphans and the debt-ridden, and keeps wealth circulating instead of being hoarded, bringing balance and brotherhood to society."),
], LONG=[
("4.3", "medium", "Describe Hajj and its importance as a pillar of Islam.", "حج اور بحیثیت رکنِ اسلام اس کی اہمیت بیان کیجیے۔",
 "Hajj is the pilgrimage to the Holy Kaaba in Makkah, performed in the month of Zilhajj, and is the fifth pillar of Islam. It is obligatory once in a lifetime on every adult Muslim who has the health and wealth to undertake it. The pilgrim puts on the simple white Ihram, performs Tawaf of the Kaaba, Sa'i between Safa and Marwah, stays at Arafat, and completes the other rites. Its importance: Hajj is a great act of worship that washes away sins and brings a person closer to Allah; it is a magnificent display of the unity and equality of Muslims, as people of every colour, country and rank stand together in the same dress; it revives the memory of the sacrifices of Hazrat Ibrahim (AS); and it teaches patience, sacrifice, brotherhood and devotion. A Hajj performed sincerely makes a believer as pure as a newborn child."),
("4.1", "medium", "Explain how the five pillars of Islam build an individual and a society.", "اسلام کے پانچ ارکان کس طرح فرد اور معاشرے کی تعمیر کرتے ہیں؟ وضاحت کیجیے۔",
 "The five pillars of Islam are the Kalima (declaration of faith), Salah (prayer), Zakat (charity), Sawm (fasting) and Hajj (pilgrimage). Together they build both the individual and society. The Kalima fixes belief in Tawheed and the Prophethood, giving life a clear purpose. Salah, offered five times a day, keeps a person God-conscious, disciplined and pure, and gathers people in congregation as equals. Zakat purifies wealth and the heart, supports the poor and reduces inequality. Sawm teaches self-control, patience and sympathy for the hungry, and strengthens taqwa. Hajj unites Muslims from all over the world and teaches sacrifice and brotherhood. Thus the pillars reform the individual's belief, worship and character, and at the same time create a just, caring and united society."),
])

# ───────────── Unit 5: Seerah of the Holy Prophet (PBUH) ─────────────
U[5] = dict(MCQ=[
("5.1", "easy", "The Holy Prophet (PBUH) was born in the city of:", "نبی کریم ﷺ کس شہر میں پیدا ہوئے؟",
 ["Makkah", "Madinah", "Taif", "Jerusalem"], ["مکہ", "مدینہ", "طائف", "بیت المقدس"],
 "The Prophet (PBUH) was born in Makkah in the Year of the Elephant."),
("5.2", "medium", "The migration of the Holy Prophet (PBUH) from Makkah to Madinah is called:", "نبی کریم ﷺ کی مکہ سے مدینہ ہجرت کہلاتی ہے:",
 ["Hijrat", "Bi'that", "Mi'raj", "Fath"], ["ہجرت", "بعثت", "معراج", "فتح"],
 "Hijrat marks the start of the Islamic (Hijri) calendar."),
], SHORT=[
("5.1", "easy", "What titles was the Holy Prophet (PBUH) known by before Prophethood, and why?", "نبوت سے پہلے نبی کریم ﷺ کن القاب سے مشہور تھے اور کیوں؟",
 "Even before Prophethood, the people of Makkah called him As-Sadiq (the truthful) and Al-Amin (the trustworthy) because of his perfect honesty and trustworthiness. People left their valuables in his care, and everyone trusted his word, which shows his noble character from a young age."),
("5.3", "medium", "Write two examples of the excellent character (Akhlaq) of the Holy Prophet (PBUH).", "نبی کریم ﷺ کے اعلیٰ اخلاق کی دو مثالیں لکھیے۔",
 "The Holy Prophet (PBUH) forgave those who had harmed him, as he did at the conquest of Makkah; he was kind to the poor, orphans, women and even his enemies; he was truthful, humble and patient; and he kept his promises and dealt justly with all. His whole life was a perfect model of good character, which the Quran itself praises."),
], LONG=[
("5.2", "medium", "Describe the importance and lessons of the Hijrat (migration to Madinah).", "ہجرتِ مدینہ کی اہمیت اور اس سے ملنے والے اسباق بیان کیجیے۔",
 "The Hijrat was the migration of the Holy Prophet (PBUH) and his Companions from Makkah to Madinah after years of persecution. Its importance: it saved the Muslims from oppression, gave them a place where they could live and worship freely, and allowed the first Islamic state and society to be built in Madinah. The Islamic (Hijri) calendar begins from this event, showing its great significance. The lessons of Hijrat are many: it teaches firm faith and trust in Allah, patience and sacrifice for the sake of religion, the importance of planning and taking means (as the Prophet did), and the brotherhood between the Muhajireen and the Ansar who shared their homes and wealth. The Hijrat turned a persecuted community into a strong, united ummah."),
("5.1", "medium", "Give an account of the early life of the Holy Prophet (PBUH) up to the first revelation.", "نبی کریم ﷺ کی ابتدائی زندگی کا پہلی وحی تک احوال بیان کیجیے۔",
 "The Holy Prophet (PBUH) was born in Makkah in 571 CE, the Year of the Elephant, in the noble family of Banu Hashim. His father Abdullah had passed away before his birth, and his mother Amina died when he was six, so he was cared for first by his grandfather Abdul Muttalib and then by his uncle Abu Talib. From childhood he was known for his truthfulness and trustworthiness, earning the titles As-Sadiq and Al-Amin. He worked as a shepherd and later in trade, and married Hazrat Khadija (RA). He disliked the idol-worship and evils of his people and often went to the cave of Hira to worship Allah. At the age of forty, while in the cave of Hira, the angel Jibrail (AS) brought the first revelation beginning with 'Iqra', and his mission of Prophethood began. His early life shows a pure, honest and thoughtful character that prepared him for his great mission."),
])

# ───────────── Unit 6: Akhlaq and Social Life ─────────────
U[6] = dict(MCQ=[
("6.1", "easy", "Good moral character and manners in Islam are called:", "اسلام میں اچھے اخلاق و کردار کہلاتے ہیں:",
 ["Akhlaq", "Ibadat", "Aqaid", "Jihad"], ["اخلاق", "عبادت", "عقائد", "جہاد"],
 "Akhlaq refers to Islamic morals and good conduct."),
("6.2", "medium", "The rights that people owe to one another in Islam are called:", "اسلام میں لوگوں کے ایک دوسرے پر حقوق کہلاتے ہیں:",
 ["Huquq-ul-Ibad", "Huquq-Allah", "Zakat", "Sawm"], ["حقوق العباد", "حقوق اللہ", "زکوٰۃ", "صوم"],
 "Huquq-ul-Ibad are the rights of fellow human beings."),
], SHORT=[
("6.1", "easy", "What is meant by Akhlaq? Name any two good morals taught by Islam.", "اخلاق سے کیا مراد ہے؟ اسلام کی سکھائی ہوئی کوئی دو اچھی خصلتیں بتائیے۔",
 "Akhlaq means good moral character and conduct. Islam teaches many good morals, such as truthfulness, honesty, patience, humility, kindness, keeping promises, justice, forgiveness and respect for elders. These qualities make a person trustworthy and useful to society."),
("6.2", "medium", "Write two rights of parents upon their children in Islam.", "اسلام میں والدین کے اولاد پر دو حقوق لکھیے۔",
 "Children must obey and respect their parents, speak to them gently and never say even 'uff' to them. They should serve them, especially in old age, pray for them, look after their needs, and never hurt them. The Quran places kindness to parents right after the worship of Allah."),
], LONG=[
("6.1", "medium", "Describe the importance of good character (Akhlaq) in Islam and its effects on society.", "اسلام میں حسنِ اخلاق کی اہمیت اور معاشرے پر اس کے اثرات بیان کیجیے۔",
 "Good character (Akhlaq) holds a very high place in Islam. The Holy Prophet (PBUH) said that he was sent to perfect good morals, and that the best of people are those with the best character. Islam teaches truthfulness, honesty, justice, patience, humility, kindness, forgiveness and the fulfilling of promises, and forbids lying, backbiting, cheating, pride and cruelty. The effects of good character on society are great: it builds trust and love among people, reduces disputes and crime, protects the rights of others, and creates a peaceful, just and cooperative community. A society of people with good Akhlaq is strong and happy, while bad morals destroy peace and unity. Therefore a Muslim must adopt good character both in worship and in daily dealings, following the example of the Holy Prophet (PBUH)."),
("6.2", "medium", "Explain the balance between Huquq-Allah (rights of Allah) and Huquq-ul-Ibad (rights of people) in Islam.", "اسلام میں حقوق اللہ اور حقوق العباد کے درمیان توازن کی وضاحت کیجیے۔",
 "Islam divides duties into two kinds: Huquq-Allah, the rights of Allah, and Huquq-ul-Ibad, the rights of fellow human beings. Huquq-Allah include belief in Tawheed, prayer, fasting, zakat and other worship. Huquq-ul-Ibad include kindness and justice to parents, relatives, neighbours, the poor, orphans and all people, fulfilling trusts and promises, and not harming anyone's life, wealth or honour. Islam requires a balance between the two: worship of Allah is not complete if a person ignores the rights of others. In fact, Allah may forgive shortcomings in His own rights through repentance, but the rights of people are not forgiven until the wronged person forgives or is compensated. This balance makes a Muslim both devoted to Allah and good to His creation, and it builds a society that is both God-fearing and just."),
])

# ───────────── Unit 7: Islamic Personalities ─────────────
U[7] = dict(MCQ=[
("7.1", "easy", "The first Caliph of Islam was:", "اسلام کے پہلے خلیفہ کون تھے؟",
 ["Hazrat Abu Bakr (RA)", "Hazrat Umar (RA)", "Hazrat Usman (RA)", "Hazrat Ali (RA)"], ["حضرت ابوبکر صدیق رضی اللہ عنہ", "حضرت عمر رضی اللہ عنہ", "حضرت عثمان رضی اللہ عنہ", "حضرت علی رضی اللہ عنہ"],
 "Hazrat Abu Bakr (RA) was the first of the Khulafa-e-Rashideen."),
("7.1", "medium", "The compilation of the Holy Quran into one volume was begun during the caliphate of:", "قرآنِ کریم کو ایک جلد میں جمع کرنے کا آغاز کس خلیفہ کے دور میں ہوا؟",
 ["Hazrat Abu Bakr (RA)", "Hazrat Ali (RA)", "Hazrat Umar (RA)", "Hazrat Muawiya (RA)"], ["حضرت ابوبکر صدیق رضی اللہ عنہ", "حضرت علی رضی اللہ عنہ", "حضرت عمر رضی اللہ عنہ", "حضرت معاویہ رضی اللہ عنہ"],
 "The Quran was first collected into one book under Hazrat Abu Bakr (RA)."),
], SHORT=[
("7.1", "easy", "Name the four Rightly-Guided Caliphs (Khulafa-e-Rashideen) in order.", "چاروں خلفائے راشدین کے نام ترتیب سے لکھیے۔",
 "The four Rightly-Guided Caliphs, in order, are: Hazrat Abu Bakr Siddiq (RA), Hazrat Umar Farooq (RA), Hazrat Usman Ghani (RA) and Hazrat Ali (RA). They led the Muslim ummah with justice and piety after the Holy Prophet (PBUH)."),
("7.2", "medium", "Write two qualities of Hazrat Umar Farooq (RA) as a ruler.", "بحیثیت حکمران حضرت عمر فاروق رضی اللہ عنہ کی دو خصوصیات لکھیے۔",
 "Hazrat Umar (RA) was famous for his justice and fear of Allah; he treated all people, rich and poor, equally before the law. He set up many institutions of good governance, such as the department of justice, the treasury (Bait-ul-Mal), a stipend system and the Islamic calendar, and he personally looked after the welfare of his people, even the poor and the weak."),
], LONG=[
("7.1", "medium", "Describe the life and services of Hazrat Abu Bakr Siddiq (RA) to Islam.", "حضرت ابوبکر صدیق رضی اللہ عنہ کی زندگی اور اسلام کے لیے خدمات بیان کیجیے۔",
 "Hazrat Abu Bakr Siddiq (RA) was the closest Companion of the Holy Prophet (PBUH) and the first adult man to accept Islam. He was a wealthy and respected merchant who spent his whole wealth for Islam, freeing many slaves such as Hazrat Bilal (RA). He accompanied the Prophet (PBUH) on the Hijrat and was with him in the cave of Thaur. The Prophet (PBUH) chose him to lead the prayers in his final illness. After the Prophet's passing he became the first Caliph. His great services include keeping the ummah united, firmly dealing with the false claimants of prophethood and those who refused zakat (the Wars of Riddah), and beginning the collection of the Holy Quran into one volume. He ruled with justice, simplicity and deep devotion, and is an outstanding example of faith, sacrifice and loyalty."),
("7.2", "medium", "Write a note on the services of Hazrat Usman Ghani (RA) and Hazrat Ali (RA) to Islam.", "حضرت عثمان غنی رضی اللہ عنہ اور حضرت علی رضی اللہ عنہ کی اسلام کے لیے خدمات پر نوٹ لکھیے۔",
 "Hazrat Usman Ghani (RA), the third Caliph, was known for his modesty, generosity and service to Islam. He spent his wealth freely for the Muslims, equipped the army of Tabuk, and bought a well for the whole community. His greatest service was the preparation of standard copies of the Holy Quran, which were sent to different regions so that all Muslims recited it in one way; for this he is greatly honoured. Hazrat Ali (RA), the fourth Caliph, was the cousin and son-in-law of the Prophet (PBUH) and among the first to accept Islam as a child. He was famous for his knowledge, bravery and justice, took part in almost all the battles, and was known as the 'Gate of Knowledge'. He served Islam with great courage and wisdom throughout his life. Both Caliphs are shining examples of sacrifice, piety and devotion to Islam."),
])
