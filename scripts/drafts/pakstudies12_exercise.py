# -*- coding: utf-8 -*-
"""Class 12 Pakistan Studies (Punjab) - the book's END-OF-CHAPTER EXERCISE (owner, Jan 2027: every Punjab 9-12 book's exercise).

Book: PECTAA "Mutalia-e-Pakistan 12" (2026, Urdu medium), the same book as scripts/drafts/pakstudies12.py, read from the
100-page image PDF ("12th Class Pak Study New Book PDF (PECTAA)", taleem360 viewer); printed page = PDF page - 2.
Each chapter ends with "Mashqi Sawalat": Q1 MCQs (i, ii, ...), Q2 short answers (i, ii, ...), Q3 detailed answers (i, ii, ...).
Labels: "MCQ 3.2" (= MCQ ii of chapter 3), "Short 3.2", "Long 3.2". Long questions are whole 8-mark questions (part "a").

Chapters 1, 2, 4 and 5: the site's bank already holds exactly these exercise questions, in book order (checked item by item
against the book, Jan 2 2027), so they are only tagged with X(...): export_bank.py marks the bank question as the exercise
item, no copy is added. The bank's four text short questions (ch 1 "Islamic welfare state", ch 4 "Central Asia for Pakistan's
economy", "SAARC objectives", "OIC objectives") and the extra text MCQs are not exercise items and stay untagged.
Chapters 3 (Constitutional and Administrative System, pp. 34-48) and 6 (Resources and Economic Development of Pakistan,
pp. 77-95) are deleted whole by ALP 1258, so they were not on the site; their exercises are added here, every item rem
("Not in ALP 2027" on the Exercise card; never in papers, tests or "Add for me"). Questions in English in our own words,
the book's Urdu wording in UR (merged into src/data/urdu/punjab-12-pakstudies.json by scripts/build_urdu_ps12.py).
The book prints no key: answers written from the chapter text (facts checked on the book's pages, cited in "why").
Book misprint: chapter 6 prints its fourth long question as "(vi)"; it is Long 6.4 here. MCQ 3.5 asks the number of judges of
the AJK Supreme Court; the book says "a Chief Justice and three judges", so the answer is 4."""
import json

UR = {}
def u(en, ur):
    if ur: UR[en] = ur
    return en

_TOP = json.load(open("src/data/topics-punjab-12-pakstudies.json", encoding="utf-8"))["chapters"]
_REMSEC = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l if t["removed"]}
_SECS = {(int(c), t["sec"]) for c, l in _TOP.items() for t in l}
_SEEN = set()

def _label(kind, ch, no):
    exn = f"{kind} {ch}.{no}"
    assert exn not in _SEEN, exn
    _SEEN.add(exn)
    return exn

def _base(kind, ch, no, page, sec, q, qu, diff):
    assert (ch, sec) in _SECS, (ch, sec)
    return dict(ch=ch, sec=sec, page=page, diff=diff, ex=True, exn=_label(kind, ch, no), rem=(ch, sec) in _REMSEC, board=[], q=u(q, qu))

def M(ch, no, page, sec, q, o, a, why, qu, ou, diff="easy"):
    assert len(o) == 4 and len(ou) == 4 and 0 <= a < 4, (ch, no)
    for e, x in zip(o, ou): u(e, x)
    d = _base("MCQ", ch, no, page, sec, q, qu, diff)
    d.update(o=o, a=a, why=why)
    return d

def S(ch, no, page, sec, q, ans, qu, diff="easy"):
    d = _base("Short", ch, no, page, sec, q, qu, diff)
    d.update(ans=ans)
    return d

def L(ch, no, page, sec, q, ans, qu, diff="medium"):
    d = _base("Long", ch, no, page, sec, q, qu, diff)
    d.update(ans=ans, kind="descriptive")
    return d

def X(kind, ch, no, sec, bank_q):
    """Already in the bank (text copied exactly from pakstudies12.py): tag it, add no copy."""
    return dict(dup=bank_q, exn=_label(kind, ch, no), rem=(ch, sec) in _REMSEC)

ITEMS = [
 # ---- Chapters 1, 2, 4, 5: exercise questions already in the bank (book order)
 X("MCQ", 1, 1, "1.6", 'The Prime Minister who presented the Objectives Resolution in 1949 was:'),
 X("MCQ", 1, 2, "1.2", 'In the subcontinent, separate electorates were first demanded by:'),
 X("MCQ", 1, 3, "1.2", 'The Lahore Resolution was passed in:'),
 X("MCQ", 1, 4, "1.4", "The literal meaning of 'Adl' (justice) is:"),
 X("MCQ", 1, 5, "1.2", 'Allama Iqbal delivered his famous presidential address of 1930 at:'),
 X("MCQ", 1, 6, "1.6", 'Quaid-e-Azam, addressing the people at Dhaka, urged the nation to avoid provincial prejudices in:'),
 X("MCQ", 1, 7, "1.7", '"No Arab has superiority over a non-Arab... the criterion of excellence is only piety." The Holy Prophet ﷺ said this:'),
 X("MCQ", 1, 8, "1.3", '"Indeed, the religion with Allah is Islam" is stated in Surah:'),
 X("MCQ", 2, 1, "2.1", 'The constitution of 1956 remained in force in the country for:'),
 X("MCQ", 2, 2, "2.3", 'After the creation of Bangladesh, General Yahya Khan handed over power to:'),
 X("MCQ", 2, 3, "2.2", 'In August 1990, the government of Benazir Bhutto was dismissed by:'),
 X("MCQ", 2, 4, "2.2", 'The first general elections in the country were held in:'),
 X("MCQ", 2, 5, "2.5", 'The Holy Prophet ﷺ delivered the Last Sermon (Khutba Hajjat-ul-Wida) in:'),
 X("MCQ", 2, 6, "2.6", 'The king of Britain signed the Magna Carta in:'),
 X("MCQ", 2, 7, "2.5", 'The right of citizens to own and keep property falls under:'),
 X("MCQ", 2, 8, "2.6", 'The anniversary of the UN Universal Declaration of Human Rights is celebrated every year on:'),
 X("MCQ", 2, 9, "2.6", 'The United Nations adopted the Universal Declaration of Human Rights in:'),
 X("MCQ", 2, 10, "2.8", 'The Government of Pakistan and the United Nations signed the framework for sustainable development in:'),
 X("MCQ", 4, 1, "4.4", 'The first meeting of the Organization of Islamic Conference (1969) was held in:'),
 X("MCQ", 4, 2, "4.2", 'Diplomatic relations between Pakistan and China were established in:'),
 X("MCQ", 4, 3, "4.3", 'In 1991 the state that broke up was:'),
 X("MCQ", 4, 4, "4.2", 'The UN Security Council passed its resolution on Kashmir (plebiscite) in:'),
 X("MCQ", 4, 5, "4.2", 'India ended the special status of Jammu and Kashmir in:'),
 X("MCQ", 5, 1, "5.1", "The literal meaning of the English word 'education' is:"),
 X("MCQ", 5, 2, "5.2", 'The number of levels (stages) of education in Pakistan is:'),
 X("MCQ", 5, 3, "5.3", "The basis of a country's industrial development is:"),
 X("MCQ", 5, 4, "5.2", 'The duration of elementary education is:'),
 X("MCQ", 5, 5, "5.3", 'The teaching method of Allama Iqbal Open University is:'),
 X("MCQ", 5, 6, "5.5", 'Pakistan won the Hockey World Cup for the first time in:'),
 X("MCQ", 5, 7, "5.5", 'Pakistan won its first Cricket World Cup against:'),
 X("MCQ", 5, 8, "5.5", 'In 1962 the Government of Pakistan awarded the Tamgha-e-Imtiaz to:'),
 X("MCQ", 5, 9, "5.5", 'The body responsible for cricket at international level is:'),
 X("MCQ", 5, 10, "5.6", 'The Pakistan Tourism Development Corporation was established to promote tourism in:'),
 X("Short", 1, 1, "1.1", 'Define ideology.'),
 X("Short", 1, 2, "1.2", 'What is meant by the Two-Nation Theory?'),
 X("Short", 1, 3, "1.2", 'What did Allama Iqbal say in his Allahabad address of 1930?'),
 X("Short", 1, 4, "1.6", 'What did Quaid-e-Azam say at the 1943 Karachi session of the Muslim League?'),
 X("Short", 1, 5, "1.5", 'What is modernity (jiddat)?'),
 X("Short", 1, 6, "1.4", 'What is meant by fair distribution of wealth?'),
 X("Short", 1, 7, "1.7", 'Write the concept of tolerance.'),
 X("Short", 1, 8, "1.7", 'What is meant by peaceful co-existence?'),
 X("Short", 2, 1, "2.4", 'What is meant by the sovereignty of Allah?'),
 X("Short", 2, 2, "2.1", 'Give the reason for the abrogation of the 1962 constitution.'),
 X("Short", 2, 3, "2.4", 'State the functions of the Council of Islamic Ideology.'),
 X("Short", 2, 4, "2.5", 'Write the definition of rights.'),
 X("Short", 2, 5, "2.6", 'When and by whom was the Universal Declaration of Human Rights adopted?'),
 X("Short", 2, 6, "2.8", 'What does the UN Agenda 2030 for sustainable development require regarding children?'),
 X("Short", 2, 7, "2.7", 'Write two measures taken at government level in Pakistan to end child labour and the employment of under-age persons.'),
 X("Short", 2, 8, "2.4", 'Write any two Islamic provisions of the 1973 constitution.'),
 X("Short", 2, 9, "2.6", 'Write any two points of the UN Universal Declaration of Human Rights 1948.'),
 X("Short", 2, 10, "2.8", 'Write the importance of self-sufficiency in food in three lines.'),
 X("Short", 4, 1, "4.3", "Briefly describe Russia's cooperation in Pakistan's industrial and technical sectors."),
 X("Short", 4, 2, "4.2", 'What is the China-Pakistan Economic Corridor project?'),
 X("Short", 4, 3, "4.5", 'What was the purpose of establishing the International Monetary Fund (IMF)?'),
 X("Short", 4, 4, "4.3", 'In which fields is the European Union cooperating with Pakistan?'),
 X("Short", 4, 5, "4.1", 'Write the definition of foreign policy.'),
 X("Short", 4, 6, "4.4", 'Write the names of the Muslim states of Central Asia.'),
 X("Short", 5, 1, "5.5", 'Write the names of any two distinguished squash players of Pakistan.'),
 X("Short", 5, 2, "5.3", 'What is the difference between professional and general education?'),
 X("Short", 5, 3, "5.3", 'What is meant by information technology?'),
 X("Short", 5, 4, "5.3", 'What is the education of special persons?'),
 X("Short", 5, 5, "5.3", 'Introduce the distance education system.'),
 X("Short", 5, 6, "5.5", 'State the mental benefits of sports.'),
 X("Short", 5, 7, "5.5", 'Write the names of four distinguished wrestlers of Pakistan.'),
 X("Short", 5, 8, "5.6", 'Give two suggestions for the promotion of tourism in Pakistan.'),
 X("Short", 5, 9, "5.5", 'How many Hockey World Cups has Pakistan won? Write the years.'),
 X("Short", 5, 10, "5.7", 'Write the concept of national cohesion.'),
 X("Long", 1, 1, "1.1", 'Islam is the ideological basis of Pakistan. Discuss.'),
 X("Long", 1, 2, "1.3", 'Describe the basic principles of Islam.'),
 X("Long", 1, 3, "1.4", 'Write the definition of an Islamic welfare state and describe its duties.'),
 X("Long", 1, 4, "1.7", 'Explain how Islam promotes peace and tolerance.'),
 X("Long", 1, 5, "1.6", 'Describe Pakistan as a modern Islamic state with reference to Quaid-e-Azam and Allama Iqbal.'),
 X("Long", 2, 1, "2.2", 'Explain the role of political parties in developing democracy in Pakistan.'),
 X("Long", 2, 2, "2.3", 'Describe the causes and effects of the separation of East Pakistan.'),
 X("Long", 2, 3, "2.4", 'Explain the Islamic provisions of the 1973 constitution.'),
 X("Long", 2, 4, "2.5", 'Describe the rights that Islam has given to citizens.'),
 X("Long", 2, 5, "2.6", 'Explain the Universal Declaration of Human Rights 1948 of the UN General Assembly.'),
 X("Long", 2, 6, "2.7", 'Compare the rights given under the constitution of Pakistan with the human rights of the United Nations.'),
 X("Long", 2, 7, "2.7", 'Review the present condition of women, child labour and employment of under-age persons in Pakistan.'),
 X("Long", 4, 1, "4.1", "Analyse the basic principles of Pakistan's foreign policy."),
 X("Long", 4, 2, "4.3", "Review Pakistan's relations with the USA."),
 X("Long", 4, 3, "4.4", "Describe Pakistan's relations with the countries of the Middle East."),
 X("Long", 4, 4, "4.4", 'Explain the role of Pakistan in the Organization of Islamic Cooperation.'),
 X("Long", 4, 5, "4.2", 'What role has China played in the construction and development of Pakistan? Describe.'),
 X("Long", 4, 6, "4.2", 'Analyse the Kashmir issue.'),
 X("Long", 4, 7, "4.5", "Describe Pakistan's relations with the SAARC countries."),
 X("Long", 5, 1, "5.1", 'Describe the educational aims of Pakistan.'),
 X("Long", 5, 2, "5.2", 'Explain the levels of education.'),
 X("Long", 5, 3, "5.4", 'Give the educational problems of Pakistan and suggestions to solve them.'),
 X("Long", 5, 4, "5.5", 'Explain the importance of sports.'),
 X("Long", 5, 5, "5.5", "Review Pakistan's performance in hockey and cricket."),
 X("Long", 5, 6, "5.6", 'Describe the problems facing the tourism industry in Pakistan and suggestions to solve them.'),
 X("Long", 5, 7, "5.7", 'Explain the role of the state, society and government in establishing a welfare state.'),

 # ---- Chapter 3: Constitutional and Administrative System (deleted by ALP 2026-27; exercise pp. 47-48)
 M(3, 1, 47, "3.1", "The head of the provincial government, nominated by the Federation, is the:", ["Governor", "President", "Lord Mayor", "Mayor"], 0,
   "The Governor is the constitutional head of a province; provinces act in his name (book p. 39).",
   "صوبائی حکومت کا سربراہ جسے وفاق نامزد کرتا ہے:", ["گورنر", "صدر", "لارڈ میئر", "میئر"]),
 M(3, 2, 47, "3.1", "The body that makes laws for carrying out provincial functions is the:", ["National Assembly", "Senate", "Provincial Assembly", "local governments"], 2,
   "The provincial assembly legislates on provincial subjects.",
   "صوبائی فرائض کی انجام دہی کے لیے جو ادارہ قانون سازی کرتا ہے:", ["قومی اسمبلی", "سینیٹ", "صوبائی اسمبلی", "مقامی حکومتیں"]),
 M(3, 3, 47, "3.1", "The number of members of the Kashmir Council is:", ["12", "14", "16", "18"], 1,
   "14: 8 from Azad Jammu and Kashmir and 6 from the Government of Pakistan (book p. 40).",
   "کشمیر کونسل کے ارکان کی تعداد ہے:", ["12", "14", "16", "18"]),
 M(3, 4, 47, "3.1", "The number of members of the Gilgit-Baltistan Council is:", ["12", "14", "16", "18"], 0,
   "12: 6 nominated by the Prime Minister of Pakistan and 6 elected by the Gilgit-Baltistan Assembly (book p. 41).",
   "گلگت بلتستان کونسل کے ارکان کی تعداد ہے:", ["12", "14", "16", "18"]),
 M(3, 5, 48, "3.1", "The number of judges in the Supreme Court of Azad Jammu and Kashmir is:", ["3", "4", "5", "6"], 1,
   "A Chief Justice and three judges, four in all (book p. 41).",
   "آزاد جموں و کشمیر کی سپریم کورٹ میں ججوں کی تعداد ہے:", ["3", "4", "5", "6"], diff="medium"),
 M(3, 6, 48, "3.1", "The system of local governments in Pakistan was changed in:", ["2001", "2003", "2005", "2007"], 2,
   "June 2005: powers of local governments were given back to the provinces (book p. 44).",
   "پاکستان میں مقامی حکومتوں کے نظام میں تبدیلی لائی گئی:", ["2001ء میں", "2003ء میں", "2005ء میں", "2007ء میں"], diff="medium"),
 M(3, 7, 48, "3.1", "The number of tiers of the local government system in rural areas is:", ["one", "two", "three", "four"], 1,
   "Under the 2013 Acts rural areas have two tiers (Khyber Pakhtunkhwa three) (book p. 44).",
   "مقامی حکومتوں کے دیہی علاقوں کے نظام کے درجے ہیں:", ["ایک", "دو", "تین", "چار"], diff="medium"),
 M(3, 8, 48, "3.1", "The head of a Metropolitan Corporation is the:", ["Chairman", "Chairperson", "Lord Mayor", "Mayor"], 2,
   "The Lord Mayor is the executive head of the Metropolitan Corporation (book p. 45).",
   "میٹروپولیٹن کارپوریشن کا سربراہ ہوتا ہے:", ["چیئرمین", "چیئرپرسن", "لارڈ میئر", "میئر"]),
 S(3, 1, 48, "3.1", "What is the number of members of the Legislative Assembly of Azad Jammu and Kashmir?",
   "53 members: 45 elected directly by the people of Azad Jammu and Kashmir, and reserved seats for 1 religious scholar, 1 technocrat, 1 overseas Kashmiri and 5 women.",
   "آزاد جموں و کشمیر کی قانون ساز اسمبلی کے ممبران کی تعداد کتنی ہے؟"),
 S(3, 2, 48, "3.1", "How is the Gilgit-Baltistan Council formed?",
   "It has 12 members: 6 nominated by the Prime Minister of Pakistan and 6 elected by the Gilgit-Baltistan Legislative Assembly. The Prime Minister of Pakistan is its chairman.",
   "گلگت بلتستان کونسل کی تشکیل کیسے ہوتی ہے؟"),
 S(3, 3, 48, "3.1", "Write any two functions of the provincial government.",
   "It makes laws on provincial subjects such as education, health and agriculture, and it keeps law and order through the police (also: public services like schools and hospitals, the provincial budget, supervising local governments).",
   "صوبائی حکومت کے کوئی سے دو فرائض تحریر کریں۔"),
 S(3, 4, 48, "3.1", "When were local governments established in Pakistan?",
   "Under a presidential order in August 2001, local governments were set up and given political, administrative and financial powers. Under Article 140-A, all provinces then passed local government Acts in 2013.",
   "پاکستان میں مقامی حکومتیں کب قائم کی گئیں؟"),
 S(3, 5, 48, "3.1", "Name the different tiers of local governments.",
   "Rural areas: union council (village or neighbourhood council) and district council (tehsil council in Khyber Pakhtunkhwa). Urban areas: municipal or town committee, municipal corporation and metropolitan corporation.",
   "مقامی حکومتوں کے مختلف درجات بتائیں۔"),
 S(3, 6, 48, "3.1", "What functions does the Chief Officer perform?",
   "The Chief Officer is a senior government officer who works as secretary of the district council, supervises all departments of the district and oversees its development projects.",
   "چیف آفیسر کیا فرائض سرانجام دیتا ہے؟"),
 L(3, 1, 48, "3.1", "Describe the functions of the Federation and the provinces under the constitution of 1973.",
   "Federation: acts in the name of the President; its work is done by the Prime Minister and the cabinet; Parliament (Majlis-e-Shoora) makes its laws; keeps the union together and protects the interests of all units; advises the units on policy and gives them information; manages the national economy and levies taxes; regulates internal and foreign trade; keeps internal peace and protects the country's freedom; sets up the judicial system and gives justice to all units; keeps armed forces for defence and declares war when needed. Provinces: act in the name of the Governor, powers used by the Chief Minister and cabinet; (1) legislation on education, health, agriculture, criminal procedure, provided it does not clash with federal law; (2) public services: infrastructure, schools, colleges, hospitals; (3) law and order through the police and provincial laws; (4) preparing and passing the provincial budget; (5) setting up, helping and supervising local governments.",
   "1973ء کے آئین کے تحت وفاق اور صوبوں کے فرائض بیان کریں۔"),
 L(3, 2, 48, "3.1", "Describe the administrative structure and functions of Gilgit-Baltistan.",
   "In 2009 the Government of Pakistan gave the Northern Areas the name Gilgit-Baltistan and limited self-rule, with an elected assembly and a council. Gilgit-Baltistan Council: 12 members, 6 nominated by the Prime Minister of Pakistan and 6 elected by the assembly; chaired by the Prime Minister of Pakistan; an administrative body. Governor: constitutional head, appointed by the Government of Pakistan and holds office at its pleasure. Chief Minister: executive head, elected by a majority of the Legislative Assembly; leader of the house and head of the cabinet. Legislative Assembly: one house of 33 members (24 directly elected, 6 women, 3 technocrats); elects the Chief Minister, Speaker and Deputy Speaker and makes laws on the region's affairs. Judiciary: Chief Court (powers under the 2009 order, equal to a high court; hears appeals of all citizens) and Supreme Appellate Court (a Chief Judge and two judges appointed by the Prime Minister of Pakistan for three years; equal to the Supreme Court; hears appeals against the Chief Court).",
   "گلگت بلتستان کا انتظامی ڈھانچہ اور فرائض بیان کریں۔"),
 L(3, 3, 48, "3.1", "Explain the mutual relations between provincial and local governments.",
   "Article 140-A of the 1973 constitution makes every province set up local governments and devolve political, administrative and financial powers and duties to them. In August 2001 local governments were set up under a presidential order and given powers so that basic services reach citizens at their doorstep; the offices of commissioner, deputy commissioner and district magistrate were ended and their powers given to the nazim and naib nazim, so district administration came under local rather than provincial control. Provinces could still suspend local governments and take back powers; local governments needed provincial permission to levy or raise taxes, and provinces appointed key officers. Nazims linked to political parties shared funds unfairly; provincial officers were not bound to obey local governments. In June 2005 the system was changed and powers went back to the provinces; the Chief Minister got the right to reject the district government's proposals and remove the district nazim. Provinces did not share enough resources, so local projects stopped, and some departments (police, agriculture) were never handed over, causing a tug of war and strained relations. Under the 2013 Acts provinces again set up local governments and supervise them.",
   "صوبائی و مقامی حکومتوں کے باہمی تعلقات واضح کریں۔"),
 L(3, 4, 48, "3.1", "Describe the functions of the district or tehsil council in Pakistan.",
   "Composition: chairmen of all union (village/neighbourhood) councils of the district are members, plus reserved seats (at least 15 women, 3 peasants, 5 non-Muslims, 1 youth, 1 technocrat); they elect a chairman and vice chairman; a Chief Officer works as secretary. Functions: (i) approving by-laws and taxes and passing the annual budget; (ii) promoting welfare work and social reform among citizens; (iii) providing land for industry, agriculture and trade markets; (iv) building bridges and roads, removing encroachments and arranging street lights; (v) holding cattle markets, public fairs and sports; (vi) helping people in storms, floods, earthquakes and other disasters; (vii) helping orphans, widows, the poor and the disabled; (viii) helping union councils supply drinking and irrigation water in rural areas.",
   "پاکستان میں ضلعی یا تحصیل کونسل کے فرائض بیان کریں۔"),
 L(3, 5, 48, "3.1", "Explain the functions of the Metropolitan Corporation in Pakistan.",
   "Composition: chairmen of all town committees of the metropolitan area plus reserved seats (25 women, 5 workers, 2 youth, 10 non-Muslims); a Lord Mayor (head) and Deputy Mayor are elected; a senior Chief Officer supervises departments and development. Functions: (i) approving municipal laws and by-laws and enforcing them; (ii) planning housing colonies, markets, roads and public places, removing encroachments, keeping the environment clean, making parks and arranging transport; (iii) managing traffic, building bridges, flyovers and underpasses and beautifying the city; (iv) building and maintaining drinking water reservoirs and sewerage; (v) setting up libraries, museums and art centres; (vi) making and passing the budget and approving and collecting taxes and fees; (vii) arranging sports, cultural fairs and cattle markets; (viii) issuing licences and permits; (ix) helping widows, orphans, the disabled and victims of disasters.",
   "پاکستان میں میٹروپولیٹن کارپوریشن کے فرائض واضح کریں۔"),

 # ---- Chapter 6: Resources and Economic Development of Pakistan (deleted by ALP 2026-27; exercise pp. 94-95)
 M(6, 1, 94, "6.1", "Which of these is part of the China-Pakistan Economic Corridor project?", ["Karachi Port", "Muhammad Bin Qasim Port", "Gwadar Port", "Pasni Port"], 2,
   "CPEC links Gwadar to Kashgar; Gwadar is its main trade centre (book p. 93).",
   "چین پاکستان اقتصادی راہداری منصوبے کا حصہ ہے:", ["کراچی پورٹ", "محمد بن قاسم پورٹ", "گوادر پورٹ", "پسنی پورٹ"]),
 M(6, 2, 94, "6.1", "The suitable area in Pakistan for building dams for hydroelectricity is:", ["the northern and north-western mountains", "the plains", "the desert areas", "the coastal areas"], 0,
   "The northern and north-western mountains give the natural setting for dams (book p. 83).",
   "پاکستان میں پن بجلی کے لیے ڈیم بنانے کی مناسب جگہ ہے:", ["شمالی اور شمال مغربی پہاڑی علاقہ", "میدانی علاقہ", "صحرائی علاقہ", "ساحلی علاقہ"]),
 M(6, 3, 94, "6.1", "Mangla Dam has been built on the:", ["River Jhelum", "River Sutlej", "River Indus", "River Ravi"], 0,
   "Mangla Dam is on the River Jhelum (book p. 83).",
   "منگلا ڈیم تعمیر کیا گیا ہے:", ["دریائے جہلم پر", "دریائے ستلج پر", "دریائے سندھ پر", "دریائے راوی پر"]),
 M(6, 4, 94, "6.1", "The Oil and Gas Development Corporation of Pakistan was established in:", ["1961", "1975", "1977", "1982"], 0,
   "OGDC was set up in 1961 to search for oil and gas (book p. 79).",
   "پاکستان آئل اینڈ گیس ڈویلپمنٹ کارپوریشن کا قیام عمل میں آیا:", ["1961ء میں", "1975ء میں", "1977ء میں", "1982ء میں"], diff="medium"),
 M(6, 5, 94, "6.1", "Warsak Dam has been built on the:", ["River Indus", "River Sutlej", "River Kabul", "River Ravi"], 2,
   "Warsak Dam is on the River Kabul (book p. 83).",
   "وارسک ڈیم تعمیر کیا گیا ہے:", ["دریائے سندھ پر", "دریائے ستلج پر", "دریائے کابل پر", "دریائے راوی پر"]),
 M(6, 6, 94, "6.1", "The use of machines began in Britain in the:", ["16th century", "17th century", "18th century", "19th century"], 2,
   "At the end of the 18th century (book p. 88).",
   "برطانیہ میں مشینوں کا استعمال شروع ہوا:", ["16ویں صدی میں", "17ویں صدی میں", "18ویں صدی میں", "19ویں صدی میں"], diff="medium"),
 M(6, 7, 94, "6.1", "The joint solar energy project of China and Pakistan is in the Punjab city of:", ["Bahawalpur", "Multan", "Khanewal", "Rawalpindi"], 0,
   "The China-Pakistan solar project is at Bahawalpur (book p. 84).",
   "چین اور پاکستان کا مشترکہ شمسی توانائی کا منصوبہ صوبہ پنجاب کے جس شہر میں ہے:", ["بہاول پور میں", "ملتان میں", "خانیوال میں", "راول پنڈی میں"]),
 M(6, 8, 94, "6.1", "Pakistan's first nuclear power plant was set up at:", ["Karachi", "Lahore", "Mianwali", "Peshawar"], 0,
   "Karachi Nuclear Power Plant (book p. 83); the second is at Chashma, Mianwali.",
   "پاکستان میں پہلا نیوکلیئر پاور پلانٹ لگایا گیا:", ["کراچی میں", "لاہور میں", "میانوالی میں", "پشاور میں"]),
 S(6, 1, 94, "6.1", "Define minerals.",
   "Minerals are valuable natural substances taken out of the earth by mining, such as coal, marble, iron and gypsum. They are metallic (iron, copper, chromite) or non-metallic (rock salt, limestone, coal, marble, gypsum).",
   "معدنیات کی تعریف بیان کریں۔"),
 S(6, 2, 94, "6.1", "What is meant by renewable resources of energy?",
   "Energy from natural sources that are renewed after use and keep being available, such as water, sunlight and wind; e.g. hydroelectricity, solar, wind and biogas energy.",
   "قابلِ تجدید توانائی کے وسائل سے کیا مراد ہے؟"),
 S(6, 3, 94, "6.1", "In which sectors is gypsum being used in Pakistan?",
   "In agriculture, to improve the soil so that crops grow better, and in industry for cement, plaster of Paris, sulphuric acid and ammonium sulphate.",
   "پاکستان میں جپسم کا استعمال کن شعبوں میں کیا جا رہا ہے؟"),
 S(6, 4, 94, "6.1", "Define unemployment.",
   "According to the International Labour Organization, unemployment is the condition in which a person wants to work but cannot find a job.",
   "بے روزگاری کی تعریف کریں۔"),
 S(6, 5, 94, "6.1", "Why is international trade important?",
   "It drives economic growth and reduces poverty, lets countries exchange goods, services and technology, lowers prices for consumers, creates jobs, earns foreign exchange through exports and strengthens relations between countries.",
   "بین الاقوامی تجارت کیوں اہم ہے؟"),
 S(6, 6, 94, "6.1", "What is meant by small industry?",
   "Small industrial units with little capital and few workers, such as making small electrical tools, sports goods and leather goods. They promote local crafts, give local jobs and earn export income.",
   "چھوٹی صنعت سے کیا مراد ہے؟"),
 S(6, 7, 94, "6.1", "Why is solar energy important?",
   "Solar energy is the cheapest and environment-friendly source, it is plentiful in Pakistan, it can run machines, motors and air-conditioners, and it will be the biggest source in future because other sources are costly and hard to reach.",
   "شمسی توانائی کیوں اہم ہے؟"),
 S(6, 8, 94, "6.1", "What is meant by special economic zones?",
   "Special areas for industry where investors get tax exemptions, duty-free imports and other investment-friendly policies, with roads, electricity, gas and water provided; several are being built under CPEC.",
   "خصوصی اقتصادی زونز سے کیا مراد ہے؟"),
 L(6, 1, 95, "6.1", "Describe the importance of minerals in the national industry and economy.",
   "Minerals are a key source of jobs and economic growth, and mining is an industry in itself. Raw material: iron ore for steel, limestone and gypsum for cement, rock salt and sulphur for chemicals, chromite for steel and machines, copper for electric wires. Energy: coal, oil and natural gas run power plants, factories, transport and homes. Exports of marble, chromite, rock salt and gemstones earn foreign exchange; local minerals reduce imports and save foreign exchange. Agriculture: gypsum improves soil and minerals give fertilizers. Employment in mining areas of Balochistan, Khyber Pakhtunkhwa and Punjab (Salt Range, Potohar), and development of backward areas with roads and services. Government revenue through royalties and taxes. Problems: lack of trained people, money and modern technology; with investment and skills Pakistan's large reserves (e.g. Saindak, Reko Diq copper and gold) can speed industrial progress.",
   "قومی صنعت اور معیشت میں معدنیات کی اہمیت بیان کریں۔"),
 L(6, 2, 95, "6.1", "Analyse cottage and small industries in Pakistan.",
   "Cottage industry: goods made by skilled people at home or in small workshops with simple tools, e.g. carpets, toys, jewellery, decorations, pottery and handicrafts; most workers live in villages and small towns. Small industry: small units with little capital, e.g. small electrical tools, sports goods (Sialkot), cutlery, surgical instruments and leather goods. Importance: need little capital and simple skills; give jobs to many people, women at home included; use local raw material; supply everyday needs; earn foreign exchange through exports; spread industry to rural areas and stop migration to cities; keep traditional crafts alive. Problems: shortage of capital and loans, old tools and methods, costly raw material, energy shortages, weak marketing and middlemen, competition from factory goods. Suggestions: easy loans (e.g. SMEDA support), training, modern tools, marketing and export help, tax relief and industrial estates for small units.",
   "پاکستان میں گھریلو اور چھوٹی صنعتوں کا تجزیہ کریں۔"),
 L(6, 3, 95, "6.1", "Analyse the different available energy resources in Pakistan.",
   "Non-renewable: coal (Thar, Lakhra, Salt Range; used in power plants, brick kilns, factories), natural gas (Sui 1952 and other fields; homes, industry, fertilizer, CNG), mineral oil (Potohar, Sindh, Balochistan; OGDC since 1961; refined into petrol, diesel, kerosene), thermal power from oil, gas and coal, and nuclear power (first plant at Karachi, then Chashma in Mianwali). They give a large share of energy but pollute, will run out and oil is largely imported. Renewable: hydroelectricity (dams in the northern hills: Tarbela on the Indus, Mangla on the Jhelum, Warsak on the Kabul, Ghazi Barotha), solar energy (cheapest, plentiful; China-Pakistan solar park at Bahawalpur), wind energy (wind mills, coastal corridor of Sindh), biogas from animal and plant waste. Renewable sources are clean and cheap to run but dams and solar systems cost much to build. Pakistan needs more hydro, solar and wind power to cut import bills and meet growing demand.",
   "پاکستان میں توانائی کے مختلف دستیاب وسائل کا تجزیہ کریں۔"),
 L(6, 4, 95, "6.1", "Describe the importance of tourism as an industry in Pakistan.",
   "Pakistan has northern mountains and valleys (K-2, Nanga Parbat, Swat, Hunza, Skardu, Murree), historical sites (Mohenjo-daro, Harappa, Taxila, Lahore Fort, Badshahi Mosque), religious sites for Muslims, Sikhs and Buddhists (Kartarpur, Hasan Abdal), deserts and beaches. Importance: earns foreign exchange; creates jobs in hotels, transport, guiding and handicrafts; develops roads and services in remote areas; raises income of local people; promotes local crafts and culture; improves the country's image abroad; increases government revenue and investment. Needs: better roads, hotels and security, publicity and easy visas, protection of sites and the environment.",
   "پاکستان میں ایک صنعت کے طور پر سیاحت کی اہمیت بیان کریں۔"),
 L(6, 5, 95, "6.1", "Analyse the effects of Pakistan's international trade on the economy.",
   "Trade is the exchange of goods and services; international trade is between countries. Exports (cotton and textiles, garments, rice, leather goods, sports goods, surgical instruments, fruit, carpets) earn foreign exchange, create jobs and support industry and agriculture. Imports (petroleum, machinery, iron and steel, chemicals, edible oil, medicines, tea) supply energy and capital goods for development and goods the country does not make. Positive effects: economic growth, new technology, lower prices and more choice for consumers, better relations with other countries, use of ports (Karachi, Port Qasim, Gwadar) and dry ports. Negative effects: imports are larger than exports, so there is a trade deficit, pressure on the rupee and more foreign loans; dependence on a few exports and markets. Remedy: more value-added exports, new markets, less import of luxury goods and local energy to cut the oil bill.",
   "پاکستان کی بین الاقوامی تجارت کے معیشت پر اثرات کا تجزیہ کریں۔"),
]

MCQ = [d for d in ITEMS if "o" in d]
SHORT = [d for d in ITEMS if "dup" not in d and "o" not in d and "kind" not in d]
LONG_A = [d for d in ITEMS if d.get("kind") == "descriptive"]
LONG_B = []
DUP = [d for d in ITEMS if "dup" in d]
