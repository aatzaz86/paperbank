# -*- coding: utf-8 -*-
"""KP English 12 — task paper (BISE Peshawar HSSC-II pattern). Written by PaperBank in our own words.
Book: English 12, Khyber Pakhtunkhwa Textbook Board (KPTBB), Peshawar.
Units 1-19 are the book's chapters (19 = the novel Lord of the Flies); 20 Grammar and Vocabulary, 21 Unseen Passages,
22 Writing. Unit 15 (Once Upon a Time, Gabriel Okara) is excluded and has no items here.
Poem lines are printed only for public-domain poems (all first published before 1929) and were checked word for word:
  The Solitary Reaper (Wordsworth, 1807) and The Toys (Patmore, 1877) against Representative Poetry Online (U of Toronto);
  If (Kipling, 1910) against poetryfoundation.org; All the World's a Stage (As You Like It II.vii) against
  shakespeare.mit.edu; The Deserted Village (Goldsmith, 1770), lines 1-34 and 51-56, against Representative Poetry Online.
Prose lessons and the novel are never quoted: questions only. Unseen passages are original.
"""

KINDS = {
    "fmcq": "Grammar, vocabulary and writing MCQs",
    "tmcq": "Textbook MCQs (lessons, poems, novel)",
    "fpassage": "Unseen passage (comprehension)",
    "rtc": "Explanation with reference to the context",
    "fstanza": "Paraphrase of a stanza",
    "essay": "Essay writing",
    "gram12": "Narration and pairs of words",
    "tprose": "Questions on prose lessons",
    "novel": "Questions on Lord of the Flies",
}

MCQ = [  # (kind, unit, diff, q, [correct, wrong, wrong, wrong], why)
 # ---------------- Unit 20: grammar, vocabulary, spelling, pronunciation, literary devices, writing ----------------
 ("fmcq", 20, "easy", "He said, \"I am tired.\" The correct indirect form is:",
  ["He said that he was tired.", "He said that I am tired.", "He said that he is tired.", "He says that he was tired."],
  "With a past reporting verb, 'I am' changes to 'he was'."),
 ("fmcq", 20, "medium", "She said to me, \"Where do you live?\" The correct indirect form is:",
  ["She asked me where I lived.", "She asked me where did I live.", "She said to me where do I live.", "She asked me where do you live."],
  "A reported question takes statement word order and the present changes to the past."),
 ("fmcq", 20, "medium", "The teacher said to the boys, \"Do not make a noise.\" In indirect speech:",
  ["The teacher forbade the boys to make a noise.", "The teacher told the boys that do not make a noise.",
   "The teacher said the boys not make a noise.", "The teacher ordered the boys that they not make noise."],
  "A negative command is reported with 'forbade ... to' or 'told ... not to'."),
 ("fmcq", 20, "hard", "He said, \"The earth moves round the sun.\" In indirect speech:",
  ["He said that the earth moves round the sun.", "He said that the earth moved round the sun.",
   "He said that the earth had moved round the sun.", "He said that the earth was moving round the sun."],
  "A universal truth keeps its present tense in indirect speech."),
 ("fmcq", 20, "easy", "Choose the passive voice of: \"They are building a new bridge.\"",
  ["A new bridge is being built by them.", "A new bridge is built by them.", "A new bridge was being built by them.",
   "A new bridge has been built by them."],
  "Present continuous active becomes 'is/are being + past participle'."),
 ("fmcq", 20, "medium", "Choose the passive voice of: \"Who wrote this letter?\"",
  ["By whom was this letter written?", "Who was this letter written?", "By whom this letter was written?",
   "Whom was this letter wrote by?"],
  "'Who' in the active becomes 'By whom' with question order in the passive."),
 ("fmcq", 20, "easy", "Fill in the blank: She has been ill ____ Monday.",
  ["since", "for", "from", "by"], "'Since' is used with a point of time."),
 ("fmcq", 20, "easy", "Fill in the blank: He is good ____ mathematics.",
  ["at", "in", "on", "with"], "The fixed expression is 'good at'."),
 ("fmcq", 20, "easy", "Fill in the blank: The patient died ____ cholera.",
  ["of", "from", "with", "by"], "We die 'of' a disease."),
 ("fmcq", 20, "medium", "Fill in the blank: He was accused ____ theft.",
  ["of", "for", "with", "about"], "The verb 'accuse' takes the preposition 'of'."),
 ("fmcq", 20, "easy", "Choose the correct article: He is ____ honest man.",
  ["an", "a", "the", "no article"], "'Honest' begins with a vowel sound because the h is silent."),
 ("fmcq", 20, "medium", "Choose the correct article: She is ____ European writer.",
  ["a", "an", "the", "no article"], "'European' begins with the consonant sound /j/."),
 ("fmcq", 20, "medium", "Choose the correct form: If I ____ a bird, I would fly to my village.",
  ["were", "was being", "am", "had"], "An imaginary present condition uses 'were' for all persons."),
 ("fmcq", 20, "medium", "Choose the correct form: By the time we reached the station, the train ____.",
  ["had left", "has left", "left", "was leaving"], "The earlier of two past actions takes the past perfect."),
 ("fmcq", 20, "hard", "Choose the correct sentence.",
  ["Neither the teacher nor the students were present.", "Neither the teacher nor the students was present.",
   "Neither the teacher or the students were present.", "Neither the teacher nor the students is present."],
  "With 'neither ... nor' the verb agrees with the nearer subject, 'students'."),
 ("fmcq", 20, "hard", "Which sentence is grammatically correct?",
  ["Each of the boys has a book.", "Each of the boys have a book.", "Each of the boys have books.", "Each of boys has a book."],
  "'Each' is singular and takes a singular verb."),
 ("fmcq", 20, "easy", "Choose the synonym of 'diligent'.",
  ["hard-working", "lazy", "careless", "clever"], "A diligent person works with steady effort."),
 ("fmcq", 20, "easy", "Choose the synonym of 'melancholy'.",
  ["sad", "joyful", "angry", "noisy"], "Melancholy means a deep, gentle sadness."),
 ("fmcq", 20, "medium", "Choose the antonym of 'transparent'.",
  ["opaque", "clear", "bright", "thin"], "Opaque things let no light pass through."),
 ("fmcq", 20, "medium", "Choose the antonym of 'humble'.",
  ["arrogant", "modest", "polite", "simple"], "An arrogant person is proud, the opposite of humble."),
 ("fmcq", 20, "hard", "Choose the word closest in meaning to 'ephemeral'.",
  ["short-lived", "eternal", "heavenly", "powerful"], "Ephemeral things last only a short time."),
 ("fmcq", 20, "medium", "The word 'plaintive' means:",
  ["sorrowful", "simple", "loud", "flat"], "A plaintive sound expresses sorrow."),
 ("fmcq", 20, "easy", "Choose the correctly spelt word.",
  ["necessary", "neccessary", "necessery", "nesessary"], "'Necessary' has one c and double s."),
 ("fmcq", 20, "medium", "Which of these words is spelt correctly?",
  ["accommodate", "acommodate", "accomodate", "acomodate"], "'Accommodate' has double c and double m."),
 ("fmcq", 20, "medium", "Pick the correct spelling.",
  ["committee", "commitee", "comittee", "comitee"], "'Committee' has double m, double t and double e."),
 ("fmcq", 20, "hard", "Identify the word with the correct spelling.",
  ["conscientious", "consciencious", "conscientous", "concientious"], "'Conscientious' is built on 'science' with -tious."),
 ("fmcq", 20, "easy", "In which word is the first letter silent?",
  ["knife", "kettle", "kite", "keen"], "The k in 'knife' is not pronounced."),
 ("fmcq", 20, "medium", "In which word is the letter 'b' silent?",
  ["doubt", "double", "bubble", "table"], "The b in 'doubt' is not pronounced."),
 ("fmcq", 20, "hard", "Which word has the stress on the second syllable?",
  ["comPUter", "TAble", "WAter", "HAPpy"], "'Computer' is stressed on 'pu'."),
 ("fmcq", 20, "hard", "The noun 'record' is stressed on the first syllable. The verb 'record' is stressed on:",
  ["the second syllable", "the first syllable", "both syllables equally", "neither syllable"],
  "Many two-syllable verbs, like re-CORD, take stress on the second syllable."),
 ("fmcq", 20, "medium", "Which word rhymes with 'though'?",
  ["show", "through", "tough", "cough"], "'Though' and 'show' share the same vowel sound /əʊ/."),
 ("fmcq", 20, "easy", "\"She is as brave as a lion\" contains a:",
  ["simile", "metaphor", "personification", "pun"], "A simile compares two things using 'as' or 'like'."),
 ("fmcq", 20, "easy", "\"The world is a stage\" is an example of:",
  ["metaphor", "simile", "alliteration", "onomatopoeia"], "A metaphor compares directly, without 'like' or 'as'."),
 ("fmcq", 20, "easy", "\"The wind whispered through the trees\" is an example of:",
  ["personification", "hyperbole", "simile", "irony"], "Whispering, a human action, is given to the wind."),
 ("fmcq", 20, "medium", "\"Peter Piper picked a peck of pickled peppers\" shows:",
  ["alliteration", "assonance", "metaphor", "oxymoron"], "Alliteration repeats the same first consonant sound."),
 ("fmcq", 20, "easy", "Words like 'buzz', 'hiss' and 'bang' are examples of:",
  ["onomatopoeia", "alliteration", "personification", "simile"], "Onomatopoeic words imitate the sounds they name."),
 ("fmcq", 20, "medium", "\"I have told you a million times\" is an example of:",
  ["hyperbole", "understatement", "simile", "metonymy"], "Hyperbole is deliberate exaggeration."),
 ("fmcq", 20, "hard", "The phrases 'bitter sweet' and 'deafening silence' are examples of:",
  ["oxymoron", "paradox", "simile", "euphemism"], "An oxymoron puts two contradictory words side by side."),
 ("fmcq", 20, "medium", "A fire station burning down is an example of:",
  ["situational irony", "dramatic irony", "verbal irony", "satire"], "The outcome is the opposite of what is expected."),
 ("fmcq", 20, "easy", "A poem of fourteen lines is called a:",
  ["sonnet", "ballad", "ode", "elegy"], "The sonnet has fourteen lines."),
 ("fmcq", 20, "medium", "A poem that mourns the death of someone is called:",
  ["an elegy", "an ode", "a lyric", "an epic"], "An elegy is a lament for the dead."),
 ("fmcq", 20, "easy", "The sentence that states the main idea of a paragraph is called the:",
  ["topic sentence", "concluding sentence", "supporting sentence", "transition"], "The topic sentence gives the paragraph's main idea."),
 ("fmcq", 20, "medium", "In an essay, the sentence that states the writer's main argument is the:",
  ["thesis statement", "topic sentence", "hook", "conclusion"], "The thesis statement sums up the essay's central claim."),
 ("fmcq", 20, "easy", "Which linking word shows contrast?",
  ["however", "moreover", "therefore", "furthermore"], "'However' introduces a contrasting idea."),
 ("fmcq", 20, "medium", "Which linking word shows result?",
  ["consequently", "although", "besides", "meanwhile"], "'Consequently' means 'as a result'."),
 ("fmcq", 20, "easy", "A formal letter that begins \"Dear Sir\" should normally end with:",
  ["Yours faithfully", "Yours lovingly", "Your friend", "Best wishes"], "'Yours faithfully' closes a letter to an unnamed reader."),
 ("fmcq", 20, "easy", "Choose the correct word: The ____ of the medicine was bitter.",
  ["taste", "test", "tease", "toast"], "'Taste' is the flavour; 'test' is an examination."),
 ("fmcq", 20, "easy", "Choose the correct word: He gave me good ____ about my studies.",
  ["advice", "advise", "advices", "adviser"], "'Advice' is the noun; 'advise' is the verb."),
 ("fmcq", 20, "medium", "Choose the correct word: The ____ of the school called a meeting.",
  ["principal", "principle", "principel", "principality"], "'Principal' is the head; a 'principle' is a rule."),
 ("fmcq", 20, "hard", "Choose the correct word: The rain did not ____ the match.",
  ["affect", "effect", "afect", "effects"], "'Affect' is the usual verb; 'effect' is usually a noun."),
 ("fmcq", 20, "medium", "Choose the correct word: The flood caused great ____ to the crops.",
  ["damage", "damages", "damaging", "damned"], "'Damage' (uncountable) means harm; 'damages' is money paid by a court."),
 ("fmcq", 20, "medium", "Choose the correct question tag: \"Let's go for a walk, ____?\"",
  ["shall we", "will we", "don't we", "won't you"], "Sentences beginning with 'Let's' take the tag 'shall we'."),
 ("fmcq", 20, "medium", "Choose the correct question tag: \"She can swim, ____?\"",
  ["can't she", "can she", "doesn't she", "isn't she"], "A positive statement with 'can' takes a negative 'can't' tag."),
 ("fmcq", 20, "easy", "The plural of 'phenomenon' is:",
  ["phenomena", "phenomenons", "phenomenas", "phenomenon"], "Like 'criterion', 'phenomenon' takes the Greek plural -a."),
 ("fmcq", 20, "hard", "Choose the meaning of the idiom 'to burn the midnight oil'.",
  ["to work or study late into the night", "to waste money", "to start a fire", "to lose one's temper"],
  "The idiom pictures someone studying by lamplight late at night."),
 ("fmcq", 20, "medium", "Choose the meaning of the idiom 'a blessing in disguise'.",
  ["something good that first seemed bad", "a hidden enemy", "a false promise", "a gift from a stranger"],
  "A misfortune that later proves helpful is a blessing in disguise."),

 # ---------------- Units 1-19 (except 15): textbook recall ----------------
 # Unit 1 Seerat-e-Tayyiba and the Muslim Youth
 ("tmcq", 1, "easy", "Even before prophethood, the Holy Prophet (PBUH) was known among the people of Makkah as:",
  ["Al-Sadiq and Al-Amin", "Al-Farooq", "Saifullah", "Asadullah"], "His truthfulness and trustworthiness earned him these titles."),
 ("tmcq", 1, "easy", "The young companion Hazrat Usama bin Zaid (RA) was given command of an army by the Holy Prophet (PBUH). This shows that Islam:",
  ["trusts young people with responsibility", "gives power only to the rich", "prefers age over ability",
   "keeps the young away from leadership"], "He was made commander while still a young man."),
 ("tmcq", 1, "medium", "According to the lesson, the best way for Muslim youth to succeed in both worlds is to:",
  ["follow the Seerah of the Holy Prophet (PBUH) in daily life", "copy foreign fashions", "seek wealth at any cost",
   "avoid education"], "The lesson presents the Seerah as the complete model for the young."),
 # Unit 2 Jinnah's Vision of Pakistan
 ("tmcq", 2, "medium", "In his address of 11 August 1947, the Quaid-e-Azam spoke to:",
  ["the Constituent Assembly of Pakistan", "the students of Islamia College", "the Muslim League at Lahore",
   "the British Parliament"], "It was his address as President of the Constituent Assembly."),
 ("tmcq", 2, "medium", "Which of the following did the Quaid-e-Azam call a great curse that must be put down with an iron hand?",
  ["bribery and corruption", "trade and commerce", "education", "agriculture"], "He named bribery and corruption among the biggest evils."),
 ("tmcq", 2, "easy", "The Quaid-e-Azam's famous motto for the nation was:",
  ["Unity, Faith, Discipline", "Work, Work, Work", "Peace, Progress, Prosperity", "Truth, Justice, Freedom"],
  "Unity, Faith and Discipline was his guiding motto."),
 # Unit 3 The Solitary Reaper
 ("tmcq", 3, "easy", "The Solitary Reaper was written by:",
  ["William Wordsworth", "John Keats", "Rudyard Kipling", "Oliver Goldsmith"], "Wordsworth wrote it after a tour of Scotland."),
 ("tmcq", 3, "easy", "The girl in The Solitary Reaper is a:",
  ["Highland lass reaping alone in a field", "shepherdess on a hill", "milkmaid in a village", "princess in a castle"],
  "The poet sees a single Highland girl cutting and binding grain."),
 ("tmcq", 3, "medium", "The poet could not understand the reaper's song because:",
  ["it was in a language he did not know", "she sang too softly", "he was too far away", "the wind drowned it"],
  "She sang in the Scottish Gaelic tongue, unknown to the poet."),
 ("tmcq", 3, "hard", "In The Solitary Reaper the girl's voice is compared to the songs of the nightingale and the:",
  ["cuckoo", "lark", "robin", "parrot"], "The cuckoo's spring call in the Hebrides is the second comparison."),
 # Unit 4 Truck Art
 ("tmcq", 4, "easy", "Pakistani truck art is best described as:",
  ["the colourful decoration of trucks and buses", "the art of building truck engines", "painting road signs",
   "drawing maps for drivers"], "Trucks are covered with bright paintings, metal work and verses."),
 ("tmcq", 4, "medium", "Foreigners sometimes call Pakistan's decorated trucks 'jingle trucks' because of the:",
  ["chains and bells that jingle as they move", "songs played by drivers", "horns fitted on them", "sound of their engines"],
  "Hanging chains and pendants make a jingling sound."),
 ("tmcq", 4, "medium", "Which of these is commonly painted on Pakistani trucks?",
  ["birds, flowers, landscapes and poetic verses", "only company advertisements", "plain single colours", "traffic rules"],
  "Truck art mixes nature scenes, portraits and verses."),
 # Unit 5 The Last Leaf
 ("tmcq", 5, "easy", "The Last Leaf was written by:",
  ["O. Henry", "Kate Chopin", "Guy de Maupassant", "Leo Tolstoy"], "O. Henry is known for surprise endings."),
 ("tmcq", 5, "easy", "In The Last Leaf, Johnsy is ill with:",
  ["pneumonia", "malaria", "typhoid", "cholera"], "Pneumonia was sweeping through the artists' colony."),
 ("tmcq", 5, "medium", "Johnsy believed that she would die when:",
  ["the last ivy leaf fell", "winter ended", "her friend left", "the doctor stopped coming"],
  "She linked her life to the leaves on the ivy vine."),
 ("tmcq", 5, "easy", "Who painted the last leaf on the wall?",
  ["Behrman", "Sue", "the doctor", "Johnsy"], "Old Behrman painted it on the stormy night."),
 ("tmcq", 5, "hard", "Behrman's painting of the leaf is called his masterpiece because:",
  ["it saved a life at the cost of his own", "it sold for a great price", "it won a prize", "it was his largest painting"],
  "The painted leaf gave Johnsy the will to live, but Behrman died of pneumonia."),
 # Unit 6 If
 ("tmcq", 6, "easy", "The poem If was written by:",
  ["Rudyard Kipling", "William Wordsworth", "Coventry Patmore", "Oliver Goldsmith"], "Kipling's If was published in 1910."),
 ("tmcq", 6, "easy", "In If, the poet calls Triumph and Disaster:",
  ["two impostors", "two friends", "two teachers", "two enemies"], "Both should be treated alike, as deceivers."),
 ("tmcq", 6, "easy", "The poem If is addressed by the speaker to his:",
  ["son", "student", "friend", "soldiers"], "The poem ends by calling the listener 'my son'."),
 # Unit 7 Hubble
 ("tmcq", 7, "medium", "The Hubble Space Telescope was launched into orbit in:",
  ["1990", "1969", "1957", "2005"], "It was carried up by the Space Shuttle Discovery in 1990."),
 ("tmcq", 7, "medium", "The Hubble Space Telescope is named after:",
  ["the astronomer Edwin Hubble", "the scientist Isaac Newton", "the astronaut Neil Armstrong", "the engineer Henry Hubble"],
  "Edwin Hubble showed that the universe is expanding."),
 ("tmcq", 7, "hard", "Hubble sees the sky more clearly than ground telescopes mainly because it:",
  ["works above the blurring effect of Earth's atmosphere", "has the largest mirror ever made", "is closer to the stars",
   "works only at night"], "In orbit, the air no longer distorts the light it collects."),
 # Unit 8 Lessons from the Battle of Uhud
 ("tmcq", 8, "easy", "The Battle of Uhud was fought in:",
  ["3 A.H.", "2 A.H.", "5 A.H.", "8 A.H."], "Uhud took place in 3 A.H. (625 C.E.)."),
 ("tmcq", 8, "medium", "The Holy Prophet (PBUH) placed a group of archers on a small hill at Uhud under the command of:",
  ["Hazrat Abdullah bin Jubair (RA)", "Hazrat Khalid bin Walid", "Hazrat Ali (RA)", "Hazrat Hamza (RA)"],
  "He was ordered to hold the pass whatever happened."),
 ("tmcq", 8, "medium", "The main reason for the Muslims' setback at Uhud was that:",
  ["most of the archers left their post against orders", "they had no weapons", "they fought at night",
   "the enemy had more horses"], "Leaving the hill let the enemy attack from behind."),
 ("tmcq", 8, "hard", "The uncle of the Holy Prophet (PBUH) who was martyred at Uhud was:",
  ["Hazrat Hamza (RA)", "Hazrat Abbas (RA)", "Abu Talib", "Hazrat Ali (RA)"], "Hazrat Hamza, 'the Lion of Allah', fell at Uhud."),
 # Unit 9 The Toys
 ("tmcq", 9, "easy", "The Toys was written by:",
  ["Coventry Patmore", "William Shakespeare", "Rudyard Kipling", "William Wordsworth"], "Patmore wrote it after his wife's death."),
 ("tmcq", 9, "easy", "In The Toys, the father punished his son because the boy had:",
  ["disobeyed him for the seventh time", "broken a window", "told a lie", "lost his books"],
  "The boy disobeyed his father's law a seventh time."),
 ("tmcq", 9, "medium", "When the father went to his son's bed, he found the child:",
  ["asleep, with his eyelashes still wet from crying", "awake and playing", "reading a book", "waiting for his mother"],
  "The boy had cried himself to sleep."),
 ("tmcq", 9, "hard", "In The Toys, the child's toys stand for:",
  ["the small worldly things that people value too much", "the wealth of the father", "the gifts of the mother",
   "the boy's school prizes"], "The father sees that grown men, too, take joy in trifles before God."),
 # Unit 10 Gender Inequality and its Implications
 ("tmcq", 10, "easy", "Gender inequality means:",
  ["unequal treatment of people because of their sex", "difference in people's heights", "unequal wealth of countries",
   "differences between languages"], "It is discrimination based on being male or female."),
 ("tmcq", 10, "medium", "One major result of keeping girls out of school is:",
  ["slower economic and social development", "faster growth of industry", "lower population growth", "better health care"],
  "An uneducated half of society cannot add fully to progress."),
 ("tmcq", 10, "medium", "Islam gives women the right to:",
  ["education, property and inheritance", "nothing outside the home", "inheritance only", "education only"],
  "Islam secures women's rights to learning, owning property and inheritance."),
 # Unit 11 Jahangir Khan the Conqueror
 ("tmcq", 11, "easy", "Jahangir Khan is famous for:",
  ["squash", "cricket", "hockey", "tennis"], "He is one of the greatest squash players of all time."),
 ("tmcq", 11, "easy", "Jahangir Khan won the British Open title:",
  ["ten times in a row", "twice", "five times", "once"], "He won it every year from 1982 to 1991."),
 ("tmcq", 11, "medium", "Jahangir Khan remained unbeaten in competitive matches for about:",
  ["five and a half years", "one year", "ten years", "six months"], "His unbeaten run lasted from 1981 to 1986."),
 ("tmcq", 11, "hard", "Jahangir Khan's father, who had also won the British Open, was:",
  ["Roshan Khan", "Hashim Khan", "Azam Khan", "Torsam Khan"], "Roshan Khan won the British Open in 1957."),
 # Unit 12 All the World's a Stage
 ("tmcq", 12, "easy", "All the World's a Stage is taken from Shakespeare's play:",
  ["As You Like It", "Hamlet", "Macbeth", "The Tempest"], "Jaques speaks it in Act II, Scene VII."),
 ("tmcq", 12, "easy", "According to All the World's a Stage, man's life has:",
  ["seven ages", "five ages", "three ages", "ten ages"], "The speech divides life into seven ages."),
 ("tmcq", 12, "medium", "In All the World's a Stage, the soldier seeks 'the bubble reputation'. The word 'bubble' shows that fame is:",
  ["empty and short-lived", "heavy and lasting", "colourful and useful", "round and complete"],
  "Like a bubble, reputation bursts quickly."),
 ("tmcq", 12, "hard", "The last age of man in All the World's a Stage is described as:",
  ["second childishness and mere oblivion", "the age of the justice", "the age of the lover", "the age of the soldier"],
  "Old age returns man to helplessness, like a child."),
 # Unit 13 Technical Education
 ("tmcq", 13, "easy", "Technical education mainly prepares students to:",
  ["learn practical skills for work and industry", "memorise history", "study only literature", "avoid manual work"],
  "It trains people in hands-on, job-ready skills."),
 ("tmcq", 13, "medium", "A country with many skilled technicians is most likely to:",
  ["reduce unemployment and grow its industry", "import more workers", "lose its industries", "need fewer schools"],
  "Skilled workers find jobs and build industry."),
 ("tmcq", 13, "medium", "A common wrong attitude in our society, which the lesson criticises, is that:",
  ["manual and technical work is looked down upon", "technical jobs pay too much", "all students should be engineers",
   "factories should be closed"], "Respect for skilled labour must replace the old prejudice against it."),
 # Unit 14 Lingkuan Gorge
 ("tmcq", 14, "medium", "The story In Lingkuan Gorge was written by the Chinese writer:",
  ["Yang Shuo", "Lu Xun", "Mao Dun", "Lao She"], "Yang Shuo wrote this story of railway builders."),
 ("tmcq", 14, "easy", "In Lingkuan Gorge the work going on in the mountains is the building of a:",
  ["railway", "dam", "school", "palace"], "Workers are cutting a railway through the mountains."),
 ("tmcq", 14, "hard", "The main theme of In Lingkuan Gorge is:",
  ["devotion to duty and the spirit of nation-building", "the cruelty of war", "the love of money", "the life of kings"],
  "Despite hardship and danger, the workers and their families put their duty first."),
 # Unit 16 Tourist Attractions in Pakistan
 ("tmcq", 16, "easy", "Swat valley is often called the:",
  ["Switzerland of the East", "Paris of Asia", "Venice of the East", "Roof of the World"], "Its green valleys and snowy peaks invite that comparison."),
 ("tmcq", 16, "medium", "Lake Saiful Muluk is situated in the:",
  ["Kaghan valley", "Swat valley", "Chitral valley", "Hunza valley"], "It lies near Naran in the Kaghan valley."),
 ("tmcq", 16, "easy", "The world's second highest mountain, located in Pakistan, is:",
  ["K2", "Nanga Parbat", "Tirich Mir", "Rakaposhi"], "K2 is 8,611 metres high."),
 ("tmcq", 16, "hard", "Shandur, famous for its polo festival, lies between:",
  ["Chitral and Gilgit", "Swat and Dir", "Peshawar and Kohat", "Hunza and Skardu"], "The Shandur Pass links Chitral with Gilgit."),
 # Unit 17 Desiree's Baby
 ("tmcq", 17, "easy", "Désirée's Baby was written by:",
  ["Kate Chopin", "O. Henry", "Edgar Allan Poe", "Mark Twain"], "Kate Chopin set the story in Louisiana."),
 ("tmcq", 17, "medium", "As a baby, Désirée had been found and adopted by:",
  ["Monsieur and Madame Valmondé", "the Aubigny family", "La Blanche", "a priest"], "She was found lying near the Valmondé gateway."),
 ("tmcq", 17, "medium", "Armand turned against Désirée because he believed that:",
  ["she had Black ancestry", "she was lazy", "she loved another man", "she had stolen money"],
  "He blamed her for the baby's mixed-race appearance."),
 ("tmcq", 17, "hard", "The letter Armand found at the end of the story revealed that:",
  ["his own mother was of Black descent", "Désirée was a princess", "the baby was not his", "his father had disowned him"],
  "The twist shows that the 'taint' Armand feared came from his own side."),
 # Unit 18 Lines from The Deserted Village
 ("tmcq", 18, "easy", "The Deserted Village was written by:",
  ["Oliver Goldsmith", "Thomas Gray", "William Wordsworth", "Alexander Pope"], "Goldsmith published it in 1770."),
 ("tmcq", 18, "easy", "The name of the village in The Deserted Village is:",
  ["Auburn", "Grasmere", "Stratford", "Lissoy"], "The poem opens with 'Sweet Auburn!'."),
 ("tmcq", 18, "medium", "According to the poet, the village was ruined because:",
  ["a rich man's greed drove the villagers off the land", "a flood swept it away", "an earthquake struck it",
   "the villagers became lazy"], "Wealth gathered in a few hands while the peasants were forced out."),
 ("tmcq", 18, "hard", "In The Deserted Village, the poet says that once destroyed, a nation cannot replace its:",
  ["bold peasantry", "princes and lords", "churches", "merchants"], "Princes can be made again, but not a ruined peasantry."),
 # Unit 19 Lord of the Flies
 ("tmcq", 19, "easy", "Lord of the Flies was written by:",
  ["William Golding", "George Orwell", "Charles Dickens", "Thomas Hardy"], "Golding published the novel in 1954."),
 ("tmcq", 19, "easy", "The boys in Lord of the Flies use a conch shell to:",
  ["call meetings and give the holder the right to speak", "carry water", "hunt pigs", "signal ships"],
  "The conch stands for order and democratic rule."),
 ("tmcq", 19, "medium", "In Lord of the Flies, the boys first light a fire with the help of:",
  ["Piggy's glasses", "a matchbox", "two stones", "a lighter from the plane"], "The lenses focus sunlight to start the fire."),
 ("tmcq", 19, "easy", "Who leads the choirboys who become the hunters?",
  ["Jack", "Ralph", "Simon", "Piggy"], "Jack Merridew heads the choir and later the hunters."),
 ("tmcq", 19, "medium", "The 'Lord of the Flies' in the novel is:",
  ["a pig's head stuck on a stick", "a giant insect", "the leader of the boys", "the naval officer"],
  "The fly-covered pig's head is left as an offering to the beast."),
 ("tmcq", 19, "hard", "Who kills Piggy by rolling a rock down on him?",
  ["Roger", "Jack", "Robert", "Maurice"], "Roger releases the boulder, which also smashes the conch."),
 ("tmcq", 19, "medium", "The boys are finally rescued by:",
  ["a naval officer", "a fishing boat", "Piggy's aunt", "an airline pilot"], "A naval officer lands after seeing the smoke of the burning island."),
]

SR = "The Solitary Reaper (William Wordsworth)"
IF = "If (Rudyard Kipling)"
TOYS = "The Toys (Coventry Patmore)"
STAGE = "All the World's a Stage (William Shakespeare)"
DV = "Lines from The Deserted Village (Oliver Goldsmith)"

SHORT = [  # (kind, unit, diff, q, ans, extra)
 # ======================= RTC (reference to the context) =======================
 ("rtc", 3, "medium",
  "Behold her, single in the field,\nYon solitary Highland Lass!\nReaping and singing by herself;\nStop here, or gently pass!\n"
  "Alone she cuts and binds the grain,\nAnd sings a melancholy strain;\nO listen! for the Vale profound\nIs overflowing with the sound.",
  "Reference: The Solitary Reaper by William Wordsworth. Context: on a tour of the Scottish Highlands the poet sees a girl "
  "working alone in a field and singing; her song, though he cannot understand it, stays in his heart. Explanation: the poet "
  "asks the reader to look at the lonely Highland girl who reaps and sings by herself, and to stop or pass quietly so as not to "
  "disturb her. She cuts and ties the corn alone and sings a sad tune; the deep valley is filled with her voice. Key points: "
  "solitude, harmony of nature and labour, power of music, sad (melancholy) tone.",
  {"title": SR}),
 ("rtc", 3, "hard",
  "Will no one tell me what she sings?--\nPerhaps the plaintive numbers flow\nFor old, unhappy, far-off things,\nAnd battles long ago:\n"
  "Or is it some more humble lay,\nFamiliar matter of to-day?\nSome natural sorrow, loss, or pain,\nThat has been, and may be again?",
  "Reference: The Solitary Reaper by William Wordsworth. Context: the poet hears a Highland girl singing in a language he does "
  "not know. Explanation: he wonders what her song is about. Perhaps it is a sad song about old unhappy events and battles of "
  "the distant past; or it may be a simple song about everyday life, some ordinary grief, loss or pain that people have felt "
  "before and will feel again. Points: 'plaintive numbers' = sad verses; 'lay' = song; the mystery of the song increases its "
  "charm; universal human sorrow.",
  {"title": SR}),
 ("rtc", 6, "medium",
  "If you can keep your head when all about you\nAre losing theirs and blaming it on you,\nIf you can trust yourself when all men doubt you,\n"
  "But make allowance for their doubting too;\nIf you can wait and not be tired by waiting,\nOr being lied about, don't deal in lies,\n"
  "Or being hated, don't give way to hating,\nAnd yet don't look too good, nor talk too wise:",
  "Reference: If by Rudyard Kipling. Context: a father lists the qualities his son needs to become a complete man. "
  "Explanation: stay calm when others panic and blame you; believe in yourself when others doubt you, yet understand why they "
  "doubt; be patient; do not answer lies with lies or hatred with hatred; and do not show off your goodness or wisdom. Points: "
  "self-control, self-confidence balanced with humility, patience, honesty, tolerance.",
  {"title": IF}),
 ("rtc", 6, "hard",
  "If you can make one heap of all your winnings\nAnd risk it on one turn of pitch-and-toss,\nAnd lose, and start again at your beginnings\n"
  "And never breathe a word about your loss;\nIf you can force your heart and nerve and sinew\nTo serve your turn long after they are gone,\n"
  "And so hold on when there is nothing in you\nExcept the Will which says to them: 'Hold on!'",
  "Reference: If by Rudyard Kipling. Context: the poet advises his son on the virtues of a true man. Explanation: a man should "
  "have the courage to risk all he has gained; if he loses, he should begin again from the start without complaining. He should "
  "drive his tired body to keep working when its strength is gone, holding on by will-power alone. Points: courage, risk-taking, "
  "silence about losses, perseverance, strength of will ('pitch-and-toss' = a gambling game, here a single risk).",
  {"title": IF}),
 ("rtc", 9, "medium",
  "My little Son, who look'd from thoughtful eyes\nAnd moved and spoke in quiet grown-up wise,\nHaving my law the seventh time disobey'd,\n"
  "I struck him, and dismiss'd\nWith hard words and unkiss'd,\nHis Mother, who was patient, being dead.",
  "Reference: The Toys by Coventry Patmore. Context: a widowed father punishes his little son and later regrets it. Explanation: "
  "the poet describes his serious, thoughtful son who behaved like a grown-up. When the boy disobeyed him for the seventh time, "
  "the father hit him and sent him to bed with harsh words and without a goodnight kiss. The boy's gentle, patient mother was "
  "dead, so there was no one to soften the father's anger. Points: harshness of the father, loneliness of the motherless child, "
  "seeds of the father's repentance.",
  {"title": TOYS}),
 ("rtc", 9, "hard",
  "For, on a table drawn beside his head,\nHe had put, within his reach,\nA box of counters and a red-vein'd stone,\n"
  "A piece of glass abraded by the beach\nAnd six or seven shells,\nA bottle with bluebells\nAnd two French copper coins, ranged there with careful art,\n"
  "To comfort his sad heart.",
  "Reference: The Toys by Coventry Patmore. Context: after punishing his son, the father visits his bed and finds him asleep. "
  "Explanation: beside the boy's head, on a table, the child had neatly arranged his little treasures — counters, a veined stone, "
  "a piece of sea-worn glass, some shells, a bottle of bluebells and two copper coins — to console himself in his sorrow. The sight "
  "moves the father to tears. Points: innocence of the child, simple toys as comfort, the father's realisation and pity; leads to "
  "the comparison between man's 'toys' and God's mercy.",
  {"title": TOYS}),
 ("rtc", 12, "easy",
  "All the world's a stage,\nAnd all the men and women merely players:\nThey have their exits and their entrances;\n"
  "And one man in his time plays many parts,\nHis acts being seven ages. At first the infant,\nMewling and puking in the nurse's arms.",
  "Reference: All the World's a Stage, from Shakespeare's As You Like It (Act II, Scene VII), spoken by Jaques. Context: Jaques "
  "describes human life as a play in seven acts. Explanation: the world is like a theatre and people are actors who enter at "
  "birth and leave at death; each person plays several roles in life, which has seven stages. The first is the infant, who "
  "cries and is sick in the nurse's arms. Points: extended metaphor of the stage, helplessness of infancy, brevity of life.",
  {"title": STAGE}),
 ("rtc", 12, "hard",
  "Full of strange oaths and bearded like the pard,\nJealous in honour, sudden and quick in quarrel,\nSeeking the bubble reputation\n"
  "Even in the cannon's mouth. And then the justice,\nIn fair round belly with good capon lined,\nWith eyes severe and beard of formal cut,\n"
  "Full of wise saws and modern instances;",
  "Reference: All the World's a Stage (As You Like It, Shakespeare). Context: Jaques is describing the seven ages of man; these "
  "lines show the fourth (soldier) and fifth (justice). Explanation: the soldier swears strange oaths, has a bristly beard like a "
  "leopard, is touchy about his honour and quick to fight, and risks his life even before the cannon for fame that bursts like a "
  "bubble. The justice is well fed and fat, stern-eyed, with a neatly trimmed beard, full of wise sayings and everyday examples. "
  "Points: 'pard' = leopard, 'bubble reputation' = empty fame, 'capon' = fattened chicken (bribes hinted), 'saws' = proverbs.",
  {"title": STAGE}),
 ("rtc", 18, "medium",
  "Sweet Auburn! loveliest village of the plain,\nWhere health and plenty cheer'd the labouring swain,\nWhere smiling spring its earliest visit paid,\n"
  "And parting summer's lingering blooms delay'd:\nDear lovely bowers of innocence and ease,\nSeats of my youth, when every sport could please,\n"
  "How often have I loiter'd o'er thy green,\nWhere humble happiness endear'd each scene!",
  "Reference: Lines from The Deserted Village by Oliver Goldsmith. Context: the poet remembers the happy past of his village, "
  "now deserted. Explanation: Auburn was the loveliest village of the plain, where the hard-working farmer enjoyed health and "
  "plenty; spring came early and summer flowers stayed long. Its shady places were full of innocence and peace; there the poet "
  "spent his youth enjoying every game and wandering over the green, where simple happiness made every scene dear. Points: "
  "nostalgia, rural simplicity, personification of spring and summer, 'swain' = peasant.",
  {"title": DV}),
 ("rtc", 18, "hard",
  "Ill fares the land, to hastening ills a prey,\nWhere wealth accumulates, and men decay:\nPrinces and lords may flourish, or may fade;\n"
  "A breath can make them, as a breath has made:\nBut a bold peasantry, their country's pride,\nWhen once destroy'd, can never be supplied.",
  "Reference: Lines from The Deserted Village by Oliver Goldsmith. Context: after describing the happy village of Auburn, the "
  "poet laments its ruin by the greed of the rich. Explanation: a country suffers fast-growing evils when wealth gathers in a few "
  "hands and the common people decline. Princes and lords rise and fall; a king's word can create them. But the brave peasants, "
  "the pride of a nation, can never be replaced once destroyed. Points: social criticism, contrast of wealth and human welfare, "
  "dignity of the farmer, relevance to unequal societies today.",
  {"title": DV}),
 ("rtc", 18, "hard",
  "The swain mistrustless of his smutted face,\nWhile secret laughter titter'd round the place;\nThe bashful virgin's sidelong looks of love,\n"
  "The matron's glance that would those looks reprove:\nThese were thy charms, sweet village! sports like these\n"
  "With sweet succession, taught e'en toil to please:\nThese round thy bowers their cheerful influence shed,\nThese were thy charms—but all these charms are fled.",
  "Reference: Lines from The Deserted Village by Oliver Goldsmith. Context: the poet recalls the holiday games of Auburn's "
  "villagers before the village was ruined. Explanation: a young peasant, unaware that his face had been blackened in fun, made "
  "everyone laugh quietly; a shy girl cast loving side-glances, and an older woman looked at her to check her. Such innocent "
  "pleasures, one after another, made even hard work pleasant and spread cheer through the village. But all these charms have "
  "now disappeared. Points: humour and innocence of rural life, 'smutted' = blackened, contrast of past joy and present ruin.",
  {"title": DV}),

 # ======================= FSTANZA (paraphrase) =======================
 ("fstanza", 3, "medium",
  "No Nightingale did ever chaunt\nMore welcome notes to weary bands\nOf travellers in some shady haunt,\nAmong Arabian sands:\n"
  "A voice so thrilling ne'er was heard\nIn spring-time from the Cuckoo-bird,\nBreaking the silence of the seas\nAmong the farthest Hebrides.",
  "Paraphrase: Never did a nightingale sing sweeter notes to tired groups of travellers resting in some shady place in the "
  "Arabian desert. Never was such a thrilling voice heard from the cuckoo in spring, breaking the silence of the sea among the "
  "distant Hebrides islands. (The girl's song is sweeter and more stirring than both birds.)",
  {"title": SR}),
 ("fstanza", 3, "medium",
  "Whate'er the theme, the Maiden sang\nAs if her song could have no ending;\nI saw her singing at her work,\nAnd o'er the sickle bending;--\n"
  "I listened, motionless and still;\nAnd, as I mounted up the hill,\nThe music in my heart I bore,\nLong after it was heard no more.",
  "Paraphrase: Whatever her song was about, the girl sang as if it would never end. I watched her singing as she worked, bent "
  "over her sickle. I listened without moving. Then, as I climbed up the hill, I carried the music in my heart long after I "
  "could no longer hear it.",
  {"title": SR}),
 ("fstanza", 6, "medium",
  "If you can dream—and not make dreams your master;\nIf you can think—and not make thoughts your aim;\nIf you can meet with Triumph and Disaster\n"
  "And treat those two impostors just the same;\nIf you can bear to hear the truth you've spoken\nTwisted by knaves to make a trap for fools,\n"
  "Or watch the things you gave your life to, broken,\nAnd stoop and build 'em up with worn-out tools:",
  "Paraphrase: If you can have dreams without being ruled by them, and think deeply without making thinking your only goal; if "
  "you can face success and failure calmly, treating both as deceivers; if you can tolerate hearing your honest words twisted "
  "by rogues to mislead foolish people, or see your life's work ruined and patiently rebuild it with whatever old tools you "
  "have left —",
  {"title": IF}),
 ("fstanza", 6, "hard",
  "If you can talk with crowds and keep your virtue,\nOr walk with Kings—nor lose the common touch,\nIf neither foes nor loving friends can hurt you,\n"
  "If all men count with you, but none too much;\nIf you can fill the unforgiving minute\nWith sixty seconds' worth of distance run,\n"
  "Yours is the Earth and everything that's in it,\nAnd—which is more—you'll be a Man, my son!",
  "Paraphrase: If you can mix with ordinary crowds without losing your goodness, and keep company with kings without losing your "
  "sympathy for common people; if neither enemies nor dear friends can wound you; if you value everyone but depend on no one too "
  "much; if you can use every precious minute fully, then the whole world will be yours, and, what is greater, you will be a "
  "true man, my son.",
  {"title": IF}),
 ("fstanza", 9, "medium",
  "Then, fearing lest his grief should hinder sleep,\nI visited his bed,\nBut found him slumbering deep,\nWith darken'd eyelids, and their lashes yet\n"
  "From his late sobbing wet.\nAnd I, with moan,\nKissing away his tears, left others of my own;",
  "Paraphrase: Afraid that his sorrow would keep him awake, I went to his bed. But he was fast asleep; his eyelids looked dark "
  "and his lashes were still wet from his recent crying. With a groan, I kissed away his tears and left my own tears on his face.",
  {"title": TOYS}),
 ("fstanza", 9, "hard",
  "And Thou rememberest of what toys\nWe made our joys,\nHow weakly understood\nThy great commanded good,\nThen, fatherly not less\n"
  "Than I whom Thou hast moulded from the clay,\nThou'lt leave Thy wrath, and say,\n\"I will be sorry for their childishness.\"",
  "Paraphrase: (O God,) when You remember what petty things we took delight in, and how poorly we understood the great good You "
  "commanded, then, with no less a father's love than mine, though You made me from clay, You will set aside Your anger and say, "
  "\"I will pity them for their childish ways.\"",
  {"title": TOYS}),
 ("fstanza", 12, "medium",
  "And then the whining school-boy, with his satchel\nAnd shining morning face, creeping like snail\nUnwillingly to school. And then the lover,\n"
  "Sighing like furnace, with a woeful ballad\nMade to his mistress' eyebrow. Then a soldier,",
  "Paraphrase: Next comes the complaining schoolboy who, with his school bag and freshly washed face, drags himself to school "
  "slowly like a snail. Then comes the young lover, sighing heavily like a furnace and writing a sad love song even about his "
  "beloved's eyebrow. After him comes the soldier.",
  {"title": STAGE}),
 ("fstanza", 12, "hard",
  "And so he plays his part. The sixth age shifts\nInto the lean and slipper'd pantaloon,\nWith spectacles on nose and pouch on side,\n"
  "His youthful hose, well saved, a world too wide\nFor his shrunk shank; and his big manly voice,\nTurning again toward childish treble, pipes\n"
  "And whistles in his sound. Last scene of all,",
  "Paraphrase: Thus the judge plays his role. In the sixth stage man becomes a thin old man in slippers, with glasses on his nose "
  "and a purse at his side. The stockings he wore in youth, carefully kept, are now far too loose for his shrunken legs, and his "
  "deep manly voice turns back into a thin childish one that squeaks and whistles. Then comes the last stage of all.",
  {"title": STAGE}),
 ("fstanza", 18, "medium",
  "How often have I paus'd on every charm,\nThe shelter'd cot, the cultivated farm,\nThe never-failing brook, the busy mill,\n"
  "The decent church that topt the neighbouring hill,\nThe hawthorn bush, with seats beneath the shade,\nFor talking age and whisp'ring lovers made!",
  "Paraphrase: How often did I stop to admire each lovely sight of the village: the cottage sheltered by trees, the well-tilled "
  "farm, the stream that never dried up, the busy mill, the simple church on top of the nearby hill, and the hawthorn bush with "
  "seats in its shade, where old people chatted and young lovers whispered.",
  {"title": DV}),
 ("fstanza", 18, "medium",
  "How often have I blest the coming day,\nWhen toil remitting lent its turn to play,\nAnd all the village train, from labour free,\n"
  "Led up their sports beneath the spreading tree;\nWhile many a pastime circled in the shade,\nThe young contending as the old survey'd;\n"
  "And many a gambol frolick'd o'er the ground,\nAnd sleights of art and feats of strength went round;",
  "Paraphrase: How often I welcomed the holiday, when work stopped and gave way to play. Free from labour, all the villagers "
  "gathered under the wide tree for their games. Many sports went on in the shade: the young competed while the old watched. "
  "There was much merry jumping about on the ground, and tricks of skill and displays of strength passed from one to another.",
  {"title": DV}),
 ("fstanza", 18, "hard",
  "And still, as each repeated pleasure tir'd,\nSucceeding sports the mirthful band inspir'd;\nThe dancing pair that simply sought renown\n"
  "By holding out to tire each other down:",
  "Paraphrase: Whenever one game, played again and again, became tiresome, a new one took its place and kept the cheerful "
  "group lively; for example, a couple danced, seeking simple fame by trying to outlast each other until one of them grew tired.",
  {"title": DV}),

 # ======================= GRAM12: narration + pairs of words =======================
 ("gram12", 20, "medium",
  "(a) Change the following sentences into indirect narration:\n"
  "(i) He said to me, \"I am writing a letter.\"\n(ii) She said, \"I visited Swat last year.\"\n"
  "(iii) The teacher said to Ali, \"Why are you late?\"\n(iv) Father said to his son, \"Work hard.\"\n"
  "(v) He said, \"What a beautiful scene it is!\"\n"
  "(b) Use the following pairs of words in sentences to show the difference in meaning:\n"
  "(i) Affect – Effect (ii) Accept – Except (iii) Dairy – Diary (iv) Lose – Loose (v) Principal – Principle",
  "(a) (i) He told me that he was writing a letter. (ii) She said that she had visited Swat the previous year. (iii) The teacher "
  "asked Ali why he was late. (iv) Father advised his son to work hard. (v) He exclaimed with joy that it was a very beautiful "
  "scene. (b) Affect = influence (verb); effect = result (noun). Accept = take willingly; except = leaving out. Dairy = place "
  "where milk products are made; diary = daily record book. Lose = fail to keep; loose = not tight. Principal = head of a "
  "college; principle = rule or belief. (1 mark per sentence; each pair must show both meanings.)",
  {}),
 ("gram12", 20, "medium",
  "(a) Change the following sentences into indirect narration:\n"
  "(i) She said, \"I can speak three languages.\"\n(ii) He said to me, \"Have you finished your work?\"\n"
  "(iii) The officer said to the soldiers, \"Do not leave your posts.\"\n(iv) Ahmad said, \"I will go to Peshawar tomorrow.\"\n"
  "(v) She said, \"May Allah bless you, my son!\"\n"
  "(b) Use the following pairs of words in sentences to show the difference in meaning:\n"
  "(i) Advice – Advise (ii) Brake – Break (iii) Cite – Site (iv) Complement – Compliment (v) Stationary – Stationery",
  "(a) (i) She said that she could speak three languages. (ii) He asked me if I had finished my work. (iii) The officer ordered "
  "the soldiers not to leave their posts. (iv) Ahmad said that he would go to Peshawar the next day. (v) She prayed that Allah "
  "might bless her son. (b) Advice = counsel (noun); advise = give counsel (verb). Brake = device that stops a vehicle; break = "
  "to smash. Cite = quote as evidence; site = place. Complement = something that completes; compliment = praise. Stationary = "
  "not moving; stationery = writing materials.",
  {}),
 ("gram12", 20, "hard",
  "(a) Change the following sentences into indirect narration:\n"
  "(i) The stranger said to me, \"Where is the post office?\"\n(ii) He said, \"I have been waiting here for two hours.\"\n"
  "(iii) The mother said to her daughter, \"Please help me in the kitchen.\"\n(iv) Sana said, \"Alas! I have failed.\"\n"
  "(v) The boy said, \"Honesty is the best policy.\"\n"
  "(b) Use the following pairs of words in sentences to show the difference in meaning:\n"
  "(i) Canon – Cannon (ii) Council – Counsel (iii) Eminent – Imminent (iv) Human – Humane (v) Wander – Wonder",
  "(a) (i) The stranger asked me where the post office was. (ii) He said that he had been waiting there for two hours. "
  "(iii) The mother requested her daughter to help her in the kitchen. (iv) Sana exclaimed with sorrow that she had failed. "
  "(v) The boy said that honesty is the best policy (universal truth, tense unchanged). (b) Canon = rule or law; cannon = big gun. "
  "Council = group of advisers; counsel = advice / lawyer. Eminent = famous; imminent = about to happen. Human = of people; humane "
  "= kind. Wander = roam; wonder = feel surprise or curiosity.",
  {}),
 ("gram12", 20, "medium",
  "(a) Change the following sentences into indirect narration:\n"
  "(i) He said, \"My brother is a doctor.\"\n(ii) The guide said to the tourists, \"Do you want to see the fort?\"\n"
  "(iii) The captain said, \"Let us start the match.\"\n(iv) She said to me, \"You must not waste water.\"\n"
  "(v) They said, \"We were playing cricket yesterday.\"\n"
  "(b) Use the following pairs of words in sentences to show the difference in meaning:\n"
  "(i) Beside – Besides (ii) Coarse – Course (iii) Desert – Dessert (iv) Quiet – Quite (v) Weather – Whether",
  "(a) (i) He said that his brother was a doctor. (ii) The guide asked the tourists whether they wanted to see the fort. "
  "(iii) The captain proposed that they should start the match. (iv) She told me that I must not waste water. (v) They said that "
  "they had been playing cricket the day before. (b) Beside = next to; besides = in addition to. Coarse = rough; course = path or "
  "programme of study. Desert = dry sandy land; dessert = sweet dish. Quiet = silent; quite = completely / fairly. Weather = state "
  "of the atmosphere; whether = if.",
  {}),
 ("gram12", 20, "hard",
  "(a) Change the following sentences into indirect narration:\n"
  "(i) The doctor said to the patient, \"Take this medicine twice a day.\"\n(ii) Hina said to her friend, \"Will you come to my party?\"\n"
  "(iii) He said, \"I saw this film last week.\"\n(iv) The beggar said, \"May you live long, sir!\"\n"
  "(v) The old man said to the boys, \"Don't climb that tree.\"\n"
  "(b) Use the following pairs of words in sentences to show the difference in meaning:\n"
  "(i) Aisle – Isle (ii) Berth – Birth (iii) Elicit – Illicit (iv) Personal – Personnel (v) Vain – Vein",
  "(a) (i) The doctor advised the patient to take that medicine twice a day. (ii) Hina asked her friend if she would come to her "
  "party. (iii) He said that he had seen that film the week before. (iv) The beggar prayed respectfully that the gentleman might "
  "live long. (v) The old man forbade the boys to climb that tree. (b) Aisle = passage between rows of seats; isle = small island. Berth = sleeping place on a train or ship; birth = being born. Elicit = draw "
  "out; illicit = unlawful. Personal = private; personnel = staff. Vain = proud / useless; vein = blood vessel.",
  {}),
 ("gram12", 20, "medium",
  "(a) Change the following sentences into indirect narration:\n"
  "(i) Ali said, \"I am going to the library now.\"\n(ii) The teacher said to the class, \"Open your books.\"\n"
  "(iii) She said to him, \"Which book do you like most?\"\n(iv) He said, \"Hurrah! We have won the match.\"\n"
  "(v) Saima said, \"I had already eaten.\"\n"
  "(b) Use the following pairs of words in sentences to show the difference in meaning:\n"
  "(i) Bear – Bare (ii) Fair – Fare (iii) Hole – Whole (iv) Peace – Piece (v) Steal – Steel",
  "(a) (i) Ali said that he was going to the library then. (ii) The teacher ordered the class to open their books. (iii) She asked "
  "him which book he liked most. (iv) He exclaimed with joy that they had won the match. (v) Saima said that she had already eaten. "
  "(b) Bear = carry / an animal; bare = uncovered. Fair = just / a funfair; fare = money for a journey. Hole = gap; whole = complete. "
  "Peace = calm; piece = part. Steal = take dishonestly; steel = hard metal.",
  {}),

 # ======================= TPROSE (prose lessons) =======================
 ("tprose", 1, "medium", "How can the Seerat-e-Tayyiba guide the Muslim youth of today? Discuss with reference to the lesson 'Seerat-e-Tayyiba and the Muslim Youth'.",
  "Points: the Holy Prophet (PBUH) as a complete model (Uswa-e-Hasana); truthfulness and trustworthiness (Sadiq, Amin) from youth; "
  "hard work, honest trade, kindness to elders, the poor and orphans; seeking knowledge; trust in young companions (e.g. Hazrat "
  "Usama bin Zaid, Hazrat Ali RA); self-discipline and good character; avoiding drugs, idleness and blind imitation; serving the "
  "nation; conclusion — following the Seerah brings success in both worlds.", {}),
 ("tprose", 2, "medium", "What was the Quaid-e-Azam's vision of Pakistan? Explain with reference to the lesson 'Jinnah's Vision of Pakistan'.",
  "Points: a democratic welfare state based on Islamic principles of equality, justice and brotherhood; address to the Constituent "
  "Assembly, 11 August 1947; equal rights and religious freedom for all citizens, minorities protected; duty of the government to "
  "maintain law and order; war on bribery, corruption, black-marketing, nepotism and jobbery; unity, faith, discipline; "
  "conclusion — relevance of his vision for Pakistan today.", {}),
 ("tprose", 4, "easy", "Describe the main features of Pakistani truck art and explain why it is regarded as a part of our cultural identity.",
  "Points: trucks and buses decorated with bright paint, mirror and metal work (chamak patti), wood carving, chains and bells; "
  "motifs — birds, flowers, landscapes, heroes, verses and sayings; centres of the craft (workshops in Karachi, Rawalpindi, "
  "Peshawar, etc.); drivers' pride, a 'home on wheels'; skill passed down in families; international recognition and use in "
  "fashion and design; conclusion — a living folk art reflecting the culture and emotions of ordinary people.", {}),
 ("tprose", 5, "medium", "Write a summary of 'The Last Leaf' and explain its relevance to our society.",
  "Points: Sue and Johnsy, young artists in Greenwich Village; Johnsy falls ill with pneumonia and loses the will to live; she "
  "believes she will die when the last ivy leaf falls; Sue tells old Behrman, a failed painter; on a stormy night the last leaf "
  "seems to survive; Johnsy regains hope and recovers; Behrman dies of pneumonia — he had painted the leaf on the wall in the storm, "
  "his masterpiece. Relevance: power of hope and will-power, selfless sacrifice, true friendship, care for neighbours and the sick.", {}),
 ("tprose", 5, "hard", "Sketch the character of old Behrman in 'The Last Leaf'. Why is his last painting called his masterpiece?",
  "Points: an old, unsuccessful painter who always talked of a masterpiece he would paint; rough and hard-drinking on the outside, "
  "kind and protective inside; cared for the two young artists; scorned Johnsy's 'foolish' fancy yet acted to save her; painted the "
  "leaf on a cold, stormy night and caught pneumonia; died for another's life. Masterpiece because it looked real, restored "
  "Johnsy's will to live and was an act of supreme sacrifice.", {}),
 ("tprose", 7, "medium", "What is the Hubble Space Telescope? Describe its importance for our understanding of the universe.",
  "Points: a large telescope in orbit around the Earth, launched in 1990 (NASA with the European Space Agency), named after "
  "astronomer Edwin Hubble; works above the atmosphere, so images are sharp; early mirror fault corrected by astronauts in a "
  "servicing mission; contributions — images of distant galaxies, help in measuring the age and expansion of the universe, study "
  "of black holes, birth of stars and planets; conclusion — a window on the universe and an example of scientific cooperation.", {}),
 ("tprose", 8, "medium", "Give a brief account of the Battle of Uhud and the lessons we learn from it.",
  "Points: fought in 3 A.H. near Madinah; Quraysh (about 3,000) came to avenge Badr; Muslims about 700 after Abdullah bin Ubayy "
  "withdrew; archers posted on a hill under Hazrat Abdullah bin Jubair with strict orders; early Muslim success; most archers left "
  "for booty; Khalid bin Walid attacked from behind; Hazrat Hamza martyred, the Holy Prophet (PBUH) wounded. Lessons: obedience "
  "to the leader, discipline, avoiding greed, patience in hardship, steadfastness, danger of hypocrites.", {}),
 ("tprose", 10, "medium", "What are the causes and effects of gender inequality in our society? How can it be reduced?",
  "Points: meaning; causes — customs, lack of education, poverty, early marriage, misinterpretation of religion; effects — low "
  "literacy of women, poor health of mothers and children, loss of half the nation's talent, slower economic growth; Islam's "
  "teaching of equal dignity and rights (education, property, inheritance); remedies — girls' education, legal protection, "
  "awareness, job opportunities, changing attitudes; conclusion.", {}),
 ("tprose", 11, "easy", "Why is Jahangir Khan called 'the Conqueror'? Describe the qualities that made him a great sportsman.",
  "Points: born 1963 in Karachi into a squash family (father Roshan Khan); weak health as a child; youngest World Open champion "
  "in 1981; unbeaten for about five and a half years (over 500 matches); ten British Open titles in a row (1982–1991); six World "
  "Open titles. Qualities: hard training, fitness, determination after his brother Torsam's death, discipline, humility, "
  "sportsmanship; brought honour to Pakistan; lesson for youth.", {}),
 ("tprose", 13, "medium", "Why is technical education necessary for the progress of Pakistan? Discuss with reference to the lesson.",
  "Points: meaning of technical and vocational education; needs of industry, agriculture and modern technology; reduces "
  "unemployment and dependence on foreign experts; self-employment and small business; earning abroad for skilled workers; "
  "attitude problem — preference for white-collar jobs; need for more polytechnics, modern labs and links with industry; "
  "conclusion — skilled hands build strong nations.", {}),
 ("tprose", 14, "hard", "Describe the scene at Lingkuan Gorge and explain what the story teaches us about devotion to duty.",
  "Points: setting — a remote mountain gorge in China where a railway is being built; harsh weather and dangerous terrain; "
  "the narrator stays among the railway builders; workers carry on their hard and risky work day and night; even their "
  "families, children included, share their patience and pride in the work; the narrator is moved by their spirit. Lessons: devotion to duty, sacrifice for "
  "national progress, collective effort, dignity of labour.", {}),
 ("tprose", 16, "easy", "Describe some of the important tourist attractions of Pakistan. How can tourism help our economy?",
  "Points: northern areas — Swat, Kalam, Malam Jabba, Kaghan and Naran, Lake Saiful Muluk, Chitral and the Kalash valleys, "
  "Shandur, Hunza, K2 and other peaks; historical sites — Taxila, Mohenjo-daro, Takht-i-Bahi, Lahore Fort, Badshahi Mosque, Khyber "
  "Pass; beaches and deserts; benefits — foreign exchange, jobs, local business, cultural exchange, a soft image of Pakistan; "
  "needs — roads, hotels, security, cleanliness, promotion.", {}),
 ("tprose", 17, "medium", "Write a summary of 'Désirée's Baby' and comment on its ending.",
  "Points: Désirée, a foundling adopted by the Valmondés, marries Armand Aubigny of L'Abri; their baby is born and Armand is "
  "happy at first; later the baby shows signs of mixed race; Armand turns cold and accuses Désirée; she goes away with the "
  "baby into the bayou and never returns; Armand burns her belongings and finds a letter from his mother revealing that he himself "
  "is of Black descent. Ending: ironic twist, exposes racial prejudice, pride and cruelty; Armand's guilt and the innocent "
  "victims.", {}),
 ("tprose", 17, "hard", "Discuss the theme of racial prejudice in 'Désirée's Baby'. Who is to blame for the tragedy?",
  "Points: slave-owning Louisiana society; value placed on 'pure' white descent; Armand's harsh treatment of slaves; his love "
  "changes into hatred when he suspects Désirée; Madame Valmondé's love unchanged; irony — Armand's own mother was of Black "
  "descent; blame lies on Armand's pride and cruelty and on the prejudiced society; message — judge people by character, not race.", {}),

 # ======================= NOVEL: Lord of the Flies =======================
 ("novel", 19, "medium", "Sketch the character of Ralph in 'Lord of the Flies'.",
  "Points: fair-haired, sensible boy chosen as leader by vote; stands for order, democracy and civilisation; uses the conch for "
  "meetings; insists on shelters and the signal fire for rescue; friendship with Piggy grows; weaknesses — at times uncertain, "
  "drawn into the killing of Simon; rivalry with Jack; hunted by Jack's tribe at the end; weeps for the loss of innocence and "
  "for Piggy when rescued.", {}),
 ("novel", 19, "medium", "Compare and contrast the characters of Ralph and Jack in 'Lord of the Flies'.",
  "Points: Ralph — elected leader, reason, rules, rescue (signal fire), concern for the group; Jack — choir leader turned hunter, "
  "desire for power, love of hunting and violence, rejects rules, face paint, forms his own tribe at Castle Rock; conflict over "
  "fire vs hunting; Jack's appeal to fear and appetite wins most boys; contrast shows civilisation vs savagery.", {}),
 ("novel", 19, "hard", "What is the significance of the conch in 'Lord of the Flies'?",
  "Points: found by Ralph and Piggy, used to call the first assembly; the holder may speak — symbol of order, free speech and "
  "democratic authority; its power weakens as the boys turn savage; Jack ignores it; it is smashed when Piggy is killed, marking "
  "the total collapse of order and civilisation on the island.", {}),
 ("novel", 19, "hard", "Discuss the theme of civilisation versus savagery in 'Lord of the Flies'.",
  "Points: British schoolboys stranded on an island; early attempt at rules — assemblies, conch, shelters, fire; gradual slide "
  "into savagery — hunting, painted faces, ritual dance, killing of Simon and Piggy, hunt for Ralph; Golding's view that evil lies "
  "within human nature and civilisation is a thin cover; the naval officer and the war outside show adult savagery too.", {}),
 ("novel", 19, "medium", "What is 'the beast' in 'Lord of the Flies'? How does fear of the beast affect the boys?",
  "Points: begins with a little boy's fear of a 'snake-thing'; grows into belief in a beast on the mountain (the dead parachutist); "
  "Simon understands that the beast is inside the boys themselves; Jack uses the fear to gain power and offers the pig's head; "
  "fear drives the boys to savagery and to killing Simon; symbol of inner evil.", {}),
 ("novel", 19, "medium", "Sketch the character of Piggy and explain his role in 'Lord of the Flies'.",
  "Points: fat, asthmatic, wears glasses, mocked by others; most intelligent and rational boy; advises Ralph, values rules and the "
  "conch; his glasses make fire — symbol of science and intellect; physically weak and socially rejected; killed by Roger's "
  "boulder along with the conch; his death marks the end of reason on the island.", {}),
 ("novel", 19, "hard", "Discuss the role of Simon in 'Lord of the Flies'.",
  "Points: quiet, kind, shy boy who helps the littluns and builds shelters; often alone in nature; faints and is seen as odd; "
  "his vision of the pig's head ('Lord of the Flies') shows him that the beast is within the boys; discovers the dead "
  "parachutist and runs to tell the truth; killed by the frenzied boys in the dance; symbol of goodness and spiritual insight; "
  "a Christ-like figure.", {}),

 # ======================= ESSAYS (unit 22) =======================
 ("essay", 22, "easy", "The Importance of Education",
  "Outline: introduction — education as the light of life; Islam's stress on knowledge; role in personal growth and character; "
  "economic progress and jobs; education of women; problems in Pakistan — low literacy, dropouts, poor facilities; remedies — "
  "more schools, trained teachers, technical education; conclusion.", {}),
 ("essay", 22, "medium", "Climate Change and Pakistan",
  "Outline: meaning of climate change; causes — greenhouse gases, deforestation; effects on Pakistan — floods (e.g. 2022), "
  "heatwaves, melting glaciers, water shortage, crop loss; Pakistan's small share in emissions but high risk; remedies — "
  "tree plantation, clean energy, water storage, awareness; role of individuals; conclusion.", {}),
 ("essay", 22, "medium", "The Role of Youth in Nation Building",
  "Outline: youth as the majority of Pakistan's population; energy and ideas; education and skills; honesty and discipline; "
  "social work and volunteering; avoiding drugs and negative use of social media; examples from history (Pakistan Movement); "
  "need for opportunities and guidance; conclusion.", {}),
 ("essay", 22, "medium", "Uses and Abuses of Social Media",
  "Outline: introduction; uses — communication, learning, business, awareness, voice to the people; abuses — fake news, waste of "
  "time, addiction, cyberbullying, loss of privacy, effect on studies and health; responsible use; role of parents and teachers; "
  "conclusion.", {}),
 ("essay", 22, "hard", "Corruption: Causes and Cures",
  "Outline: meaning; forms — bribery, nepotism, misuse of power; causes — weak accountability, poverty, greed, lack of moral "
  "education; effects — injustice, poverty, loss of trust, slow development; the Quaid's warning against corruption; cures — "
  "strong laws, transparency, merit, e-governance, moral and religious teaching; conclusion.", {}),
 ("essay", 22, "easy", "My Favourite Personality",
  "Outline: introducing the personality (e.g. the Quaid-e-Azam, Allama Iqbal, Abdul Sattar Edhi); early life; achievements; "
  "qualities that inspire — honesty, hard work, service; lessons for students; conclusion.", {}),
 ("essay", 22, "medium", "Load-Shedding and the Energy Crisis in Pakistan",
  "Outline: introduction; causes — demand above supply, expensive oil-based power, line losses and theft, circular debt; effects "
  "— industry, jobs, students, daily life; solutions — hydropower and dams, solar and wind energy, saving electricity, better "
  "management; conclusion.", {}),
 ("essay", 22, "medium", "Science and Technology in Our Daily Life",
  "Outline: introduction; blessings — medicine, transport, communication, computers and the internet, agriculture; dangers — "
  "pollution, weapons, unemployment from machines, over-dependence; need for wise use; Muslims' past contribution to science; "
  "conclusion.", {}),
 ("essay", 22, "hard", "The Problem of Unemployment in Pakistan",
  "Outline: introduction; causes — population growth, a defective education system, lack of technical skills, slow industrial "
  "growth, corruption and nepotism; effects — poverty, crime, frustration, brain drain; remedies — technical and vocational "
  "training, small industries, agriculture-based industry, loans for youth, merit; conclusion.", {}),
 ("essay", 22, "easy", "A Visit to a Historical Place",
  "Outline: introduction — the place (e.g. Takht-i-Bahi, Lahore Fort, Taxila); the journey; description of what was seen; its "
  "history and importance; feelings and lessons learnt; need to protect our heritage; conclusion.", {}),
 ("essay", 22, "medium", "Pollution: A Global Threat",
  "Outline: meaning; kinds — air, water, land, noise; causes — industry, vehicles, plastics, waste; effects on health and nature; "
  "smog in Pakistani cities; remedies — laws, clean fuel, recycling, tree plantation, public awareness; conclusion.", {}),
 ("essay", 22, "hard", "Women's Role in the Development of Pakistan",
  "Outline: introduction; women in the Pakistan Movement (e.g. Fatima Jinnah); women in education, health, business, sports, "
  "armed forces and politics; obstacles — illiteracy, customs, harassment; rights in Islam and the Constitution; steps for "
  "empowerment; conclusion.", {}),
 ("essay", 22, "medium", "Sports and Their Importance",
  "Outline: introduction; physical health, mental freshness; discipline, teamwork, sportsmanship; national honour (squash, "
  "hockey, cricket heroes); careers in sport; neglect of sports in schools; need for grounds and coaching; conclusion.", {}),
]

# ======================= UNSEEN PASSAGES (unit 21, original) =======================
SHORT += [
 ("fpassage", 21, "medium",
  "Pakistan is often described as an agricultural country, and water is the blood that keeps its farms alive. The great Indus "
  "river system, fed by the glaciers of the Himalaya, Karakoram and Hindu Kush, waters millions of acres of land. Yet experts now "
  "warn that Pakistan is fast moving towards a serious shortage of water. Seventy years ago each citizen had more than five "
  "thousand cubic metres of water a year; today the figure has fallen to around a fifth of that, and it continues to drop.\n\n"
  "Several causes lie behind this decline. The population has grown rapidly, and every new mouth needs water to drink and food "
  "that needs water to grow. Our methods of irrigation are old and wasteful: water flows through unlined canals and floods whole "
  "fields, so a large part of it soaks into the ground or evaporates before it reaches the roots of the crops. In the cities, "
  "leaking pipes and careless habits waste huge quantities every day. At the same time we have built too few reservoirs, so much "
  "of the monsoon rain rushes into the sea instead of being stored for the dry months.\n\n"
  "Climate change has made matters worse. Rising temperatures are melting glaciers faster than before, which may bring floods in "
  "the short term but less water in the long run. Rainfall has also become less predictable, with droughts in some years and "
  "destructive floods in others.\n\n"
  "The problem, however, is not beyond solution. Lining canals, using drip and sprinkler irrigation, and growing crops that need "
  "less water can save a great deal. New dams and small ponds can store rainwater, while treated waste water can be used for "
  "parks and industry. Above all, every citizen must learn to respect water. Closing a running tap, repairing a leaking pipe and "
  "washing a car with a bucket instead of a hose may seem small acts, but when millions of people adopt them, they can secure the "
  "future of a whole nation.",
  "1. Because agriculture depends on it; water keeps the farms alive. 2. The glaciers of the Himalaya, Karakoram and Hindu Kush. "
  "3. Rapid population growth; old, wasteful irrigation; leaking city pipes and careless use; too few reservoirs. 4. Unlined canals "
  "and flood irrigation let water soak away or evaporate. 5. Faster-melting glaciers (floods now, less water later) and "
  "unpredictable rain — droughts and floods. 6. Lining canals, drip/sprinkler irrigation, low-water crops, dams and ponds, reuse "
  "of treated water, saving water at home. 7. Reservoirs = places where water is stored; predictable = that can be known in "
  "advance; secure = make safe. 8. Title: 'Pakistan's Growing Water Crisis' / 'Save Water, Save Pakistan'. Summary: Pakistan faces "
  "a water shortage caused by population growth, waste and climate change, but better irrigation, storage and careful habits can "
  "solve it.",
  {"qs": ["Why is water called the 'blood' of Pakistan's farms?",
          "Where does the Indus river system get its water?",
          "What are the main causes of the decline in water available per person?",
          "How is water wasted in irrigation, according to the passage?",
          "How has climate change affected Pakistan's water supply?",
          "What steps does the writer suggest to overcome the shortage?",
          "Give the meanings of the following words as used in the passage: reservoirs, predictable, secure.",
          "Suggest a suitable title for the passage and summarise it in two or three sentences."],
   "title": "Pakistan's Water Crisis"}),
 ("fpassage", 21, "medium",
  "In a small room in the old quarter of Karachi, a young man once opened a free dispensary with a few medicines and a great deal "
  "of determination. His name was Abdul Sattar Edhi, and that modest beginning grew into one of the largest welfare organisations "
  "in the world. When he died in 2016, the whole nation mourned him, and he was given a state funeral, an honour usually reserved "
  "for presidents and generals.\n\n"
  "Edhi's childhood shaped his life. His mother suffered from a long illness, and as a boy he nursed her with patience until her "
  "death. This experience taught him how lonely and helpless the sick and the poor can feel when no one cares for them. He "
  "decided that he would spend his life serving such people, whoever they were.\n\n"
  "Over the years the Edhi Foundation built a network of ambulances that reached every corner of the country. It set up homes "
  "for orphans, shelters for the elderly and the mentally ill, and centres where abandoned babies could be left safely instead of "
  "being thrown away. Edhi's volunteers buried unclaimed bodies with dignity and rushed to help victims of bomb blasts, floods and "
  "earthquakes. Remarkably, Edhi refused to accept money from governments, preferring to depend on the small donations of ordinary "
  "citizens. He believed that people would give generously if they trusted that every rupee would reach the needy.\n\n"
  "What made Edhi truly great was his simplicity. He owned only a couple of plain outfits, slept in a small room beside his office "
  "and ate simple food. He never asked about the religion, caste or language of anyone who needed help. For him, humanity was the "
  "only identity that mattered.\n\n"
  "Edhi's life teaches us that one does not need wealth or power to change the world. A sincere heart, hard work and the courage "
  "to begin, even with very little, can light a lamp that shines for generations.",
  "1. He opened a free dispensary in a small room in Karachi with a few medicines. 2. A state funeral, an honour usually given to "
  "presidents and generals. 3. Nursing his sick mother taught him how helpless the sick and poor feel; he resolved to serve them. "
  "4. Ambulance network, homes for orphans, the elderly and mentally ill, cradles for abandoned babies, burial of unclaimed bodies, "
  "disaster relief. 5. He wanted to depend on ordinary citizens' small donations and believed people give when they trust that "
  "money reaches the needy. 6. Few clothes, a small room beside his office, simple food; he helped everyone regardless of religion, "
  "caste or language. 7. Modest = small/simple; abandoned = left alone without care; dignity = respect. 8. Title: 'Edhi: A Servant "
  "of Humanity'. Lesson: sincerity, hard work and courage, not wealth, change the world.",
  {"qs": ["How did Abdul Sattar Edhi begin his welfare work?",
          "What honour was given to Edhi at his death, and why was it unusual?",
          "How did Edhi's childhood shape his life?",
          "Name the different services provided by the Edhi Foundation.",
          "Why did Edhi refuse money from governments?",
          "Give two examples of Edhi's simplicity and fairness.",
          "Give the meanings of the following words as used in the passage: modest, abandoned, dignity.",
          "Suggest a suitable title for the passage and state the lesson it teaches."],
   "title": "Abdul Sattar Edhi"}),
 ("fpassage", 21, "hard",
  "Few creatures are as busy, or as useful, as the honeybee. A single colony may contain tens of thousands of bees, yet it works "
  "like one well-organised body. At its heart lives the queen, whose only task is to lay eggs, sometimes more than a thousand in a "
  "day. Around her are the drones, the male bees, whose purpose is to mate with a queen. The great majority of the colony, however, "
  "are the workers, all of them female, and it is they who keep the hive alive.\n\n"
  "A worker bee's life is short but full. In her first weeks she stays inside the hive, cleaning cells, feeding the young, building "
  "wax combs and guarding the entrance. Only later does she fly out to collect nectar and pollen from flowers. When she discovers a "
  "rich patch of flowers, she returns to the hive and performs a remarkable 'waggle dance'. The direction and length of the dance "
  "tell her sisters exactly where the food lies and how far away it is. Scientists who first decoded this dance were astonished to "
  "find such precise communication in an insect.\n\n"
  "The value of bees goes far beyond the honey they make. As they move from flower to flower, they carry pollen that allows plants "
  "to produce fruit and seeds. A large share of the crops we eat, including many fruits, vegetables and oil seeds, depend on this "
  "pollination. Without bees, our tables would be much emptier and our food far more expensive.\n\n"
  "Sadly, bee populations in many parts of the world are falling. The heavy use of pesticides, the loss of wild flowers to farms "
  "and buildings, diseases and changes in climate are all to blame. Farmers, governments and ordinary people can help by using "
  "fewer harmful chemicals, planting flowering trees and shrubs, and protecting the natural places where bees live. In saving "
  "the bee, we are, in a very real sense, saving ourselves.",
  "1. Queen — lays eggs; drones — male bees that mate with a queen; workers — female bees that do all the work of the hive. "
  "2. Cleaning cells, feeding the young, building wax combs, guarding the entrance, and later collecting nectar and pollen. "
  "3. To tell other bees the direction and distance of food. 4. Such precise communication was unexpected in an insect. 5. By "
  "carrying pollen they let plants produce fruit and seeds; much of our food depends on it. 6. Pesticides, loss of wild flowers, "
  "diseases, climate change; remedies — fewer chemicals, planting flowers and trees, protecting habitats. 7. Colony = a group "
  "living together; decoded = understood the meaning of; pollination = transfer of pollen. 8. Inference: because human food "
  "supply depends on bees. Title: 'The Busy Bee' / 'Why We Need Bees'.",
  {"qs": ["Name the three kinds of bees in a colony and state the role of each.",
          "What duties does a young worker bee perform inside the hive?",
          "What is the purpose of the 'waggle dance'?",
          "Why were scientists astonished when they decoded the dance?",
          "Explain why bees are valuable apart from producing honey.",
          "Why are bee populations falling, and how can people help?",
          "Give the meanings of the following words as used in the passage: colony, decoded, pollination.",
          "What does the writer mean by saying that in saving the bee we are saving ourselves? Suggest a suitable title."],
   "title": "The Honeybee"}),
 ("fpassage", 21, "medium",
  "Late at night, in thousands of homes across Pakistan, a familiar blue glow lights up young faces. Students who promise "
  "themselves that they will check their phones for just five minutes often find that an hour has slipped away. They scroll "
  "through videos, messages and endless posts, and when they finally put the phone down, sleep refuses to come.\n\n"
  "Doctors explain that this is no accident. The bright light of screens tricks the brain into believing that it is still day. It "
  "reduces the production of melatonin, a natural chemical that tells the body when it is time to rest. At the same time, the "
  "exciting and ever-changing content keeps the mind alert. The result is that many teenagers sleep far less than the eight to "
  "ten hours that experts recommend for their age.\n\n"
  "The effects of this lost sleep are serious. A tired student finds it hard to concentrate in class and remembers less of what "
  "he or she studies. Mood suffers too: lack of sleep makes young people more irritable, anxious and easily upset. Over time, "
  "poor sleep has also been linked with weak immunity, weight gain and headaches. Ironically, the very device that promises to "
  "keep us connected may leave us too tired to enjoy the people around us.\n\n"
  "Fortunately, a few simple habits can make a big difference. Keeping phones out of the bedroom, or at least switching them off "
  "an hour before bed, allows the mind to calm down. Reading a book, offering the Isha prayer and making a plan for the next day "
  "are better ways to end the evening. Going to bed and waking up at the same time every day, even at weekends, trains the body's "
  "inner clock. Technology is a wonderful servant, but it becomes a cruel master when we allow it to steal the rest our bodies "
  "and minds need.",
  "1. Students using phones late at night, losing track of time and then unable to sleep. 2. Screen light makes the brain think "
  "it is day and reduces melatonin; exciting content keeps the mind alert. 3. A natural chemical that tells the body it is time "
  "to rest. 4. Eight to ten hours. 5. Poor concentration and memory, irritability and anxiety, weak immunity, weight gain, "
  "headaches. 6. Phones out of the bedroom or off an hour before bed, reading, prayer, planning, fixed sleep times. 7. Irritable "
  "= easily annoyed; ironically = in a way opposite to what is expected; recommend = advise. 8. Technology helps us when we "
  "control it but harms us when it controls us. Title: 'Screens and Sleep' / 'The Thief of Sleep'.",
  {"qs": ["What situation does the writer describe in the first paragraph?",
          "Why do screens make it difficult to fall asleep?",
          "What is melatonin?",
          "How many hours of sleep do experts recommend for teenagers?",
          "What are the effects of lost sleep on students?",
          "What habits does the writer suggest for better sleep?",
          "Give the meanings of the following words as used in the passage: irritable, ironically, recommend.",
          "Explain the last sentence of the passage and suggest a suitable title."],
   "title": "Screens and Sleep"}),
 ("fpassage", 21, "hard",
  "Winding through some of the highest mountains on Earth, the Karakoram Highway links Pakistan with China across the Khunjerab "
  "Pass, more than four thousand seven hundred metres above sea level. It is often called the Eighth Wonder of the World, and "
  "those who have travelled on it understand why. On one side rise snow-capped peaks; on the other, the road clings to cliffs "
  "above rushing rivers far below.\n\n"
  "Building the highway was a heroic task. Work began in the late 1950s and continued for about twenty years. Engineers and "
  "workers from both countries had to cut through solid rock, often hanging from ropes over deep gorges. Landslides, avalanches "
  "and freezing winters constantly threatened their lives. Explosives had to be carried on the backs of men and animals to places "
  "no machine could reach. Hundreds of workers lost their lives during the construction, and small memorials along the route "
  "still honour their sacrifice.\n\n"
  "The highway has changed life in the northern areas. Villages that were once cut off for months during winter are now connected "
  "to markets, schools and hospitals. Farmers of Hunza and Gilgit can send their apricots, cherries and potatoes to distant cities. "
  "Tourists from Pakistan and abroad come to admire its beauty, bringing income to local hotels, guides and shopkeepers. In recent "
  "years the road has also become an important part of trade between Pakistan and China.\n\n"
  "Yet the highway also faces challenges. Landslides still block it from time to time, and in 2010 a huge landslide created the "
  "Attabad Lake, drowning part of the road and several villages. Traffic and tourism bring pollution and litter to a fragile "
  "environment. If the Karakoram Highway is to remain a source of pride, it must be maintained carefully and travelled "
  "responsibly, so that its beauty survives for the generations who will follow.",
  "1. Pakistan and China, across the Khunjerab Pass (over 4,700 m). 2. Its height, snow-capped peaks, roads on cliffs above "
  "rivers; and the great difficulty of building it. 3. Cutting solid rock while hanging from ropes; landslides, avalanches, "
  "freezing winters; explosives carried by men and animals. 4. Hundreds of workers died; memorials along the route honour them. "
  "5. Links remote villages with markets, schools and hospitals; farmers sell fruit; tourism brings income; Pakistan–China trade. "
  "6. Landslides (e.g. the Attabad Lake, 2010), pollution and litter in a fragile environment. 7. Clings = holds on tightly; "
  "fragile = easily damaged; sacrifice = giving up life or something valuable for others. 8. Title: 'The Karakoram Highway' / "
  "'A Road through the Mountains'. Summary: a difficult and costly road that has transformed the north but needs care to "
  "protect it.",
  {"qs": ["Which countries does the Karakoram Highway link, and through which pass?",
          "Why is the highway called the Eighth Wonder of the World?",
          "What difficulties did the builders of the highway face?",
          "How has the sacrifice of the workers been remembered?",
          "How has the highway changed life in the northern areas?",
          "What challenges does the highway face today?",
          "Give the meanings of the following words as used in the passage: clings, fragile, sacrifice.",
          "Suggest a suitable title for the passage and summarise it in two or three sentences."],
   "title": "The Karakoram Highway"}),
]
