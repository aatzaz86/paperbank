# Class 12 Pakistan Studies (Punjab, PECTAA "Mutalia-e-Pakistan 12", 2026 Urdu medium book; 2027 exam).
# The book is Urdu only (image PDF, read from page images). Questions are in English in our own words; the Urdu wording
# (book wording for exercise questions) is in UR below and is written to src/data/urdu/punjab-12-pakstudies.json by
# scripts/build_urdu_ps12.py. Page = printed page number (PDF page - 2). The book has no section numbers; sec = our topics.
# ALP 1258: chapter 3 (Constitutional and Administrative System) and chapter 6 (Resources and Economic Development) are deleted.
# The ALP list calls the deleted chapters "3 administrative system" and "4 resources and economic development", and its
# pairing scheme and model paper use "chapter 6" for the foreign-affairs material, which is the book's chapter 4
# (Pakistan and International Affairs). We use the book's numbering: live chapters 1, 2, 4, 5.
# Pairing scheme: short and long questions are set from the book's exercise questions (a few chapter-4 shorts from the text,
# as in the model paper); MCQs from the whole chapter. Long questions are whole 8-mark questions (stored as part "a").

UR = {}
def u(en, ur):
    if ur: UR[en] = ur
    return en

def M(ch, sec, page, diff, q, o, a, why, qu=None, ou=None):
    if ou:
        for e, x in zip(o, ou): u(e, x)
    return dict(ch=ch, sec=sec, page=page, diff=diff, q=u(q, qu), o=o, a=a, why=why)
def S(ch, sec, page, diff, q, ans, qu=None): return dict(ch=ch, sec=sec, page=page, diff=diff, q=u(q, qu), ans=ans)
def L(ch, sec, page, diff, q, ans, qu=None): return dict(ch=ch, sec=sec, page=page, diff=diff, q=u(q, qu), ans=ans, kind="descriptive")

MCQ = [
 # ---- Chapter 1: Islam and Pakistan (exercise MCQs first)
 M(1, "1.6", 7, "easy", "The Prime Minister who presented the Objectives Resolution in 1949 was:", ["Khawaja Nazim-ud-Din", "Muhammad Ali Bogra", "Ch. Muhammad Ali", "Liaquat Ali Khan"], 3, "Liaquat Ali Khan moved it on 12 March 1949.",
   "قراردادِ مقاصد 1949ء پیش کرنے والے وزیرِاعظم کا نام ہے:", ["خواجہ ناظم الدین", "محمد علی بوگرہ", "چودھری محمد علی", "لیاقت علی خان"]),
 M(1, "1.2", 2, "easy", "In the subcontinent, separate electorates were first demanded by:", ["Allama Muhammad Iqbal", "Sir Syed Ahmad Khan", "Ch. Rehmat Ali", "Quaid-e-Azam"], 1, "Sir Syed asked for separate representation of Muslims.",
   "برصغیر پاک و ہند میں جداگانہ انتخابات کا مطالبہ سب سے پہلے کیا:", ["علامہ محمد اقبال نے", "سرسید احمد خان نے", "چودھری رحمت علی نے", "قائداعظم نے"]),
 M(1, "1.2", 3, "easy", "The Lahore Resolution was passed in:", ["1930", "1935", "1940", "1945"], 2, "23 March 1940.",
   "قراردادِ لاہور پیش ہوئی:", ["1930ء میں", "1935ء میں", "1940ء میں", "1945ء میں"]),
 M(1, "1.4", 5, "medium", "The literal meaning of 'Adl' (justice) is:", ["a peaceful and prosperous society", "collective welfare", "building of character", "putting a thing in its right place"], 3, "Book's meaning of 'adl.",
   "عدل کے لفظی معنی ہیں:", ["پرامن اور خوشحال معاشرہ", "اجتماعی بہتری", "کردار کی تعمیر و تشکیل", "کسی صحیح چیز کو صحیح جگہ پر رکھنا"]),
 M(1, "1.2", 3, "easy", "Allama Iqbal delivered his famous presidential address of 1930 at:", ["Delhi", "Lahore", "Karachi", "Allahabad"], 3, "Allahabad, December 1930.",
   "علامہ اقبال رحمۃ اللہ علیہ نے 1930ء میں اپنا مشہور صدارتی خطبہ دیا:", ["دہلی میں", "لاہور میں", "کراچی میں", "الہ آباد میں"]),
 M(1, "1.6", 8, "medium", "Quaid-e-Azam, addressing the people at Dhaka, urged the nation to avoid provincial prejudices in:", ["July 1946", "February 1947", "September 1947", "March 1948"], 3, "Dhaka speech, March 1948.",
   "قائداعظم رحمۃ اللہ علیہ نے ڈھاکہ میں خطاب کرتے ہوئے قوم کو صوبائی تعصبات سے گریز کرنے کی تلقین کی:", ["جولائی 1946ء میں", "فروری 1947ء میں", "ستمبر 1947ء میں", "مارچ 1948ء میں"]),
 M(1, "1.7", 9, "medium", "\"No Arab has superiority over a non-Arab... the criterion of excellence is only piety.\" The Holy Prophet ﷺ said this:", ["right after prophethood", "at the time of Hijrat to Madina", "at the Last Sermon (Hajjat-ul-Wida)", "at the Treaty of Hudaibiya"], 2, "Khutba Hajjat-ul-Wida.",
   "\"اے لوگو! بے شک تمہارا رب بھی ایک ہے... فضیلت کا معیار صرف تقویٰ ہے۔\" رسول اللہ ﷺ نے یہ ارشاد فرمایا:", ["نبوت کے فوراً بعد", "ہجرتِ مدینہ کے موقع پر", "حجۃ الوداع کے موقع پر", "صلح حدیبیہ کے موقع پر"]),
 M(1, "1.3", 4, "medium", "\"Indeed, the religion with Allah is Islam\" is stated in Surah:", ["Al-Baqarah", "Aal-e-Imran", "An-Nisa", "Al-Maidah"], 1, "Aal-e-Imran, verse 19.",
   "\"اللہ تعالیٰ کے نزدیک پسندیدہ دین اسلام ہے\" جس سورۃ میں فرمایا:", ["البقرۃ", "آلِ عمران", "النساء", "المائدہ"]),
 M(1, "1.7", 10, "medium", "\"For you is your religion and for me is mine\" is from Surah:", ["Al-Kafirun", "Al-Ikhlas", "Al-Baqarah", "Al-Hujurat"], 0, "Al-Kafirun, verse 6.",
   "\"تمہارے لیے تمہارا دین ہے اور میرے لیے میرا دین\" کس سورۃ میں ہے:", ["الکافرون", "الاخلاص", "البقرۃ", "الحجرات"]),
 M(1, "1.2", 2, "easy", "The basis of the Two-Nation Theory is that Muslims and Hindus are:", ["one nation with two languages", "two separate nations with different religion and culture", "two provinces", "two political parties"], 1, "Separate nations.",
   "دو قومی نظریے کی بنیاد یہ ہے کہ مسلمان اور ہندو:", ["دو زبانوں والی ایک قوم ہیں", "مختلف مذہب و ثقافت رکھنے والی دو الگ قومیں ہیں", "دو صوبے ہیں", "دو سیاسی جماعتیں ہیں"]),

 # ---- Chapter 2: Constitutional and Political Development in Pakistan (exercise MCQs first)
 M(2, "2.1", 13, "medium", "The constitution of 1956 remained in force in the country for:", ["two years", "two and a half years", "three years", "four years"], 1, "March 1956 to October 1958.",
   "1956ء کا آئین ملک میں نافذ رہا:", ["دو سال تک", "اڑھائی سال تک", "تین سال تک", "چار سال تک"]),
 M(2, "2.3", 18, "medium", "After the creation of Bangladesh, General Yahya Khan handed over power to:", ["Feroz Khan Noon", "Nurul Amin", "Fazal Elahi Chaudhry", "Zulfiqar Ali Bhutto"], 3, "20 December 1971.",
   "بنگلہ دیش کے قیام کے بعد جنرل محمد یحییٰ خان نے اقتدار سپرد کیا:", ["فیروز خان نون کو", "نورالامین کو", "فضل الٰہی چودھری کو", "ذوالفقار علی بھٹو کو"]),
 M(2, "2.2", 19, "medium", "In August 1990, the government of Benazir Bhutto was dismissed by:", ["Ghulam Ishaq Khan", "Farooq Ahmad Leghari", "Balakh Sher Mazari", "Wasim Sajjad"], 0, "President Ghulam Ishaq Khan.",
   "اگست 1990ء میں محترمہ بے نظیر کی حکومت کو برطرف کیا:", ["غلام اسحاق خان نے", "فاروق احمد لغاری نے", "بلخ شیر مزاری نے", "وسیم سجاد نے"]),
 M(2, "2.2", 17, "easy", "The first general elections in the country were held in:", ["1964", "1968", "1970", "1972"], 2, "December 1970.",
   "ملک میں پہلے عام انتخابات ہوئے:", ["1964ء میں", "1968ء میں", "1970ء میں", "1972ء میں"]),
 M(2, "2.5", 23, "medium", "The Holy Prophet ﷺ delivered the Last Sermon (Khutba Hajjat-ul-Wida) in:", ["9 AH", "10 AH", "11 AH", "12 AH"], 1, "10 AH.",
   "حضور نبی کریم ﷺ نے خطبہ حجۃ الوداع دیا:", ["9 ہجری میں", "10 ہجری میں", "11 ہجری میں", "12 ہجری میں"]),
 M(2, "2.6", 24, "medium", "The king of Britain signed the Magna Carta in:", ["1015", "1115", "1215", "1315"], 2, "1215 AD.",
   "برطانیہ میں میگنا کارٹا دستاویز پر بادشاہ نے دستخط کیے:", ["1015ء میں", "1115ء میں", "1215ء میں", "1315ء میں"]),
 M(2, "2.5", 23, "easy", "The right of citizens to own and keep property falls under:", ["social rights", "economic rights", "religious rights", "cultural rights"], 1, "Economic rights.",
   "شہریوں کو جائیداد بنانے اور نجی جائیداد رکھنے کا حق جس زمرے میں آتا ہے:", ["معاشرتی", "معاشی", "مذہبی", "ثقافتی"]),
 M(2, "2.6", 25, "easy", "The anniversary of the UN Universal Declaration of Human Rights is celebrated every year on:", ["1 December", "5 December", "8 December", "10 December"], 3, "Human Rights Day.",
   "ہر سال جس تاریخ کو اقوامِ متحدہ کے انسانی حقوق کے عالمی منشور کی سالگرہ منائی جاتی ہے:", ["یکم دسمبر", "5 دسمبر", "8 دسمبر", "10 دسمبر"]),
 M(2, "2.6", 25, "easy", "The United Nations adopted the Universal Declaration of Human Rights in:", ["1946", "1947", "1948", "1949"], 2, "10 December 1948.",
   "اقوامِ متحدہ نے انسانی حقوق کا عالمی منشور منظور کیا:", ["1946ء میں", "1947ء میں", "1948ء میں", "1949ء میں"]),
 M(2, "2.8", 31, "medium", "The Government of Pakistan and the United Nations signed the framework for sustainable development in:", ["2016", "2018", "2020", "2022"], 1, "One UN Programme 2018–2022.",
   "حکومتِ پاکستان اور اقوامِ متحدہ نے پائیدار ترقی کے فریم ورک پر دستخط کیے:", ["2016ء میں", "2018ء میں", "2020ء میں", "2022ء میں"]),
 M(2, "2.4", 21, "medium", "The constitution of 1973 was enforced on:", ["23 March 1973", "14 August 1973", "25 December 1973", "1 January 1974"], 1, "14 August 1973.",
   "1973ء کا آئین نافذ ہوا:", ["23 مارچ 1973ء کو", "14 اگست 1973ء کو", "25 دسمبر 1973ء کو", "یکم جنوری 1974ء کو"]),

 # ---- Chapter 4: Pakistan and International Affairs (exercise MCQs first)
 M(4, "4.4", 56, "easy", "The first meeting of the Organization of Islamic Conference (1969) was held in:", ["Riyadh", "Tehran", "Jeddah", "Rabat"], 3, "Rabat, Morocco.",
   "اسلامی کانفرنس کی تنظیم کا پہلا اجلاس 1969ء میں منعقد ہوا:", ["ریاض میں", "تہران میں", "جدہ میں", "رباط میں"]),
 M(4, "4.2", 52, "easy", "Diplomatic relations between Pakistan and China were established in:", ["1948", "1949", "1950", "1951"], 3, "21 May 1951.",
   "پاکستان اور چین کے درمیان سفارتی تعلقات قائم ہوئے:", ["1948ء میں", "1949ء میں", "1950ء میں", "1951ء میں"]),
 M(4, "4.3", 54, "easy", "In 1991 the state that broke up was:", ["the former Soviet Union", "Ukraine", "Sudan", "Vietnam"], 0, "USSR dissolved in December 1991.",
   "1991ء میں شکست و ریخت ہوئی:", ["سابق سوویت یونین کی", "یوکرائن کی", "سوڈان کی", "ویتنام کی"]),
 M(4, "4.2", 51, "medium", "The UN Security Council passed its resolution on Kashmir (plebiscite) in:", ["1947", "1949", "1951", "1953"], 1, "UNCIP resolution of 5 January 1949.",
   "اقوامِ متحدہ کی سلامتی کونسل نے کشمیر پر قرارداد منظور کی:", ["1947ء میں", "1949ء میں", "1951ء میں", "1953ء میں"]),
 M(4, "4.2", 51, "easy", "India ended the special status of Jammu and Kashmir in:", ["1965", "1971", "1999", "2019"], 3, "5 August 2019.",
   "بھارت نے جموں و کشمیر کی خصوصی حیثیت ختم کی:", ["1965ء میں", "1971ء میں", "1999ء میں", "2019ء میں"]),
 M(4, "4.5", 53, "medium", "SAARC was founded in 1985 at:", ["Islamabad", "Dhaka", "New Delhi", "Kathmandu"], 1, "Dhaka, 1985.",
   "سارک کی بنیاد 1985ء میں رکھی گئی:", ["اسلام آباد میں", "ڈھاکہ میں", "نئی دہلی میں", "کٹھمنڈو میں"]),
 M(4, "4.5", 53, "medium", "The number of member countries of SAARC is:", ["six", "seven", "eight", "nine"], 2, "Pakistan, India, Bangladesh, Sri Lanka, Nepal, Maldives, Bhutan, Afghanistan.",
   "سارک کے رکن ممالک کی تعداد ہے:", ["چھ", "سات", "آٹھ", "نو"]),
 M(4, "4.2", 52, "medium", "The China-Pakistan Economic Corridor (CPEC) is an important project of China's:", ["Silk Road Fund only", "One Belt One Road initiative", "Look East policy", "Marshall Plan"], 1, "Belt and Road Initiative of President Xi Jinping.",
   "پاک چین اقتصادی راہداری (CPEC) چین کے کس منصوبے کا اہم حصہ ہے:", ["صرف سلک روڈ فنڈ", "ون بیلٹ ون روڈ", "لُک ایسٹ پالیسی", "مارشل پلان"]),
 M(4, "4.2", 52, "medium", "The highway that links Pakistan and China is:", ["GT Road", "Karakoram Highway", "Indus Highway", "Makran Coastal Highway"], 1, "Also called the Silk Road / Shahrah-e-Resham.",
   "پاکستان اور چین کو ملانے والی شاہراہ ہے:", ["جی ٹی روڈ", "شاہراہِ قراقرم", "انڈس ہائی وے", "مکران کوسٹل ہائی وے"]),
 M(4, "4.5", 58, "medium", "The headquarters of the International Monetary Fund (IMF) is in:", ["the USA", "Britain", "Russia", "China"], 0, "Washington, D.C.",
   "بین الاقوامی مالیاتی فنڈ (IMF) کا مرکزی دفتر ہے:", ["امریکہ میں", "برطانیہ میں", "روس میں", "چین میں"]),
 M(4, "4.4", 57, "medium", "The second Islamic Summit Conference was held in Lahore in:", ["1972", "1973", "1974", "1977"], 2, "February 1974.",
   "دوسری اسلامی سربراہی کانفرنس لاہور میں منعقد ہوئی:", ["1972ء میں", "1973ء میں", "1974ء میں", "1977ء میں"]),
 M(4, "4.1", 49, "easy", "The policy a country adopts for its relations with other countries is called:", ["economic policy", "foreign policy", "education policy", "defence production"], 1, "Definition of foreign policy.",
   "کسی ملک کی دوسرے ممالک کے ساتھ تعلقات کے لیے اختیار کی گئی پالیسی کہلاتی ہے:", ["معاشی پالیسی", "خارجہ پالیسی", "تعلیمی پالیسی", "دفاعی پیداوار"]),

 # ---- Chapter 5: Education, Sports and Tourism in Pakistan (exercise MCQs first)
 M(5, "5.1", 62, "medium", "The literal meaning of the English word 'education' is:", ["to nurture (bring up)", "to learn", "to test", "to go forward"], 0, "From Latin educare.",
   "انگریزی لفظ ایجوکیشن کے معنی ہیں:", ["نشوونما کرنا", "سیکھنا", "پرکھنا", "آگے بڑھنا"]),
 M(5, "5.2", 63, "medium", "The number of levels (stages) of education in Pakistan is:", ["two", "three", "four", "five"], 2, "Elementary, secondary, higher secondary, higher education.",
   "پاکستان میں تعلیم کے مدارج ہیں:", ["دو", "تین", "چار", "پانچ"]),
 M(5, "5.3", 65, "medium", "The basis of a country's industrial development is:", ["business education", "engineering education", "commerce education", "religious education"], 1, "Engineering education.",
   "ملک کی صنعتی ترقی کے لیے بنیادی حیثیت رکھتی ہے:", ["بزنس کی تعلیم", "انجینئرنگ کی تعلیم", "کامرس کی تعلیم", "مذہبی تعلیم"]),
 M(5, "5.2", 63, "easy", "The duration of elementary education is:", ["six years", "seven years", "eight years", "nine years"], 2, "Grades 1 to 8.",
   "ایلیمنٹری تعلیم کا دورانیہ ہے:", ["چھ سال", "سات سال", "آٹھ سال", "نو سال"]),
 M(5, "5.3", 66, "easy", "The teaching method of Allama Iqbal Open University is:", ["non-formal", "distance", "complex", "none of these"], 1, "Distance learning.",
   "علامہ اقبال اوپن یونیورسٹی کا طریقہ تدریس ہے:", ["غیر رسمی", "فاصلاتی", "پیچیدہ", "ان میں کوئی نہیں"]),
 M(5, "5.5", 70, "easy", "Pakistan won the Hockey World Cup for the first time in:", ["1971", "1972", "1973", "1974"], 0, "Barcelona, 1971.",
   "پاکستان نے پہلی مرتبہ ہاکی کا ورلڈ کپ جیتا:", ["1971ء میں", "1972ء میں", "1973ء میں", "1974ء میں"]),
 M(5, "5.5", 70, "easy", "Pakistan won its first Cricket World Cup against:", ["Australia", "New Zealand", "West Indies", "England"], 3, "Final in Melbourne, 1992.",
   "پاکستان نے اپنا پہلا عالمی کرکٹ کپ جس ملک کے خلاف جیتا، اس کا نام ہے:", ["آسٹریلیا", "نیوزی لینڈ", "ویسٹ انڈیز", "انگلینڈ"]),
 M(5, "5.5", 71, "medium", "In 1962 the Government of Pakistan awarded the Tamgha-e-Imtiaz to:", ["Imam Bakhsh Pehlwan", "Jhara Pehlwan", "Bholu Pehlwan", "Gama Pehlwan"], 2, "Bholu Pehlwan.",
   "1962ء میں حکومتِ پاکستان کی جانب سے تمغائے امتیاز سے نوازا گیا:", ["امام بخش پہلوان کو", "جھارا پہلوان کو", "بھولو پہلوان کو", "گاما پہلوان کو"]),
 M(5, "5.5", 70, "easy", "The body responsible for cricket at international level is:", ["ICC", "PCB", "IPC", "PHF"], 0, "International Cricket Council.",
   "بین الاقوامی سطح پر کرکٹ کا ذمہ دار ادارہ ہے:", ["آئی سی سی", "پی سی بی", "آئی پی سی", "پی ایچ ایف"]),
 M(5, "5.6", 72, "medium", "The Pakistan Tourism Development Corporation was established to promote tourism in:", ["1970", "1972", "1974", "1976"], 0, "PTDC, 1970.",
   "پاکستان میں سیاحت کے فروغ کے لیے پاکستان ٹورازم ڈویلپمنٹ کارپوریشن کا قیام عمل میں لایا گیا:", ["1970ء میں", "1972ء میں", "1974ء میں", "1976ء میں"]),
]

SHORT = [
 # ---- Chapter 1 (exercise)
 S(1, "1.1", 1, "easy", "Define ideology.", "A set of beliefs, ideas and aims that a nation adopts to organize its individual and collective life; for Pakistan it is Islam.", "نظریہ کی تعریف بیان کریں۔"),
 S(1, "1.2", 2, "easy", "What is meant by the Two-Nation Theory?", "Muslims and Hindus of the subcontinent were two separate nations with different religion, culture, history and way of life, so Muslims needed a separate homeland.", "دو قومی نظریہ سے کیا مراد ہے؟"),
 S(1, "1.2", 3, "medium", "What did Allama Iqbal say in his Allahabad address of 1930?", "He said Muslims are a separate nation and proposed a separate Muslim state formed by joining Punjab, NWFP, Sindh and Balochistan in the north-west of India.", "علامہ محمد اقبال رحمۃ اللہ علیہ نے 1930ء میں خطبہ الٰہ آباد میں کیا فرمایا؟"),
 S(1, "1.6", 8, "medium", "What did Quaid-e-Azam say at the 1943 Karachi session of the Muslim League?", "He said that the bond of unity of Muslims is Islam, the Holy Quran and Islamic teachings, and that Pakistan would be run according to Islamic principles.", "قائداعظم محمد علی جناح رحمۃ اللہ علیہ نے 1943ء کے اجلاس منعقدہ کراچی میں کیا فرمایا؟"),
 S(1, "1.5", 6, "medium", "What is modernity (jiddat)?", "Adopting new ideas, knowledge and technology to meet the needs of the time while staying within the basic principles of Islam (ijtihad).", "جدیدیت کسے کہتے ہیں؟"),
 S(1, "1.4", 5, "medium", "What is meant by fair distribution of wealth?", "Wealth should not be concentrated in a few hands; through Zakat, Ushr, inheritance laws and a ban on interest and hoarding, it should reach all sections of society.", "دولت کی منصفانہ تقسیم سے کیا مراد ہے؟"),
 S(1, "1.7", 9, "easy", "Write the concept of tolerance.", "Respecting others' beliefs, opinions and ways of life even when they differ, and treating them with patience and kindness.", "رواداری کا مفہوم تحریر کریں۔"),
 S(1, "1.7", 10, "easy", "What is meant by peaceful co-existence?", "Living with other people and nations in peace, harmony and love, irrespective of religion or race, without conflict.", "بقائے باہمی کا کیا مطلب ہے؟"),
 S(1, "1.4", 5, "easy", "What is meant by an Islamic welfare state?", "A state run according to the Quran and Sunnah that provides justice, security and the basic needs of life to all citizens, Muslim and non-Muslim.", "اسلامی فلاحی ریاست سے کیا مراد ہے؟"),
 # ---- Chapter 2 (exercise)
 S(2, "2.4", 20, "easy", "What is meant by the sovereignty of Allah?", "Supreme authority over the universe belongs to Allah alone; the state exercises power as a sacred trust within the limits prescribed by Him.", "اللہ تعالیٰ کی 'حاکمیت' سے کیا مراد ہے؟"),
 S(2, "2.1", 15, "medium", "Give the reason for the abrogation of the 1962 constitution.", "Mass agitation against Ayub Khan's rule; he resigned in March 1969 and handed power to General Yahya Khan, who imposed martial law and abrogated the constitution.", "1962ء کے آئین کی منسوخی کی وجہ بتائیں۔"),
 S(2, "2.4", 22, "medium", "State the functions of the Council of Islamic Ideology.", "To recommend ways to make laws conform to Islam, to advise the parliament and provincial assemblies on whether a law is Islamic, and to help Muslims live according to Islamic teachings.", "اسلامی نظریاتی کونسل کے فرائض بیان کریں۔"),
 S(2, "2.5", 23, "easy", "Write the definition of rights.", "Rights are those conditions of social life recognized by society and the state that a person needs to develop his personality and live a good life.", "حقوق کی تعریف لکھیں۔"),
 S(2, "2.6", 25, "easy", "When and by whom was the Universal Declaration of Human Rights adopted?", "By the General Assembly of the United Nations on 10 December 1948.", "انسانی حقوق کے عالمی منشور کو کب اور کس نے منظور کیا؟"),
 S(2, "2.8", 31, "medium", "What does the UN Agenda 2030 for sustainable development require regarding children?", "Ending child poverty, hunger and child labour, ensuring health and quality education for all children, and protecting them from violence and exploitation.", "بچوں سے متعلق پائیدار ترقی کے اہداف میں اقوامِ متحدہ کا ایجنڈا 2030ء کیا تقاضا کرتا ہے؟"),
 S(2, "2.7", 29, "medium", "Write two measures taken at government level in Pakistan to end child labour and the employment of under-age persons.", "Laws banning employment of children under the prescribed age (Employment of Children Act, Punjab Restriction on Employment of Children Act) and free compulsory education under Article 25-A; labour inspections and child protection bureaus.", "پاکستان میں چائلڈ لیبر اور کم عمر کے افراد کے روزگار کے خاتمے کے لیے حکومتی سطح پر کیے گئے دو اقدامات تحریر کریں۔"),
 S(2, "2.4", 21, "easy", "Write any two Islamic provisions of the 1973 constitution.", "Islam is the state religion; no law shall be made against the Quran and Sunnah (also: President and Prime Minister must be Muslims; Council of Islamic Ideology).", "1973ء کے آئین کی کوئی سی دو اسلامی دفعات تحریر کریں۔"),
 S(2, "2.6", 25, "medium", "Write any two points of the UN Universal Declaration of Human Rights 1948.", "All human beings are born free and equal in dignity and rights; everyone has the right to life, liberty and security of person (also freedom of thought, expression, education).", "اقوامِ متحدہ کے انسانی حقوق کے عالمی منشور 1948ء کے کوئی سے دو نکات تحریر کریں۔"),
 S(2, "2.8", 31, "medium", "Write the importance of self-sufficiency in food in three lines.", "It ensures food security for the growing population, saves foreign exchange spent on imports, and makes the country independent and stable against crises.", "خوراک میں خود کفالت اہمیت تین سطروں میں تحریر کریں۔"),
 # ---- Chapter 4 (exercise + text)
 S(4, "4.3", 55, "medium", "Briefly describe Russia's cooperation in Pakistan's industrial and technical sectors.", "Russia helped set up the Pakistan Steel Mills at Karachi and cooperated in energy, oil and gas exploration and technical training.", "پاکستان کی صنعتی اور فنی شعبہ جات میں روس کی معاونت کو مختصراً بیان کریں۔"),
 S(4, "4.2", 52, "medium", "What is the China-Pakistan Economic Corridor project?", "A network of roads, railways, energy projects and industrial zones linking Gwadar port to Kashgar in China, part of China's One Belt One Road; it aims to improve Pakistan's infrastructure and trade.", "پاکستان اور عوامی جمہوریہ چین کے اقتصادی راہداری منصوبہ کیا ہے؟"),
 S(4, "4.5", 58, "medium", "What was the purpose of establishing the International Monetary Fund (IMF)?", "To promote international monetary cooperation and exchange stability, help balanced growth of trade, and give loans to member countries facing balance-of-payments problems.", "بین الاقوامی مالیاتی فنڈ یا انٹرنیشنل مونیٹری فنڈ (IMF) کو بنانے کا کیا مقصد تھا؟"),
 S(4, "4.3", 55, "medium", "In which fields is the European Union cooperating with Pakistan?", "Trade (GSP Plus status), development aid in education and health, democracy and governance, and disaster relief.", "یورپی یونین کن شعبوں میں پاکستان سے تعاون کر رہا ہے؟"),
 S(4, "4.1", 49, "easy", "Write the definition of foreign policy.", "The set of principles and decisions a state adopts to conduct its relations with other countries and protect its national interests.", "خارجہ پالیسی کی تعریف تحریر کریں۔"),
 S(4, "4.4", 52, "easy", "Write the names of the Muslim states of Central Asia.", "Uzbekistan, Turkmenistan, Tajikistan, Kazakhstan and Kyrgyzstan (with Azerbaijan).", "وسط ایشیا کی مسلم ریاستوں کے نام تحریر کریں۔"),
 S(4, "4.4", 53, "medium", "Why is the Central Asian region important for Pakistan's economy?", "It is rich in energy and minerals Pakistan needs, and the landlocked states can use Pakistan's ports (Gwadar, Karachi) for trade, increasing transit trade.", "وسطی ایشیا کا خطہ پاکستان کی معیشت کے لیے کیوں اہم ہے؟"),
 S(4, "4.5", 53, "medium", "Write two objectives of SAARC.", "To promote welfare and quality of life of the people of South Asia, and to increase cooperation in economic, social, cultural, technical and scientific fields.", "سارک کے دو مقاصد تحریر کریں۔"),
 S(4, "4.4", 56, "medium", "Write two objectives of the Organization of Islamic Cooperation (OIC).", "To strengthen Islamic solidarity and cooperation among Muslim states, and to protect holy places and support Muslims' struggle for their rights (e.g. Palestine, Kashmir).", "اسلامی تعاون کی تنظیم کے دو مقاصد تحریر کریں۔"),
 # ---- Chapter 5 (exercise)
 S(5, "5.5", 70, "easy", "Write the names of any two distinguished squash players of Pakistan.", "Jahangir Khan and Jansher Khan (also Hashim Khan, Qamar Zaman).", "پاکستان کے سکواش کے کوئی سے دو مایہ ناز کھلاڑیوں کے نام تحریر کریں۔"),
 S(5, "5.3", 64, "medium", "What is the difference between professional and general education?", "General education gives broad knowledge of arts and sciences; professional education trains for a specific profession such as medicine, engineering, law or teaching.", "پیشہ ورانہ اور عام تعلیم میں کیا فرق ہے؟"),
 S(5, "5.3", 66, "medium", "What is meant by information technology?", "The use of computers, the internet and telecommunication to store, process and transmit information.", "انفارمیشن ٹیکنالوجی سے کیا مراد ہے؟"),
 S(5, "5.3", 65, "medium", "What is the education of special persons?", "Education given in special institutions, with special methods and aids, to children with disabilities (visual, hearing, physical or mental) so they can become useful citizens.", "خصوصی افراد کی تعلیم کیا ہوتی ہے؟"),
 S(5, "5.3", 66, "medium", "Introduce the distance education system.", "Education given without regular attendance through books, radio, TV, internet and tutors, e.g. Allama Iqbal Open University and the Virtual University.", "فاصلاتی نظامِ تعلیم کا تعارف پیش کریں۔"),
 S(5, "5.5", 69, "medium", "State the mental benefits of sports.", "They refresh the mind, reduce stress, improve concentration and decision-making, and build confidence and discipline.", "کھیل سے حاصل ہونے والے ذہنی فوائد بیان کریں۔"),
 S(5, "5.5", 71, "easy", "Write the names of four distinguished wrestlers of Pakistan.", "Gama Pehlwan, Bholu Pehlwan, Imam Bakhsh Pehlwan and Jhara Pehlwan.", "پاکستان میں کشتی کے چار مایہ ناز کھلاڑیوں کے نام لکھیں۔"),
 S(5, "5.6", 73, "medium", "Give two suggestions for the promotion of tourism in Pakistan.", "Improve roads, hotels and security in tourist areas, and advertise Pakistan's tourist places internationally (easy visa, online information).", "پاکستان میں سیاحت کے فروغ کے لیے دو تجاویز پیش کریں۔"),
 S(5, "5.5", 70, "easy", "How many Hockey World Cups has Pakistan won? Write the years.", "Four: 1971, 1978, 1982 and 1994.", "پاکستان نے ہاکی کے کتنے ورلڈ کپ جیتے ہیں؟ سال بھی لکھیں۔"),
 S(5, "5.7", 74, "easy", "Write the concept of national cohesion.", "Unity and harmony among all people of a country, irrespective of language, region or sect, with loyalty to the nation.", "قومی یکجہتی کا مفہوم تحریر کریں۔"),
]

LONG = [
 # ---- Chapter 1 (exercise long questions)
 L(1, "1.1", 1, "medium", "Islam is the ideological basis of Pakistan. Discuss.", "Pakistan was demanded so that Muslims could live according to Islam; the Two-Nation Theory rested on religion; Lahore Resolution 1940; statements of Quaid-e-Azam (Pakistan came into being the day the first Hindu became Muslim; Islam our guide) and Iqbal; Objectives Resolution 1949 and Islamic provisions of constitutions; Islam unites people of all regions.", "اسلام، پاکستان کی نظریاتی اساس ہے، بحث کریں۔"),
 L(1, "1.3", 3, "medium", "Describe the basic principles of Islam.", "Tauheed (oneness of Allah), Risalat (finality of prophethood), Akhirat; equality and brotherhood; justice ('adl); consultation (shura); tolerance; protection of rights of minorities and women; fair distribution of wealth; rule of law.", "اسلام کے بنیادی اصول بیان کریں۔"),
 L(1, "1.4", 5, "medium", "Write the definition of an Islamic welfare state and describe its duties.", "A state run according to the Quran and Sunnah which ensures the welfare of all citizens. Duties: enforcement of Islamic laws, justice for all, protection of life, property and honour, provision of basic needs (food, clothing, shelter, education, health), fair distribution of wealth (Zakat, Ushr), protection of minorities, defence of the country, promotion of good and prevention of evil.", "اسلامی فلاحی ریاست کی تعریف اور اس کے فرائض بیان کریں۔"),
 L(1, "1.7", 9, "medium", "Explain how Islam promotes peace and tolerance.", "Islam means peace; Quran: no compulsion in religion, 'for you your religion'; Holy Prophet's treatment of non-Muslims (Charter of Madina, conquest of Makkah general amnesty); Khulafa-e-Rashideen's treaties protecting churches and property of non-Muslims; equality in the Last Sermon; ban on transgression; peaceful co-existence.", "اسلام امن اور رواداری کو فروغ دیتا ہے، وضاحت کریں۔"),
 L(1, "1.6", 7, "medium", "Describe Pakistan as a modern Islamic state with reference to Quaid-e-Azam and Allama Iqbal.", "Iqbal: ijtihad and modern interpretation of Islam; separate Muslim state for Islamic culture; spiritual democracy. Quaid: Pakistan a laboratory of Islamic principles; democracy, equality, social justice from Islam; rights of minorities (11 August 1947); Islamic economic system (State Bank 1948); unity, faith, discipline.", "پاکستان بحیثیت ایک جدید اسلامی ریاست قائداعظم رحمۃ اللہ علیہ اور علامہ محمد اقبال رحمۃ اللہ علیہ کے حوالے سے بیان کریں۔"),
 # ---- Chapter 2 (exercise long questions)
 L(2, "2.2", 17, "medium", "Explain the role of political parties in developing democracy in Pakistan.", "They organize public opinion, present manifestos, contest elections, form governments and act as opposition, educate voters, struggle for restoration of democracy (e.g. movements against martial law), and bring constitutional amendments by consensus (18th Amendment). Weaknesses: personality politics, lack of internal democracy.", "پاکستان میں جمہوریت کو ترقی دینے میں سیاسی جماعتوں کا کردار واضح کریں۔"),
 L(2, "2.3", 18, "medium", "Describe the causes and effects of the separation of East Pakistan.", "Causes: geographical distance, economic disparity, language controversy, political deprivation, role of Hindu teachers, Awami League's Six Points, 1970 election crisis and delay in transfer of power, Indian intervention. Effects: loss of half the country and population, 1971 war and POWs, economic loss, need for a new constitution (1973).", "مشرقی پاکستان کی علیحدگی کے اسباب و اثرات بیان کریں۔"),
 L(2, "2.4", 21, "medium", "Explain the Islamic provisions of the 1973 constitution.", "Islam state religion; sovereignty belongs to Allah; Objectives Resolution part of the constitution; President and PM Muslims; definition of Muslim; no law repugnant to Quran and Sunnah; Council of Islamic Ideology and Federal Shariat Court; Islamic teaching and Arabic; Zakat, Auqaf, mosques; elimination of riba; promotion of Islamic unity; observance of Islamic moral standards.", "1973ء کے آئین کی اسلامی دفعات کی وضاحت کریں۔"),
 L(2, "2.5", 22, "medium", "Describe the rights that Islam has given to citizens.", "Right to life and protection of honour and property; equality and justice; freedom of religion and opinion; right to earn and own property; right to education; rights of women, children, orphans, elderly, neighbours and minorities; privacy; social security from Bait-ul-Mal (Khutba Hajjat-ul-Wida).", "اسلام نے شہریوں کو کون کون سے حقوق دیے ہیں، بیان کریں۔"),
 L(2, "2.6", 24, "medium", "Explain the Universal Declaration of Human Rights 1948 of the UN General Assembly.", "Adopted 10 December 1948 with 30 articles: all are born free and equal; right to life, liberty, security; no slavery or torture; equality before law and fair trial; freedom of movement, thought, religion, expression and assembly; right to nationality, marriage, property, work, social security, education, rest and cultural life; duties to community.", "اقوامِ متحدہ کی جنرل اسمبلی کے انسانی حقوق کے منشور 1948ء کی وضاحت کریں۔"),
 L(2, "2.7", 27, "medium", "Compare the rights given under the constitution of Pakistan with the human rights of the United Nations.", "Both guarantee life, liberty, equality before law, fair trial, freedom of movement, assembly, association, speech, religion, property and education (Articles 8–28 of the 1973 constitution / UDHR). Differences: Pakistan's rights operate within Islamic injunctions and reasonable restrictions of law, public order and morality; UDHR is a universal declaration, not binding law.", "پاکستان کے آئین کے تحت دیے گئے حقوق اور اقوامِ متحدہ کے انسانی حقوق کا موازنہ کریں۔"),
 L(2, "2.7", 29, "medium", "Review the present condition of women, child labour and employment of under-age persons in Pakistan.", "Women: constitutional equality, reserved seats, laws against harassment and violence, progress in education and jobs, but problems of literacy and traditions. Child labour: millions of children work in brick kilns, workshops and homes due to poverty; laws ban it and Article 25-A gives free education; weak enforcement; need poverty reduction, awareness and strict implementation.", "پاکستان میں خواتین، چائلڈ لیبر اور کم عمر کے افراد کے لیے روزگار کے موجودہ حالات کا جائزہ لیں۔"),
 # ---- Chapter 4 (exercise long questions)
 L(4, "4.1", 49, "medium", "Analyse the basic principles of Pakistan's foreign policy.", "Protection of sovereignty and territorial integrity; good relations with all countries, especially neighbours; special relations with the Muslim world; support for the right of self-determination (Kashmir, Palestine); non-interference in others' affairs; peaceful settlement of disputes; support for the UN and world peace; economic development and trade; non-alignment and balanced relations with major powers.", "پاکستان کی خارجہ پالیسی کے بنیادی اصولوں کا تجزیہ کریں۔"),
 L(4, "4.3", 54, "medium", "Review Pakistan's relations with the USA.", "USA recognized Pakistan in 1947; SEATO and CENTO alliances (1954–55); economic and military aid; tensions in 1965 and 1971; cooperation during the Afghan war (1979–89); sanctions after nuclear tests (1998); partnership in the war on terror after 2001; present relations based on trade, education and security cooperation.", "پاکستان کے امریکہ کے ساتھ تعلقات کا جائزہ لیں۔"),
 L(4, "4.4", 56, "medium", "Describe Pakistan's relations with the countries of the Middle East.", "Religious, cultural and historical bonds; close ties with Saudi Arabia, UAE, Kuwait, Qatar, Iran, Turkey; Pakistani workers and remittances; oil and financial help; defence cooperation; support for Palestine; OIC role.", "پاکستان کے مشرقِ وسطیٰ کے ممالک کے ساتھ تعلقات بیان کریں۔"),
 L(4, "4.4", 56, "medium", "Explain the role of Pakistan in the Organization of Islamic Cooperation.", "Founding member (Rabat 1969); hosted the second Islamic Summit at Lahore in 1974 and extraordinary sessions; raised Kashmir and Palestine issues; supported Afghan and Bosnian Muslims; promoted economic and scientific cooperation; peace efforts among Muslim states.", "پاکستان کا اسلامی تعاون کی تنظیم میں کردار واضح کریں۔"),
 L(4, "4.2", 52, "medium", "What role has China played in the construction and development of Pakistan? Describe.", "Diplomatic relations since 1951; support in wars and at the UN; Karakoram Highway; heavy industries (Heavy Mechanical Complex, Taxila; aeronautical complex); defence cooperation (JF-17); nuclear power plants; CPEC with roads, energy, Gwadar port and economic zones; trade and education.", "چین نے پاکستان کی تعمیر و ترقی میں کیا کردار ادا کیا ہے؟ بیان کریں۔"),
 L(4, "4.2", 51, "medium", "Analyse the Kashmir issue.", "Partition plan: Muslim-majority areas to Pakistan; the Hindu Maharaja's disputed accession to India (1947); war of 1947–48; UN resolutions (1948–49) for plebiscite never implemented; wars of 1965; Simla Agreement 1972; freedom struggle and Indian atrocities; abolition of Article 370 in 2019; Pakistan supports Kashmiris' right of self-determination under UN resolutions.", "مسئلہ کشمیر کا تجزیہ کریں۔"),
 L(4, "4.5", 53, "medium", "Describe Pakistan's relations with the SAARC countries.", "SAARC founded at Dhaka in 1985 with eight members; Pakistan supports regional cooperation in trade, culture and technology; good relations with Sri Lanka, Nepal, Maldives, Bangladesh, Bhutan; brotherly ties and transit trade with Afghanistan; India's hostility and Kashmir issue have kept SAARC ineffective.", "پاکستان کے سارک ممالک کے ساتھ تعلقات بیان کریں۔"),
 # ---- Chapter 5 (exercise long questions)
 L(5, "5.1", 62, "medium", "Describe the educational aims of Pakistan.", "Protect the ideology of Pakistan and make it part of life; base curriculum on Quran, Sunnah and Islamic principles; improve curriculum and textbooks; train teachers; use computers in teaching; raise literacy and enrolment; prepare students for professional and technical education; encourage education of poor and deserving students; promote research and higher education to international standards; equal opportunities for all; improve examination systems.", "پاکستان کے تعلیمی مقاصد بیان کریں۔"),
 L(5, "5.2", 63, "medium", "Explain the levels of education.", "Early childhood care and education (ECCE), primary and elementary education (grades 1–8); secondary education (grades 9–10: arts, science, computer); higher secondary education (grades 11–12, intermediate groups leading to professional fields); higher education in colleges and universities (graduation, master's, M.Phil, Ph.D.).", "تعلیم کے مدارج کی وضاحت کریں۔"),
 L(5, "5.4", 67, "medium", "Give the educational problems of Pakistan and suggestions to solve them.", "Problems: low literacy and enrolment, dropout, poverty, shortage of schools and trained teachers, outdated curriculum, multiple education systems, low budget, gender gap, poor examination system. Suggestions: more budget, free compulsory education (Article 25-A), teacher training, modern curriculum, technical education, IT, scholarships, uniform system.", "پاکستان کے تعلیمی مسائل اور ان کے حل کے لیے تجاویز دیں۔"),
 L(5, "5.5", 69, "medium", "Explain the importance of sports.", "Physical health and fitness; mental freshness and reduced stress; discipline, teamwork and sportsmanship; character building; national unity and pride; international recognition; healthy use of leisure and protection from bad habits; career opportunities.", "کھیلوں کی اہمیت واضح کریں۔"),
 L(5, "5.5", 70, "medium", "Review Pakistan's performance in hockey and cricket.", "Hockey: four World Cups (1971, 1978, 1982, 1994), Olympic gold medals (1960, 1968, 1984), Asian Games and Champions Trophy titles; famous players like Hassan Sardar, Islahuddin, Samiullah. Cricket: Test status 1952; World Cup 1992 under Imran Khan; T20 World Cup 2009; Champions Trophy 2017; stars such as Hanif Muhammad, Javed Miandad, Wasim Akram, Babar Azam.", "ہاکی اور کرکٹ میں پاکستان کی کارکردگی کا جائزہ پیش کریں۔"),
 L(5, "5.6", 72, "medium", "Describe the problems facing the tourism industry in Pakistan and suggestions to solve them.", "Problems: poor roads and transport, lack of hotels and facilities, security concerns, weak advertisement, visa difficulties, pollution and lack of trained staff. Suggestions: improve infrastructure and security, easy visas, international marketing, private investment, training guides, protection of heritage and environment, role of PTDC.", "پاکستان میں سیر و سیاحت کی صنعت کو درپیش مسائل اور ان کے حل کے لیے تجاویز بیان کریں۔"),
 L(5, "5.7", 74, "medium", "Explain the role of the state, society and government in establishing a welfare state.", "State: constitution guaranteeing rights, rule of law, justice. Government: provide education, health, jobs, social security, fair distribution of resources, eliminate corruption. Society: tolerance, cooperation, charity, honesty, payment of taxes, national cohesion; together they ensure the welfare of all citizens.", "ایک فلاحی ریاست کے قیام میں ریاست، معاشرے اور حکومت کے کردار کی وضاحت کریں۔"),
]
LONG_A = LONG
LONG_B = []
