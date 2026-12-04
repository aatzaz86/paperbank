# Class 12 English, unit 0 = English Grammar and Composition 11-12 (PECTAA) and unseen material, as the ALP 1258 pairing scheme asks:
# Q6 essay (three topics from the grammar book + one unseen), Q7 6 idioms (grammar book) + 2 phrasal verbs (unseen) to use in sentences,
# Q8 an unseen Urdu paragraph to translate into English (English-medium candidates: a paragraph on a topic instead).

def S(kind, q, ans):
    return dict(kind=kind, ch=0, sec="0", page=1, q=q, ans=ans)

ESSAY_T = ["Pollution", "Patriotism", "My Hobby", "Climate Change", "Science and Technology", "Value of Time", "Dignity of Labour",
           "Uses and Abuses of the Mobile Phone", "Hard Work is the Key to Success", "Tolerance", "Education of Women",
           "Social Media", "The Role of Youth in Nation-Building", "Quaid-e-Azam", "Allama Muhammad Iqbal", "Village Life",
           "Hazrat Muhammad (PBUH) as a Model of Character", "Artificial Intelligence", "Online Learning", "Road Accidents",
           "Terrorism", "Health is Wealth", "A Visit to a Historical Place", "The Importance of Trees", "Inflation in Pakistan"]

# (idiom, meaning, example sentence)
IDIOMS = [
 ("Apple of discord", "cause of a quarrel", "The disputed land became an apple of discord between the two brothers."),
 ("Bag and baggage", "with all one's belongings", "The tenant left the house bag and baggage."),
 ("Poke one's nose", "interfere in others' affairs", "You should not poke your nose into my personal matters."),
 ("Without fail", "certainly; always", "He goes for a walk every morning without fail."),
 ("To bell the cat", "to do a dangerous task for others", "Everyone criticised the cruel officer, but no one was ready to bell the cat."),
 ("Die in harness", "die while still working", "The old teacher wished to die in harness."),
 ("A bed of roses", "an easy, comfortable life", "Life is not a bed of roses; it is full of struggle."),
 ("A blessing in disguise", "something that seems bad but turns out good", "Missing the train proved a blessing in disguise, as it met an accident."),
 ("At sixes and sevens", "in disorder", "After the guests left, everything in the house was at sixes and sevens."),
 ("A wild goose chase", "a useless search", "Looking for the lost ring in the crowded market was a wild goose chase."),
 ("Burn the midnight oil", "work or study late at night", "She burnt the midnight oil before her final examinations."),
 ("Crocodile tears", "false sorrow", "The thief shed crocodile tears before the judge."),
 ("Cry over spilt milk", "regret what cannot be undone", "You have failed once; now don't cry over spilt milk but work hard."),
 ("Hit below the belt", "act unfairly", "Mocking his poverty in the debate was hitting below the belt."),
 ("Hand in glove", "very closely associated (in wrongdoing)", "The police found that the guard was hand in glove with the robbers."),
 ("In the nick of time", "just in time", "The ambulance arrived in the nick of time."),
 ("Once in a blue moon", "very rarely", "My uncle visits us once in a blue moon."),
 ("Through thick and thin", "in all circumstances", "A true friend stands by you through thick and thin."),
 ("To turn over a new leaf", "to change one's conduct for the better", "After failing the test, Ali decided to turn over a new leaf."),
 ("A bolt from the blue", "a sudden, unexpected event", "The news of his death came as a bolt from the blue."),
 ("Add fuel to the fire", "make a bad situation worse", "His rude remarks added fuel to the fire."),
 ("A man of letters", "a learned person; a writer", "Allama Iqbal was a great man of letters."),
 ("At a snail's pace", "very slowly", "The traffic moved at a snail's pace on the Mall Road."),
 ("Beat about the bush", "avoid the main point", "Don't beat about the bush; tell me the truth."),
 ("By leaps and bounds", "very rapidly", "Technology is developing by leaps and bounds."),
 ("Call a spade a spade", "speak frankly", "He is an honest man who calls a spade a spade."),
 ("Fish in troubled waters", "take advantage of a disturbed situation", "Hoarders fish in troubled waters during floods."),
 ("Give the devil his due", "be fair even to a bad person", "To give the devil his due, he is a hard worker."),
 ("Hard nut to crack", "a difficult problem or person", "This mathematics question is a hard nut to crack."),
 ("Lion's share", "the largest part", "The eldest son took the lion's share of the property."),
 ("Make both ends meet", "live within one's income", "It is difficult for a labourer to make both ends meet these days."),
 ("Null and void", "having no legal force", "The court declared the agreement null and void."),
 ("Red-letter day", "a memorable day", "The day I passed my examination was a red-letter day for me."),
 ("Spick and span", "very neat and clean", "Her room is always spick and span."),
 ("Ups and downs", "good and bad times", "Every person faces ups and downs in life."),
]
# (phrasal verb, meaning, example)
PHRASAL = [
 ("Call off", "cancel", "The match was called off due to rain."),
 ("Look into", "investigate", "The police are looking into the matter."),
 ("Break down", "stop working; lose control of feelings", "Our car broke down on the motorway."),
 ("Bring up", "raise a child; mention", "She was brought up by her grandparents."),
 ("Carry on", "continue", "Carry on with your work."),
 ("Give up", "stop doing; abandon", "He gave up smoking last year."),
 ("Look after", "take care of", "Children should look after their parents in old age."),
 ("Put off", "postpone", "The meeting has been put off till Monday."),
 ("Run out of", "use up the supply of", "We ran out of petrol on the way."),
 ("Set up", "establish", "The government has set up a new hospital in our town."),
 ("Turn down", "refuse", "He turned down the job offer."),
 ("Make up for", "compensate", "He worked hard to make up for the lost time."),
 ("Get over", "recover from", "She took a long time to get over her illness."),
 ("Come across", "meet or find by chance", "I came across an old friend in the market."),
 ("Look down upon", "regard as inferior", "We should not look down upon the poor."),
 ("Take after", "resemble a parent or relative", "He takes after his father."),
]

# Q8: Urdu paragraph -> English (model translations)
URDU_PARA = [
 ("اخلاقی گراوٹ کا مطلب صرف اقدار کا زوال نہیں بلکہ احساسِ ذمہ داری کا خاتمہ بھی ہے۔ جب معاشرے میں سچ اور جھوٹ کے درمیان فاصلہ ختم ہونے لگے اور ذاتی مفاد کو اصول پر ترجیح دی جانے لگے تو یہ اخلاقی گراوٹ کی واضح علامت ہے اور اس کے ساتھ عدم برداشت معاشرے کو اندر سے کھوکھلا کر دیتی ہے۔",
  "Moral decline does not mean only the fall of values but also the end of the sense of responsibility. When the distance between truth and falsehood begins to vanish in a society and personal interest is preferred to principle, it is a clear sign of moral decline, and along with it intolerance makes the society hollow from within."),
 ("وقت ایک انمول دولت ہے۔ جو قومیں وقت کی قدر کرتی ہیں وہ ترقی کی منزلیں طے کرتی ہیں۔ گزرا ہوا وقت کبھی واپس نہیں آتا، اس لیے ہمیں اپنا ہر لمحہ کسی مفید کام میں صرف کرنا چاہیے۔ طلبہ کے لیے وقت کی پابندی کامیابی کی کنجی ہے۔",
  "Time is a priceless wealth. The nations that value time make progress. Time once gone never comes back, so we should spend every moment in some useful work. For students, punctuality is the key to success."),
 ("درخت انسان کے بہترین دوست ہیں۔ یہ ہمیں آکسیجن، سایہ، پھل اور لکڑی فراہم کرتے ہیں۔ درخت زمین کے کٹاؤ کو روکتے ہیں اور ماحول کو صاف رکھتے ہیں۔ بدقسمتی سے ہم بے دردی سے درخت کاٹ رہے ہیں جس کی وجہ سے موسم بدل رہا ہے۔ ہمیں زیادہ سے زیادہ درخت لگانے چاہییں۔",
  "Trees are the best friends of man. They provide us with oxygen, shade, fruit and wood. Trees check soil erosion and keep the environment clean. Unfortunately, we are cutting trees mercilessly, due to which the climate is changing. We should plant as many trees as possible."),
 ("محنت کامیابی کی کنجی ہے۔ دنیا میں جتنے بھی بڑے لوگ گزرے ہیں انھوں نے دن رات محنت کر کے نام پیدا کیا۔ قائدِ اعظم نے ہمیں کام، کام اور صرف کام کا سبق دیا۔ اگر ہم اپنے ملک کو ترقی یافتہ دیکھنا چاہتے ہیں تو ہمیں محنت کو اپنا شعار بنانا ہوگا۔",
  "Hard work is the key to success. All the great people of the world made their names by working day and night. Quaid-e-Azam taught us the lesson of work, work and only work. If we want to see our country developed, we shall have to make hard work our motto."),
 ("صفائی نصف ایمان ہے۔ ہمارا دین ہمیں جسم، لباس اور گھر کو صاف رکھنے کا حکم دیتا ہے۔ گندگی بیماریوں کو جنم دیتی ہے۔ اگر ہر شہری اپنی گلی اور محلے کو صاف رکھے تو ہمارا ملک خوب صورت اور صحت مند بن سکتا ہے۔",
  "Cleanliness is half of faith. Our religion commands us to keep our body, clothes and home clean. Dirt gives birth to diseases. If every citizen keeps his street and locality clean, our country can become beautiful and healthy."),
 ("موبائل فون جدید دور کی ایک اہم ایجاد ہے۔ اس کے ذریعے ہم دنیا کے کسی بھی کونے میں بات کر سکتے ہیں اور معلومات حاصل کر سکتے ہیں۔ لیکن اس کا بے جا استعمال وقت کا ضیاع ہے اور نوجوان نسل کو پڑھائی سے دور کر رہا ہے۔ ہمیں اسے سمجھ داری سے استعمال کرنا چاہیے۔",
  "The mobile phone is an important invention of the modern age. Through it we can talk to anyone in any corner of the world and get information. But its excessive use is a waste of time and is taking the young generation away from studies. We should use it wisely."),
 ("تعلیم کسی بھی قوم کی ترقی میں ریڑھ کی ہڈی کی حیثیت رکھتی ہے۔ تعلیم انسان کو اچھے اور برے میں تمیز سکھاتی ہے۔ جس قوم کے افراد تعلیم یافتہ ہوں وہ دنیا میں عزت پاتی ہے۔ حکومت کو چاہیے کہ ہر بچے کے لیے مفت تعلیم کا بندوبست کرے۔",
  "Education is the backbone of the progress of any nation. Education teaches man to distinguish between good and bad. A nation whose people are educated earns respect in the world. The government should arrange free education for every child."),
 ("سچ بولنا ایک عظیم خوبی ہے۔ سچا آدمی ہر جگہ عزت پاتا ہے اور لوگ اس پر اعتماد کرتے ہیں۔ جھوٹ وقتی فائدہ تو دے سکتا ہے مگر آخرکار انسان کو رسوا کر دیتا ہے۔ ہمارے پیارے نبی ﷺ کو ان کی سچائی کی وجہ سے صادق اور امین کہا جاتا تھا۔",
  "Speaking the truth is a great virtue. A truthful man is respected everywhere and people trust him. A lie may give a temporary benefit, but in the end it disgraces a person. Our Holy Prophet (ﷺ) was called Sadiq and Amin because of his truthfulness."),
 ("آلودگی ہمارے دور کا ایک سنگین مسئلہ ہے۔ کارخانوں کا دھواں، گاڑیوں کا شور اور گندا پانی ہماری صحت کو تباہ کر رہے ہیں۔ بڑے شہروں میں سموگ نے سانس لینا مشکل بنا دیا ہے۔ ہمیں آلودگی پر قابو پانے کے لیے مل کر کوشش کرنی چاہیے۔",
  "Pollution is a serious problem of our age. The smoke of factories, the noise of vehicles and dirty water are ruining our health. In big cities smog has made breathing difficult. We should make joint efforts to control pollution."),
 ("والدین اللہ تعالیٰ کی بہت بڑی نعمت ہیں۔ وہ اپنی اولاد کی خاطر ہر دکھ برداشت کرتے ہیں۔ ہمارا فرض ہے کہ ہم ان کی عزت کریں، ان کا کہنا مانیں اور بڑھاپے میں ان کی خدمت کریں۔ والدین کی خدمت دنیا اور آخرت میں کامیابی کا ذریعہ ہے۔",
  "Parents are a great blessing of Allah. They bear every hardship for the sake of their children. It is our duty to respect them, obey them and serve them in their old age. Serving parents is a means of success in this world and the Hereafter."),
]
PARA_T = ["Artificial Intelligence", "My Favourite Teacher", "The Importance of Sports", "A Rainy Day", "Social Media and Students",
          "Load Shedding", "The Value of Books", "Cleanliness", "Traffic Problems in Big Cities", "Kindness to Animals"]

W = "Answers will vary; check introduction, body, conclusion, content and language."
SHORT = ([S("essay", t, W) for t in ESSAY_T]
         + [S("idiom_e", i, f"Meaning: {m}. Sentence: {e}") for i, m, e in IDIOMS]
         + [S("phrasal", p, f"Meaning: {m}. Sentence: {e}") for p, m, e in PHRASAL]
         + [S("urdu_para", u, e) for u, e in URDU_PARA]
         + [S("paragraph", t, "Answers will vary; 150-200 words, one clear topic sentence, supporting details and a conclusion.") for t in PARA_T])
MCQ = []
