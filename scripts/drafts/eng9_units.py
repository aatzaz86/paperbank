# Class 9 English (PCTB new book 2025-26, ALP 2026-27): tasks from the textbook units.
# Units 5, 8 and 10 are removed for 2027 and have no questions here. Page = printed page number.
# Unit 1 and Unit 4 are image pages in the PDF; their text was read by OCR and checked by hand.

def M(kind, ch, page, q, o, a, why=""):
    return dict(kind=kind, ch=ch, sec=str(ch), page=page, q=q, o=o, a=a, why=why)

def S(kind, ch, page, q, ans, **kw):
    d = dict(kind=kind, ch=ch, sec=str(ch), page=page, q=q, ans=ans); d.update(kw); return d

# ---- spellings: (unit, page, correct, three wrong spellings); the right one moves to a different place each time
SP = [
 (1, 5, "chaos", "choas", "chaus", "chous"), (1, 5, "compassion", "compasion", "compassoin", "commpassion"),
 (1, 5, "eloquence", "eloquance", "elloquence", "eloquense"), (1, 5, "dilemma", "dilema", "dillemma", "dilemmma"),
 (1, 5, "meditation", "meditasion", "medditation", "meditatoin"), (1, 6, "unparalleled", "unparalelled", "unparrallelled", "unparalleld"),
 (1, 5, "embodiment", "embodyment", "embodimant", "embodement"), (1, 6, "transformation", "transfermation", "transformaton", "transfarmation"),
 (2, 19, "commendable", "commendible", "comendable", "commandable"), (2, 19, "devotion", "devosion", "divotion", "devottion"),
 (2, 19, "martyrdom", "martyrdum", "martirdom", "marterdom"), (2, 19, "preservation", "preservasion", "perservation", "preservetion"),
 (2, 19, "supreme", "suprime", "supream", "supereme"), (2, 18, "sovereignty", "soverignty", "sovereinty", "sovreignty"),
 (2, 18, "patriotism", "patriotisim", "patreotism", "patriottism"),
 (3, 34, "jocund", "jokund", "jocunde", "joccund"), (3, 34, "fluttering", "flutering", "flutterring", "fluterring"),
 (3, 34, "solitude", "solitued", "sollitude", "solitute"), (3, 34, "continuous", "continous", "contineous", "continuos"),
 (3, 32, "daffodils", "daffodills", "dafodils", "daffadils"),
 (4, 52, "beacon", "beecan", "beccan", "becone"), (4, 52, "alleviate", "aleviate", "allevaite", "alleviat"),
 (4, 53, "resolute", "resolut", "rezolute", "ressolute"), (4, 52, "furious", "furius", "furrious", "furiouse"),
 (4, 53, "traverse", "travers", "traversse", "travarse"), (4, 52, "perilous", "perillous", "perilus", "parilous"),
 (6, 75, "elucidate", "elusidate", "eluccidate", "elucidait"), (6, 76, "gratification", "gratefication", "grattification", "gratificasion"),
 (6, 76, "methodically", "methodicaly", "metodically", "methodecally"), (6, 76, "perpetually", "perpetualy", "perpettually", "perpetualley"),
 (6, 76, "reliable", "relaible", "reliabel", "realiable"), (6, 76, "significant", "significent", "signifficant", "significunt"),
 (6, 76, "intrigued", "intriged", "intreagued", "intrigeud"),
 (7, 88, "triumphant", "triumfant", "triumphent", "trioumphant"), (7, 88, "triumph", "triumf", "trioumph", "triumhp"),
 (7, 88, "virtue", "vertue", "virtoe", "virtu"), (7, 88, "sinew", "sinue", "sineu", "synew"),
 (9, 110, "prosperity", "prosparity", "prasperity", "prosperety"), (9, 110, "inclusive", "inclusiv", "incluseve", "enclusive"),
 (9, 110, "formidable", "formidible", "formmidable", "formidabel"), (9, 110, "cohesion", "cohesoin", "coheshion", "cohezion"),
 (9, 110, "curiosity", "curiousity", "curiocity", "curiosaty"), (9, 111, "pedagogical", "pedagogicle", "pedagogecal", "peddagogical"),
 (9, 110, "literacy", "litracy", "literasy", "litteracy"),
 (11, 151, "malicious", "malicius", "mallicious", "malicous"), (11, 151, "precocious", "precosious", "precocius", "precoscious"),
 (11, 151, "stupefied", "stupified", "stupefide", "stuppefied"), (11, 151, "shabby", "shaby", "shabbey", "shabbie"),
 (11, 151, "impassive", "impasive", "impassiv", "imppassive"), (11, 151, "gallivanting", "galivanting", "galliventing", "gallivantting"),
]
SPELLING = []
for i, (u, p, ok, *bad) in enumerate(SP):
    opts = [b.strip() for b in bad]
    k = i % 4
    opts.insert(k, ok)
    SPELLING.append(M("spelling", u, p, "", [o.capitalize() for o in opts], k, f"Correct spelling: {ok}."))

# ---- meanings: (unit, page, question with **word**, right meaning, three wrong ones)
MN = [
 (1, 5, "The Rasoolullah (PBUH) had profound **compassion** for humanity.", "sympathy", "anger", "fear", "pride"),
 (1, 5, "The world stood on the verge of **chaos**.", "disorder", "peace", "progress", "wealth"),
 (1, 5, "The word **dazzling** means:", "very bright", "very dark", "very hot", "very cold"),
 (1, 5, "The word **eradicate** means:", "to get rid of", "to protect", "to increase", "to spread"),
 (1, 5, "The word **everlasting** means:", "continuing forever", "lasting a short time", "ending soon", "very old"),
 (1, 5, "The word **solitude** means:", "being alone", "being in a crowd", "being sad", "being busy"),
 (1, 5, "The word **proclaim** means:", "to announce publicly", "to hide", "to doubt", "to forget"),
 (1, 5, "The word **dune** means:", "a hill of sand", "a lake", "a valley", "a forest"),
 (1, 6, "Arabia is a land of **unparalleled** charm and beauty.", "matchless", "ordinary", "hidden", "fading"),
 (2, 19, "It is considered a **commendable** quality.", "admirable", "beautiful", "lazy", "strong"),
 (2, 19, "The word **render** means:", "perform", "refer", "refuse", "retain"),
 (2, 19, "The word **devoid** means:", "completely without", "full of", "proud of", "afraid of"),
 (2, 19, "The word **supreme** means:", "highest", "lowest", "weakest", "smallest"),
 (2, 19, "The word **instances** means:", "examples", "orders", "rules", "stories"),
 (2, 19, "The word **devotion** means:", "great love and loyalty", "hatred", "laziness", "carelessness"),
 (2, 19, "The word **native** means:", "of one's birthplace", "foreign", "ancient", "strange"),
 (3, 34, "A poet could not but be gay in such a **jocund** company.", "cheerful", "sad", "lonely", "silent"),
 (3, 34, "Which is the **bliss** of solitude.", "great happiness", "deep sorrow", "fear", "anger"),
 (3, 34, "The word **host** means:", "a large number", "a guest", "a single one", "a garden"),
 (3, 34, "The word **fluttering** means:", "moving lightly and quickly", "falling down", "standing still", "breaking"),
 (3, 33, "In vacant or in **pensive** mood.", "thoughtful", "angry", "playful", "sleepy"),
 (3, 33, "The waves beside them danced; but they outdid the **sparkling** waves in glee.", "shining", "dark", "muddy", "rough"),
 (4, 52, "Her life would always be a **beacon** of light.", "a light that guides", "a dark cloud", "a high wall", "a small lamp"),
 (4, 52, "The word **alleviate** means:", "to make less severe", "to make worse", "to ignore", "to hide"),
 (4, 52, "The chiefs got **furious**.", "very angry", "very happy", "very tired", "very sad"),
 (4, 53, "She had **resolute** faith in Allah.", "strong and determined", "weak", "doubtful", "careless"),
 (4, 53, "The word **traverse** means:", "to cross", "to climb", "to stop", "to return"),
 (4, 52, "The word **perilous** means:", "dangerous", "safe", "easy", "pleasant"),
 (4, 53, "The word **reveal** means:", "to make known", "to keep secret", "to forget", "to cover"),
 (6, 75, "\"Taseer, this jar represents you and your time,\" his grandfather **elucidated**.", "explained", "shouted", "laughed", "asked"),
 (6, 76, "He was putting off important tasks and indulging in immediate **gratification**.", "pleasure", "pain", "hard work", "punishment"),
 (6, 76, "Taseer looked **intrigued**.", "very interested", "very bored", "very angry", "very sleepy"),
 (6, 76, "He **methodically** placed the large rocks inside first.", "in a careful and logical way", "carelessly", "angrily", "quickly"),
 (6, 76, "His parents were **perpetually** worried.", "constantly", "rarely", "never", "suddenly"),
 (6, 76, "His friends appreciated that he was more **reliable**.", "trustworthy", "careless", "lazy", "noisy"),
 (6, 75, "Taseer's story became a **cherished** tale.", "loved and valued", "forgotten", "disliked", "feared"),
 (6, 73, "Taseer often found himself **procrastinating**.", "delaying work", "working hard", "sleeping early", "helping others"),
 (7, 88, "And treat those two **impostors** just the same.", "deceivers", "friends", "teachers", "kings"),
 (7, 88, "The word **knave** means:", "a dishonest man", "an honest man", "a brave man", "a wise man"),
 (7, 88, "The word **sinew** means:", "tissue joining muscle to bone", "a bone", "a vein", "the skin"),
 (7, 88, "And **stoop** and build 'em up with worn-out tools.", "bend down", "stand up", "run away", "look up"),
 (7, 88, "If you can meet with **Triumph** and Disaster.", "great success", "failure", "danger", "sorrow"),
 (7, 88, "If you can talk with crowds and keep your **virtue**.", "high moral standards", "great wealth", "bad habits", "physical strength"),
 (9, 110, "It serves as the **bedrock** of sustainable development.", "a strong base", "a weak point", "a final step", "a big hurdle"),
 (9, 110, "The word **crucial** means:", "vital", "social", "initial", "optional"),
 (9, 110, "Ensuring its quality remains a **formidable** challenge.", "very difficult", "very easy", "very small", "very funny"),
 (9, 110, "Inclusive education reduces social tensions and enhances social **cohesion**.", "togetherness", "division", "fighting", "silence"),
 (9, 110, "The word **literacy** means:", "the ability to read and write", "the ability to sing", "the ability to swim", "the ability to draw"),
 (9, 111, "The word **prosperity** means:", "success and wealth", "poverty", "illness", "failure"),
 (9, 110, "The word **enhance** means:", "to improve", "to reduce", "to destroy", "to hide"),
 (9, 111, "The word **pedagogical** means:", "relating to teaching methods", "relating to medicine", "relating to farming", "relating to sports"),
 (11, 151, "Mrs. Slater looks **piqued**.", "irritated", "solid", "contented", "hidden"),
 (11, 151, "**Hearth** means:", "fireplace", "palace", "ditch", "nest"),
 (11, 151, "Mrs. Jordan remains **impassive**.", "showing no feeling", "very excited", "deeply sad", "very angry"),
 (11, 151, "Victoria is a **precocious** child.", "developed early", "very lazy", "very weak", "very rude"),
 (11, 151, "The word **shabby** means:", "in poor condition", "brand new", "very costly", "very clean"),
 (11, 151, "The word **malicious** means:", "wishing to harm", "kind", "generous", "polite"),
 (11, 151, "Everybody is **stupefied** at the news.", "shocked", "pleased", "bored", "relaxed"),
 (11, 151, "The word **bureau** means:", "a writing desk with drawers", "a bed", "a cupboard for clothes", "a carpet"),
 (11, 151, "Grandfather has been **gallivanting** about.", "going about enjoying himself", "sleeping all day", "working hard", "lying ill"),
]
MEANING = []
for i, (u, p, q, ok, *bad) in enumerate(MN):
    opts = list(bad); k = (i * 3 + 1) % 4; opts.insert(k, ok)
    MEANING.append(M("meaning", u, p, q, opts, k, f"{ok}"))

# ---- textbook grammar points (Q1 (d) may also come from the textbook)
GRAMMAR_U = [
 M("grammar", 1, 10, "A noun is a word that names a person, a place, a thing or a/an:", ["action", "idea", "quality of a verb", "connection"], 1),
 M("grammar", 1, 10, "\"I, you, he, she, it, we, they\" are ------ pronouns.", ["possessive", "personal", "reflexive", "relative"], 1),
 M("grammar", 1, 11, "\"am, is, are, was, were\" are ------ verbs.", ["action", "linking", "main", "transitive"], 1),
 M("grammar", 1, 12, "\"Although, because, since, unless\" are ------ conjunctions.", ["coordinating", "subordinating", "correlative", "compound"], 1),
 M("grammar", 1, 12, "\"Either...or, neither...nor\" are ------ conjunctions.", ["coordinating", "subordinating", "correlative", "simple"], 2),
 M("grammar", 1, 13, "Ashfaq Ahmad was a ------ writer.", ["famed", "famous", "fame", "infamous"], 1),
 M("grammar", 1, 13, "It is ------ to get the correct information from the university office.", ["advisable", "advice", "advise", "advised"], 0),
 M("grammar", 1, 13, "This is a very ------ seminar.", ["information", "informed", "informative", "informing"], 2),
 M("grammar", 1, 13, "My mother becomes ------ if I come late.", ["anxiety", "anxious", "anxieties", "anxiously"], 1),
 M("grammar", 4, 56, "**Preparing** food for the journey was Hazrat Asma's (R.A.) responsibility. The underlined word is a/an:", ["gerund", "infinitive", "participle", "adverb"], 0),
 M("grammar", 4, 56, "She chose ------ away her inherited garden to the poor.", ["give", "to give", "giving", "given"], 1),
 M("grammar", 4, 56, "She helped her father by ------ supplies for the journey.", ["prepare", "to prepare", "preparing", "prepared"], 2),
 M("grammar", 2, 24, "\"Patriots render great sacrifice.\" The tense is:", ["simple present", "present continuous", "simple past", "present perfect"], 0),
 M("grammar", 6, 74, "\"His grandfather emptied the jar.\" The tense is:", ["simple present", "simple past", "past perfect", "present perfect"], 1),
 M("grammar", 7, 89, "If you can dream — and not make dreams your master. \"and\" is a/an:", ["preposition", "conjunction", "adverb", "pronoun"], 1),
 M("grammar", 9, 114, "\"Education is a powerful tool for empowerment.\" This is a/an ------ sentence.", ["simple", "compound", "complex", "imperative"], 0),
]

# ---- short questions (Q2 (a)): units 1, 2, 3, 4, 6 and 7, 9
QA = [
 S("qa", 1, 2, "What kind of fair was held at Ukaz every year?", "A fair for poetical competitions was held at Ukaz every year."),
 S("qa", 1, 2, "Where was the Rasoolullah (PBUH) born?", "He (PBUH) was born in Makkah Mukarramah, about fifty miles from the Red Sea."),
 S("qa", 1, 2, "How were the Arabs known for their memory and eloquence?", "They had a remarkable memory and were eloquent; this found expression in their poetry."),
 S("qa", 1, 3, "What was the condition of the world in the fifth and sixth centuries?", "The world stood on the verge of chaos and civilization had started crumbling."),
 S("qa", 1, 3, "Why did the Rasoolullah (PBUH) spend time in solitude in the cave of Hira?", "He spent time in meditation and remembrance of Allah, with a pressing urge to remove wrong beliefs and social evils."),
 S("qa", 1, 3, "What was the first revelation in the cave of Hira?", "Hazrat Jibril (A.S.) conveyed the first verses of Surah Al-Alaq: \"Read in the name of thy Lord Who created...\""),
 S("qa", 1, 4, "To whom did the pagan Arabs send a delegation, and why?", "They sent it to his uncle, Abu Talib, to stop the Rasoolullah (PBUH) from preaching."),
 S("qa", 1, 4, "What did the Rasoolullah (PBUH) say to his uncle?", "Even if they put the sun in his right hand and the moon in his left, he would not abandon preaching the Oneness of Allah."),
 S("qa", 1, 4, "What does Michael H. Hart say about the Rasoolullah (PBUH)?", "He calls him the most influential person in history, supremely successful in both religious and worldly matters."),
 S("qa", 1, 5, "What did Hazrat Ayesha (R.A.) say about his (PBUH) character?", "She said that his morals and character are an embodiment of the Holy Quran."),
 S("qa", 2, 17, "What is the origin of the word 'patriot'?", "It comes from the Latin word 'patriota', which means countryman."),
 S("qa", 2, 17, "What are the supreme values of a patriot according to the text?", "The sovereignty, integrity and honour of the country."),
 S("qa", 2, 17, "Why did Quaid-e-Azam Muhammad Ali Jinnah want a separate homeland for the Muslims?", "To protect the values, culture and traditions of the Muslims of the subcontinent and give them a sense of identity."),
 S("qa", 2, 18, "Which wars are mentioned in the text where soldiers laid down their lives for Pakistan?", "The wars of 1965, 1971 and the Kargil War 1999."),
 S("qa", 2, 18, "Who is awarded Nishan-e-Haider in Pakistan?", "It is the highest military award given to great patriots who lay down their lives for the country."),
 S("qa", 2, 17, "What does patriotism mean?", "Patriotism means love for the motherland or devotion to one's country."),
 S("qa", 2, 18, "Why do you think Quaid-e-Azam Muhammad Ali Jinnah's efforts were crucial in securing a separate homeland?", "He united the Muslims as a nation and secured a homeland where their values, culture and identity were safe."),
 S("qa", 2, 18, "How does the spirit of patriotism help a nation?", "It makes people alert against foreign invasion and inspires and guides the nation continuously."),
 S("qa", 3, 32, "What is the central idea of the poem \"Daffodils\"?", "The beauty of nature gives lasting joy; the memory of the daffodils fills the poet's heart with pleasure in lonely moments."),
 S("qa", 3, 32, "Where did the poet see the daffodils?", "He saw them beside the lake, beneath the trees, fluttering and dancing in the breeze."),
 S("qa", 3, 32, "Why does the poet compare the daffodils to the stars?", "They were countless and continuous like the stars that shine on the Milky Way."),
 S("qa", 3, 33, "What does the poet mean by \"the bliss of solitude\"?", "When he is alone and thoughtful, the memory of the daffodils gives him great happiness."),
 S("qa", 3, 33, "Why do you think the poet describes the daffodils as \"jocund company\"?", "Because they looked cheerful and lively, and their company made the poet happy."),
 S("qa", 3, 32, "Identify the personification in the poem.", "The daffodils are shown \"dancing\" and \"tossing their heads in sprightly dance\", like people."),
 S("qa", 4, 50, "What title was given to Hazrat Asma (R.A.), and why?", "She was called Zaat-un-Nitaqain because she tied the food on the camel's back with her own belt."),
 S("qa", 4, 50, "Who migrated from Makkah Mukarramah to Madinah Munawwarah in 622 A.D.?", "The Rasoolullah (PBUH) and his companion Hazrat Abu Bakr Siddique (R.A.)."),
 S("qa", 4, 51, "What did Hazrat Asma (R.A.) do when Abu Jehl demanded to know where her father was?", "She politely replied, \"How would I know?\" and did not reveal the secret even when he slapped her."),
 S("qa", 4, 51, "How did Hazrat Asma (R.A.) alleviate her blind grandfather's concern about the family's wealth?", "She put pebbles in her father's place for money, covered them with a cloth and let him touch them."),
 S("qa", 4, 52, "List the family relations of Hazrat Asma (R.A.) mentioned in the text.", "Daughter of Hazrat Abu Bakr (R.A.), stepsister of Hazrat Ayesha (R.A.), wife of Hazrat Zubair (R.A.), mother of Hazrat Abdullah bin Zubair (R.A.)."),
 S("qa", 4, 52, "How did Hazrat Asma (R.A.) show her generosity?", "She sold her inherited garden and gave all the money to the poor and the needy."),
 S("qa", 4, 50, "Why was the task of supplying food to the cave of Thawr dangerous?", "Even the slightest mistake could have endangered the life of the Rasoolullah (PBUH); she had to cross rugged mountains at night."),
 S("qa", 6, 73, "What are Taseer's positive qualities?", "He was cheerful and kind-hearted and was adored by all."),
 S("qa", 6, 74, "How did Taseer's teachers and parents feel about his time management?", "His teachers were greatly concerned and his parents were perpetually worried."),
 S("qa", 6, 75, "What lesson did Taseer's grandfather teach him using the jar, rocks, pebbles and sand?", "Put the important things first; if you prioritise the big rocks, everything else finds its place."),
 S("qa", 6, 76, "How had Taseer wasted his time before he visited his grandfather?", "He spent hours on video games, chatting with friends and daydreaming while his work piled up."),
 S("qa", 6, 74, "How did Taseer fill the jar at first?", "He poured in the sand first, then the pebbles, so the big rocks did not fit."),
 S("qa", 6, 75, "What was the impact of good time management on Taseer's life?", "His grades improved, he felt less stressed and had more time for family and friends."),
 S("qa", 6, 74, "What do the big rocks, pebbles and sand represent?", "Rocks: important things like schoolwork, family, health; pebbles: hobbies and friendships; sand: small trivial things."),
 S("qa", 7, 88, "According to the poet, how should one respond to criticism and blame?", "One should keep calm and keep one's head when others lose theirs and blame you."),
 S("qa", 7, 88, "What does the poem say about dreams and aspirations?", "One should dream but not make dreams one's master."),
 S("qa", 7, 88, "Why does the poet call Triumph and Disaster \"impostors\"?", "Both are temporary and deceptive, so they should be treated just the same."),
 S("qa", 7, 88, "How should a person handle personal losses?", "He should start again from the beginning and never speak a word about his loss."),
 S("qa", 7, 88, "What does the poem suggest about persistence in difficult times?", "Hold on with the will even when nothing else is left."),
 S("qa", 9, 107, "How has quality education been defined in the text?", "It helps people gain the knowledge, skills and values needed for productive and fulfilling lives."),
 S("qa", 9, 107, "Name three benefits of quality education mentioned in the essay.", "It fosters economic growth, reduces poverty and promotes gender equality."),
 S("qa", 9, 108, "How does quality education promote understanding and tolerance?", "It teaches about different cultures, religions and perspectives, fostering mutual respect."),
 S("qa", 9, 109, "Why is STEM education important for driving innovation?", "It equips students with technical skills and a problem-solving mindset needed for new ideas and discoveries."),
 S("qa", 9, 109, "What does STEM stand for?", "Science, Technology, Engineering and Mathematics."),
 S("qa", 9, 107, "How does quality education empower individuals?", "It gives skills like literacy and numeracy, so they can take part in social, economic and political life."),
 S("qa", 9, 109, "What issues undermine the effectiveness of education systems?", "Shortage of teachers, low salaries and inadequate training."),
 S("qa", 9, 108, "Describe the role of education in reducing poverty.", "It gives skills for better jobs and equal opportunities, breaking the cycle of poverty."),
]

# ---- the play (Q2 (b), 4 marks): Unit 11 "The Dear Departed"
PLAY = [S("play", 11, 151, q, a) for q, a in [
 ("How does the conflict over Mr. Merryweather's possessions drive the plot of the play? What does this conflict reveal about the characters' values and priorities?",
  "The Slaters and the Jordans quarrel over the bureau, the clock and the money even before the funeral; the conflict leads to the grandfather's return and his decision. It shows that greed matters more to them than love or grief."),
 ("In what ways does Stanley Houghton use satire to criticize family dynamics and social values in the play? How effective is this approach in conveying his message?",
  "He mocks the daughters' false grief, their haste to take the furniture and their quarrels; the humour makes the greed obvious and the message about selfishness very effective."),
 ("What do the actions and words of Mrs. Slater and Mrs. Jordan reveal about their true motivations?",
  "Their talk of mourning is false; they care about the bureau, the clock and the insurance, so they behave selfishly throughout."),
 ("How does the play challenge the traditional idea of family unity and affection?",
  "Instead of caring for the old father, the daughters fight over his things; family ties break when wealth is involved."),
 ("What role does the clock on the mantelpiece play in the story?",
  "Mrs. Slater wants the clock and has it brought down; it shows her greed and, when the grandfather notices it, exposes her."),
 ("How does Victoria's character differ from the adults' around her?",
  "Victoria is honest and innocent; she questions the adults' actions and shows that children see through hypocrisy."),
 ("How do the characters display hypocrisy throughout the play? Give examples.",
  "They pretend to mourn but quarrel over property; Mrs. Slater wears new slippers and takes the bureau while talking of respect for the dead."),
 ("What decision does Abel Merryweather announce at the end of the play, and why?",
  "He will change his will, marry Mrs. John Shorrocks and leave his property to the one he lives with; he is disgusted by his daughters' greed."),
 ("Why did Mrs. Slater want to move the bureau before the Jordans arrived?",
  "She wanted to take it for herself, pretending that grandfather had promised it to her."),
 ("How does the setting of the play affect the way the characters interact?",
  "One confined living room keeps everyone together, so their quarrels and hypocrisy come out clearly."),
]]

# ---- paragraphs for translation / simple English (Q3): units 1, 2, 4, 6 and 9
PARA = [S("para", u, p, t, "Translation / rewriting: answers will vary.") for u, p, t in [
 (1, 2, "Arabia is the land of unparalleled charm and beauty, with its trackless deserts of sand dunes in the dazzling rays of the tropical sun. Its starry sky has excited the imagination of poets and travellers. It was in this land that the Rasoolullah (PBUH) was born in Makkah Mukarramah which is about fifty miles from the Red Sea."),
 (1, 2, "The Arabs possessed a remarkable memory and were an eloquent people. Their eloquence and memory found expression in their poetry. Every year a fair was held for poetical competitions at Ukaz."),
 (1, 2, "In the fifth and sixth centuries, the world stood on the verge of chaos. It seemed that the civilization, which had taken four thousand years to grow, had started crumbling. At this point in time, Allah (SWT) raised a Rasool (PBUH) among them to lift humanity from ignorance into the light of faith."),
 (1, 3, "The period of waiting had come to a close. His (PBUH) heart was overflowing with profound compassion for humanity. He (PBUH) had a pressing urge to eradicate wrong beliefs, social evils, cruelty and injustice. The moment had arrived when he (PBUH) was to be bestowed with 'Nabuwat'."),
 (2, 17, "Patriotism means love for the motherland or devotion to one's country. A patriot loves his country and is willing to sacrifice when the need arises. The word patriot comes from the Latin word \"patriota\" which means countryman. It is considered a commendable quality."),
 (2, 17, "Patriotism gives people the strength and courage to safeguard the interests of the country and nation. For a patriot, the sovereignty, integrity, and honour of the country are of supreme values on which no compromise can be made. Patriots render great sacrifice for the preservation and protection of these values."),
 (2, 17, "Quaid-e-Azam Muhammad Ali Jinnah was a nation builder and great patriot. He wanted to protect the values, culture, and traditions of the Muslims of the subcontinent. He gave the Muslims a sense of identity by securing a separate homeland for them."),
 (2, 18, "Patriotism, therefore, is not just a feeling rather it is a live spirit that continuously inspires and guides a nation."),
 (4, 50, "The Rasoolullah (PBUH) and his close companion, Hazrat Abu Bakr Siddique (R.A.), migrated from Makkah Mukarramah to Madinah Munawwarah in the year 622 A.D. When the chiefs of various tribes of Makkah Mukarramah came to know about the migration, they got furious. They offered huge rewards and bounties for their capture, dead or alive."),
 (4, 51, "On the night of the migration, a tribal chief of the disbelievers, Abu Jehl, in a fit of fury, headed towards Hazrat Abu Bakr Siddique's (R.A.) home. He began to knock at the door violently. Addressing Hazrat Asma (R.A.), he demanded, \"Where is your father?\" She politely replied, \"How would I know?\""),
 (4, 52, "Hazrat Asma (R.A.) was so generous that she sold her inherited garden and gave away all the money to the poor and the needy. Nobody ever returned empty-handed from her doorstep."),
 (4, 52, "Hazrat Asma (R.A.) will always be remembered for her courage, generosity and wisdom. She had resolute faith in Allah (SWT). Her life would always be a beacon of light for all of us."),
 (6, 73, "Taseer was well known for his cheerful nature and kind-heartedness. He was adored by all but despite these admirable qualities, he had one flaw, and that was his time management. He was terribly weak in managing his time."),
 (6, 74, "\"Let me show you something,\" his grandfather replied with a smile. He emptied the jar and methodically placed the large rocks inside first. Later, he added the pebbles, which fit in the spaces between the rocks. Finally, he poured the sand, which filled the gaps left by the pebbles. To Taseer's amazement, everything fitted perfectly."),
 (6, 75, "At first, it was challenging for Taseer. He was putting off important tasks and indulging in immediate gratification. However, with practice and determination, he started to see improvements. He felt more in control of his time and less stressed about deadlines."),
 (6, 75, "Taseer's newfound time management skills also had a positive impact on his relationships. His parents were proud of his progress, and his friends appreciated that he was more reliable."),
 (6, 75, "From that day on, Taseer remembered his grandfather's wise words and the lesson of the jar. He became a master of time management, and the lesson he learnt continued to guide him through the rest of his life."),
 (9, 108, "Education promotes understanding, tolerance, and respect for diversity, fostering peaceful coexistence in diverse societies. It cultivates empathy and critical thinking, enabling individuals to engage constructively in democratic processes and resolve conflicts peacefully."),
 (9, 108, "Education encourages critical thinking, allowing individuals to question and understand the root causes of conflicts and violence. Literate individuals are more likely to seek peaceful solutions."),
 (9, 109, "Quality education encourages students to think creatively and critically. These skills are essential for innovation, enabling individuals to develop new ideas, solve problems, and create innovative solutions to challenges."),
 (9, 107, "Human capital refers to the knowledge, skills, and health that individuals accumulate over their lives, which enables them to contribute effectively to economic growth and development."),
 (9, 107, "In Pakistan, quality education is essential for economic growth. It equips individuals with skills and knowledge necessary for the workforce. For example, subjects like mathematics, science, and technology help students develop critical thinking and problem-solving abilities."),
]]

# ---- poems (Q4): summary of one poem OR a stanza of the other (both poems are long out of copyright)
POEM = [
 S("poem", 3, 32, "Write down the summary of the poem “Daffodils” by William Wordsworth.", "The poet wandered alone and suddenly saw a host of golden daffodils beside a lake, dancing in the breeze, countless like stars. Their joy outdid the waves. Later, lying in a vacant or thoughtful mood, he recalls them and his heart fills with pleasure and dances with the daffodils.", title="Daffodils"),
 S("poem", 7, 87, "Write down the summary of the poem “If” by Rudyard Kipling.", "A father's advice: keep calm when others blame you, trust yourself, be patient and honest, dream and think without being ruled by them, treat triumph and disaster alike, start again after losses, hold on with will power, keep virtue and the common touch, and use every minute well. Then the world is yours and you will be a man.", title="If"),
]
DAFF = ["I wandered lonely as a cloud\nThat floats on high o'er vales and hills,\nWhen all at once I saw a crowd,\nA host, of golden daffodils;\nBeside the lake, beneath the trees,\nFluttering and dancing in the breeze.",
        "Continuous as the stars that shine\nAnd twinkle on the milky way,\nThey stretched in never-ending line\nAlong the margin of a bay:\nTen thousand saw I at a glance,\nTossing their heads in sprightly dance.",
        "The waves beside them danced; but they\nOut-did the sparkling waves in glee:\nA poet could not but be gay,\nIn such a jocund company:\nI gazed—and gazed—but little thought\nWhat wealth the show to me had brought:",
        "For oft, when on my couch I lie\nIn vacant or in pensive mood,\nThey flash upon that inward eye\nWhich is the bliss of solitude;\nAnd then my heart with pleasure fills,\nAnd dances with the daffodils."]
IF = ["If you can keep your head when all about you\nAre losing theirs and blaming it on you,\nIf you can trust yourself when all men doubt you,\nBut make allowance for their doubting too;",
      "If you can wait and not be tired by waiting,\nOr being lied about, don't deal in lies,\nOr being hated, don't give way to hating,\nAnd yet don't look too good, nor talk too wise:",
      "If you can dream—and not make dreams your master;\nIf you can think—and not make thoughts your aim;\nIf you can meet with Triumph and Disaster\nAnd treat those two impostors just the same;",
      "If you can make one heap of all your winnings\nAnd risk it on one turn of pitch-and-toss,\nAnd lose, and start again at your beginnings\nAnd never breathe a word about your loss;",
      "If you can force your heart and nerve and sinew\nTo serve your turn long after they are gone,\nAnd so hold on when there is nothing in you\nExcept the Will which says to them: ‘Hold on!’",
      "If you can talk with crowds and keep your virtue,\nOr walk with Kings—nor lose the common touch,\nIf neither foes nor loving friends can hurt you,\nIf all men count with you, but none too much;"]
STANZA = ([S("stanza", 3, 33, t, "Reference: “Daffodils” by William Wordsworth. Paraphrase in simple English; answers will vary.", title="Daffodils") for t in DAFF]
          + [S("stanza", 7, 87, t, "Reference: “If” by Rudyard Kipling. Paraphrase in simple English; answers will vary.", title="If") for t in IF])

# ---- words / phrases / idioms to use in sentences (Q5)
WORDS = {
 1: "bestow chaos compassion crumble dazzling dilemma eloquence embodiment eradicate everlasting meditation proclaim solitude transformation unparalleled",
 2: "commendable devoid devotion embrace instances martyrdom native preservation spirit supreme sovereignty sacrifice",
 3: "bliss continuous fluttering jocund pensive sprightly glee",
 4: "alleviate beacon bounties constant detect furious infuriated migrate perilous render resolute reveal traverse venture",
 6: "cherished elucidate gratification intrigued methodically perpetually prioritising reliable significant procrastinating",
 7: "imposter knave sinew stoop triumph virtue",
 9: "bedrock cohesion conflict crucial curiosity enhance equip essential formidable holistic inclusive literacy prosperity",
 11: "bureau gallivanting hearth impassive malicious piqued precocious shabby speck stupefied",
}
WORD = [S("word", u, 0, w.capitalize(), "Sentences will vary.") for u, ws in WORDS.items() for w in ws.split()]

MCQ = SPELLING + MEANING + GRAMMAR_U
SHORT = QA + PLAY + PARA + POEM + STANZA + WORD
