"""Federal Board English 10 (FBISE SSC-II, NCP 2022-23, AF 2025): all content original except poems, which are public
domain (published before 1929). Units: 1 Reading, 2 Poetry, 3 Vocabulary and Grammar, 4 Writing.
MCQ: (topic, q, [correct, w, w, w], why). PASSAGES: (title, text, [5 questions; (i) is precis + title], answer guide).
STANZAS: (title, poet, lines, paraphrase). POEMQ: (title, poet, lines, [3 questions], answer).
MODAL / ADVERB: (instructions + six numbered sentences, answer). NARR: (paragraph, answer). CONJ: (words, text with six blanks, answer).
NARRATIVE: cue strings (topic, moral or prompt). ESSAY: topic strings."""

MCQ = [
("pos", "In 'She solved the problem easily', the word 'easily' is a/an:", ["Adverb of manner", "Adjective", "Adverb of time", "Preposition"], "Tells how."),
("pos", "Choose the sentence with a collective noun.", ["The jury announced its decision.", "The judge is fair.", "Courts are busy.", "He won the case."], "Group of people."),
("pos", "Which word is an abstract noun?", ["Honesty", "Teacher", "Table", "Lahore"], "Idea, not a thing."),
("pos", "'Neither of the boys ___ present.' Choose the correct verb.", ["was", "were", "are", "have been"], "Neither takes a singular verb."),
("verbal", "In 'I enjoy reading novels', 'reading' is a:", ["Gerund", "Present participle", "Infinitive", "Finite verb"], "Object of 'enjoy'."),
("verbal", "Choose the sentence with a participle used as an adjective.", ["The crying baby woke everyone.", "Crying does not help.", "She wants to cry.", "He cried loudly."], "Describes baby."),
("clause", "'When the bell rang, the students left.' The underlined clause 'When the bell rang' is a/an:", ["Adverb clause of time", "Noun clause", "Adjective clause", "Main clause"], "Tells when."),
("clause", "Which is a compound sentence?", ["I wanted to go, but it was raining.", "Because it rained, I stayed home.", "The boy who won is my friend.", "Stay here."], "Two main clauses joined by 'but'."),
("clause", "Which is a complex sentence?", ["Although he was tired, he finished the work.", "He was tired and he slept.", "He was tired.", "Finish the work."], "Main + subordinate clause."),
("conj", "Choose the correct conjunction: He is poor ___ he is honest.", ["but", "and", "so", "or"], "Contrast."),
("conj", "Choose the correct conjunction: Work hard ___ you will fail.", ["or", "and", "but", "because"], "Alternative / warning."),
("conj", "Choose the correct conjunction: She stayed at home ___ she was ill.", ["because", "although", "unless", "but"], "Reason."),
("conj", "'___ it was raining, they played the match.' Choose the correct word.", ["Although", "Because", "Unless", "So"], "Concession."),
("prep", "He has been ill ___ Monday.", ["since", "for", "from", "by"], "Point of time."),
("prep", "The book is ___ the table.", ["on", "in", "at", "by"], "Surface."),
("prep", "She is good ___ mathematics.", ["at", "in", "on", "with"], "Fixed preposition."),
("tense", "By next year, she ___ her degree.", ["will have completed", "will complete", "completes", "has completed"], "Future perfect."),
("tense", "They ___ football when it started to rain.", ["were playing", "played", "are playing", "have played"], "Past continuous interrupted."),
("tense", "I ___ this city for ten years.", ["have known", "know", "am knowing", "knew"], "Present perfect with 'for'."),
("voice", "The passive of 'They are painting the house' is:", ["The house is being painted by them.", "The house was painted by them.", "The house has been painted by them.", "The house is painted by them."], "Present continuous passive."),
("voice", "The indirect form of: He said, 'I am busy.' is:", ["He said that he was busy.", "He said that I am busy.", "He said that he is busy.", "He told that he was busy."], "Backshift."),
("voice", "The indirect form of: She said to me, 'Close the door.' is:", ["She told me to close the door.", "She said to me close the door.", "She told me that close the door.", "She asked me that I close the door."], "Imperative → to-infinitive."),
("modal", "You ___ wear a seat belt; it is the law.", ["must", "may", "might", "could"], "Obligation."),
("modal", "___ I borrow your pen?", ["May", "Must", "Should", "Would"], "Polite permission."),
("modal", "You ___ see a doctor if the pain continues.", ["should", "must not", "can't", "may not"], "Advice."),
("modal", "She ___ speak three languages when she was ten.", ["could", "can", "must", "shall"], "Past ability."),
("adverb", "Choose the adverb of frequency.", ["usually", "quickly", "here", "very"], "How often."),
("adverb", "He drives ___. Choose the correct adverb.", ["carefully", "careful", "care", "caring"], "Adverb of manner."),
("article", "She is ___ honest woman.", ["an", "a", "the", "no article"], "Vowel sound."),
("article", "___ Indus is the longest river of Pakistan.", ["The", "A", "An", "No article"], "Names of rivers."),
("vocab", "Choose the synonym of 'diligent'.", ["Hard-working", "Lazy", "Careless", "Proud"], "Meaning."),
("vocab", "Choose the antonym of 'scarce'.", ["Plentiful", "Rare", "Little", "Few"], "Opposite."),
("vocab", "Choose the correctly spelt word.", ["Environment", "Enviroment", "Envirnment", "Enviornment"], "Spelling."),
("vocab", "The idiom 'to burn the midnight oil' means:", ["To work or study late at night", "To waste oil", "To set a fire", "To sleep early"], "Idiom."),
("vocab", "Which word has a negative connotation?", ["Stubborn", "Determined", "Firm", "Resolute"], "Connotation."),
("figure", "'The wind whispered through the trees' is an example of:", ["Personification", "Simile", "Metaphor", "Alliteration"], "Human action given to wind."),
("figure", "'He is as brave as a lion' contains a:", ["Simile", "Metaphor", "Hyperbole", "Pun"], "Uses 'as'."),
("figure", "'Time is a thief' is an example of:", ["Metaphor", "Simile", "Onomatopoeia", "Alliteration"], "Direct comparison."),
("figure", "'Peter Piper picked a peck of pickled peppers' shows:", ["Alliteration", "Rhyme", "Irony", "Simile"], "Repeated initial sounds."),
("figure", "The rhyme scheme of a stanza whose lines end in day, night, way, light is:", ["ABAB", "AABB", "ABBA", "ABCD"], "Alternate rhyme."),
("punct", "Choose the correctly punctuated sentence.", ["\"Where are you going?\" asked Ali.", "\"Where are you going\" asked Ali?", "Where are you going? asked Ali.", "\"Where are you going,\" asked Ali?"], "Question mark inside quotes."),
("punct", "Which sentence uses the apostrophe correctly?", ["The children's toys were everywhere.", "The childrens' toys were everywhere.", "The childrens toys' were everywhere.", "The children toy's were everywhere."], "Plural without s."),
]

PASSAGES = [
("The Value of Volunteering",
"Volunteering means giving one's time and skills to help others without expecting payment. In Pakistan, thousands of young people volunteer every year: they teach children in their neighbourhoods, collect donations for flood victims, plant trees and help at hospitals and blood banks. During the floods of 2022, student volunteers packed food, cleaned shelters and raised money online within days, proving that young people can respond to a crisis faster than many organisations. Volunteering benefits society, but it also benefits the volunteer. People who help others learn to communicate, solve problems and work in teams. They become more confident because they see the real difference their efforts make. Many employers and universities value volunteer work because it shows responsibility and commitment, qualities that marks alone cannot measure. Research also suggests that helping others improves our own mood and reduces stress. However, volunteering should be done wisely. Volunteers must not neglect their studies or health, and they should work with trustworthy organisations so that donations reach the right people. Schools can play an important role by creating clubs, recognising students' service and linking them with community projects. Even small acts count: reading to a younger child, helping an elderly neighbour with shopping or cleaning a local park all make a community stronger. If every young person gave just two hours a week, the combined effort would change the face of our towns and villages. Volunteering, in the end, teaches us that we are not only individuals but members of a community whose well-being depends on each of us.",
["Write the precis of the passage and suggest a suitable title.", "How did student volunteers help during the floods of 2022?", "Give two benefits of volunteering for the volunteer.", "Why should volunteering be done wisely? (OR) What role can schools play in promoting volunteering?", "What does the writer mean by 'we are not only individuals but members of a community'?"],
"Precis (about one third): Volunteering, giving time to help others unpaid, benefits both society and the volunteer, building skills and confidence; it must be balanced with studies and done through trustworthy groups, and schools should encourage it. Title: The Value of Volunteering. (ii) Packed food, cleaned shelters, raised money online. (iii) Communication, teamwork, problem-solving, confidence; valued by employers. (iv) Not neglect studies/health; use trustworthy organisations / clubs, recognition, community links. (v) Our well-being is linked; each person has duties to society."),
("Smart Phones and Students",
"The smart phone has become an inseparable part of student life. It can be a powerful tool for learning: students can watch lessons, search for information, use dictionaries and join online study groups at any time. During school closures, phones kept millions of learners connected with their teachers. Yet the same device can become a serious distraction. Notifications, games and endless videos pull attention away from studies, and many students check their phones dozens of times an hour without realising it. Research shows that constant switching between tasks reduces concentration and memory, so a student who studies with a phone beside the book may spend two hours on work that needs only one. Late-night use is another problem. The blue light of screens and the excitement of social media delay sleep, and tired students find it hard to concentrate in class the next morning. Some also face cyberbullying or harmful content that affects their mental health. The answer is not to ban phones completely but to use them with discipline. Students can switch off notifications while studying, keep the phone in another room at night and set daily limits on entertainment apps. Parents can set an example by putting their own phones aside during family time, and schools can teach digital responsibility along with other subjects. A phone is like a sharp knife: in skilled hands it is useful, but careless use can cause harm. The choice of how to use it is ours.",
["Write the precis of the passage and suggest a suitable title.", "How can the smart phone help students in learning?", "Why does a student with a phone beside the book take longer to study?", "How does late-night phone use affect students? (OR) What can parents and schools do to help students use phones responsibly?", "Explain the comparison of a phone with a sharp knife."],
"Precis: Smart phones help learning but distract students, reduce concentration and sleep and expose them to harm; disciplined use, parental example and school guidance are the solution. Title: Smart Phones: Tool or Trap. (ii) Lessons, information, dictionaries, study groups, contact during closures. (iii) Task switching reduces concentration and memory. (iv) Delayed sleep, tiredness in class / parents set example, schools teach digital responsibility. (v) Useful when used skilfully, harmful when used carelessly."),
("Saving Water at Home",
"Pakistan is among the countries facing serious water stress. Rapid population growth, wasteful farming methods and climate change are reducing the amount of clean water available to each person. While dams and large projects are important, every household can also play a part, because a great deal of water is wasted in our homes. A dripping tap can waste thousands of litres in a year, and leaving the tap open while brushing teeth or washing dishes adds to the loss. Washing cars and courtyards with a running pipe is another common habit that wastes precious water. Saving water does not require expensive technology. Families can repair leaking taps and pipes, use a bucket instead of a hose, and run washing machines only with full loads. Water used for washing vegetables can be reused to water plants. Rooftop rainwater can be collected in tanks and used for cleaning. In schools, students can form water clubs, check for leaks and place reminders near taps. Changing habits is the most difficult step, because people often believe that water is endless. Awareness campaigns on television and social media can show the real situation and encourage small daily actions. Religious teachings also advise against wasting water even when it is plentiful. If millions of households save even a few buckets a day, the total saving will be enormous. Water conservation is therefore not only the duty of the government; it is the responsibility of every citizen who wants a secure future for the next generation.",
["Write the precis of the passage and suggest a suitable title.", "What are the causes of water shortage in Pakistan?", "Give three ways in which water is wasted in homes.", "Suggest three simple ways to save water at home. (OR) How can students help in saving water at school?", "Why is changing habits the most difficult step in saving water?"],
"Precis: Pakistan faces water stress; much water is wasted at home, but simple habits like fixing leaks, using buckets, reusing water and collecting rainwater, along with awareness, can save a lot, making conservation every citizen's duty. Title: Every Drop Counts. (ii) Population growth, wasteful farming, climate change. (iii) Dripping taps, open taps while brushing, washing with running pipes. (iv) Fix leaks, bucket not hose, reuse water / water clubs, check leaks, reminders. (v) People believe water is endless; habits are hard to change."),
("The Art of Listening",
"We are taught to speak, read and write, but rarely are we taught to listen. Yet listening is the skill we use most in daily life, and it is often the one we do worst. Many people listen only to reply: while the other person is talking, they are already preparing their own answer. As a result, they miss important information and the speaker feels ignored. Good listening is active. An active listener looks at the speaker, avoids interrupting and shows interest through small responses such as nodding. He asks questions to clarify what he has not understood and sometimes repeats the main idea in his own words to check that he has understood correctly. Above all, he tries to understand the speaker's feelings as well as words. The benefits of good listening are many. Students who listen carefully in class understand lessons better and need less time to revise. Friends and families who listen to each other have fewer misunderstandings and quarrels. In the workplace, managers who listen to their staff make better decisions and earn their respect. Doctors who listen patiently to patients diagnose illnesses more accurately. Listening also teaches humility, because it reminds us that others have knowledge and experiences that we lack. In an age of noise, when everyone wants to be heard on social media, the person who truly listens is rare and valuable. Like any skill, listening improves with practice. If we decide to listen first and speak later, we may be surprised by how much we learn and how many friends we make.",
["Write the precis of the passage and suggest a suitable title.", "What is wrong with 'listening only to reply'?", "Describe two qualities of an active listener.", "How does good listening help students and doctors? (OR) Why does listening teach humility?", "What does the writer mean by 'in an age of noise'?"],
"Precis: Listening, though most used, is poorly practised; active listening, with attention, questions and empathy, improves learning, relationships, decisions and health care, teaches humility and grows with practice. Title: The Art of Listening. (ii) Misses information; speaker feels ignored. (iii) Eye contact, no interruption, clarifying questions, empathy. (iv) Students understand better; doctors diagnose accurately / others know what we do not. (v) Everyone wants to speak, especially on social media, few listen."),
]

STANZAS = [
("The Village Blacksmith", "Henry Wadsworth Longfellow", "Under a spreading chestnut-tree\nThe village smithy stands;\nThe smith, a mighty man is he,\nWith large and sinewy hands;\nAnd the muscles of his brawny arms\nAre strong as iron bands.",
 "Paraphrase: The village blacksmith's workshop stands beneath a wide chestnut tree. The blacksmith is a powerful man with big, strong hands, and the muscles of his arms are as hard and strong as iron bands."),
("Solitude", "Alexander Pope", "Happy the man, whose wish and care\nA few paternal acres bound,\nContent to breathe his native air,\nIn his own ground.",
 "Paraphrase: That man is truly happy whose desires and worries are limited to the small piece of land he inherited from his father; he is satisfied to live and breathe the air of his homeland on his own land."),
("Sea Fever", "John Masefield", "I must go down to the seas again, to the lonely sea and the sky,\nAnd all I ask is a tall ship and a star to steer her by;\nAnd the wheel's kick and the wind's song and the white sail's shaking,\nAnd a grey mist on the sea's face, and a grey dawn breaking.",
 "Paraphrase: The poet feels a strong urge to return to the open, lonely sea under the wide sky. He wants nothing more than a tall sailing ship and a star to guide it, the feel of the ship's wheel, the sound of the wind, the flapping white sails and the misty grey dawn over the sea."),
("Up-Hill", "Christina Rossetti", "Does the road wind up-hill all the way?\nYes, to the very end.\nWill the day's journey take the whole long day?\nFrom morn to night, my friend.",
 "Paraphrase: A traveller asks whether the road climbs uphill all the way, and is told that it does, right to the end. He asks whether the journey will last the whole day, and the reply is that it will take from morning till night. Life's journey is long and difficult till its end."),
]

POEMQ = [
("The Brook", "Alfred, Lord Tennyson", "I chatter, chatter, as I flow\nTo join the brimming river,\nFor men may come and men may go,\nBut I go on for ever.",
 ["Who is the speaker in these lines?", "What contrast is drawn in the last two lines?", "Identify the figure of speech in 'I chatter, chatter' and write the rhyme scheme of the stanza."],
 "(i) The brook (stream). (ii) Human life is short and temporary but the brook (nature) flows on forever. (iii) Personification (and repetition); rhyme scheme ABAB."),
("Fog", "Carl Sandburg", "The fog comes\non little cat feet.\n\nIt sits looking\nover harbor and city\non silent haunches\nand then moves on.",
 ["To what is the fog compared?", "Which words show that the fog is quiet?", "Name the figure of speech used in the poem and explain it."],
 "(i) A cat. (ii) 'little cat feet', 'silent haunches'. (iii) Metaphor (implied comparison with a cat): the fog arrives softly, sits still and then leaves, like a cat."),
("The Village Blacksmith", "Henry Wadsworth Longfellow", "His hair is crisp, and black, and long,\nHis face is like the tan;\nHis brow is wet with honest sweat,\nHe earns whate'er he can,\nAnd looks the whole world in the face,\nFor he owes not any man.",
 ["Why is the blacksmith's sweat called 'honest'?", "What does 'looks the whole world in the face' show about him?", "Pick out a simile from the stanza and write the rhyme scheme."],
 "(i) He earns by hard, honest work. (ii) He is self-respecting and confident; he owes nothing to anyone. (iii) 'His face is like the tan'; ABCBDB."),
("The Listeners", "Walter de la Mare", "'Is there anybody there?' said the Traveller,\nKnocking on the moonlit door;\nAnd his horse in the silence champed the grasses\nOf the forest's ferny floor.",
 ["What is the Traveller doing?", "What kind of atmosphere is created in these lines?", "Identify an example of alliteration in the stanza."],
 "(i) Knocking at the door of a house at night and asking if anyone is there. (ii) Mysterious, lonely and silent. (iii) 'forest's ferny floor' (f sound)."),
]

MODAL = [
("Fill in any FOUR blanks with suitable modal auxiliaries using the hints in brackets.\n1. You ______ not park here; it is a no-parking zone. (prohibition)\n2. ______ you help me carry this box? (polite request)\n3. It ______ rain this evening; take an umbrella. (possibility)\n4. Students ______ submit their forms by Friday. (obligation)\n5. My grandfather ______ swim across the river when he was young. (past ability)\n6. You ______ eat more vegetables. (advice)",
 "1. must 2. Could / Would / Can 3. may / might 4. must 5. could 6. should"),
("Fill in any FOUR blanks with suitable modal auxiliaries using the hints in brackets.\n1. ______ I come in, sir? (permission)\n2. She ______ be at home; her car is outside. (strong deduction)\n3. We ______ finish this project by tomorrow. (future certainty)\n4. You ______ have told me earlier. (criticism of a past action)\n5. He ______ lift heavy weights. (present ability)\n6. You ______ not worry; everything is ready. (no necessity)",
 "1. May 2. must 3. will 4. should 5. can 6. need"),
("Fill in any FOUR blanks with suitable modal auxiliaries using the hints in brackets.\n1. ______ you like some tea? (offer)\n2. Children ______ obey their parents. (moral duty)\n3. It ______ be true; he never lies. (impossibility of the opposite: deduction)\n4. You ______ use my laptop if you need it. (permission)\n5. ______ we go for a walk? (suggestion)\n6. When I was a child, I ______ play in the street for hours. (past habit)",
 "1. Would 2. ought to / should 3. must 4. may / can 5. Shall 6. would / used to"),
("Fill in any FOUR blanks with suitable modal auxiliaries using the hints in brackets.\n1. Drivers ______ stop at a red light. (rule)\n2. I ______ not find my keys yesterday. (past inability)\n3. You ______ take a jacket; it might get cold. (advice)\n4. ______ I open the window? (offer / suggestion)\n5. The train ______ arrive at any moment. (possibility)\n6. You ______ not shout in the library. (prohibition)",
 "1. must 2. could 3. should 4. Shall 5. may / might / could 6. must"),
]

ADVERB = [
("Rewrite any FOUR sentences, replacing the underlined (capitalised) words with a suitable adverb.\n1. He spoke IN A LOUD VOICE.\n2. She finished the work WITH GREAT CARE.\n3. They visit us EVERY WEEK.\n4. He answered the question IN AN HONEST WAY.\n5. The train arrived AT THIS MOMENT.\n6. The children played IN A HAPPY MANNER.",
 "1. He spoke loudly. 2. She finished the work carefully. 3. They visit us weekly. 4. He answered the question honestly. 5. The train arrived just now / now. 6. The children played happily."),
("Rewrite any FOUR sentences, replacing the underlined (capitalised) words with a suitable adverb.\n1. She dresses IN A SIMPLE WAY.\n2. He came back AFTER A SHORT TIME.\n3. The guests arrived AT THE SAME TIME.\n4. He drove WITHOUT CARE.\n5. They worked WITH PATIENCE.\n6. She smiled IN A SWEET MANNER.",
 "1. simply 2. soon / shortly 3. simultaneously / together 4. carelessly 5. patiently 6. sweetly"),
("Rewrite any FOUR sentences, replacing the underlined (capitalised) words with a suitable adverb.\n1. He reached the station IN TIME FOR THE TRAIN AND NOT LATE.\n2. She speaks English WITH FLUENCY.\n3. The old man walked WITH SLOW STEPS.\n4. We meet EVERY DAY.\n5. He replied WITHOUT ANY DELAY.\n6. The soldier fought WITH BRAVERY.",
 "1. punctually / on time 2. fluently 3. slowly 4. daily 5. immediately / promptly 6. bravely"),
("Rewrite any FOUR sentences, replacing the underlined (capitalised) words with a suitable adverb.\n1. She answered IN A POLITE MANNER.\n2. The baby slept WITHOUT A SOUND.\n3. He comes here ONCE A MONTH.\n4. They agreed WITH JOY.\n5. The plan failed IN A COMPLETE WAY.\n6. He arrived AT A LATE HOUR.",
 "1. politely 2. silently / soundlessly 3. monthly 4. joyfully / happily 5. completely 6. late"),
]

NARR = [
("Change the narration of the following paragraph.\nAhmad said to his mother, \"I am feeling hungry. Have you cooked anything?\" His mother said, \"Wait a minute. I am making rice for you.\"",
 "Ahmad told his mother that he was feeling hungry and asked her if she had cooked anything. His mother asked him to wait a minute and said that she was making rice for him."),
("Change the narration of the following paragraph.\nThe teacher said to the students, \"Do not make a noise. The principal is coming. Have you finished your work?\" The students replied, \"Yes, we have finished it.\"",
 "The teacher told the students not to make a noise as the principal was coming, and asked them whether they had finished their work. The students replied that they had finished it."),
("Change the narration of the following paragraph.\nSara said, \"What a beautiful garden this is! Who looks after it?\" The gardener said, \"I water these plants every morning.\"",
 "Sara exclaimed that it was a very beautiful garden and asked who looked after it. The gardener said that he watered those plants every morning."),
("Change the narration of the following paragraph.\nThe doctor said to the patient, \"Take this medicine twice a day. You will feel better soon.\" The patient said, \"Thank you, doctor. Should I avoid cold drinks?\"",
 "The doctor advised the patient to take that medicine twice a day and said that he would feel better soon. The patient thanked the doctor and asked whether he should avoid cold drinks."),
]

CONJ = [
("and / but / because / so / although / unless",
 "Hamid wanted to join the cricket team, ______ he was not selected in the first trial. He was disappointed, ______ he did not give up. He practised every evening ______ his coach had told him to improve his batting. ______ he had very little time after school, he managed two hours of practice daily. He knew that he could not succeed ______ he worked hard. In the next trial he scored fifty runs, ______ he was finally selected.",
 "but; but (or and); because; Although; unless; so"),
("and / or / but / since / when / therefore",
 "It was a hot afternoon ______ the electricity had gone off. ______ the fans stopped, the children became restless. Mother asked them to sit quietly ______ read a book. ______ there was no light in the house, they moved to the verandah. The breeze was pleasant, ______ they soon forgot the heat. They had to stay calm, ______ the electricity came back an hour later.",
 "and; When; or (and); Since; therefore (and); but"),
("because / although / and / yet / unless / so that",
 "Ali saved money for months ______ he could buy a bicycle. ______ the bicycle was expensive, he did not lose hope. He worked in his uncle's shop ______ helped his neighbours with small jobs. He knew he could not buy it ______ he saved regularly. At last he bought it, ______ he still rode carefully ______ he valued it greatly.",
 "so that; Although; and; unless; yet (and); because"),
("but / or / because / although / and / so",
 "Ayesha loves reading, ______ her favourite books are about science. She visits the library twice a week ______ it has a large collection. ______ she is busy with exams, she still reads for half an hour daily. Her friends ask whether she prefers novels ______ science books. She says she likes both, ______ science excites her more. She wants to be a scientist, ______ she studies very hard.",
 "and; because; Although; or; but; so"),
]

NARRATIVE = [
"Write a narrative on the topic: A Day I Will Never Forget.",
"Write a narrative that ends with the moral: Honesty is the best policy.",
"Write a narrative on the prompt: You found a lost wallet on your way to school.",
"Write a narrative on the topic: My First Day at a New School.",
"Write a narrative that ends with the moral: A friend in need is a friend indeed.",
"Write a narrative on the prompt: The lights went out during your examination preparation.",
"Write a narrative on the topic: A Journey by Train.",
"Write a narrative that ends with the moral: Slow and steady wins the race.",
"Write a narrative on the prompt: You helped an injured person on the road.",
]

ESSAY = [
"Climate Change and Pakistan", "The Role of Youth in Nation Building", "Uses and Abuses of Social Media", "The Importance of Sports",
"Artificial Intelligence in Our Lives", "Clean Water and Sanitation for All", "The Importance of Time Management", "Women's Education",
"Road Safety", "Tolerance in Society",
]
