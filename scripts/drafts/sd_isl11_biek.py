# -*- coding: utf-8 -*-
"""Islamic Education XI (HSSC-I) — Sindh boards, BIEK Karachi Model Paper 2026 (new book). The new STBB book is not
online, so the units are the topic groups the BIEK 2026 model paper asks (50 marks: 10 MCQ x 1; Section B: Q2(a)
translate any 4 of 8 Quranic ayat x 2, Q2(b) translate/explain any 2 of 4 ahadith x 2, Q3 any 4 of 8 short x 2;
Section C any 2 of 3 long x 10). Written in our own words from standard HSSC-I Islamiat content; some items adapted
from our earlier sd_isl11 draft. Every item has English and Urdu (⟨ ⟩ = text read left-to-right).
Quranic Arabic in AYAT is copied exactly from tq9/tq10/tq11/tq12_ayat.json (never typed from memory). Hadith Arabic is
given only for very well-known short ahadith.
MCQ:    (sec, diff, q, q_ur, [correct, w, w, w], [ur_correct, ur_w, ur_w, ur_w], why)
SHORT:  (sec, diff, q, q_ur, ans)
LONG (whole question, 10 marks): (sec, diff, q, q_ur, ans)
AYAT (unit 1; Q2(a) translate an ayah): (sec, diff, q, q_ur, ans) — q holds the Arabic text and its reference and asks
      for the translation; q_ur is the Urdu question with the Arabic kept as is; ans = English translation + one-line lesson.
HADITH (unit 2; Q2(b) translate/explain a hadith): (sec, diff, q, q_ur, ans) — same shape as AYAT; q gives the hadith
      (Arabic where certain, else in translation) with its source, ans = English translation/explanation + lesson."""

UNITS = {
 1: "Holy Quran",
 2: "Hadith and Sunnah",
 3: "Tawheed and Aqaid (Faith)",
 4: "Ibadaat (Worship)",
 5: "Seerah: Rahmat-ul-lil-Alameen",
 6: "Akhlaq and Social Life",
 7: "Islamic Personalities",
}

SECS = {
 "1.1": "Revelation (Wahi) and introduction of the Holy Quran", "1.2": "Compilation and preservation of the Quran",
 "1.3": "Teachings of the Holy Quran", "1.4": "Selected Quranic ayat (translation and lesson)",
 "2.1": "Hadith and Sunnah: meaning and importance", "2.2": "Compilation of Hadith and the Sihah Sittah",
 "2.3": "Selected ahadith (translation and explanation)",
 "3.1": "Tawheed and Shirk", "3.2": "Risalat and Khatm-e-Nubuwwat", "3.3": "Aakhirat (the Hereafter)",
 "3.4": "Angels, revealed books and Taqdeer",
 "4.1": "Salat (prayer)", "4.2": "Saum (fasting)", "4.3": "Zakat", "4.4": "Hajj",
 "5.1": "Rahmat-ul-lil-Alameen: mercy of the Holy Prophet (PBUH)", "5.2": "Makki life and Hijrat",
 "5.3": "Madani life: Mithaq-e-Madinah, Hudaybiyyah and Fath-e-Makkah", "5.4": "Khutba Hajjat-ul-Wida and Uswa-e-Hasana",
 "6.1": "Akhlaq-e-Hasana (good character)", "6.2": "Huquq-ul-Ibad (rights of people)",
 "6.3": "Social evils and their remedies",
 "7.1": "Khulafa-e-Rashideen", "7.2": "Ummahat-ul-Momineen and Hazrat Fatimah (RA)",
 "7.3": "Imams and scholars of Islam",
}

U = {}

# ───────────────────────── Unit 1: Holy Quran ─────────────────────────
U[1] = dict(MCQ=[
("1.1", "easy", "The Holy Quran was revealed over a period of about:", "قرآنِ مجید تقریباً کتنے عرصے میں نازل ہوا؟",
 ["23 years", "13 years", "10 years", "40 years"], ["⟨23⟩ سال", "⟨13⟩ سال", "⟨10⟩ سال", "⟨40⟩ سال"],
 "Revelation continued from the start of Prophethood until shortly before the Prophet's death, about 23 years."),
("1.1", "easy", "The first revelation came to the Holy Prophet (PBUH) in the cave of:", "نبی کریم ﷺ پر پہلی وحی کس غار میں نازل ہوئی؟",
 ["Hira", "Thawr", "Uhud", "Safa"], ["غارِ حرا", "غارِ ثور", "اُحد", "صفا"],
 "The first verses of Surah Al-Alaq were revealed in the cave of Hira."),
("1.1", "easy", "The number of surahs in the Holy Quran is:", "قرآنِ مجید میں سورتوں کی تعداد ہے:",
 ["114", "112", "30", "116"], ["⟨114⟩", "⟨112⟩", "⟨30⟩", "⟨116⟩"],
 "The Quran has 114 surahs divided into 30 paras."),
("1.2", "medium", "The Holy Quran was first collected into one compiled copy (mushaf) during the caliphate of:", "قرآنِ مجید کو پہلی مرتبہ ایک مصحف کی صورت میں کس خلیفہ کے دور میں جمع کیا گیا؟",
 ["Hazrat Abu Bakr (RA)", "Hazrat Umar (RA)", "Hazrat Usman (RA)", "Hazrat Ali (RA)"], ["حضرت ابو بکر صدیقؓ", "حضرت عمر فاروقؓ", "حضرت عثمان غنیؓ", "حضرت علیؓ"],
 "After many huffaz were martyred at Yamamah, Hazrat Abu Bakr (RA) had the Quran compiled on Hazrat Umar's advice."),
("1.2", "medium", "The Companion who led the work of compiling the Holy Quran was:", "قرآنِ مجید کی تدوین کے کام کی نگرانی کس صحابی نے کی؟",
 ["Hazrat Zaid bin Thabit (RA)", "Hazrat Bilal (RA)", "Hazrat Abu Hurairah (RA)", "Hazrat Khalid bin Walid (RA)"], ["حضرت زید بن ثابتؓ", "حضرت بلالؓ", "حضرت ابو ہریرہؓ", "حضرت خالد بن ولیدؓ"],
 "Hazrat Zaid bin Thabit (RA), a scribe of revelation, collected the Quran."),
("1.2", "hard", "Hazrat Usman (RA) is called 'Jami-ul-Quran' because he:", "حضرت عثمانؓ کو 'جامع القرآن' کیوں کہا جاتا ہے؟",
 ["had standard copies prepared and sent to the main cities", "was the first to memorise the Quran", "wrote the first tafsir", "added the diacritical marks"], ["انہوں نے معیاری نسخے تیار کروا کر بڑے شہروں میں بھیجے", "وہ سب سے پہلے حافظِ قرآن تھے", "انہوں نے پہلی تفسیر لکھی", "انہوں نے اعراب لگائے"],
 "He united the Ummah on one standard text of the Quran."),
], SHORT=[
("1.1", "easy", "What is Wahi? Name the ways in which Wahi came to the Holy Prophet (PBUH).", "وحی کسے کہتے ہیں؟ نبی کریم ﷺ پر وحی آنے کے طریقے بیان کیجیے۔",
 "Wahi is the message of Allah sent to His prophets for the guidance of mankind. It came to the Holy Prophet (PBUH) mostly through the angel Jibrail (AS), sometimes in human form; sometimes like the ringing of a bell, which was the hardest form; through true dreams; and by direct speech, as on the night of Mi'raj."),
("1.1", "medium", "Differentiate between Makki and Madani surahs.", "مکی اور مدنی سورتوں میں فرق بیان کیجیے۔",
 "Makki surahs were revealed before the Hijrat; they are usually short and stress Tawheed, Risalat, the Hereafter and good morals. Madani surahs were revealed after the Hijrat; they are usually longer and give laws about worship, family, trade, war, peace and running a Muslim state."),
("1.2", "medium", "How was the Holy Quran preserved during the life of the Holy Prophet (PBUH)?", "نبی کریم ﷺ کی حیاتِ مبارکہ میں قرآنِ مجید کی حفاظت کس طرح کی گئی؟",
 "The Holy Prophet (PBUH) memorised each revelation, and many Companions learnt it by heart. He had it written down by scribes of revelation (katibeen-e-wahi) such as Hazrat Zaid bin Thabit (RA) on leather, bones and palm leaves, and he told them where each ayah was to be placed. Jibrail (AS) also revised the Quran with him every Ramadan."),
("1.3", "medium", "Write any four teachings of the Holy Quran about social life.", "معاشرتی زندگی کے بارے میں قرآنِ مجید کی کوئی چار تعلیمات لکھیے۔",
 "(i) Be good to parents and never speak harshly to them. (ii) All believers are brothers; make peace between them. (iii) Do not mock others, call them bad names, spy or backbite. (iv) Be just, fulfil trusts and give relatives, orphans and the poor their rights. (v) Spend in moderation, neither wastefully nor miserly."),
], LONG=[
("1.1", "medium", "Describe the importance and virtues (fazail) of the Holy Quran in the life of a Muslim.", "ایک مسلمان کی زندگی میں قرآنِ مجید کی اہمیت اور فضائل بیان کیجیے۔",
 "The Holy Quran is the last and complete book of Allah, revealed to the Holy Prophet Muhammad (PBUH) over about 23 years.\n"
 "Importance and virtues:\n"
 "1. Word of Allah: it is Allah's own speech, free from doubt, and Allah Himself has promised to protect it, so not a word of it has changed.\n"
 "2. Book of guidance: it guides the whole of mankind in belief, worship, morals, family life, trade and government until the Day of Judgement.\n"
 "3. Complete code of life: it gives principles for every field of life, which the Sunnah explains in detail.\n"
 "4. Reward of recitation: reciting it earns great reward, and the Prophet (PBUH) said the best of people are those who learn the Quran and teach it.\n"
 "5. Healing and mercy: it is a cure for the diseases of the heart such as pride, greed and envy, and a mercy for the believers.\n"
 "6. Source of unity: it binds Muslims of every race and country into one Ummah.\n"
 "7. Intercession: it will intercede for those who recited it and acted upon it.\n"
 "Duty of a Muslim: to recite it daily with respect, understand its meaning, act upon its teachings and convey its message to others."),
("1.2", "medium", "Write a detailed note on the compilation and preservation of the Holy Quran.", "قرآنِ مجید کی جمع و تدوین اور حفاظت پر تفصیلی نوٹ لکھیے۔",
 "Allah has promised to protect the Quran, and He did so through memory and writing.\n"
 "1. In the Prophet's (PBUH) time: each revelation was memorised by the Prophet and by many Companions. Scribes of revelation such as Hazrat Zaid bin Thabit (RA) wrote it down on leather, bones and palm leaves, and the Prophet told them the order of the ayat and surahs. Jibrail (AS) revised the Quran with him every Ramadan, twice in the last year.\n"
 "2. In the time of Hazrat Abu Bakr (RA): many huffaz were martyred in the Battle of Yamamah. On Hazrat Umar's advice, Hazrat Abu Bakr (RA) asked Hazrat Zaid bin Thabit (RA) to collect the Quran. He gathered the written pieces and checked each against the memory of reliable huffaz, and a complete compiled copy (mushaf) was prepared and kept with the caliph, later with Hazrat Hafsah (RA).\n"
 "3. In the time of Hazrat Usman (RA): as Islam spread, people began to differ in reciting it. Hazrat Usman (RA) had standard copies made from Hazrat Abu Bakr's mushaf by a committee led by Hazrat Zaid bin Thabit (RA) and sent them to the main cities. Therefore he is called Jami-ul-Quran.\n"
 "4. Later: diacritical marks (i'rab) and dots were added to help non-Arabs read it correctly.\n"
 "Conclusion: through millions of huffaz and written copies, the Quran has remained exactly as it was revealed."),
("1.3", "hard", "What guidance does Surah Al-Hujurat (49:10-13) give for a peaceful society?", "سورۃ الحجرات (آیات ۱۰ تا ۱۳) پرامن معاشرے کے لیے کیا رہنمائی دیتی ہے؟",
 "Surah Al-Hujurat is a Madani surah that teaches the manners of Muslim society.\n"
 "1. Brotherhood (49:10): all believers are brothers; when two of them quarrel, others must make peace between them and fear Allah so that they receive mercy.\n"
 "2. No mockery (49:11): one group must not make fun of another, for those mocked may be better. Do not taunt one another or call each other by bad nicknames.\n"
 "3. Avoid suspicion (49:12): much suspicion is sinful, so avoid it.\n"
 "4. No spying (49:12): do not search for other people's faults.\n"
 "5. No backbiting (49:12): backbiting is compared to eating the flesh of one's dead brother, which everyone hates; one should repent and fear Allah.\n"
 "6. Equality (49:13): all people are created from one man and one woman; nations and tribes are only for recognition. The most honourable in Allah's sight is the most righteous (muttaqi).\n"
 "Result: these teachings remove hatred, pride of race and family, and quarrels, and build a society based on love, respect, trust and justice."),
])

# Q2(a) ayat for translation — Arabic copied exactly from tq*_ayat.json
U[1]["AYAT"] = [
("1.4", "easy", 'Translate the following ayah into English and write its lesson:\nذَٰلِكَ الْكِتَابُ لَا رَيْبَ ۛ فِيهِ ۛ هُدًى لِلْمُتَّقِينَ\n(Surah Al-Baqarah, 2:2)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nذَٰلِكَ الْكِتَابُ لَا رَيْبَ ۛ فِيهِ ۛ هُدًى لِلْمُتَّقِينَ\n(سورۃ البقرہ، آیت ⟨2:2⟩)',
 'Translation: This is the Book (the Quran) in which there is no doubt; it is guidance for those who fear Allah (the muttaqeen).\nLesson: The Quran is free from all doubt, and only those who fear Allah truly benefit from its guidance.'),
("1.4", "easy", 'Translate the following ayah into English and write its lesson:\nالَّذِينَ يُؤْمِنُونَ بِالْغَيْبِ وَيُقِيمُونَ الصَّلَاةَ وَمِمَّا رَزَقْنَاهُمْ يُنْفِقُونَ\n(Surah Al-Baqarah, 2:3)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nالَّذِينَ يُؤْمِنُونَ بِالْغَيْبِ وَيُقِيمُونَ الصَّلَاةَ وَمِمَّا رَزَقْنَاهُمْ يُنْفِقُونَ\n(سورۃ البقرہ، آیت ⟨2:3⟩)',
 'Translation: Those who believe in the unseen, establish prayer, and spend out of what We have provided for them.\nLesson: The God-fearing believe in what they cannot see, pray regularly and spend in the way of Allah.'),
("1.4", "medium", 'Translate the following ayah into English and write its lesson:\nيَا أَيُّهَا الَّذِينَ آمَنُوا اتَّقُوا اللَّهَ حَقَّ تُقَاتِهِ وَلَا تَمُوتُنَّ إِلَّا وَأَنْتُمْ مُسْلِمُونَ\n(Surah Aal-e-Imran, 3:102)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nيَا أَيُّهَا الَّذِينَ آمَنُوا اتَّقُوا اللَّهَ حَقَّ تُقَاتِهِ وَلَا تَمُوتُنَّ إِلَّا وَأَنْتُمْ مُسْلِمُونَ\n(سورۃ آلِ عمران، آیت ⟨3:102⟩)',
 'Translation: O you who believe! Fear Allah as He deserves to be feared, and do not die except as Muslims (in a state of submission).\nLesson: A believer should keep taqwa all his life and remain firm on Islam until death.'),
("1.4", "medium", 'Translate the following ayah into English and write its lesson:\nوَلْتَكُنْ مِنْكُمْ أُمَّةٌ يَدْعُونَ إِلَى الْخَيْرِ وَيَأْمُرُونَ بِالْمَعْرُوفِ وَيَنْهَوْنَ عَنِ الْمُنْكَرِ ۚ وَأُولَٰئِكَ هُمُ الْمُفْلِحُونَ\n(Surah Aal-e-Imran, 3:104)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nوَلْتَكُنْ مِنْكُمْ أُمَّةٌ يَدْعُونَ إِلَى الْخَيْرِ وَيَأْمُرُونَ بِالْمَعْرُوفِ وَيَنْهَوْنَ عَنِ الْمُنْكَرِ ۚ وَأُولَٰئِكَ هُمُ الْمُفْلِحُونَ\n(سورۃ آلِ عمران، آیت ⟨3:104⟩)',
 'Translation: And let there be among you a group who invite to goodness, enjoin what is right and forbid what is wrong; and it is they who are successful.\nLesson: Calling people to good and stopping them from evil is a duty of the Ummah and the way to success.'),
("1.4", "medium", 'Translate the following ayah into English and write its lesson:\nإِنَّ فِي خَلْقِ السَّمَاوَاتِ وَالْأَرْضِ وَاخْتِلَافِ اللَّيْلِ وَالنَّهَارِ لَآيَاتٍ لِأُولِي الْأَلْبَابِ\n(Surah Aal-e-Imran, 3:190)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nإِنَّ فِي خَلْقِ السَّمَاوَاتِ وَالْأَرْضِ وَاخْتِلَافِ اللَّيْلِ وَالنَّهَارِ لَآيَاتٍ لِأُولِي الْأَلْبَابِ\n(سورۃ آلِ عمران، آیت ⟨3:190⟩)',
 'Translation: Surely in the creation of the heavens and the earth and in the alternation of night and day there are signs for people of understanding.\nLesson: Reflecting on the universe leads a thinking person to recognise Allah, its Creator.'),
("1.4", "easy", 'Translate the following ayah into English and write its lesson:\nيَا أَيُّهَا الَّذِينَ آمَنُوا اتَّقُوا اللَّهَ وَكُونُوا مَعَ الصَّادِقِينَ\n(Surah At-Tawbah, 9:119)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nيَا أَيُّهَا الَّذِينَ آمَنُوا اتَّقُوا اللَّهَ وَكُونُوا مَعَ الصَّادِقِينَ\n(سورۃ التوبہ، آیت ⟨9:119⟩)',
 'Translation: O you who believe! Fear Allah and be with those who are truthful.\nLesson: Taqwa and the company of truthful people keep a believer on the right path.'),
("1.4", "hard", 'Translate the following ayah into English and write its lesson:\nلَقَدْ جَاءَكُمْ رَسُولٌ مِنْ أَنْفُسِكُمْ عَزِيزٌ عَلَيْهِ مَا عَنِتُّمْ حَرِيصٌ عَلَيْكُمْ بِالْمُؤْمِنِينَ رَءُوفٌ رَحِيمٌ\n(Surah At-Tawbah, 9:128)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nلَقَدْ جَاءَكُمْ رَسُولٌ مِنْ أَنْفُسِكُمْ عَزِيزٌ عَلَيْهِ مَا عَنِتُّمْ حَرِيصٌ عَلَيْكُمْ بِالْمُؤْمِنِينَ رَءُوفٌ رَحِيمٌ\n(سورۃ التوبہ، آیت ⟨9:128⟩)',
 'Translation: Indeed a Messenger has come to you from among yourselves; your suffering is grievous to him; he is deeply concerned for you, and to the believers he is most kind and merciful.\nLesson: The Holy Prophet (PBUH) is a mercy who cares deeply for his Ummah, so we should love and follow him.'),
("1.4", "medium", 'Translate the following ayah into English and write its lesson:\nإِنَّ اللَّهَ يَأْمُرُ بِالْعَدْلِ وَالْإِحْسَانِ وَإِيتَاءِ ذِي الْقُرْبَىٰ وَيَنْهَىٰ عَنِ الْفَحْشَاءِ وَالْمُنْكَرِ وَالْبَغْيِ ۚ يَعِظُكُمْ لَعَلَّكُمْ تَذَكَّرُونَ\n(Surah An-Nahl, 16:90)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nإِنَّ اللَّهَ يَأْمُرُ بِالْعَدْلِ وَالْإِحْسَانِ وَإِيتَاءِ ذِي الْقُرْبَىٰ وَيَنْهَىٰ عَنِ الْفَحْشَاءِ وَالْمُنْكَرِ وَالْبَغْيِ ۚ يَعِظُكُمْ لَعَلَّكُمْ تَذَكَّرُونَ\n(سورۃ النحل، آیت ⟨16:90⟩)',
 'Translation: Indeed Allah commands justice, doing good (ihsan) and giving to relatives, and He forbids indecency, wrongdoing and oppression. He advises you so that you may take heed.\nLesson: Islam builds society on justice, kindness and help for relatives, and forbids shameless deeds, evil and injustice.'),
("1.4", "hard", 'Translate the following ayah into English and write its lesson:\nوَقَضَىٰ رَبُّكَ أَلَّا تَعْبُدُوا إِلَّا إِيَّاهُ وَبِالْوَالِدَيْنِ إِحْسَانًا ۚ إِمَّا يَبْلُغَنَّ عِنْدَكَ الْكِبَرَ أَحَدُهُمَا أَوْ كِلَاهُمَا فَلَا تَقُلْ لَهُمَا أُفٍّ وَلَا تَنْهَرْهُمَا وَقُلْ لَهُمَا قَوْلًا كَرِيمًا\n(Surah Bani Israil (Al-Isra), 17:23)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nوَقَضَىٰ رَبُّكَ أَلَّا تَعْبُدُوا إِلَّا إِيَّاهُ وَبِالْوَالِدَيْنِ إِحْسَانًا ۚ إِمَّا يَبْلُغَنَّ عِنْدَكَ الْكِبَرَ أَحَدُهُمَا أَوْ كِلَاهُمَا فَلَا تَقُلْ لَهُمَا أُفٍّ وَلَا تَنْهَرْهُمَا وَقُلْ لَهُمَا قَوْلًا كَرِيمًا\n(سورۃ بنی اسرائیل (الاسراء)، آیت ⟨17:23⟩)',
 "Translation: Your Lord has decreed that you worship none but Him, and be good to parents. If one or both of them reach old age with you, do not say to them even 'uff', nor scold them, but speak to them with respectful words.\nLesson: After the worship of Allah, kindness and respect to parents, especially in their old age, is our greatest duty."),
("1.4", "medium", 'Translate the following ayah into English and write its lesson:\nوَعِبَادُ الرَّحْمَٰنِ الَّذِينَ يَمْشُونَ عَلَى الْأَرْضِ هَوْنًا وَإِذَا خَاطَبَهُمُ الْجَاهِلُونَ قَالُوا سَلَامًا\n(Surah Al-Furqan, 25:63)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nوَعِبَادُ الرَّحْمَٰنِ الَّذِينَ يَمْشُونَ عَلَى الْأَرْضِ هَوْنًا وَإِذَا خَاطَبَهُمُ الْجَاهِلُونَ قَالُوا سَلَامًا\n(سورۃ الفرقان، آیت ⟨25:63⟩)',
 "Translation: The (true) servants of the Most Merciful are those who walk on the earth humbly, and when the ignorant address them, they say words of peace.\nLesson: Humility and a peaceful answer to rude people are signs of Allah's true servants."),
("1.4", "hard", 'Translate the following ayah into English and write its lesson:\nمَا كَانَ مُحَمَّدٌ أَبَا أَحَدٍ مِنْ رِجَالِكُمْ وَلَٰكِنْ رَسُولَ اللَّهِ وَخَاتَمَ النَّبِيِّينَ ۗ وَكَانَ اللَّهُ بِكُلِّ شَيْءٍ عَلِيمًا\n(Surah Al-Ahzab, 33:40)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nمَا كَانَ مُحَمَّدٌ أَبَا أَحَدٍ مِنْ رِجَالِكُمْ وَلَٰكِنْ رَسُولَ اللَّهِ وَخَاتَمَ النَّبِيِّينَ ۗ وَكَانَ اللَّهُ بِكُلِّ شَيْءٍ عَلِيمًا\n(سورۃ الاحزاب، آیت ⟨33:40⟩)',
 'Translation: Muhammad is not the father of any of your men, but he is the Messenger of Allah and the Seal (last) of the Prophets; and Allah has full knowledge of everything.\nLesson: The Holy Prophet (PBUH) is the last prophet; no prophet will come after him (Khatm-e-Nubuwwat).'),
("1.4", "easy", 'Translate the following ayah into English and write its lesson:\nيَا أَيُّهَا الَّذِينَ آمَنُوا اذْكُرُوا اللَّهَ ذِكْرًا كَثِيرًا\n(Surah Al-Ahzab, 33:41)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nيَا أَيُّهَا الَّذِينَ آمَنُوا اذْكُرُوا اللَّهَ ذِكْرًا كَثِيرًا\n(سورۃ الاحزاب، آیت ⟨33:41⟩)',
 'Translation: O you who believe! Remember Allah with much remembrance.\nLesson: A believer should remember Allah often, in every state of life.'),
("1.4", "easy", 'Translate the following ayah into English and write its lesson:\nيَا أَيُّهَا الَّذِينَ آمَنُوا اتَّقُوا اللَّهَ وَقُولُوا قَوْلًا سَدِيدًا\n(Surah Al-Ahzab, 33:70)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nيَا أَيُّهَا الَّذِينَ آمَنُوا اتَّقُوا اللَّهَ وَقُولُوا قَوْلًا سَدِيدًا\n(سورۃ الاحزاب، آیت ⟨33:70⟩)',
 'Translation: O you who believe! Fear Allah and speak words that are straight and true.\nLesson: Taqwa shows itself in truthful, honest and straightforward speech.'),
("1.4", "medium", 'Translate the following ayah into English and write its lesson:\nإِنَّمَا الْمُؤْمِنُونَ إِخْوَةٌ فَأَصْلِحُوا بَيْنَ أَخَوَيْكُمْ ۚ وَاتَّقُوا اللَّهَ لَعَلَّكُمْ تُرْحَمُونَ\n(Surah Al-Hujurat, 49:10)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nإِنَّمَا الْمُؤْمِنُونَ إِخْوَةٌ فَأَصْلِحُوا بَيْنَ أَخَوَيْكُمْ ۚ وَاتَّقُوا اللَّهَ لَعَلَّكُمْ تُرْحَمُونَ\n(سورۃ الحجرات، آیت ⟨49:10⟩)',
 "Translation: The believers are but brothers, so make peace between your two brothers, and fear Allah so that you may be shown mercy.\nLesson: Muslims are one brotherhood; settling their quarrels is a duty that brings Allah's mercy."),
("1.4", "hard", 'Translate the following ayah into English and write its lesson:\nيَا أَيُّهَا النَّاسُ إِنَّا خَلَقْنَاكُمْ مِنْ ذَكَرٍ وَأُنْثَىٰ وَجَعَلْنَاكُمْ شُعُوبًا وَقَبَائِلَ لِتَعَارَفُوا ۚ إِنَّ أَكْرَمَكُمْ عِنْدَ اللَّهِ أَتْقَاكُمْ ۚ إِنَّ اللَّهَ عَلِيمٌ خَبِيرٌ\n(Surah Al-Hujurat, 49:13)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nيَا أَيُّهَا النَّاسُ إِنَّا خَلَقْنَاكُمْ مِنْ ذَكَرٍ وَأُنْثَىٰ وَجَعَلْنَاكُمْ شُعُوبًا وَقَبَائِلَ لِتَعَارَفُوا ۚ إِنَّ أَكْرَمَكُمْ عِنْدَ اللَّهِ أَتْقَاكُمْ ۚ إِنَّ اللَّهَ عَلِيمٌ خَبِيرٌ\n(سورۃ الحجرات، آیت ⟨49:13⟩)',
 'Translation: O mankind! We created you from a male and a female and made you nations and tribes so that you may know one another. Surely the most honourable of you in the sight of Allah is the most righteous of you. Indeed Allah is All-Knowing, All-Aware.\nLesson: All humans are equal; honour lies in taqwa, not in race, tribe or wealth.'),
("1.4", "medium", 'Translate the following ayah into English and write its lesson:\nهُوَ اللَّهُ الَّذِي لَا إِلَٰهَ إِلَّا هُوَ ۖ عَالِمُ الْغَيْبِ وَالشَّهَادَةِ ۖ هُوَ الرَّحْمَٰنُ الرَّحِيمُ\n(Surah Al-Hashr, 59:22)',
 'درج ذیل آیت کا ترجمہ کیجیے اور اس کا سبق لکھیے:\nهُوَ اللَّهُ الَّذِي لَا إِلَٰهَ إِلَّا هُوَ ۖ عَالِمُ الْغَيْبِ وَالشَّهَادَةِ ۖ هُوَ الرَّحْمَٰنُ الرَّحِيمُ\n(سورۃ الحشر، آیت ⟨59:22⟩)',
 'Translation: He is Allah, besides whom there is no god; the Knower of the unseen and the seen. He is the Most Gracious, the Most Merciful.\nLesson: Allah alone is worthy of worship; He knows everything hidden and open and is full of mercy.'),
]

# ───────────────────────── Unit 2: Hadith and Sunnah ─────────────────────────
U[2] = dict(MCQ=[
("2.1", "easy", "The sayings, actions and silent approvals of the Holy Prophet (PBUH) are called:", "نبی کریم ﷺ کے اقوال، افعال اور تقریرات (خاموش تائید) کو کہتے ہیں:",
 ["Hadith", "Ijma", "Qiyas", "Tafsir"], ["حدیث", "اجماع", "قیاس", "تفسیر"],
 "Hadith records the Prophet's words, deeds and approvals."),
("2.1", "easy", "After the Holy Quran, the second source of Islamic law is:", "قرآنِ مجید کے بعد اسلامی قانون کا دوسرا ماخذ ہے:",
 ["Sunnah", "Ijma", "Qiyas", "Ijtihad"], ["سنت", "اجماع", "قیاس", "اجتہاد"],
 "The Sunnah explains and completes the Quran."),
("2.1", "medium", "A hadith in which the Holy Prophet (PBUH) relates a saying of Allah in his own words is called:", "وہ حدیث جس میں نبی کریم ﷺ اللہ تعالیٰ کا فرمان اپنے الفاظ میں بیان فرمائیں، کہلاتی ہے:",
 ["Hadith-e-Qudsi", "Hadith-e-Mursal", "Hadith-e-Da'if", "Hadith-e-Mawquf"], ["حدیثِ قدسی", "حدیثِ مرسل", "حدیثِ ضعیف", "حدیثِ موقوف"],
 "Its meaning is from Allah and its wording from the Prophet (PBUH)."),
("2.2", "easy", "The chain of narrators of a hadith is called:", "حدیث کے راویوں کے سلسلے کو کہتے ہیں:",
 ["Sanad", "Matn", "Sihah", "Riwayat-bil-ma'na"], ["سند", "متن", "صحاح", "روایت بالمعنیٰ"],
 "Sanad is the chain; Matn is the text of the hadith."),
("2.2", "medium", "The number of books in the Sihah Sittah is:", "صحاحِ ستہ میں کتابوں کی تعداد ہے:",
 ["six", "four", "five", "seven"], ["چھ", "چار", "پانچ", "سات"],
 "'Sittah' means six: Bukhari, Muslim, Abu Dawud, Tirmidhi, Nasa'i and Ibn Majah."),
("2.2", "medium", "The Companion who narrated the largest number of ahadith is:", "سب سے زیادہ احادیث روایت کرنے والے صحابی ہیں:",
 ["Hazrat Abu Hurairah (RA)", "Hazrat Bilal (RA)", "Hazrat Khalid bin Walid (RA)", "Hazrat Salman Farsi (RA)"], ["حضرت ابو ہریرہؓ", "حضرت بلالؓ", "حضرت خالد بن ولیدؓ", "حضرت سلمان فارسیؓ"],
 "Hazrat Abu Hurairah (RA) stayed close to the Prophet (PBUH) and narrated the most ahadith."),
], SHORT=[
("2.1", "easy", "Differentiate between Hadith and Sunnah.", "حدیث اور سنت میں فرق واضح کیجیے۔",
 "Hadith is the report of what the Holy Prophet (PBUH) said, did or approved. Sunnah is his practice and way of life which Muslims follow. Hadith is the record; Sunnah is the practical model it describes. Every Sunnah is known through Hadith, and both are a source of guidance after the Quran."),
("2.2", "medium", "What are Sanad and Matn of a hadith?", "حدیث کی سند اور متن سے کیا مراد ہے؟",
 "Sanad is the chain of narrators through whom a hadith reaches us, from the compiler back to the Holy Prophet (PBUH). Matn is the actual text or words of the hadith. Scholars of hadith checked both: the honesty and memory of every narrator in the sanad, and whether the matn agrees with the Quran and other authentic ahadith."),
("2.2", "medium", "Name the six books of the Sihah Sittah with their compilers.", "صحاحِ ستہ کی چھ کتابوں کے نام ان کے مؤلفین کے ساتھ لکھیے۔",
 "1. Sahih Bukhari — Imam Muhammad bin Ismail Bukhari. 2. Sahih Muslim — Imam Muslim bin Hajjaj. 3. Sunan Abu Dawud — Imam Abu Dawud. 4. Jami Tirmidhi — Imam Tirmidhi. 5. Sunan Nasa'i — Imam Nasa'i. 6. Sunan Ibn Majah — Imam Ibn Majah."),
("2.1", "medium", "Why is the Quran incomplete to understand without the Hadith? Give two examples.", "حدیث کے بغیر قرآنِ مجید کو سمجھنا کیوں ممکن نہیں؟ دو مثالیں دیجیے۔",
 "The Quran gives commands in principle, and the Hadith explains how to carry them out. For example, the Quran orders us to establish Salat, but the number of rak'aat, the timings and the method are learnt from the Hadith. Similarly the Quran orders Zakat, but its nisab and rate (2.5%) are given in the Hadith."),
], LONG=[
("2.1", "medium", "Explain the importance of Hadith and Sunnah as a source of guidance in Islam.", "اسلام میں ماخذِ ہدایت کی حیثیت سے حدیث و سنت کی اہمیت بیان کیجیے۔",
 "Hadith and Sunnah are the second source of Islamic guidance after the Holy Quran.\n"
 "1. Command of Allah: the Quran repeatedly orders the believers to obey the Messenger, and says that whoever obeys the Messenger has obeyed Allah. So following the Sunnah is a part of faith.\n"
 "2. Explanation of the Quran: the Quran gives principles and the Hadith explains them. The method of Salat, the rate and nisab of Zakat, and the rites of Hajj are known only from the Sunnah.\n"
 "3. Completion of the law: the Sunnah gives rulings on many matters about which the Quran gives only general guidance.\n"
 "4. Practical model: the life of the Prophet (PBUH) is Uswa-e-Hasana, the best example, showing how the Quran is lived in daily life — at home, in the market, in war and in peace.\n"
 "5. Moral training: the ahadith teach truthfulness, honesty, mercy, cleanliness and good manners.\n"
 "6. Preservation: the Companions memorised and wrote ahadith, and later scholars collected them with careful checking of the sanad and matn, as in the Sihah Sittah.\n"
 "Conclusion: without the Hadith, the Quran cannot be fully understood or practised; the two together form the complete guidance of Islam."),
("2.2", "hard", "Write a note on the compilation (tadween) of Hadith in different periods.", "مختلف ادوار میں تدوینِ حدیث پر نوٹ لکھیے۔",
 "1. In the Prophet's (PBUH) time: the Companions memorised his sayings with great care and acted upon them. Some, such as Hazrat Abdullah bin Amr (RA), also wrote ahadith with his permission.\n"
 "2. Period of the Companions: the Companions taught ahadith to the next generation (Tabi'een) and were very careful about accuracy; some kept written collections.\n"
 "3. Period of the Tabi'een: the Umayyad caliph Umar bin Abdul Aziz ordered scholars to collect ahadith officially, fearing that they might be lost as the scholars passed away. Imam Zuhri was among those who carried out this work. Imam Malik's Muwatta was compiled in this era.\n"
 "4. Golden period (3rd century Hijri): great muhaddithin travelled far, collected hundreds of thousands of narrations, checked each narrator's character and memory, and selected the authentic ones. The six famous books (Sihah Sittah) were compiled: Sahih Bukhari, Sahih Muslim, Sunan Abu Dawud, Jami Tirmidhi, Sunan Nasa'i and Sunan Ibn Majah.\n"
 "5. Science of Hadith: rules were made to judge ahadith (sahih, hasan, da'if), and the biographies of narrators (Asma-ur-Rijal) were written.\n"
 "Conclusion: through this careful work, the Sunnah of the Holy Prophet (PBUH) has been preserved for all time."),
("2.2", "medium", "Write an introduction of Imam Bukhari and his book Sahih Bukhari.", "امام بخاریؒ اور ان کی کتاب صحیح بخاری کا تعارف لکھیے۔",
 "Life: Imam Muhammad bin Ismail Bukhari was born in Bukhara (Central Asia) in 194 AH. He lost his father in childhood and was brought up by his mother. He had an amazing memory and began learning hadith at an early age.\n"
 "Travels: he travelled to Makkah, Madinah, Iraq, Syria, Egypt and other places to learn ahadith from hundreds of teachers.\n"
 "Sahih Bukhari: its full name is Al-Jami as-Sahih. From the hundreds of thousands of narrations he collected, he chose only those whose every narrator was honest and of strong memory and whose chain was connected. He worked on it for about sixteen years and is reported to have offered two rak'aat of prayer before writing each hadith.\n"
 "Arrangement: the book is arranged by topics (kitab and bab) such as faith, knowledge, prayer, zakat, fasting, Hajj, trade and good manners.\n"
 "Status: Muslim scholars regard Sahih Bukhari as the most authentic book after the Holy Quran, and it is the first book of the Sihah Sittah.\n"
 "Death: Imam Bukhari died in 256 AH near Samarqand. His work is a lasting service to the Sunnah."),
])

# Q2(b) ahadith for translation/explanation (Arabic only for very well-known short ahadith)
U[2]["HADITH"] = [
("2.3", "easy", "Translate and explain the following hadith:\nإِنَّمَا الْأَعْمَالُ بِالنِّيَّاتِ\n(Sahih Bukhari, Sahih Muslim)",
 "درج ذیل حدیث کا ترجمہ اور تشریح کیجیے:\nإِنَّمَا الْأَعْمَالُ بِالنِّيَّاتِ\n(صحیح بخاری، صحیح مسلم)",
 "Translation: Actions are judged only by intentions.\nExplanation: Allah rewards a deed according to the intention behind it. A good deed done to show off earns no reward, while an ordinary act done sincerely for Allah becomes worship.\nLesson: keep the intention pure (ikhlas) in every action."),
("2.3", "medium", "Translate and explain the following hadith:\nلَا يُؤْمِنُ أَحَدُكُمْ حَتَّى يُحِبَّ لِأَخِيهِ مَا يُحِبُّ لِنَفْسِهِ\n(Sahih Bukhari, Sahih Muslim)",
 "درج ذیل حدیث کا ترجمہ اور تشریح کیجیے:\nلَا يُؤْمِنُ أَحَدُكُمْ حَتَّى يُحِبَّ لِأَخِيهِ مَا يُحِبُّ لِنَفْسِهِ\n(صحیح بخاری، صحیح مسلم)",
 "Translation: None of you truly believes until he loves for his brother what he loves for himself.\nExplanation: complete faith requires wishing good for others as for oneself; it removes selfishness, envy and cheating.\nLesson: treat others as you wish to be treated; this builds brotherhood in society."),
("2.3", "easy", "Translate and explain the following hadith:\nخَيْرُكُمْ مَنْ تَعَلَّمَ الْقُرْآنَ وَعَلَّمَهُ\n(Sahih Bukhari)",
 "درج ذیل حدیث کا ترجمہ اور تشریح کیجیے:\nخَيْرُكُمْ مَنْ تَعَلَّمَ الْقُرْآنَ وَعَلَّمَهُ\n(صحیح بخاری)",
 "Translation: The best of you is the one who learns the Quran and teaches it.\nExplanation: learning the Quran (its recitation, meaning and commands) and passing it on to others is the most honoured work, because it spreads Allah's guidance.\nLesson: we should learn the Quran ourselves and help others to learn it."),
("2.3", "easy", "Translate and explain the following hadith:\nالطُّهُورُ شَطْرُ الْإِيمَانِ\n(Sahih Muslim)",
 "درج ذیل حدیث کا ترجمہ اور تشریح کیجیے:\nالطُّهُورُ شَطْرُ الْإِيمَانِ\n(صحیح مسلم)",
 "Translation: Cleanliness (purification) is half of faith.\nExplanation: Islam gives great importance to the purity of body, clothes, home and surroundings, as well as to the purity of the heart. Wudu and ghusl are conditions for prayer.\nLesson: a Muslim must keep himself and his environment clean."),
("2.3", "medium", "Translate and explain the following hadith:\nالْمُسْلِمُ مَنْ سَلِمَ الْمُسْلِمُونَ مِنْ لِسَانِهِ وَيَدِهِ\n(Sahih Bukhari, Sahih Muslim)",
 "درج ذیل حدیث کا ترجمہ اور تشریح کیجیے:\nالْمُسْلِمُ مَنْ سَلِمَ الْمُسْلِمُونَ مِنْ لِسَانِهِ وَيَدِهِ\n(صحیح بخاری، صحیح مسلم)",
 "Translation: A (true) Muslim is one from whose tongue and hand other Muslims are safe.\nExplanation: a true Muslim does not hurt others by abuse, lies, backbiting or taunts, nor by violence, theft or cheating.\nLesson: Islam is not only worship but also peace and safety for others."),
("2.3", "hard", "Translate and explain the following hadith:\nلَيْسَ الشَّدِيدُ بِالصُّرَعَةِ، إِنَّمَا الشَّدِيدُ الَّذِي يَمْلِكُ نَفْسَهُ عِنْدَ الْغَضَبِ\n(Sahih Bukhari, Sahih Muslim)",
 "درج ذیل حدیث کا ترجمہ اور تشریح کیجیے:\nلَيْسَ الشَّدِيدُ بِالصُّرَعَةِ، إِنَّمَا الشَّدِيدُ الَّذِي يَمْلِكُ نَفْسَهُ عِنْدَ الْغَضَبِ\n(صحیح بخاری، صحیح مسلم)",
 "Translation: The strong man is not the one who overcomes others in wrestling; the strong man is the one who controls himself when he is angry.\nExplanation: real strength is self-control. Anger leads to quarrels, injustice and regret, so controlling it is a sign of a strong character.\nLesson: control anger and forgive others."),
("2.3", "medium", "Translate and explain the following hadith:\nطَلَبُ الْعِلْمِ فَرِيضَةٌ عَلَى كُلِّ مُسْلِمٍ\n(Sunan Ibn Majah)",
 "درج ذیل حدیث کا ترجمہ اور تشریح کیجیے:\nطَلَبُ الْعِلْمِ فَرِيضَةٌ عَلَى كُلِّ مُسْلِمٍ\n(سنن ابن ماجہ)",
 "Translation: Seeking knowledge is an obligation upon every Muslim.\nExplanation: every Muslim, man or woman, must at least learn the knowledge of faith and worship needed in daily life; beneficial worldly knowledge is also encouraged.\nLesson: education is a religious duty, so we should seek knowledge throughout life."),
("2.3", "medium", "Translate and explain the following hadith:\nالدِّينُ النَّصِيحَةُ\n(Sahih Muslim)",
 "درج ذیل حدیث کا ترجمہ اور تشریح کیجیے:\nالدِّينُ النَّصِيحَةُ\n(صحیح مسلم)",
 "Translation: Religion is sincere advice (sincerity and good will).\nExplanation: when asked 'for whom?', the Prophet (PBUH) said: for Allah, His Book, His Messenger, the leaders of the Muslims and the common people. It means being sincere to all of them and wishing them well.\nLesson: a Muslim should be sincere and honest, and give good advice to others."),
]

# ───────────────────────── Unit 3: Tawheed and Aqaid (Faith) ─────────────────────────
U[3] = dict(MCQ=[
("3.1", "easy", "Belief in the Oneness of Allah is called:", "اللہ تعالیٰ کی وحدانیت پر ایمان کہلاتا ہے:",
 ["Tawheed", "Risalat", "Aakhirat", "Taqdeer"], ["توحید", "رسالت", "آخرت", "تقدیر"],
 "Tawheed is belief in the absolute Oneness of Allah."),
("3.1", "medium", "The opposite of Tawheed is:", "توحید کی ضد ہے:",
 ["Shirk", "Kufr-e-Nemat", "Nifaq", "Bid'ah"], ["شرک", "کفرانِ نعمت", "نفاق", "بدعت"],
 "Shirk means associating partners with Allah."),
("3.2", "easy", "The belief that Hazrat Muhammad (PBUH) is the last prophet is called:", "یہ عقیدہ کہ حضرت محمد ﷺ آخری نبی ہیں، کہلاتا ہے:",
 ["Khatm-e-Nubuwwat", "Tawheed", "Ijma", "Imamat"], ["ختمِ نبوت", "توحید", "اجماع", "امامت"],
 "The Quran calls him Khatam-un-Nabiyyin (33:40)."),
("3.3", "easy", "The period between death and the Day of Resurrection is called:", "موت سے قیامت تک کے درمیانی عرصے کو کہتے ہیں:",
 ["Barzakh", "Mahshar", "Mizan", "Sirat"], ["برزخ", "محشر", "میزان", "صراط"],
 "Barzakh is the life of the grave."),
("3.4", "medium", "The angel who brought revelation to the prophets is:", "انبیاء کرام پر وحی لانے والے فرشتے ہیں:",
 ["Hazrat Jibrail (AS)", "Hazrat Mikail (AS)", "Hazrat Israfil (AS)", "Hazrat Izrail (AS)"], ["حضرت جبرائیلؑ", "حضرت میکائیلؑ", "حضرت اسرافیلؑ", "حضرت عزرائیلؑ"],
 "Jibrail (AS) is the angel of revelation."),
("3.4", "medium", "The Zabur was revealed to:", "زبور کس نبی پر نازل ہوئی؟",
 ["Hazrat Dawood (AS)", "Hazrat Musa (AS)", "Hazrat Isa (AS)", "Hazrat Ibrahim (AS)"], ["حضرت داؤدؑ", "حضرت موسیٰؑ", "حضرت عیسیٰؑ", "حضرت ابراہیمؑ"],
 "Tawrat to Musa (AS), Zabur to Dawood (AS), Injeel to Isa (AS), Quran to Muhammad (PBUH)."),
], SHORT=[
("3.1", "easy", "What is Tawheed? Why is it called the foundation of Islam?", "توحید کیا ہے؟ اسے اسلام کی بنیاد کیوں کہا جاتا ہے؟",
 "Tawheed is the belief that Allah is One in His being, His attributes and His right to be worshipped, and has no partner. It is the foundation of Islam because the Kalima begins with it, every prophet preached it first, and all worship and obedience are directed to Allah alone. Without Tawheed no good deed is accepted."),
("3.1", "medium", "What is Shirk? Name its kinds.", "شرک کسے کہتے ہیں؟ اس کی اقسام بیان کیجیے۔",
 "Shirk is to associate anyone with Allah. Its kinds: (i) Shirk in the being of Allah (believing He has a son or partner); (ii) Shirk in His attributes (believing another has His knowledge or power); (iii) Shirk in worship (bowing, praying or sacrificing for other than Allah); (iv) hidden Shirk such as riya (showing off in worship). The Quran calls Shirk a great injustice."),
("3.2", "medium", "Write any four qualities of the prophets.", "انبیاء کرامؑ کی کوئی چار صفات لکھیے۔",
 "(i) They are chosen by Allah, not by their own effort. (ii) They are ma'soom — protected from sin. (iii) They convey Allah's message completely without any change. (iv) They practise what they preach and are the best models of character. (v) They are human beings, but receive Wahi."),
("3.3", "medium", "Write any three effects of belief in the Hereafter on human life.", "آخرت پر ایمان کے انسانی زندگی پر کوئی تین اثرات لکھیے۔",
 "(i) It makes a person responsible, since he knows he will answer to Allah for every deed. (ii) It keeps him honest and just even when nobody is watching. (iii) It gives patience in hardship and hope of reward. (iv) It controls greed and love of the world, which is temporary."),
("3.4", "medium", "Name the four famous angels and state the duty of each.", "چار مشہور فرشتوں کے نام اور ان کی ذمہ داریاں لکھیے۔",
 "Hazrat Jibrail (AS) brought revelation to the prophets. Hazrat Mikail (AS) is in charge of rain and provisions. Hazrat Israfil (AS) will blow the trumpet (Soor) on the Day of Judgement. Hazrat Izrail (AS), the angel of death, takes the souls."),
("3.4", "hard", "What is meant by belief in Taqdeer (destiny)? How does it help a Muslim?", "تقدیر پر ایمان سے کیا مراد ہے؟ یہ مسلمان کی کس طرح مدد کرتا ہے؟",
 "Belief in Taqdeer means that Allah knows everything before it happens and that nothing happens without His will and knowledge, while man is still free to choose and is responsible for his deeds. It helps a Muslim to work hard and leave the result to Allah, to be patient in trouble without despair, and to be thankful in success without pride."),
], LONG=[
("3.1", "medium", "Explain the concept of Tawheed and describe its effects on human life.", "توحید کا تصور واضح کیجیے اور انسانی زندگی پر اس کے اثرات بیان کیجیے۔",
 "Meaning: Tawheed means to believe that Allah is One — One in His being (zaat), One in His attributes (sifaat) and the only One worthy of worship (ibadat). He has no partner, no parents and no children; He is the Creator, Sustainer and Master of everything. Surah Al-Ikhlas sums up this belief.\n"
 "Importance: Tawheed is the first part of the Kalima and the first message of every prophet. It is the foundation on which the whole of Islam stands.\n"
 "Effects on human life:\n"
 "1. Self-respect: a believer bows before Allah alone, so he does not bow before any human being, idol or power.\n"
 "2. Courage: he knows life, death, profit and loss are in Allah's hands, so he fears none but Allah.\n"
 "3. Humility: everything he has is a gift from Allah, so he does not become proud.\n"
 "4. Contentment and peace: he trusts Allah (tawakkul) and is patient in difficulty.\n"
 "5. Responsibility: he knows Allah sees and hears everything, so he avoids sin even in private.\n"
 "6. Equality and brotherhood: all people are servants of one Allah, so no one is superior by race or wealth.\n"
 "7. Broad outlook: Allah is Lord of all the worlds, so his kindness is for all creation.\n"
 "Conclusion: Tawheed makes a person dignified, fearless, honest and kind, and builds a just society."),
("3.2", "medium", "Explain the belief in Risalat and the finality of Prophethood (Khatm-e-Nubuwwat).", "رسالت اور ختمِ نبوت کے عقیدے کی وضاحت کیجیے۔",
 "Risalat: Allah sent prophets and messengers to every nation to guide people to Tawheed and good deeds. The first was Hazrat Adam (AS) and the last is Hazrat Muhammad (PBUH). Believing in all the prophets without distinction is part of faith.\n"
 "Need of prophets: human reason alone cannot know how to worship Allah or what pleases Him; prophets bring Allah's guidance and show it in practice.\n"
 "Qualities: prophets are chosen by Allah, sinless (ma'soom), truthful, and the best examples of character.\n"
 "Khatm-e-Nubuwwat: Hazrat Muhammad (PBUH) is the last of the prophets. The Quran calls him 'Khatam-un-Nabiyyin' (Al-Ahzab 33:40), and he himself said that there will be no prophet after him.\n"
 "Reasons: (1) the religion was completed in his time; (2) the Quran is preserved for ever, so no new book is needed; (3) his message is for all mankind and all times; (4) his Sunnah is fully preserved.\n"
 "Importance: belief in the finality of Prophethood protects the unity of the Ummah. Whoever claims prophethood after him is a liar, and one who does not believe in it is outside Islam.\n"
 "Conclusion: Muslims must follow the Holy Prophet (PBUH) as the final guide until the Day of Judgement."),
("3.3", "medium", "Describe the belief in Aakhirat (the Hereafter) and its effects on individual and collective life.", "آخرت کے عقیدے کو بیان کیجیے اور انفرادی و اجتماعی زندگی پر اس کے اثرات لکھیے۔",
 "Meaning: Aakhirat is the belief that this world will end one day and every person will be raised again to account for his deeds.\n"
 "Stages: death; life in the grave (Barzakh); the blowing of the trumpet and the end of the world (Qiyamah); resurrection and gathering in the plain of Mahshar; the reckoning (hisab) and the weighing of deeds (Mizan); crossing the Sirat; and finally Jannah (Paradise) for the righteous and Jahannam (Hell) for the wrongdoers.\n"
 "Need: in this world many good people suffer and many wrongdoers escape punishment; justice requires another life in which everyone gets the full reward of his deeds.\n"
 "Effects on the individual: (1) sense of responsibility; (2) honesty and good deeds even in private; (3) patience and hope in hardship; (4) control over greed and desires.\n"
 "Effects on society: (1) people respect each other's rights; (2) crime, corruption and injustice decrease; (3) the rich help the poor for reward in the Hereafter; (4) peace and trust spread.\n"
 "Conclusion: belief in the Hereafter turns a person into a responsible, God-fearing citizen."),
("3.4", "medium", "Write short notes on any two: (a) Belief in angels (b) Belief in the revealed books (c) Belief in Taqdeer (d) Shirk.", "کوئی سے دو پر مختصر نوٹ لکھیے: (الف) فرشتوں پر ایمان (ب) آسمانی کتابوں پر ایمان (ج) تقدیر پر ایمان (د) شرک",
 "(a) Belief in angels: angels are Allah's creation made of light. They do not eat or sleep, never disobey Allah, and do what they are commanded. Famous angels: Jibrail (revelation), Mikail (rain and provision), Israfil (trumpet), Izrail (death). Kiraman Katibin record our deeds and Munkar-Nakir question in the grave. Believing in them is part of faith and makes a person careful of his deeds.\n"
 "(b) Belief in the revealed books: Allah sent books and scriptures to guide mankind. Four are famous: Tawrat (Hazrat Musa AS), Zabur (Hazrat Dawood AS), Injeel (Hazrat Isa AS) and the Holy Quran (Hazrat Muhammad PBUH). The earlier books were changed by people, but the Quran is protected by Allah and is the final book. A Muslim believes in all of them and follows the Quran.\n"
 "(c) Belief in Taqdeer: Allah knows everything before it happens, and nothing happens without His will; yet man is given free will and is responsible for his choices. This belief teaches hard work with trust in Allah, patience in loss, and humility in success.\n"
 "(d) Shirk: associating partners with Allah in His being, attributes or worship. It is the greatest sin and will not be forgiven if one dies on it without repentance. It degrades man by making him bow before created things. Hidden Shirk such as riya must also be avoided."),
])

# ───────────────────────── Unit 4: Ibadaat (Worship) ─────────────────────────
U[4] = dict(MCQ=[
("4.1", "easy", "Salat (prayer) was made obligatory on the occasion of:", "نماز کس موقع پر فرض ہوئی؟",
 ["Mi'raj", "Hijrat", "Battle of Badr", "Fath-e-Makkah"], ["معراج", "ہجرت", "غزوۂ بدر", "فتحِ مکہ"],
 "The five daily prayers were made obligatory on the night of Mi'raj."),
("4.2", "easy", "Fasting in the month of Ramadan was made obligatory in:", "رمضان کے روزے کس سن ہجری میں فرض ہوئے؟",
 ["2 AH", "5 AH", "8 AH", "10 AH"], ["⟨2⟩ ہجری", "⟨5⟩ ہجری", "⟨8⟩ ہجری", "⟨10⟩ ہجری"],
 "Saum of Ramadan became fard in the second year after Hijrat."),
("4.2", "medium", "According to the Quran, Lailat-ul-Qadr is better than:", "قرآنِ مجید کے مطابق لیلۃ القدر بہتر ہے:",
 ["a thousand months", "a hundred nights", "a thousand years", "seventy days"], ["ہزار مہینوں سے", "سو راتوں سے", "ہزار سال سے", "ستر دنوں سے"],
 "Surah Al-Qadr says the Night of Power is better than a thousand months."),
("4.3", "easy", "The rate of Zakat on gold, silver, cash and trade goods is:", "سونے، چاندی، نقدی اور مالِ تجارت پر زکوٰۃ کی شرح ہے:",
 ["2.5%", "5%", "10%", "20%"], ["⟨2.5%⟩", "⟨5%⟩", "⟨10%⟩", "⟨20%⟩"],
 "Zakat is one-fortieth (2.5%) of saved wealth held for a full year."),
("4.3", "medium", "The minimum amount of wealth on which Zakat becomes due is called:", "مال کی وہ کم از کم مقدار جس پر زکوٰۃ فرض ہوتی ہے، کہلاتی ہے:",
 ["Nisab", "Ushr", "Khums", "Fidyah"], ["نصاب", "عُشر", "خُمس", "فدیہ"],
 "Nisab is 7.5 tola of gold or 52.5 tola of silver, or its value."),
("4.4", "medium", "Which of the following is a fard (obligatory) rite of Hajj?", "درج ذیل میں سے حج کا فرض رکن کون سا ہے؟",
 ["Wuquf at Arafat", "Staying at Mina", "Drinking Zamzam", "Visiting Madinah"], ["وقوفِ عرفات", "منیٰ میں قیام", "آبِ زم زم پینا", "مدینہ منورہ کی زیارت"],
 "Ihram, Wuquf-e-Arafah and Tawaf-e-Ziyarah are the fara'id of Hajj."),
], SHORT=[
("4.1", "easy", "Write any four benefits of offering Salat in congregation (ba-jama'at).", "باجماعت نماز ادا کرنے کے کوئی چار فوائد لکھیے۔",
 "(i) Its reward is many times more than praying alone. (ii) It creates unity and brotherhood, as rich and poor stand in one row. (iii) It teaches discipline and obedience to the imam. (iv) It teaches punctuality. (v) Muslims of the area meet daily and learn about each other's problems."),
("4.1", "medium", "How does Salat keep a person away from evil?", "نماز انسان کو برائیوں سے کس طرح روکتی ہے؟",
 "The Quran says that Salat restrains from shameful and evil deeds. Offering it five times a day keeps Allah in one's mind, so a person feels shy to sin. The cleanliness, discipline and recitation of the Quran in prayer purify the heart, and standing before Allah regularly builds taqwa and good character."),
("4.2", "medium", "Write any four moral and social benefits of fasting.", "روزے کے کوئی چار اخلاقی اور معاشرتی فوائد لکھیے۔",
 "(i) It produces taqwa, which the Quran states as the aim of fasting. (ii) It teaches self-control and patience. (iii) It creates sympathy for the poor and hungry. (iv) It trains a person to obey Allah's command even in private. (v) It encourages charity and brings the community together at sehri, iftar and taraweeh."),
("4.3", "medium", "Name the eight categories of people who can receive Zakat (masarif-e-Zakat).", "مصارفِ زکوٰۃ (زکوٰۃ کے آٹھ مستحقین) بیان کیجیے۔",
 "According to Surah At-Tawbah (9:60): (1) the poor (fuqara); (2) the needy (masakin); (3) those employed to collect Zakat; (4) those whose hearts are to be won over; (5) freeing slaves; (6) debtors; (7) in the way of Allah (fi sabilillah); (8) travellers in need (ibn-us-sabil)."),
("4.4", "easy", "On whom is Hajj obligatory? Write its conditions.", "حج کس پر فرض ہے؟ اس کی شرائط لکھیے۔",
 "Hajj is obligatory once in a lifetime on a Muslim who is adult, sane, free, healthy, and has enough wealth to travel to Makkah and back and to provide for his family in his absence. The route must be safe; for a woman, a mahram should accompany her."),
("4.2", "hard", "What are Sadaqat-ul-Fitr and I'tikaf?", "صدقۃ الفطر اور اعتکاف سے کیا مراد ہے؟",
 "Sadaqat-ul-Fitr is a fixed charity paid by every Muslim who has the means, for himself and his dependants, before the Eid-ul-Fitr prayer; it purifies the fast from small faults and lets the poor share in the joy of Eid. I'tikaf is staying in the mosque (for women, at a fixed place at home) for worship, usually in the last ten days of Ramadan, to devote oneself fully to Allah."),
], LONG=[
("4.1", "medium", "Describe the importance of Salat in Islam and its individual and social benefits.", "اسلام میں نماز کی اہمیت اور اس کے انفرادی و اجتماعی فوائد بیان کیجیے۔",
 "Importance: Salat is the second pillar of Islam and the most important worship after faith. It was made obligatory on the night of Mi'raj. The Quran orders it again and again, the Holy Prophet (PBUH) called it the coolness of his eyes, and it will be the first deed to be judged on the Day of Judgement. It is the line that separates a believer from disbelief.\n"
 "Individual benefits:\n"
 "1. It keeps a person connected with Allah five times a day.\n"
 "2. It restrains from shameful and evil deeds (Al-Ankabut 29:45).\n"
 "3. It teaches cleanliness of body, clothes and place through wudu.\n"
 "4. It teaches punctuality and discipline.\n"
 "5. It gives peace of heart and patience in difficulties.\n"
 "Social benefits:\n"
 "1. Congregational prayer creates equality — the rich and poor, ruler and subject stand in one row.\n"
 "2. It builds brotherhood and unity as people meet daily in the mosque.\n"
 "3. It teaches obedience to a leader (imam) and organised collective life.\n"
 "4. Jumu'ah and Eid prayers bring the whole community together.\n"
 "Conclusion: Salat purifies the individual and organises society on the basis of equality, discipline and brotherhood."),
("4.2", "medium", "Explain the importance of Saum (fasting) and describe its spiritual, moral and social benefits.", "روزے کی اہمیت واضح کیجیے اور اس کے روحانی، اخلاقی اور معاشرتی فوائد بیان کیجیے۔",
 "Importance: Saum is the fourth pillar of Islam. Fasting in Ramadan was made obligatory in 2 AH. The Quran (Al-Baqarah 2:183) says that fasting was prescribed for earlier nations too, so that the believers may attain taqwa. The Quran was revealed in Ramadan, and in it is Lailat-ul-Qadr, better than a thousand months.\n"
 "Spiritual benefits: fasting is a secret worship known to Allah; it brings a person close to Allah, increases recitation of the Quran, taraweeh and dua, and is a means of forgiveness of sins.\n"
 "Moral benefits: it produces taqwa; teaches patience and self-control over hunger, thirst and desires; stops a person from lying, backbiting and anger; and trains him to obey Allah even when alone.\n"
 "Social benefits: the rich feel the hunger of the poor and become generous; Zakat, sadaqah and Sadaqat-ul-Fitr help the needy; sehri, iftar and taraweeh unite families and the community; Eid-ul-Fitr brings shared joy.\n"
 "Health benefits: it gives the digestive system rest and teaches moderation in eating.\n"
 "Conclusion: fasting trains a Muslim for a whole year of pious, disciplined and caring life."),
("4.3", "medium", "What is Zakat? Explain its importance, nisab and its economic and social benefits.", "زکوٰۃ کیا ہے؟ اس کی اہمیت، نصاب اور معاشی و معاشرتی فوائد بیان کیجیے۔",
 "Meaning: Zakat literally means purification and growth. In Shariah it is a fixed share of wealth that a Muslim owner of nisab gives every year to those entitled to it. It is the third pillar of Islam and is mentioned along with Salat many times in the Quran.\n"
 "Nisab and rate: Zakat is due on a Muslim who owns, for one full year, 7.5 tola of gold or 52.5 tola of silver, or cash and trade goods of equal value, beyond his basic needs and debts. The rate is 2.5%. (Ushr is the share due on farm produce.)\n"
 "Recipients: the eight categories named in Surah At-Tawbah (9:60), such as the poor, the needy, debtors and travellers.\n"
 "Importance: Hazrat Abu Bakr (RA) fought against those who refused to pay Zakat, showing it is an essential part of Islam.\n"
 "Economic benefits: (1) wealth circulates instead of being hoarded; (2) poverty is reduced; (3) the gap between rich and poor narrows; (4) the poor gain buying power, which helps trade.\n"
 "Social and moral benefits: (1) it purifies the heart from greed and miserliness; (2) it removes envy and hatred of the poor towards the rich; (3) it creates love, sympathy and brotherhood; (4) it reduces crime caused by poverty.\n"
 "Conclusion: Zakat is a complete system of social welfare that builds a just and caring society."),
("4.4", "medium", "Write short notes on any two: (a) Hajj (b) Jumu'ah prayer (c) Sadaqat-ul-Fitr (d) I'tikaf.", "کوئی سے دو پر مختصر نوٹ لکھیے: (الف) حج (ب) نمازِ جمعہ (ج) صدقۃ الفطر (د) اعتکاف",
 "(a) Hajj: the fifth pillar of Islam, performed in Makkah in Zil-Hajj, obligatory once in a lifetime on every adult Muslim who has the health and means. Its fara'id are Ihram, Wuquf at Arafat (9 Zil-Hajj) and Tawaf-e-Ziyarah; other rites include Sa'i between Safa and Marwah, stay at Mina and Muzdalifah, stoning (rami) and sacrifice. It shows the equality and unity of the Ummah and revives the memory of Hazrat Ibrahim (AS).\n"
 "(b) Jumu'ah prayer: the Friday prayer, offered in congregation at the time of Zuhr in place of Zuhr, with a khutbah before two rak'aat fard. The Quran (Al-Jumu'ah) orders the believers to hasten to it and leave trade. It is obligatory on adult, healthy, resident Muslim men; it brings the community together and the khutbah educates them.\n"
 "(c) Sadaqat-ul-Fitr: a charity due on every Muslim who has the means, for himself and his dependants, paid before the Eid-ul-Fitr prayer. It cleanses the fast from small mistakes and helps the poor celebrate Eid.\n"
 "(d) I'tikaf: staying in the mosque with the intention of worship, mostly in the last ten days of Ramadan, as the Holy Prophet (PBUH) regularly did. The person spends time in prayer, recitation and dhikr, leaves only for necessary needs, and seeks Lailat-ul-Qadr."),
])

# ───────────────────────── Unit 5: Seerah: Rahmat-ul-lil-Alameen ─────────────────────────
U[5] = dict(MCQ=[
("5.1", "easy", "The Quran calls the Holy Prophet (PBUH) 'Rahmat-ul-lil-Alameen' in Surah:", "قرآنِ مجید نے نبی کریم ﷺ کو 'رحمۃ للعالمین' کس سورت میں فرمایا ہے؟",
 ["Al-Anbiya", "Al-Fatihah", "Al-Ikhlas", "Al-Kawthar"], ["الانبیاء", "الفاتحہ", "الاخلاص", "الکوثر"],
 "Surah Al-Anbiya (21:107): 'We have sent you only as a mercy for all the worlds.'"),
("5.1", "medium", "When the people of Taif stoned the Holy Prophet (PBUH), he:", "جب طائف والوں نے نبی کریم ﷺ پر پتھر برسائے تو آپ ﷺ نے:",
 ["prayed for their guidance", "cursed them", "asked the angel to destroy them", "declared war on them"], ["ان کی ہدایت کے لیے دعا فرمائی", "ان پر بددعا کی", "فرشتے سے انہیں ہلاک کرنے کو کہا", "ان کے خلاف جنگ کا اعلان کیا"],
 "He refused the offer to crush them and hoped their descendants would worship Allah."),
("5.2", "easy", "The brotherhood established between the Muhajireen and the Ansar is called:", "مہاجرین اور انصار کے درمیان قائم کیا گیا بھائی چارہ کہلاتا ہے:",
 ["Mawakhat", "Mithaq", "Bai'at", "Sulh"], ["مواخات", "میثاق", "بیعت", "صلح"],
 "Mawakhat-e-Madinah paired each Muhajir with an Ansari brother."),
("5.3", "medium", "The Treaty of Hudaybiyyah was signed in:", "صلحِ حدیبیہ کس سن ہجری میں ہوئی؟",
 ["6 AH", "2 AH", "8 AH", "10 AH"], ["⟨6⟩ ہجری", "⟨2⟩ ہجری", "⟨8⟩ ہجری", "⟨10⟩ ہجری"],
 "Hudaybiyyah was in 6 AH; the Quran called it a clear victory."),
("5.3", "medium", "Makkah was conquered in:", "مکہ مکرمہ کس سن ہجری میں فتح ہوا؟",
 ["8 AH", "6 AH", "5 AH", "10 AH"], ["⟨8⟩ ہجری", "⟨6⟩ ہجری", "⟨5⟩ ہجری", "⟨10⟩ ہجری"],
 "Fath-e-Makkah took place in Ramadan, 8 AH."),
("5.4", "easy", "The Holy Prophet (PBUH) delivered the Farewell Sermon (Khutba Hajjat-ul-Wida) in:", "نبی کریم ﷺ نے خطبہ حجۃ الوداع کس سن ہجری میں ارشاد فرمایا؟",
 ["10 AH", "8 AH", "9 AH", "11 AH"], ["⟨10⟩ ہجری", "⟨8⟩ ہجری", "⟨9⟩ ہجری", "⟨11⟩ ہجری"],
 "It was delivered at Arafat during his only Hajj, in 10 AH."),
], SHORT=[
("5.1", "easy", "What is the meaning of Rahmat-ul-lil-Alameen?", "رحمۃ للعالمین کا کیا مطلب ہے؟",
 "Rahmat-ul-lil-Alameen means 'mercy for all the worlds'. Allah gave this title to the Holy Prophet (PBUH) in Surah Al-Anbiya (21:107). His mercy was not only for Muslims but for all human beings, friends and enemies, men, women and children, and even animals and the whole creation."),
("5.1", "medium", "Give two examples of the Holy Prophet's (PBUH) kindness to animals.", "جانوروں کے ساتھ نبی کریم ﷺ کی شفقت کی دو مثالیں دیجیے۔",
 "He forbade overloading animals, keeping them hungry, branding their faces and using them as targets. He told of a man forgiven for giving water to a thirsty dog, and of a woman punished for starving a cat. He also asked that an animal to be slaughtered be treated gently and the knife be sharpened so it does not suffer."),
("5.1", "medium", "How did the Holy Prophet (PBUH) show mercy to his enemies at the conquest of Makkah?", "فتحِ مکہ کے موقع پر نبی کریم ﷺ نے اپنے دشمنوں پر کس طرح رحم فرمایا؟",
 "When he entered Makkah victorious in 8 AH, the people who had persecuted him for years stood before him. Instead of taking revenge, he announced a general amnesty: there was no blame on them that day and they were free. Even bitter enemies such as Abu Sufyan were forgiven, and many people accepted Islam."),
("5.3", "medium", "What was Mithaq-e-Madinah? Write two of its terms.", "میثاقِ مدینہ کیا تھا؟ اس کی دو دفعات لکھیے۔",
 "It was the written agreement made by the Holy Prophet (PBUH) soon after the Hijrat between the Muslims, the Jews and the other tribes of Madinah. Terms: (i) all parties would defend Madinah together against an attack; (ii) every group would have religious freedom; (iii) disputes would be referred to the Holy Prophet (PBUH); (iv) no one would help the Quraysh of Makkah."),
("5.3", "hard", "Why did the Quran call the Treaty of Hudaybiyyah a 'clear victory' (Fath-um-Mubeen)?", "قرآنِ مجید نے صلحِ حدیبیہ کو 'فتحِ مبین' کیوں قرار دیا؟",
 "Although some terms seemed unfavourable, the Quraysh accepted the Muslims as an equal party. The truce allowed peaceful contact, so Islam spread rapidly and more people embraced Islam in the following two years than before. The Prophet (PBUH) could send letters to kings, and the way was opened for the conquest of Makkah."),
("5.4", "medium", "Write any four points of Khutba Hajjat-ul-Wida.", "خطبہ حجۃ الوداع کے کوئی چار نکات لکھیے۔",
 "(i) The life, property and honour of every Muslim are sacred. (ii) No Arab is superior to a non-Arab, nor a white to a black, except by taqwa. (iii) All interest (riba) and the blood-revenge of the days of ignorance are abolished. (iv) Treat women kindly; they have rights over you as you have over them. (v) Hold fast to the Book of Allah. (vi) Return trusts to their owners."),
], LONG=[
("5.1", "medium", "Explain with examples how the Holy Prophet (PBUH) was Rahmat-ul-lil-Alameen (a mercy for all the worlds).", "مثالوں سے واضح کیجیے کہ نبی کریم ﷺ رحمۃ للعالمین تھے۔",
 "Allah says in Surah Al-Anbiya (21:107) that He sent the Holy Prophet (PBUH) only as a mercy for all the worlds. His mercy reached every part of creation:\n"
 "1. Mercy for mankind: he brought the guidance of Tawheed, freeing people from idol worship, superstition and injustice.\n"
 "2. Mercy for enemies: at Taif he was stoned until he bled, but he prayed for the people's guidance and refused to let them be destroyed. At the conquest of Makkah he forgave all who had persecuted him.\n"
 "3. Mercy for children: he loved children, greeted them, played with his grandsons Hasan and Husain (RA), and shortened prayer on hearing a child cry.\n"
 "4. Mercy for women: he ended the burying of baby girls, gave women rights of inheritance and property, and said the best of men are those best to their wives.\n"
 "5. Mercy for orphans, the poor and slaves: he said he and the guardian of an orphan will be close together in Paradise; he told masters to feed and clothe slaves as themselves and encouraged freeing them.\n"
 "6. Mercy for animals: he forbade cruelty to animals and told of a man forgiven for giving water to a thirsty dog.\n"
 "7. Mercy for the Ummah: he constantly prayed for his followers, and will intercede for them on the Day of Judgement.\n"
 "Conclusion: his whole life was mercy; following him means being kind to all creation."),
("5.4", "medium", "Describe the main points of the Farewell Sermon (Khutba Hajjat-ul-Wida) and its importance.", "خطبہ حجۃ الوداع کے اہم نکات اور اس کی اہمیت بیان کیجیے۔",
 "Background: the Holy Prophet (PBUH) performed his only Hajj in 10 AH and addressed a huge gathering of more than a hundred thousand Muslims at Arafat. It is called the Farewell Sermon because he passed away soon after.\n"
 "Main points:\n"
 "1. Sanctity of life, property and honour: these are as sacred as that day, that month and that city.\n"
 "2. Equality: no Arab is superior to a non-Arab, nor a non-Arab to an Arab, nor a white to a black, except by taqwa; all are children of Adam, and Adam was made of clay.\n"
 "3. Abolition of interest: all riba of the days of ignorance was cancelled, beginning with that of his uncle Abbas.\n"
 "4. End of blood feuds: revenge for blood shed in the days of ignorance was abolished, beginning with his own family.\n"
 "5. Rights of women: husbands and wives have rights over each other; women must be treated kindly.\n"
 "6. Brotherhood: every Muslim is a brother of every other Muslim.\n"
 "7. Trusts: whoever holds a trust must return it to its owner.\n"
 "8. Guidance: he left the Book of Allah, and those who hold fast to it will never go astray.\n"
 "9. Conveying the message: he asked whether he had conveyed the message; the people said yes, and he called Allah to witness. He told those present to convey it to those absent.\n"
 "Importance: it is called the first charter of human rights; it sums up the teachings of Islam, and the ayah announcing the completion of the religion was revealed on that occasion."),
("5.3", "hard", "Describe the Mithaq-e-Madinah and the Treaty of Hudaybiyyah, and their importance.", "میثاقِ مدینہ اور صلحِ حدیبیہ کو بیان کیجیے اور ان کی اہمیت واضح کیجیے۔",
 "Mithaq-e-Madinah (1 AH): after the Hijrat, Madinah had Muslims (Muhajireen and Ansar), Jewish tribes and other Arabs. To bring peace, the Holy Prophet (PBUH) made a written agreement. Its main terms: all parties would live peacefully and defend Madinah together; every group would have freedom of religion; the oppressed would be helped; no party would help the Quraysh; disputes would be referred to the Holy Prophet (PBUH).\n"
 "Importance: it is regarded as the first written constitution of an Islamic state; it established the Prophet (PBUH) as head of state, protected the rights of minorities and gave Madinah peace and security.\n"
 "Treaty of Hudaybiyyah (6 AH): the Prophet (PBUH) set out with about fourteen hundred Companions to perform Umrah but was stopped at Hudaybiyyah. After talks, a treaty was signed: the Muslims would return that year and come for Umrah the next year for three days; there would be no war for ten years; a Makkan who went to Madinah without permission would be returned, but a Muslim who went to Makkah would not; tribes were free to ally with either side.\n"
 "Importance: some terms seemed hard, but the Quran (Surah Al-Fath) called it a clear victory. The Quraysh recognised the Muslims as an equal power, peace allowed Islam to spread rapidly, letters were sent to kings, and two years later Makkah was conquered.\n"
 "Lesson: both events show the Prophet's (PBUH) wisdom, love of peace and political foresight."),
("5.2", "medium", "Write short notes on any two: (a) Journey to Taif (b) Hijrat to Madinah (c) Mawakhat-e-Madinah (d) Fath-e-Makkah.", "کوئی سے دو پر مختصر نوٹ لکھیے: (الف) سفرِ طائف (ب) ہجرتِ مدینہ (ج) مواخاتِ مدینہ (د) فتحِ مکہ",
 "(a) Journey to Taif: in the tenth year of Prophethood, after the deaths of Hazrat Khadijah (RA) and Abu Talib, the Holy Prophet (PBUH) went to Taif to invite its people to Islam. Its chiefs mocked him and set boys to stone him until he bled. The angel of the mountains offered to crush the town, but he refused and prayed that their descendants would worship Allah — a great example of patience and mercy.\n"
 "(b) Hijrat to Madinah: when the Quraysh planned to kill him, the Prophet (PBUH), by Allah's command, left Makkah with Hazrat Abu Bakr (RA), stayed three days in the cave of Thawr, and reached Madinah, where the Ansar welcomed him. The Islamic calendar starts from the Hijrat. It saved the Muslims from persecution and led to the first Islamic state.\n"
 "(c) Mawakhat-e-Madinah: soon after reaching Madinah, the Prophet (PBUH) made each Muhajir a brother of an Ansari. The Ansar shared their homes, property and businesses with their brothers. It solved the problem of the homeless Muhajireen and created a strong, united community.\n"
 "(d) Fath-e-Makkah: in 8 AH, after the Quraysh broke the Treaty of Hudaybiyyah, the Prophet (PBUH) marched to Makkah with about ten thousand Companions. The city was taken almost without fighting. He cleared the Kaaba of idols and forgave his enemies with a general amnesty. People entered Islam in large numbers."),
])

# ───────────────────────── Unit 6: Akhlaq and Social Life ─────────────────────────
U[6] = dict(MCQ=[
("6.1", "easy", "Good moral character in Islam is called:", "اسلام میں اچھے اخلاق کو کہتے ہیں:",
 ["Akhlaq-e-Hasana", "Ibadaat", "Aqaid", "Mu'amalat"], ["اخلاقِ حسنہ", "عبادات", "عقائد", "معاملات"],
 "Akhlaq-e-Hasana means good manners and noble character."),
("6.1", "medium", "Keeping a trust safe and returning it to its owner is called:", "امانت کی حفاظت کرنا اور اسے اس کے مالک کو لوٹانا کہلاتا ہے:",
 ["Amanat", "Sabr", "Tawakkul", "Ithar"], ["امانت داری", "صبر", "توکل", "ایثار"],
 "Amanat is trustworthiness; the Quran commands returning trusts to their owners (4:58)."),
("6.1", "medium", "Preferring others over oneself is called:", "دوسروں کو اپنے اوپر ترجیح دینا کہلاتا ہے:",
 ["Ithar", "Riya", "Hasad", "Takabbur"], ["ایثار", "ریا", "حسد", "تکبر"],
 "The Ansar of Madinah are praised for their ithar."),
("6.2", "easy", "The rights of human beings upon one another are called:", "انسانوں کے ایک دوسرے پر حقوق کہلاتے ہیں:",
 ["Huquq-ul-Ibad", "Huquq-Allah", "Fara'id", "Nawafil"], ["حقوق العباد", "حقوق اللہ", "فرائض", "نوافل"],
 "Huquq-ul-Ibad are the rights of people."),
("6.3", "medium", "The Quran compares backbiting (ghibat) to:", "قرآنِ مجید نے غیبت کو کس سے تشبیہ دی ہے؟",
 ["eating the flesh of one's dead brother", "drinking poison", "burning wood", "walking in darkness"], ["اپنے مردہ بھائی کا گوشت کھانا", "زہر پینا", "لکڑی جلانا", "اندھیرے میں چلنا"],
 "Surah Al-Hujurat (49:12)."),
("6.3", "medium", "Wishing that another person should lose a blessing he has is called:", "یہ خواہش کرنا کہ کسی دوسرے سے نعمت چھن جائے، کہلاتا ہے:",
 ["Hasad (envy)", "Rashk", "Qana'at", "Shukr"], ["حسد", "رشک", "قناعت", "شکر"],
 "Hasad is envy; rashk (wishing for the same blessing without wanting it taken away) is allowed."),
], SHORT=[
("6.1", "easy", "What is truthfulness (sidq)? Why is it important in Islam?", "سچائی (صدق) کیا ہے؟ اسلام میں اس کی اہمیت کیوں ہے؟",
 "Sidq means to be true in word, intention and action. Islam orders believers to fear Allah and be with the truthful (9:119). The Prophet (PBUH) taught that truthfulness leads to goodness and goodness leads to Paradise, while lying leads to sin. Truthfulness builds trust in society and was the Prophet's famous quality (As-Sadiq)."),
("6.1", "medium", "What is Sabr (patience)? Write its kinds.", "صبر کیا ہے؟ اس کی اقسام لکھیے۔",
 "Sabr means to stay firm and calm and to control oneself for the sake of Allah. Kinds: (i) patience in obeying Allah — doing good deeds regularly; (ii) patience in avoiding sins and desires; (iii) patience in hardship, illness and loss without complaining. The Quran says Allah is with those who are patient."),
("6.2", "easy", "Write any four rights of parents.", "والدین کے کوئی چار حقوق لکھیے۔",
 "(i) Obey them in everything except sin. (ii) Speak to them gently and never say even 'uff' (17:23). (iii) Serve them and spend on their needs, especially in old age. (iv) Pray for them: 'My Lord, have mercy on them as they brought me up when I was small.' (v) Respect their friends and relatives after their death."),
("6.2", "medium", "Write any four rights of neighbours in Islam.", "اسلام میں پڑوسیوں کے کوئی چار حقوق لکھیے۔",
 "(i) Do not harm them by word or deed. (ii) Share food with them and help them in need. (iii) Visit them when ill and share their joy and grief. (iv) Respect their privacy and property. The Prophet (PBUH) said that Jibrail kept advising him about the neighbour so much that he thought the neighbour would be made an heir."),
("6.3", "medium", "What is meant by backbiting (ghibat) and slander (buhtan)?", "غیبت اور بہتان سے کیا مراد ہے؟",
 "Ghibat is to say something about a person in his absence which is true but which he would dislike. Buhtan is to say something false about a person, which is even worse because it is both a lie and backbiting. Both are major sins that destroy love and trust in society."),
("6.3", "hard", "How does Islam teach us to control anger?", "اسلام غصے پر قابو پانے کی کیا تعلیم دیتا ہے؟",
 "The Prophet (PBUH) said the strong man is the one who controls himself when angry. He advised: seek Allah's refuge from Satan, keep quiet, sit down if standing or lie down if sitting, and perform wudu. The Quran praises those who restrain anger and forgive people (3:134)."),
], LONG=[
("6.1", "medium", "Describe the importance of good character (Akhlaq-e-Hasana) in Islam with reference to the life of the Holy Prophet (PBUH).", "نبی کریم ﷺ کی سیرت کے حوالے سے اسلام میں اخلاقِ حسنہ کی اہمیت بیان کیجیے۔",
 "Meaning: Akhlaq-e-Hasana means good habits and noble conduct — truthfulness, honesty, patience, humility, kindness, justice and forgiveness.\n"
 "Importance in Islam:\n"
 "1. Purpose of Prophethood: the Holy Prophet (PBUH) said he was sent to perfect good character.\n"
 "2. Part of faith: the Prophet (PBUH) said the most perfect believers in faith are those best in character.\n"
 "3. Heaviest in the scale: good character will be the heaviest thing in the balance on the Day of Judgement.\n"
 "4. Link with worship: Salat, Saum and Zakat are meant to produce good character; worship without good conduct is incomplete.\n"
 "Examples from the Prophet's (PBUH) life:\n"
 "1. Truthfulness and trust: even enemies called him As-Sadiq and Al-Amin and left their trusts with him.\n"
 "2. Forgiveness: he forgave the people of Taif and the Quraysh at Fath-e-Makkah.\n"
 "3. Humility: he mended his own clothes, helped at home and sat with the poor.\n"
 "4. Kindness: he was gentle with children, servants, the poor and animals.\n"
 "5. Justice: he said that even if his own daughter committed theft, the law would apply to her.\n"
 "The Quran says: 'You are surely on an exalted standard of character' (Al-Qalam 68:4).\n"
 "Effects on society: good character builds trust, love, peace and cooperation, and reduces crime and quarrels.\n"
 "Conclusion: a Muslim should follow the Prophet's (PBUH) model in all dealings."),
("6.2", "medium", "Explain Huquq-ul-Ibad with special reference to the rights of parents, relatives and neighbours.", "حقوق العباد کی وضاحت کیجیے، خاص طور پر والدین، رشتہ داروں اور پڑوسیوں کے حقوق۔",
 "Meaning: Huquq-ul-Ibad are the rights that human beings owe one another. Islam gives them great importance: Allah may forgive His own rights out of mercy, but the rights of people are forgiven only when the wronged person forgives.\n"
 "Rights of parents: after the worship of Allah, the Quran commands kindness to parents (17:23-24). Children must obey and respect them, never say even 'uff', speak gently, serve them in old age, spend on their needs and pray for them. The Prophet (PBUH) said Paradise lies under the feet of the mother.\n"
 "Rights of relatives (sila-rehmi): the Quran orders giving relatives their due (17:26). One should visit them, help them, share in their joy and grief, and not cut off relations even if they do. The Prophet (PBUH) said one who cuts off ties of kinship will not enter Paradise.\n"
 "Rights of neighbours: the Quran mentions the near and the distant neighbour. A neighbour should not be harmed; one should share food, help in need, visit when ill and guard his honour and property. The Prophet (PBUH) said a person is not a true believer whose neighbour is not safe from his harm.\n"
 "Other rights: the rights of orphans, the poor, the sick, guests, servants and even non-Muslim citizens.\n"
 "Conclusion: fulfilling Huquq-ul-Ibad creates a peaceful, caring and united society."),
("6.3", "medium", "Describe any four social evils condemned by Islam and suggest their remedies.", "اسلام نے جن معاشرتی برائیوں کی مذمت کی ہے، ان میں سے کوئی چار بیان کیجیے اور ان کا تدارک تجویز کیجیے۔",
 "1. Lying: speaking against the truth. The Prophet (PBUH) called it a sign of a hypocrite. It destroys trust. Remedy: fear of Allah, the habit of speaking the truth, and good examples at home.\n"
 "2. Backbiting (ghibat): speaking ill of someone in his absence. The Quran compares it to eating a dead brother's flesh (49:12). Remedy: guard the tongue, speak good or keep quiet, and defend the absent person.\n"
 "3. Envy (hasad): wishing that others lose their blessings. The Prophet (PBUH) said envy eats up good deeds as fire eats wood. Remedy: contentment (qana'at), thankfulness and praying for others.\n"
 "4. Pride (takabbur): thinking oneself superior. The Quran forbids walking on the earth arrogantly (17:37), and the Prophet (PBUH) said that one with even a little pride will not enter Paradise. Remedy: remember one's origin and end, and that honour is only by taqwa (49:13).\n"
 "5. Cheating and bribery: taking others' wealth unjustly. The Prophet (PBUH) said, 'He who cheats is not one of us,' and cursed the giver and taker of bribes. Remedy: honest earning, accountability and belief in the Hereafter.\n"
 "General remedies: Islamic education, good company, strong law, and belief in Allah and the Hereafter.\n"
 "(Any four with remedies.)"),
("6.1", "medium", "Write short notes on any two: (a) Sidq (truthfulness) (b) Amanat (trustworthiness) (c) Adl (justice) (d) Ithar (self-sacrifice).", "کوئی سے دو پر مختصر نوٹ لکھیے: (الف) صدق (ب) امانت (ج) عدل (د) ایثار",
 "(a) Sidq: being truthful in word and deed. Allah commands believers to be with the truthful (9:119). The Prophet (PBUH) was called As-Sadiq even before Prophethood. Truth leads to righteousness and Paradise; lying leads to sin. Truthfulness creates trust in trade, courts and family life.\n"
 "(b) Amanat: honestly keeping and returning what is entrusted, including wealth, secrets, duties and public offices. The Quran orders returning trusts to their owners (4:58). The Prophet (PBUH), called Al-Amin, returned the Quraysh's trusts through Hazrat Ali (RA) even at the time of Hijrat. Betraying a trust is a sign of a hypocrite.\n"
 "(c) Adl: giving everyone his due without bias. The Quran commands justice even against oneself and relatives, and says enmity should not stop one from being just (5:8). The Prophet (PBUH) applied the law equally to all. Justice is the basis of peace and stability.\n"
 "(d) Ithar: preferring others over oneself. The Quran praises the Ansar who gave preference to the Muhajireen though they themselves were in need. Ithar removes selfishness and builds love and brotherhood."),
])

# ───────────────────────── Unit 7: Islamic Personalities ─────────────────────────
U[7] = dict(MCQ=[
("7.1", "easy", "The title 'Siddiq' was given to:", "'صدیق' کا لقب کسے ملا؟",
 ["Hazrat Abu Bakr (RA)", "Hazrat Umar (RA)", "Hazrat Usman (RA)", "Hazrat Ali (RA)"], ["حضرت ابو بکرؓ", "حضرت عمرؓ", "حضرت عثمانؓ", "حضرت علیؓ"],
 "He confirmed the event of Mi'raj without hesitation."),
("7.1", "medium", "The Hijri calendar was introduced during the caliphate of:", "ہجری کیلنڈر کس خلیفہ کے دور میں رائج ہوا؟",
 ["Hazrat Umar (RA)", "Hazrat Abu Bakr (RA)", "Hazrat Usman (RA)", "Hazrat Ali (RA)"], ["حضرت عمرؓ", "حضرت ابو بکرؓ", "حضرت عثمانؓ", "حضرت علیؓ"],
 "Hazrat Umar (RA) fixed the Hijrat as the start of the Islamic calendar."),
("7.1", "medium", "Hazrat Usman (RA) is called 'Zun-Nurain' because he:", "حضرت عثمانؓ کو 'ذوالنورین' کیوں کہا جاتا ہے؟",
 ["married two daughters of the Holy Prophet (PBUH)", "compiled the Quran twice", "migrated twice", "was born in a family of light"], ["انہوں نے نبی کریم ﷺ کی دو صاحبزادیوں سے نکاح کیا", "انہوں نے دو بار قرآن جمع کیا", "انہوں نے دو ہجرتیں کیں", "وہ نور والے خاندان میں پیدا ہوئے"],
 "He married Hazrat Ruqayyah (RA) and, after her death, Hazrat Umm Kulthum (RA)."),
("7.1", "easy", "The title 'Asadullah' (Lion of Allah) is associated with:", "'اسد اللہ' (اللہ کا شیر) کا لقب کس سے منسوب ہے؟",
 ["Hazrat Ali (RA)", "Hazrat Abu Bakr (RA)", "Hazrat Usman (RA)", "Hazrat Bilal (RA)"], ["حضرت علیؓ", "حضرت ابو بکرؓ", "حضرت عثمانؓ", "حضرت بلالؓ"],
 "Hazrat Ali (RA) was famous for his bravery."),
("7.2", "easy", "The first person to accept Islam was:", "سب سے پہلے اسلام قبول کرنے والی شخصیت:",
 ["Hazrat Khadijah (RA)", "Hazrat Aishah (RA)", "Hazrat Fatimah (RA)", "Hazrat Hafsah (RA)"], ["حضرت خدیجہؓ", "حضرت عائشہؓ", "حضرت فاطمہؓ", "حضرت حفصہؓ"],
 "Hazrat Khadijah (RA) believed in the Prophet (PBUH) as soon as the first revelation came."),
("7.3", "medium", "The founder of the Hanafi school of fiqh is:", "فقہ حنفی کے بانی ہیں:",
 ["Imam Abu Hanifa", "Imam Malik", "Imam Shafi'i", "Imam Ahmad bin Hanbal"], ["امام ابو حنیفہؒ", "امام مالکؒ", "امام شافعیؒ", "امام احمد بن حنبلؒ"],
 "Imam Abu Hanifa (Nu'man bin Thabit) of Kufa founded the Hanafi school."),
], SHORT=[
("7.1", "easy", "Write any four services of Hazrat Abu Bakr Siddiq (RA) to Islam.", "حضرت ابو بکر صدیقؓ کی اسلام کے لیے کوئی چار خدمات لکھیے۔",
 "(i) He was the first adult free man to accept Islam and spent his wealth freeing slaves such as Hazrat Bilal (RA). (ii) He accompanied the Prophet (PBUH) in the Hijrat and the cave of Thawr. (iii) As caliph he crushed the false prophets, the apostates and those who refused Zakat. (iv) He had the Quran compiled in one mushaf."),
("7.1", "medium", "Write any four administrative reforms of Hazrat Umar Farooq (RA).", "حضرت عمر فاروقؓ کی کوئی چار انتظامی اصلاحات لکھیے۔",
 "(i) He divided the state into provinces with governors. (ii) He set up Bait-ul-Mal (public treasury) and departments (diwan) with stipends for the people. (iii) He started the Hijri calendar. (iv) He organised police, courts with independent judges, and the army. (v) He founded new cities such as Kufa and Basra and dug canals."),
("7.1", "medium", "Write a note on the generosity of Hazrat Usman Ghani (RA).", "حضرت عثمان غنیؓ کی سخاوت پر نوٹ لکھیے۔",
 "Hazrat Usman (RA) was a rich trader known as 'Ghani' (generous). In Madinah he bought the well of Rumah and gave it free to the Muslims. He gave a very large share of supplies for the army in the expedition of Tabuk, and spent on enlarging the Prophet's Mosque. He spent his wealth freely for Islam throughout his life."),
("7.2", "medium", "Write the services of Hazrat Khadijah (RA) to Islam.", "حضرت خدیجہؓ کی اسلام کے لیے خدمات لکھیے۔",
 "Hazrat Khadijah (RA) was the first wife of the Holy Prophet (PBUH) and the first person to accept Islam. She comforted him after the first revelation, supported him at every step and spent all her wealth for Islam. She stayed with him through the hardships of Makkah and the boycott in Shi'b Abi Talib. The year of her death is called 'Aam-ul-Huzn' (the Year of Grief)."),
("7.2", "medium", "Write the services of Hazrat Aishah Siddiqah (RA) in the field of knowledge.", "علم کے میدان میں حضرت عائشہ صدیقہؓ کی خدمات لکھیے۔",
 "Hazrat Aishah (RA), daughter of Hazrat Abu Bakr (RA), was a wife of the Holy Prophet (PBUH) and one of the most learned Companions. She narrated over two thousand ahadith, especially about the Prophet's (PBUH) home life. Senior Companions consulted her on difficult questions of fiqh, and she taught many students, men and women."),
("7.3", "hard", "Write a brief introduction of Imam Abu Hanifa.", "امام ابو حنیفہؒ کا مختصر تعارف لکھیے۔",
 "His name was Nu'man bin Thabit; he was born in Kufa (Iraq) in 80 AH. He was a cloth merchant and a great scholar of Quran, Hadith and fiqh. With his students he worked out Islamic rulings through consultation, founding the Hanafi school, the most widely followed school in Pakistan. He refused the post of chief judge and was imprisoned, dying in Baghdad in 150 AH. He is called Imam-e-Azam."),
], LONG=[
("7.1", "medium", "Describe the life and services of Hazrat Abu Bakr Siddiq (RA).", "حضرت ابو بکر صدیقؓ کی زندگی اور خدمات بیان کیجیے۔",
 "Early life: his name was Abdullah and his title Abu Bakr; he belonged to the Quraysh, was a respected and honest trader, and was a close friend of the Holy Prophet (PBUH) even before Prophethood.\n"
 "Acceptance of Islam: he was the first adult free man to accept Islam, and many great Companions such as Hazrat Usman (RA) and Hazrat Abdur Rahman bin Auf (RA) accepted Islam through his preaching.\n"
 "Services in the Prophet's (PBUH) time:\n"
 "1. He spent his wealth freeing oppressed slaves such as Hazrat Bilal (RA).\n"
 "2. He confirmed the Mi'raj at once and was called 'Siddiq'.\n"
 "3. He was the Prophet's companion in the Hijrat and in the cave of Thawr.\n"
 "4. He took part in all the battles and gave all his wealth for the expedition of Tabuk.\n"
 "5. In the Prophet's last illness he led the prayers.\n"
 "Services as the first caliph (11–13 AH):\n"
 "1. He kept the Ummah united at the time of the Prophet's (PBUH) death.\n"
 "2. He sent the army of Usamah (RA) as the Prophet (PBUH) had planned.\n"
 "3. He firmly crushed the false prophets (such as Musailimah), the apostates and those who refused Zakat.\n"
 "4. He had the Holy Quran compiled into one mushaf.\n"
 "5. He began campaigns in Iraq and Syria.\n"
 "Character: humble, simple, generous and deeply devoted to the Prophet (PBUH).\n"
 "Death: he died in 13 AH after about two years and three months as caliph and was buried beside the Holy Prophet (PBUH)."),
("7.1", "medium", "Describe the achievements of Hazrat Umar Farooq (RA) as caliph.", "بحیثیت خلیفہ حضرت عمر فاروقؓ کے کارنامے بیان کیجیے۔",
 "Introduction: Hazrat Umar (RA) accepted Islam in Makkah, after which Muslims began to pray openly in the Haram; he was given the title 'Farooq' (one who distinguishes truth from falsehood). He was caliph for about ten years (13–23 AH).\n"
 "Conquests: Iraq, Persia, Syria, Palestine (including Jerusalem) and Egypt came under Muslim rule; he went himself to receive the keys of Jerusalem and treated its people justly.\n"
 "Administrative reforms:\n"
 "1. The state was divided into provinces and districts with governors and officers, who were strictly accountable.\n"
 "2. Bait-ul-Mal (public treasury) and departments (diwan) were set up; stipends were fixed for the people.\n"
 "3. Independent courts and judges (qazi) were appointed.\n"
 "4. Police, jails and a regular army with cantonments were organised.\n"
 "5. The Hijri calendar was introduced.\n"
 "6. New cities such as Kufa and Basra were founded and canals were dug for agriculture.\n"
 "7. A census was carried out and land was surveyed.\n"
 "Welfare: he patrolled at night to learn people's problems and fixed allowances for the poor, the old and even non-Muslims in need.\n"
 "Character: simple living, strict justice, fear of Allah and deep concern for the people.\n"
 "Death: he was martyred in 23 AH and was buried beside the Holy Prophet (PBUH) and Hazrat Abu Bakr (RA)."),
("7.1", "medium", "Write the life and services of Hazrat Usman Ghani (RA) and Hazrat Ali (RA).", "حضرت عثمان غنیؓ اور حضرت علیؓ کی زندگی اور خدمات لکھیے۔",
 "Hazrat Usman Ghani (RA):\n"
 "1. A wealthy and modest trader of the Banu Umayyah, he accepted Islam early through Hazrat Abu Bakr (RA).\n"
 "2. He married two daughters of the Prophet (PBUH), so he is called Zun-Nurain.\n"
 "3. He bought the well of Rumah for the Muslims, equipped a large part of the army for Tabuk and spent on enlarging the Prophet's Mosque.\n"
 "4. As the third caliph (about 12 years) he extended the state, built a navy, and had standard copies of the Quran prepared and sent to the provinces, so he is called Jami-ul-Quran.\n"
 "5. He was martyred in 35 AH while reciting the Quran in his house.\n"
 "Hazrat Ali (RA):\n"
 "1. A cousin of the Prophet (PBUH), brought up in his home, he was the first child to accept Islam.\n"
 "2. On the night of Hijrat he slept in the Prophet's bed and then returned people's trusts.\n"
 "3. He married Hazrat Fatimah (RA) and was the father of Hazrat Hasan and Hazrat Husain (RA).\n"
 "4. He showed great bravery at Badr, Uhud, the Trench and Khaybar, earning the title Asadullah.\n"
 "5. He was famous for knowledge and justice; the Prophet (PBUH) is reported to have called him the gate of knowledge.\n"
 "6. As the fourth caliph (35–40 AH) he faced internal conflicts with patience; he was martyred in Kufa in 40 AH."),
("7.2", "medium", "Write short notes on any two: (a) Hazrat Khadijah (RA) (b) Hazrat Aishah Siddiqah (RA) (c) Hazrat Fatimah (RA) (d) Imam Abu Hanifa.", "کوئی سے دو پر مختصر نوٹ لکھیے: (الف) حضرت خدیجہؓ (ب) حضرت عائشہ صدیقہؓ (ج) حضرت فاطمہؓ (د) امام ابو حنیفہؒ",
 "(a) Hazrat Khadijah (RA): a noble and wealthy trader of Makkah who married the Prophet (PBUH) when he was twenty-five. She was the first to believe in him, comforted him after the first revelation, spent her wealth for Islam and stood by him during persecution and the boycott. She died in the tenth year of Prophethood (Aam-ul-Huzn). The Prophet (PBUH) always remembered her with love.\n"
 "(b) Hazrat Aishah Siddiqah (RA): daughter of Hazrat Abu Bakr (RA) and wife of the Prophet (PBUH). She was very intelligent and learned, narrated over two thousand ahadith, and was consulted by senior Companions on fiqh. Her innocence was declared by Allah in Surah An-Nur. She taught many students and was a great teacher of the Ummah.\n"
 "(c) Hazrat Fatimah (RA): the youngest daughter of the Prophet (PBUH) and Hazrat Khadijah (RA). He loved her dearly and called her a part of himself. She married Hazrat Ali (RA) and was the mother of Hazrat Hasan and Hazrat Husain (RA). She lived a simple, hardworking life and is called the leader of the women of Paradise. She died a few months after the Prophet (PBUH).\n"
 "(d) Imam Abu Hanifa: Nu'man bin Thabit, born in Kufa in 80 AH. A merchant famous for honesty, he became a great jurist and founded the Hanafi school through consultation with his students, among them Imam Abu Yusuf and Imam Muhammad. He refused government office and died in prison in Baghdad in 150 AH. He is honoured as Imam-e-Azam."),
])
