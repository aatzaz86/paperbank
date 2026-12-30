# -*- coding: utf-8 -*-
"""Balochistan (BTBB) English 9 — task paper (language paper, 75 marks). Curriculum-based (National Curriculum
2022-23) with UNSEEN texts, like the Federal SLO paper, to stay clear of copyright on textbook lessons.
Passages, sentences and writing prompts are original (written by PaperBank). Poems are public domain
(published before 1929: Wordsworth, Longfellow, Tennyson).
Units: 1 Reading, 2 Poetry, 3 Vocabulary and Grammar, 4 Writing.
MCQ: (topic, q, [correct, w, w, w], why); PASSAGES: (title, text, [5 q], ans); STANZAS: (title, poet, lines, ans);
POEMQ: (title, poet, lines, [3 q], ans); TRANS: (words, text, ans); SENT: (q, ans); PUNCT: (q, ans)."""

SUMMARY = "Write down a summary of the passage and suggest a suitable title."

MCQ = [
# parts of speech
("pos", "Choose the correct noun: The ____ of the students was excellent.", ["behaviour", "behave", "behaving", "behaved"], "Noun form."),
("pos", "Identify the adjective: She wore a beautiful dress.", ["beautiful", "wore", "dress", "she"], "Describes the noun 'dress'."),
("pos", "Choose the adverb: He runs quickly.", ["quickly", "runs", "he", "fast runner"], "Modifies the verb 'runs'."),
# prepositions
("prep", "Fill in the blank: She is good ____ mathematics.", ["at", "in", "on", "for"], "'Good at' is the correct collocation."),
("prep", "Fill in the blank: The book is ____ the table.", ["on", "in", "at", "to"], "On the surface."),
("prep", "Fill in the blank: He has been living here ____ 2010.", ["since", "for", "from", "by"], "'Since' with a point of time."),
# articles
("article", "Choose the correct article: He is ____ honest man.", ["an", "a", "the", "no article"], "'Honest' begins with a vowel sound."),
("article", "Choose the correct article: ____ sun rises in the east.", ["The", "A", "An", "No article"], "Unique object takes 'the'."),
# tenses
("tense", "Choose the correct tense: She ____ her homework before dinner yesterday.", ["had finished", "finishes", "will finish", "finish"], "Past perfect for an earlier past action."),
("tense", "Choose the correct tense: Water ____ at 100 degrees Celsius.", ["boils", "boiled", "is boiling", "will boil"], "Simple present for a general truth."),
("tense", "Choose the correct tense: They ____ cricket at the moment.", ["are playing", "play", "played", "have played"], "Present continuous for an action now."),
# voice
("voice", "Choose the passive voice: 'The teacher praised the student.'", ["The student was praised by the teacher.", "The student praised the teacher.", "The student is praising the teacher.", "The teacher is praised by the student."], "Object becomes subject in passive."),
("voice", "Choose the active voice: 'The letter was written by Ali.'", ["Ali wrote the letter.", "The letter wrote Ali.", "Ali is writing the letter.", "The letter is written by Ali."], "Active voice."),
# subject-verb agreement
("agree", "Choose the correct verb: Each of the boys ____ present.", ["is", "are", "were", "have"], "'Each' takes a singular verb."),
("agree", "Choose the correct verb: The news ____ good.", ["is", "are", "were", "have been"], "'News' is singular."),
# conjunctions / transitional
("conj", "Choose the correct word: He was tired, ____ he kept working.", ["but", "and", "so", "because"], "Contrast."),
("conj", "Choose the correct word: Work hard ____ you will succeed.", ["and", "but", "or", "nor"], "Result joined by 'and'."),
# vocabulary
("vocab", "Choose the synonym of 'brave':", ["courageous", "timid", "weak", "fearful"], "Same meaning."),
("vocab", "Choose the antonym of 'ancient':", ["modern", "old", "ruined", "huge"], "Opposite meaning."),
("vocab", "Choose the correctly spelt word:", ["necessary", "neccessary", "necesary", "necessery"], "Correct spelling."),
# idiom
("vocab", "The idiom 'once in a blue moon' means:", ["very rarely", "very often", "at night", "quickly"], "Idiomatic meaning."),
]

PASSAGES = [
("The Importance of Trees",
 "Trees are among the greatest blessings of nature. They are so much a part of our surroundings that we often forget how much we depend on them. From the air we breathe to the food we eat, trees quietly support almost every form of life on Earth. A world without trees would be a world without life.\n\nThe most important service that trees provide is clean air. During the day, trees take in carbon dioxide and give out oxygen, the gas that every human being and animal needs to live. A single large tree can supply enough oxygen for several people in a year. At the same time, trees act like natural filters: they trap dust, smoke and harmful gases, making the air around us healthier to breathe.\n\nTrees also protect the land. Their roots hold the soil firmly in place and prevent it from being washed away by rain or blown away by wind. In this way they stop floods and keep farmland fertile. The shade of trees cools the air in hot weather, so areas with many trees are far more pleasant than bare, concrete cities. Forests also attract rain and store water underground.\n\nBesides these benefits, trees give us fruit, wood, medicine and paper, and they are home to countless birds and animals. Sadly, human beings are cutting down forests at an alarming rate to make room for houses, roads and factories. This careless destruction is causing pollution, rising temperatures and the loss of wildlife. If we wish to save our planet, we must plant more trees and protect the ones we have. Every tree we plant today is a gift to the generations of tomorrow.",
 [SUMMARY,
  "How do trees help to keep the air clean?\n(OR) Why can trees be called natural filters?",
  "In what ways do trees protect the land?\n(OR) How do trees help farmers?",
  "What are some of the products that trees give us?\n(OR) Why are human beings cutting down forests?",
  "What does the writer advise us to do at the end of the passage?\n(OR) Why is planting trees called 'a gift to the generations of tomorrow'?"],
 "Answers should be based on the passage: trees give oxygen, clean the air, hold the soil, prevent floods, provide many products, and must be protected by planting more."),
("Honesty",
 "Honesty is one of the finest qualities a person can possess. An honest person always speaks the truth and deals with others fairly, whether or not anyone is watching. It is often said that honesty is the best policy, and this short sentence carries a very deep meaning. A life built on truth is like a house built on strong foundations; it may face storms, but it will not fall.\n\nAn honest person enjoys peace of mind. He is never afraid of being caught in a lie, because he has nothing to hide. People trust him and are happy to do business with him, to lend him money and to seek his advice. In this way honesty slowly builds a good name, and a good name is more valuable than wealth. Money that is earned by cheating may bring comfort for a short time, but it also brings fear, guilt and shame.\n\nDishonesty, on the other hand, may seem to pay in the beginning. A dishonest person may win a prize by cheating or earn money by lying, but his success never lasts. Sooner or later the truth comes out, and he loses the trust and respect of everyone around him. Once lost, this trust is very hard to win back.\n\nHonesty is important not only for individuals but also for whole nations. When shopkeepers, officers and leaders are honest, a country makes rapid progress and its people live in peace. When dishonesty spreads, however, the whole society suffers. Therefore we should make honesty a habit from our childhood, in our words, our work and our dealings, so that we may earn the trust of others and the blessings of God.",
 [SUMMARY,
  "Why does an honest person enjoy peace of mind?\n(OR) Why do people trust an honest person?",
  "Why is a good name said to be more valuable than wealth?\n(OR) What problems does money earned by cheating bring?",
  "What finally happens to a dishonest person?\n(OR) Why does the success of a dishonest person never last?",
  "How does honesty help a whole nation?\n(OR) What advice does the writer give at the end?"],
 "Answers should be based on the passage: honesty brings peace of mind and trust, builds a good name, lasts longer than dishonest gain, and helps a nation progress."),
]

STANZAS = [
("Daffodils", "William Wordsworth",
 "I wandered lonely as a cloud\nThat floats on high o'er vales and hills,\nWhen all at once I saw a crowd,\nA host, of golden daffodils;",
 "The poet compares himself to a cloud that drifts alone over valleys and hills. Suddenly he comes upon a large group of golden daffodils, whose beauty catches his attention and lifts his lonely mood."),
("A Psalm of Life", "Henry Wadsworth Longfellow",
 "Tell me not, in mournful numbers,\nLife is but an empty dream!\nFor the soul is dead that slumbers,\nAnd things are not what they seem.",
 "The poet rejects the sad idea that life is merely an empty dream. He says that a soul which does nothing is as good as dead, and that life has a deeper meaning than it appears to have on the surface."),
("The Brook", "Alfred Lord Tennyson",
 "I chatter over stony ways,\nIn little sharps and trebles,\nI bubble into eddying bays,\nI babble on the pebbles.",
 "The brook describes its own cheerful journey, making light musical sounds as it flows over stones and pebbles and swirls into little bays. It suggests the lively, never-ending movement of the stream."),
]

POEMQ = [
("The Village Blacksmith", "Henry Wadsworth Longfellow",
 "His brow is wet with honest sweat,\nHe earns whate'er he can,\nAnd looks the whole world in the face,\nFor he owes not any man.",
 ["How does the blacksmith earn his living?", "Why can he look the whole world in the face?", "What quality of the blacksmith is praised here?"],
 "The blacksmith earns his living through hard, honest labour, his brow wet with sweat. He can face the whole world boldly because he is free of debt, and the lines praise his honesty, self-respect and dignity of labour."),
("If", "Rudyard Kipling",
 "If you can dream—and not make dreams your master;\nIf you can think—and not make thoughts your aim;\nIf you can meet with Triumph and Disaster\nAnd treat those two impostors just the same;",
 ["What does the poet advise about dreams and thoughts?", "How should one treat Triumph and Disaster?", "What is the central idea of these lines?"],
 "The poet advises that we should have dreams and thoughts but not be controlled by them. We should treat both success (Triumph) and failure (Disaster) in the same calm way, since neither is permanent. The lines teach balance, self-control and composure in life."),
("The Arrow and the Song", "Henry Wadsworth Longfellow",
 "I shot an arrow into the air,\nIt fell to earth, I knew not where;\nFor, so swiftly it flew, the sight\nCould not follow it in its flight.",
 ["What did the poet shoot into the air?", "Why could he not see where it fell?", "What idea do these lines suggest?"],
 "The poet shot an arrow into the air and could not see where it landed because it flew too swiftly for the eye to follow. The lines suggest that our words and deeds, like the arrow, travel far and have effects we may not immediately see."),
]

TRANS = [
("however, because, therefore, finally, first",
 "______, we collected all the material we needed. ______ the weather was bad, we decided to continue. The roads were slippery; ______, we drove slowly. We lost our way once; ______, we reached the camp. ______, we set up our tents and rested.",
 "Suggested: First, Because, therefore, however, Finally."),
("although, so, and, but, as",
 "Ali worked very hard ______ he could win the prize. ______ he was tired, he did not stop. His friends helped him ______ encouraged him. The task was difficult, ______ he did not give up. ______ a result, he succeeded.",
 "Suggested: so, Although, and, but, As."),
]

SENT = [
("Change into passive voice: 'The gardener waters the plants every morning.'", "The plants are watered (by the gardener) every morning."),
("Change into indirect speech: He said, \"I am busy today.\"", "He said that he was busy that day."),
("Change the tense to simple past: 'She writes a letter to her friend.'", "She wrote a letter to her friend."),
("Fill in the correct preposition: He is fond ____ reading books.", "of — He is fond of reading books."),
("Change into negative sentence: 'They have finished their work.'", "They have not finished their work."),
("Change into interrogative: 'Ali is a good student.'", "Is Ali a good student?"),
("Change into passive voice: 'Someone has stolen my bag.'", "My bag has been stolen."),
("Change into indirect speech: She said, \"I will come tomorrow.\"", "She said that she would come the next day."),
("Correct the sentence: 'He do not like tea.'", "He does not like tea."),
("Change into exclamatory: 'The scenery is very beautiful.'", "How beautiful the scenery is!"),
]

PUNCT = [
("rewrite with correct punctuation and capital letters:\nmy friend ali said i will visit lahore karachi and quetta next month",
 "My friend Ali said, \"I will visit Lahore, Karachi and Quetta next month.\""),
("rewrite with correct punctuation and capital letters:\nwhat a wonderful day it is said sara lets go to the park",
 "\"What a wonderful day it is!\" said Sara. \"Let's go to the park.\""),
]

LETTER = [
"Write a letter to your father telling him about your studies and progress in school.",
"Write an application to the Principal of your school requesting leave for three days.",
"Write a letter to your friend inviting him/her to spend the summer holidays with you.",
"Write an application to the Headmaster requesting remission of your school fees.",
]

PARAGRAPH = [
"Write a paragraph of about 80 to 100 words on 'My Aim in Life'.",
"Write a paragraph of about 80 to 100 words on 'The Importance of Education'.",
"Write a paragraph of about 80 to 100 words on 'A Visit to a Hill Station'.",
"Write a paragraph of about 80 to 100 words on 'My Favourite Teacher'.",
]

DIALOGUE = [
"Write a dialogue between a teacher and a student about the importance of regular study. (classroom)",
"Write a dialogue between two friends about the benefits of playing sports. (school ground)",
"Write a dialogue between a shopkeeper and a customer about buying books. (bookshop)",
"Write a dialogue between a doctor and a patient about keeping healthy. (clinic)",
]

# =====================================================================================================
# Additions for the BBISE SSC-I model-paper pattern (BTBB English 9, NC 2022-23).
# LMCQ: (unit, lesson title, q, [correct, w, w, w], why) — unit 1 prose lessons/themes, 2 poems.
# LSQ: (unit, lesson title, q, ans). GSQ: (q, ans) grammar / literary terms (3 marks).
# Lesson items keep only to well-known facts of: Hazrat Bilal (RA) (Islamic history), the "glass of water"
# stress parable, and R. L. Stevenson's "From a Railway Carriage" (1885). "General" items are general-knowledge
# questions on themes the model paper names; they do not claim to quote a textbook text.
# =====================================================================================================

LMCQ = [
# Hazrat Bilal (RA)
(1, "Hazrat Bilal (RA)", "Hazrat Bilal (RA) is remembered as the first ____ of Islam.", ["muezzin", "caliph", "commander", "judge"], "He was the first person appointed to call the adhan."),
(1, "Hazrat Bilal (RA)", "Hazrat Bilal's (RA) parents were originally from:", ["Abyssinia (Ethiopia)", "Persia", "Syria", "Yemen"], "His father Rabah and mother Hamamah were Abyssinians."),
(1, "Hazrat Bilal (RA)", "Before accepting Islam, Hazrat Bilal (RA) was the slave of:", ["Umayyah bin Khalaf", "Abu Lahab", "Abu Sufyan", "Utbah bin Rabiah"], "Umayyah bin Khalaf owned him and tortured him."),
(1, "Hazrat Bilal (RA)", "While he was being tortured on the burning sand, Hazrat Bilal (RA) kept saying:", ["Ahad, Ahad (One, One)", "Allahu Akbar", "SubhanAllah", "Alhamdulillah"], "He declared the Oneness of Allah."),
(1, "Hazrat Bilal (RA)", "Who bought Hazrat Bilal (RA) and set him free?", ["Hazrat Abu Bakr (RA)", "Hazrat Umar (RA)", "Hazrat Usman (RA)", "Hazrat Ali (RA)"], "Hazrat Abu Bakr (RA) paid his price and freed him."),
(1, "Hazrat Bilal (RA)", "The Holy Prophet (PBUH) chose Hazrat Bilal (RA) to call the adhan mainly because of his:", ["strong and beautiful voice", "great wealth", "noble tribe", "old age"], "His voice was loud, clear and pleasant."),
(1, "Hazrat Bilal (RA)", "After the conquest of Makkah, Hazrat Bilal (RA) called the adhan from:", ["the roof of the Kaaba", "the top of Mount Uhud", "the hill of Safa", "the cave of Hira"], "He climbed onto the Kaaba and called the adhan."),
(1, "Hazrat Bilal (RA)", "Hazrat Bilal (RA) spent his last years in Syria and is buried in:", ["Damascus", "Madinah", "Makkah", "Baghdad"], "He died in Damascus around 20 AH."),
# The glass of water
(1, "The Glass of Water", "In the parable, the speaker held up a ____ before the audience.", ["glass of water", "heavy book", "bag of stones", "bottle of medicine"], "The glass of water is the central object."),
(1, "The Glass of Water", "According to the speaker, what really decides how heavy the glass feels?", ["how long you hold it", "the amount of water in it", "the size of the glass", "the colour of the glass"], "The actual weight does not change; the time it is held does."),
(1, "The Glass of Water", "If the glass is held for a whole day, the arm will:", ["feel numb and paralysed", "become stronger", "feel nothing at all", "feel lighter"], "The longer the hold, the heavier it feels."),
(1, "The Glass of Water", "In the parable, the glass of water stands for our:", ["stresses and worries", "money and wealth", "books and lessons", "friends and relatives"], "Worries are like the glass: harmless briefly, painful if held long."),
(1, "The Glass of Water", "The main lesson of the parable is to:", ["put our worries down from time to time", "never drink water", "carry heavier loads", "avoid all work"], "Rest from worries before they become unbearable."),
# From a Railway Carriage
(2, "From a Railway Carriage", "'From a Railway Carriage' was written by:", ["Robert Louis Stevenson", "William Wordsworth", "John Keats", "Alfred Tennyson"], "R. L. Stevenson, published 1885."),
(2, "From a Railway Carriage", "The poem first appeared in the collection:", ["A Child's Garden of Verses", "Lyrical Ballads", "Songs of Innocence", "Poems in Two Volumes"], "A Child's Garden of Verses (1885)."),
(2, "From a Railway Carriage", "Complete the line: 'Faster than fairies, faster than ____'", ["witches", "wizards", "horses", "eagles"], "The poem opens: Faster than fairies, faster than witches."),
(2, "From a Railway Carriage", "The horses and cattle in the meadows seem to be charging along like:", ["troops in a battle", "waves of the sea", "birds in the sky", "children at play"], "A simile: like troops in a battle."),
(2, "From a Railway Carriage", "The sights of the hill and the plain fly as thick as:", ["driving rain", "falling snow", "autumn leaves", "flying arrows"], "'Fly as thick as driving rain.'"),
(2, "From a Railway Carriage", "'Each a glimpse and gone for ever!' means that each sight is:", ["seen for a moment and then lost", "seen again and again", "painted on the window", "a dream of the child"], "The train moves so fast that every scene vanishes at once."),
(2, "From a Railway Carriage", "The quick rhythm of the poem imitates:", ["the movement of a speeding train", "the sound of a flowing river", "the ticking of a clock", "the beating of a drum in war"], "Short, fast lines copy the rattle of the train."),
# General themes (not textbook texts)
(1, "General", "Eco-tourism means:", ["responsible travel to natural areas that protects the environment and helps local people", "building hotels on every mountain", "hunting wild animals for sport", "travelling only to big cities"], "Eco-tourism protects nature and benefits local communities."),
(1, "General", "K2, the second highest mountain in the world, lies in the ____ Range.", ["Karakoram", "Hindu Kush", "Kirthar", "Salt"], "K2 (8,611 m) is in the Karakoram, Gilgit-Baltistan."),
(1, "General", "The letters 'AI' stand for:", ["Artificial Intelligence", "Automatic Internet", "Advanced Information", "Active Instruction"], "AI = Artificial Intelligence."),
(1, "General", "Which of the following is an example of AI in daily life?", ["a voice assistant that answers spoken questions", "a wooden chair", "a paper notebook", "a bicycle bell"], "Voice assistants use AI to understand speech."),
(1, "General", "Drug addiction mainly harms a person's:", ["body, mind and family life", "handwriting only", "height only", "eyesight only"], "Addiction damages health, thinking and relationships."),
(1, "General", "The International Day against Drug Abuse and Illicit Trafficking is observed on:", ["26 June", "14 August", "5 June", "1 May"], "Marked every year on 26 June."),
(1, "General", "The main aim of drug education in schools is to:", ["make young people aware of the dangers so they stay away from drugs", "teach students how to sell medicines", "punish students who fall ill", "replace science lessons"], "Awareness helps prevention."),
]

LSQ = [
# Hazrat Bilal (RA)
(1, "Hazrat Bilal (RA)", "Who was Hazrat Bilal (RA)? Give a brief introduction.", "Hazrat Bilal bin Rabah (RA) was one of the most loved Companions of the Holy Prophet (PBUH). His parents were Abyssinians, and he was born a slave in Makkah. He accepted Islam in its early days and stayed firm in spite of cruel torture. He became the first muezzin of Islam."),
(1, "Hazrat Bilal (RA)", "How was Hazrat Bilal (RA) tortured for accepting Islam?", "His master, Umayyah bin Khalaf, made him lie on the burning sand of Makkah at midday. A heavy stone was placed on his chest and he was beaten and starved. He was ordered to give up Islam, but he kept repeating 'Ahad, Ahad', meaning Allah is One. His faith remained unshaken."),
(1, "Hazrat Bilal (RA)", "How did Hazrat Bilal (RA) get his freedom?", "Hazrat Abu Bakr (RA) saw the cruelty being done to Hazrat Bilal (RA). He bought him from Umayyah bin Khalaf and set him free for the sake of Allah. After that, Hazrat Bilal (RA) spent his life in the company and service of the Holy Prophet (PBUH)."),
(1, "Hazrat Bilal (RA)", "Why was Hazrat Bilal (RA) chosen as the first muezzin?", "When the adhan was introduced in Madinah, the Holy Prophet (PBUH) chose Hazrat Bilal (RA) to call it. He had a strong, clear and beautiful voice that could be heard far away. His deep faith and devotion also made him worthy of this honour. He called the faithful to prayer for many years."),
(1, "Hazrat Bilal (RA)", "What happened on the day of the conquest of Makkah concerning Hazrat Bilal (RA)?", "When Makkah was conquered, the Holy Prophet (PBUH) asked Hazrat Bilal (RA) to call the adhan. He climbed onto the roof of the Kaaba and called the adhan there. It was a moment of great honour for a former slave who had once been tortured in the same city. It showed that in Islam honour depends on piety, not on colour or birth."),
(1, "Hazrat Bilal (RA)", "What lesson of equality do we learn from the life of Hazrat Bilal (RA)?", "Hazrat Bilal (RA) was a black former slave, yet he was given one of the highest honours in Islam. The Companions respected him greatly for his faith. His life shows that Islam does not judge people by race, colour, wealth or family. Only piety and good deeds make a person great in the sight of Allah."),
(1, "Hazrat Bilal (RA)", "Which battles did Hazrat Bilal (RA) take part in?", "Hazrat Bilal (RA) took part in the Battle of Badr and in the other major battles in the time of the Holy Prophet (PBUH). In the Battle of Badr, his former master Umayyah bin Khalaf, who had tortured him, was killed. He served Islam bravely both as a muezzin and as a soldier."),
(1, "Hazrat Bilal (RA)", "What did Hazrat Bilal (RA) do after the death of the Holy Prophet (PBUH)?", "After the death of the Holy Prophet (PBUH), Hazrat Bilal (RA) was so full of grief that he could hardly bring himself to call the adhan in Madinah. He moved to Syria and took part in the struggle there. He died in Damascus around 20 AH and is buried there."),
# The glass of water
(1, "The Glass of Water", "Describe the experiment with the glass of water.", "A speaker raised a glass of water in front of an audience and asked how heavy it was. People guessed different weights. The speaker said that the real weight did not matter; what mattered was how long it was held. Held for a minute it was easy, for an hour the arm would ache, and for a whole day the arm would go numb."),
(1, "The Glass of Water", "How is the glass of water similar to stress and worries?", "Like the glass, a worry seems light if we think about it for a short time. If we keep thinking about it for longer, it begins to hurt us. If we carry it all day, it can leave us unable to do anything. So the weight of a worry grows with the time we hold on to it."),
(1, "The Glass of Water", "Why does the glass feel heavier as time passes, though its weight does not change?", "The weight of the water stays the same, but the arm becomes tired from holding it without rest. The muscles begin to ache and finally become numb. In the same way, the mind becomes tired when it holds a worry without a break, and the worry feels heavier and heavier."),
(1, "The Glass of Water", "What advice does the parable give about managing stress?", "The parable advises us to put our worries down from time to time, just as we would put down a glass. We should not carry our problems to bed or keep thinking about them all day. After a rest we can pick them up again with fresh energy. This keeps us calm and healthy."),
(1, "The Glass of Water", "Suggest some practical ways of 'putting the glass down' for a student.", "A student can take short breaks while studying and get enough sleep at night. Talking to parents, teachers or friends about a problem lightens the load. Prayer, exercise and hobbies also help to rest the mind. Planning work in advance avoids last-minute pressure."),
(1, "The Glass of Water", "Why is it important to manage stress in daily life?", "Too much stress harms both the body and the mind. It can cause headaches, poor sleep, anger and loss of concentration. A person under constant stress cannot study or work well. Managing stress helps us stay healthy, think clearly and enjoy life."),
# From a Railway Carriage
(2, "From a Railway Carriage", "What is the poem 'From a Railway Carriage' about?", "The poem describes a journey by train as seen through the window of a railway carriage. The train moves so fast that bridges, houses, hedges, meadows and stations rush past in a moment. The speaker catches only quick glimpses of people and places before they disappear. The poem captures the speed and excitement of train travel."),
(2, "From a Railway Carriage", "Why does the poet say the train is 'faster than fairies, faster than witches'?", "In children's stories, fairies and witches fly very fast by magic. By saying the train is faster than them, the poet shows how amazingly swift the train seems to a child. The comparison also gives the poem a magical, playful tone. It suggests that the train itself is like a wonder."),
(2, "From a Railway Carriage", "Which sights does the traveller see from the train?", "The traveller sees bridges, houses, hedges and ditches, and horses and cattle in the meadows. He sees painted stations, a child climbing and gathering brambles, and a tramp standing and staring. He also sees a green where daisies grow, a runaway cart with a man and his load, a mill and a river. Each sight lasts only a moment."),
(2, "From a Railway Carriage", "Explain: 'And charging along like troops in a battle, / All through the meadows the horses and cattle'.", "To the passenger, the horses and cattle seem to rush past like soldiers charging in battle. Actually it is the train that is moving, but from inside it the animals appear to be running. This simile shows the speed of the train and the excitement of the scene."),
(2, "From a Railway Carriage", "What does the line 'Each a glimpse and gone for ever!' tell us?", "This last line tells us that every sight is seen only for a moment and then lost from view. The train never stops, so the traveller cannot look at anything for long. The line also suggests that moments in life pass quickly and do not return."),
(2, "From a Railway Carriage", "How does the poet create the effect of speed in the poem?", "The poet uses short lines, quick rhythm and rhyming couplets that sound like the rattle of wheels on the rails. He lists many sights one after another without pause. Words such as 'charging', 'fly', 'whistle by' and 'glimpse' add to the sense of motion. The reader feels as if he too is rushing along."),
(2, "From a Railway Carriage", "Point out two similes in the poem 'From a Railway Carriage'.", "One simile is 'charging along like troops in a battle', which compares the horses and cattle to soldiers. Another is 'Fly as thick as driving rain', which compares the rushing sights to heavy, wind-driven rain. Both similes show how quickly the scenes pass the train."),
# General themes
(1, "General", "What is eco-tourism? Why is it important for the northern areas of Pakistan?", "Eco-tourism is responsible travel to natural places that protects the environment and benefits local people. The northern areas of Pakistan have mountains, glaciers, lakes and valleys that attract many tourists. If tourism is not controlled, litter and building can spoil this beauty. Eco-tourism keeps these areas clean while giving jobs to local communities."),
(1, "General", "Why are the northern mountains of Pakistan famous around the world?", "The north of Pakistan is where the Karakoram, Himalaya and Hindu Kush ranges meet. It has K2, the second highest mountain in the world, and Nanga Parbat, along with other peaks above 8,000 metres. It also has some of the longest glaciers outside the polar regions. Climbers, trekkers and tourists come from all over the world to see them."),
(1, "General", "What is Artificial Intelligence? Give two examples from daily life.", "Artificial Intelligence (AI) is the ability of computer programs to do tasks that normally need human thinking, such as understanding speech or recognising pictures. Voice assistants on mobile phones that answer spoken questions use AI. Map applications that suggest the fastest route and websites that recommend videos also use AI."),
(1, "General", "What are the benefits and dangers of AI in daily life?", "AI saves time, helps doctors find diseases, translates languages and makes many machines smarter. It can help students learn at their own pace. However, it can also spread false information, take away some jobs and be misused to invade people's privacy. We should use AI wisely and check what it tells us."),
(1, "General", "What are the harmful effects of drug addiction?", "Drug addiction damages the brain, heart, lungs and other organs and can lead to death. An addict loses interest in studies and work and often becomes aggressive or depressed. Addiction ruins family life and leads many people to crime to pay for drugs. It also wastes the energy of young people, who are the future of the nation."),
(1, "General", "How can drug education help to protect young people?", "Drug education tells young people about the real dangers of drugs before they are tempted to try them. It teaches them how to say no to friends who offer drugs. It also tells them where to get help if they or someone they know has a problem. Parents, teachers and the media all have a part to play in it."),
]

GSQ = [
("Define a gerund. Use it in two sentences in two different ways.", "A gerund is the -ing form of a verb used as a noun. As subject: Swimming is a good exercise. As object: She enjoys reading stories."),
("What is an infinitive? Give two examples in sentences.", "An infinitive is the base form of a verb, usually with 'to', used as a noun, adjective or adverb. Examples: I want to learn English. He came here to meet his teacher."),
("Define a participle. Write one sentence each with a present and a past participle.", "A participle is a verb form used as an adjective. Present participle: The crying child was hungry. Past participle: The broken window was repaired."),
("Define a metaphor. Give two examples.", "A metaphor is a figure of speech in which one thing is said to be another without using 'like' or 'as'. Examples: Life is a journey. He is a lion in the battlefield."),
("Define a simile with two examples.", "A simile is a figure of speech that compares two different things using 'like' or 'as'. Examples: She is as busy as a bee. The child's face shone like the moon."),
("What is personification? Give two examples.", "Personification gives human qualities or actions to things, animals or ideas. Examples: The wind whispered through the trees. Painted stations whistle by."),
("What is alliteration? Give two examples.", "Alliteration is the repetition of the same consonant sound at the beginning of nearby words. Examples: Peter Piper picked a peck of pickled peppers. 'Faster than fairies' repeats the 'f' sound."),
("Define hyperbole with two examples.", "Hyperbole is deliberate exaggeration used for effect and not meant literally. Examples: I have told you a million times. My bag weighs a ton."),
("What is onomatopoeia? Give two examples.", "Onomatopoeia is the use of words whose sounds imitate the sounds they name. Examples: The bees buzzed in the garden. The clock went tick-tock all night."),
("What is a rhyming couplet? Give an example.", "A rhyming couplet is a pair of lines that come one after the other and rhyme. Example: 'Faster than fairies, faster than witches, / Bridges and houses, hedges and ditches.'"),
("Name the four kinds of sentences with one example of each.", "Declarative: Pakistan is my country. Interrogative: Where do you live? Imperative: Please shut the door. Exclamatory: What a beautiful garden it is!"),
("What is the difference between active and passive voice? Give one example.", "In the active voice the subject does the action; in the passive voice the subject receives the action. Active: Ali wrote a letter. Passive: A letter was written by Ali."),
("Change into passive voice: (a) She cleans the room. (b) They are building a bridge. (c) The boy broke the glass.", "(a) The room is cleaned by her. (b) A bridge is being built by them. (c) The glass was broken by the boy."),
("Change into indirect speech: (a) He said, \"I am happy.\" (b) She said to me, \"Open the window.\" (c) He asked me, \"Are you ready?\"", "(a) He said that he was happy. (b) She told me to open the window. (c) He asked me whether I was ready."),
("What is the use of a comma and a full stop? Give one example of each.", "A comma marks a short pause and separates items in a list: I bought apples, oranges and bananas. A full stop marks the end of a statement: The sun sets in the west."),
("When do we use the apostrophe and inverted commas? Give one example of each.", "The apostrophe shows possession or a missing letter: Ali's book; don't. Inverted commas enclose the exact words of a speaker: He said, \"I am tired.\""),
("Define a preposition. Use 'in', 'on' and 'at' correctly in sentences.", "A preposition shows the relation of a noun or pronoun to another word. The pen is in the box. The book is on the table. We will meet at the gate."),
("Define a conjunction. Give examples of a coordinating and a subordinating conjunction.", "A conjunction joins words, phrases or clauses. Coordinating: I called him, but he did not answer. Subordinating: We stayed at home because it was raining."),
("What are articles? When do we use 'a', 'an' and 'the'?", "'A' and 'an' are indefinite articles used before singular countable nouns: 'a' before a consonant sound (a book) and 'an' before a vowel sound (an hour). 'The' is the definite article used for a particular or unique thing: The moon shines at night."),
("Define a clause. What is the difference between an independent and a dependent clause?", "A clause is a group of words with a subject and a verb. An independent clause makes complete sense on its own: I went home. A dependent clause cannot stand alone: because I was tired. Together: I went home because I was tired."),
("What is a phrase? How is it different from a clause?", "A phrase is a group of words without its own subject and verb, such as 'in the morning'. A clause has a subject and a verb, such as 'when the sun rose'. A phrase does not make complete sense, while an independent clause does."),
("Give the synonyms of: brave, begin, happy.", "brave — courageous; begin — start/commence; happy — glad/joyful."),
("Give the antonyms of: honest, ancient, victory.", "honest — dishonest; ancient — modern; victory — defeat."),
("Use each pair of words in sentences to show the difference: (a) principal/principle (b) quite/quiet.", "(a) The principal addressed the students. Honesty is his principle. (b) The test was quite easy. Please keep quiet in the library."),
("Define an adjective and an adverb with one example each.", "An adjective describes a noun or pronoun: She has a red car. An adverb modifies a verb, adjective or another adverb: He walked slowly."),
("What is a noun? Name four kinds of nouns with examples.", "A noun is the name of a person, place, thing or idea. Proper noun: Quetta. Common noun: city. Collective noun: army. Abstract noun: honesty."),
]

MCQ += [
("pos", "Identify the gerund: Reading books improves the mind.", ["Reading", "books", "improves", "mind"], "A gerund is an -ing verb used as a noun."),
("pos", "Identify the infinitive: She wants to become a doctor.", ["to become", "wants", "she", "doctor"], "'to' + base verb is an infinitive."),
("pos", "Choose the abstract noun:", ["kindness", "table", "teacher", "river"], "Kindness names a quality."),
("pos", "Identify the collective noun: A herd of cows was grazing.", ["herd", "cows", "grazing", "was"], "'Herd' names a group."),
("pos", "Identify the pronoun: They went to the market.", ["They", "went", "market", "to"], "'They' replaces a noun."),
("prep", "Fill in the blank: The train arrived ____ 6 o'clock.", ["at", "in", "on", "by the"], "'At' with an exact time."),
("prep", "Fill in the blank: My birthday falls ____ Monday.", ["on", "in", "at", "since"], "'On' with days."),
("prep", "Fill in the blank: He is afraid ____ dogs.", ["of", "from", "with", "by"], "'Afraid of' is correct."),
("article", "Choose the correct article: She is ____ university student.", ["a", "an", "the", "no article"], "'University' begins with a consonant sound /j/."),
("article", "Choose the correct article: I waited for ____ hour.", ["an", "a", "the", "no article"], "'Hour' begins with a vowel sound."),
("tense", "Choose the correct tense: I ____ my homework already.", ["have finished", "finish", "will finish", "was finishing"], "Present perfect with 'already'."),
("tense", "Choose the correct tense: If it rains, we ____ at home.", ["will stay", "stayed", "had stayed", "would have stayed"], "First conditional: present + will."),
("tense", "Choose the correct tense: She ____ a letter when the light went off.", ["was writing", "writes", "has written", "will write"], "Past continuous for an action in progress in the past."),
("voice", "Choose the passive voice: 'They are painting the wall.'", ["The wall is being painted by them.", "The wall was painted by them.", "The wall has been painted by them.", "The wall is painted by them."], "Present continuous passive: is being + past participle."),
("voice", "Choose the indirect speech: He said, \"I am ill.\"", ["He said that he was ill.", "He said that I am ill.", "He said that he is ill today.", "He told that I was ill."], "Present changes to past; 'I' becomes 'he'."),
("voice", "Choose the indirect speech: She said to me, \"Please help me.\"", ["She requested me to help her.", "She said me to help her.", "She requested me that help me.", "She told me please help her."], "Imperative requests use 'requested ... to'."),
("agree", "Choose the correct verb: Neither Ali nor his friends ____ present.", ["were", "was", "is", "has"], "The verb agrees with the nearer subject 'friends'."),
("agree", "Choose the correct verb: Mathematics ____ my favourite subject.", ["is", "are", "were", "have"], "'Mathematics' is singular."),
("conj", "Choose the correct word: ____ he was poor, he was honest.", ["Although", "Because", "Unless", "So"], "Contrast."),
("conj", "Choose the correct word: Hurry up, ____ you will miss the bus.", ["or", "and", "but", "because"], "'Or' warns of a result."),
("vocab", "Choose the synonym of 'glimpse':", ["quick look", "long stare", "loud noise", "deep sleep"], "A glimpse is a brief look."),
("vocab", "Choose the antonym of 'reluctant':", ["willing", "unwilling", "slow", "sad"], "Opposite of unwilling."),
("vocab", "The idiom 'a piece of cake' means:", ["something very easy", "a sweet dish", "a small share", "a costly thing"], "Idiomatic meaning."),
]

# POEMS: (title, poet, year, model summary) — "Write the summary of the poem '<title>' by <poet>." All pre-1929.
POEMS = [
("From a Railway Carriage", "Robert Louis Stevenson", 1885,
 "In this poem the poet describes what a passenger sees from the window of a fast-moving train. The train seems faster than fairies and witches, and bridges, houses, hedges and ditches rush past in a moment. Horses and cattle in the meadows appear to charge along like troops in a battle. The sights of hills and plains fly past as thick as driving rain, and painted stations whistle by in the wink of an eye. The traveller catches brief glimpses of a child gathering brambles, a tramp standing and gazing, a green full of daisies, and a runaway cart with a man and his load. A mill and a river also flash past. Every scene is only a glimpse and then gone for ever. Through its quick rhythm the poem captures the speed and excitement of a train journey."),
("Daffodils", "William Wordsworth", 1807,
 "The poet was wandering alone like a cloud over valleys and hills when he suddenly saw a large crowd of golden daffodils beside a lake under the trees. The flowers were fluttering and dancing in the breeze. They stretched in an endless line along the bay, like the stars that twinkle in the Milky Way, and he saw ten thousand of them at a glance. The waves of the lake also danced, but the daffodils outdid them in joy. The poet felt that he could not help being happy in such cheerful company. At that time he did not realise what wealth the scene had given him. Later, whenever he lies on his couch in a thoughtful or empty mood, the daffodils flash upon his 'inward eye' and his heart fills with pleasure and dances with them. The poem shows the lasting joy that nature can give to the human mind."),
("The Village Blacksmith", "Henry Wadsworth Longfellow", 1840,
 "The poem describes a village blacksmith who works in his smithy under a spreading chestnut tree. He is a strong man with large, muscular hands, long black hair and a face tanned by work. He works hard from morning till night and earns his living honestly, so he owes nothing to anyone and can face the whole world with self-respect. Children coming home from school love to watch the roaring fire and the flying sparks. On Sundays he goes to church and hears his daughter singing in the choir; her voice reminds him of her dead mother and he wipes away a tear. His life is a mixture of toiling, rejoicing and sorrowing. Each day he begins some task and finishes it, and so he earns a night's rest. The poet thanks him for the lesson that our fortunes are shaped by honest work, just as iron is shaped at the forge."),
("A Psalm of Life", "Henry Wadsworth Longfellow", 1838,
 "In this poem the poet rejects the gloomy idea that life is only an empty dream. He says that life is real and serious, and the grave is not its final goal; the body returns to dust, but the soul does not. The purpose of life is neither pleasure nor sorrow but action, so that every tomorrow finds us better than today. Time is short, and our hearts are beating like muffled drums towards the grave. In the battlefield of the world we should not be like dumb, driven cattle but heroes in the struggle. We should not trust the future or mourn the past but act in the living present with faith in God. The lives of great men remind us that we too can make our lives noble and leave 'footprints on the sands of time' to guide others. The poet ends by urging us to be up and doing, ready to work hard and to wait patiently."),
("Leisure", "W. H. Davies", 1911,
 "In this short poem the poet regrets that modern life is so full of cares that we have no time to stop and enjoy nature. He asks what kind of life it is if we cannot stand and stare at the world around us. We have no time to stand under the trees and gaze peacefully, as sheep and cows do. We cannot watch squirrels hiding their nuts in the grass when we pass through the woods. We do not notice the streams shining in daylight like the starry sky at night. We have no time to notice Beauty dancing or to wait for her smile to spread from her eyes to her lips. The poet concludes that a life so busy that it has no time to stand and stare is a poor life. The poem teaches us to make time for rest and the simple beauties of nature."),
("The Solitary Reaper", "William Wordsworth", 1807,
 "The poet sees a young Highland girl reaping grain alone in a field and singing a sad song to herself. Her song fills the deep valley, and the poet asks passers-by either to stop and listen or to pass gently so as not to disturb her. He says that no nightingale ever sang a more welcome song to tired travellers in the Arabian desert, and no cuckoo in spring was ever so thrilling among the far islands of the Hebrides. The poet cannot understand the words, as she sings in her own language. He wonders whether she is singing of old unhappy events and battles long ago, or of some ordinary sorrow, loss or pain of everyday life. Whatever the theme, she sang as if her song would never end. The poet listened motionless and then went up the hill. He carried the music in his heart long after he could hear it no more."),
("Stopping by Woods on a Snowy Evening", "Robert Frost", 1923,
 "The speaker stops his horse on a snowy evening to watch the woods fill up with snow. He thinks he knows the owner of the woods, but the owner lives in the village and will not see him stopping there. His little horse finds it strange to stop where there is no farmhouse, between the woods and a frozen lake, on the darkest evening of the year. The horse shakes the bells on its harness as if to ask whether there is some mistake. The only other sounds are the soft wind and the falling snowflakes. The speaker finds the woods lovely, dark and deep and is tempted to stay. But he remembers that he has promises to keep and a long way to go before he can sleep. The poem suggests that duty must come before rest and pleasure."),
("The Brook", "Alfred Lord Tennyson", 1855,
 "In this poem the brook tells the story of its own journey. It starts from the haunts of the coot and the heron and sparkles out among the ferns before hurrying down into the valley. It rushes down hills, slips between ridges and flows past many little villages, a town and dozens of bridges. It chatters over stony ways, bubbles into swirling bays and babbles on the pebbles. It winds about through fields, carrying flowers and foam, and moves slowly through the meadows past the shining shallows. Finally it joins the brimming river. Throughout the poem the brook repeats that men may come and men may go, but it goes on for ever. The poem contrasts the short life of human beings with the endless flow of nature."),
]

# STANZA9: (title, poet, lines, model summary) — stanzas quoted exactly from pre-1929 poems.
STANZA9 = [
("From a Railway Carriage", "Robert Louis Stevenson",
 "Faster than fairies, faster than witches,\nBridges and houses, hedges and ditches;\nAnd charging along like troops in a battle,\nAll through the meadows the horses and cattle:\nAll of the sights of the hill and the plain\nFly as thick as driving rain;\nAnd ever again, in the wink of an eye,\nPainted stations whistle by.",
 "The poet describes the amazing speed of a train. It seems faster than fairies and witches, and bridges, houses, hedges and ditches rush past. The horses and cattle in the meadows appear to charge along like soldiers in a battle. All the sights of hills and plains fly past as thickly as driving rain, and stations disappear in the wink of an eye."),
("From a Railway Carriage", "Robert Louis Stevenson",
 "Here is a child who clambers and scrambles,\nAll by himself and gathering brambles;\nHere is a tramp who stands and gazes;\nAnd there is the green for stringing the daisies!\nHere is a cart run away in the road\nLumping along with man and load;\nAnd here is a mill and there is a river:\nEach a glimpse and gone for ever!",
 "From the train window the traveller catches quick glimpses of life outside. He sees a child climbing alone and picking brambles, a tramp standing and staring, and a green where daisies grow. He sees a runaway cart bumping along the road with a man and his load, and then a mill and a river. Each sight is seen for only a moment and then is lost for ever."),
("Daffodils", "William Wordsworth",
 "For oft, when on my couch I lie\nIn vacant or in pensive mood,\nThey flash upon that inward eye\nWhich is the bliss of solitude;\nAnd then my heart with pleasure fills,\nAnd dances with the daffodils.",
 "The poet says that the memory of the daffodils has become a lasting treasure. Often, when he lies on his couch with an empty or thoughtful mind, the picture of the flowers flashes before his imagination, which is the blessing of being alone. At such times his heart fills with joy and seems to dance with the daffodils. The stanza shows how beautiful sights of nature give comfort long afterwards."),
("Leisure", "W. H. Davies",
 "What is this life if, full of care,\nWe have no time to stand and stare.\n\nNo time to stand beneath the boughs\nAnd stare as long as sheep or cows.\n\nNo time to see, when woods we pass,\nWhere squirrels hide their nuts in grass.",
 "The poet asks what value life has if we are so full of worries that we cannot stop to look at the world around us. We have no time to stand under the trees and gaze calmly, as sheep and cows do. When we pass through the woods we do not notice the squirrels hiding their nuts in the grass. The lines regret that busy modern life leaves no time to enjoy nature."),
("A Psalm of Life", "Henry Wadsworth Longfellow",
 "Lives of great men all remind us\nWe can make our lives sublime,\nAnd, departing, leave behind us\nFootprints on the sands of time;",
 "The poet says that the lives of great people show us that we too can make our own lives noble and grand. If we live well, then when we leave this world we will leave behind a good example, like footprints on the sands of time, for others to follow."),
("The Village Blacksmith", "Henry Wadsworth Longfellow",
 "Under a spreading chestnut-tree\nThe village smithy stands;\nThe smith, a mighty man is he,\nWith large and sinewy hands;\nAnd the muscles of his brawny arms\nAre strong as iron bands.",
 "The poet introduces the village blacksmith, whose workshop stands under a wide chestnut tree. The blacksmith is a powerful man with large, strong hands. The muscles of his arms are as strong as bands of iron, which shows the strength he has gained through hard work."),
("The Solitary Reaper", "William Wordsworth",
 "Behold her, single in the field,\nYon solitary Highland Lass!\nReaping and singing by herself;\nStop here, or gently pass!\nAlone she cuts and binds the grain,\nAnd sings a melancholy strain;\nO listen! for the Vale profound\nIs overflowing with the sound.",
 "The poet asks us to look at a Highland girl working alone in a field. She is cutting and binding the grain and singing to herself. He asks passers-by to stop and listen or to pass quietly so as not to disturb her. She sings a sad song, and the deep valley is filled with its sound."),
("Stopping by Woods on a Snowy Evening", "Robert Frost",
 "The woods are lovely, dark and deep,\nBut I have promises to keep,\nAnd miles to go before I sleep,\nAnd miles to go before I sleep.",
 "The speaker is charmed by the beauty of the dark, deep woods and is tempted to stay there. But he remembers that he has promises to fulfil and a long way to travel before he can rest. The repeated last line stresses that duty comes before rest, and it may also suggest the long journey of life before death."),
("The Arrow and the Song", "Henry Wadsworth Longfellow",
 "Long, long afterward, in an oak\nI found the arrow, still unbroke;\nAnd the song, from beginning to end,\nI found again in the heart of a friend.",
 "Long after shooting the arrow, the poet found it unbroken in an oak tree. He also found the song he had once sung, kept whole in the heart of a friend. The stanza suggests that our words and deeds are not lost; a kind word or song lives on in the memory of those who love us."),
("Abou Ben Adhem", "Leigh Hunt",
 "Abou Ben Adhem (may his tribe increase!)\nAwoke one night from a deep dream of peace,\nAnd saw, within the moonlight in his room,\nMaking it rich, and like a lily in bloom,\nAn angel writing in a book of gold:—",
 "The poet prays that people like Abou Ben Adhem may increase in number. One night Abou Ben Adhem woke from a peaceful sleep and saw an angel in the moonlight of his room. The angel's presence made the room look rich and beautiful like a lily in bloom, and the angel was writing in a golden book."),
]

# PASSAGE5: (title, text, [5 questions], answer guide) — original passages (PaperBank), 180-320 words.
PASSAGE5 = [
("The Partition of Bengal (1905)",
 "In the early twentieth century, Bengal was the largest province of British India. It included Bengal, Bihar and Orissa, and it was far too big to be governed properly from Calcutta. The eastern districts, where most people were Muslims, were especially neglected. They had few schools, roads or industries, and most of their wealth flowed to Calcutta.\n\nIn 1905 the Viceroy, Lord Curzon, decided to divide the province. The partition came into effect on 16 October 1905. A new province of Eastern Bengal and Assam was created, with Dacca as its capital, and it had a Muslim majority. The western part, with Calcutta, remained a separate province.\n\nThe Muslims of the east welcomed the partition. For the first time they hoped to get better schools, more jobs and a fair share in government. The Hindu leaders, however, opposed it strongly. They claimed that it divided the Bengali nation, and they started a movement to boycott British goods and use only local products. Protests and violence spread across the province.\n\nIn 1911 the British government gave way. At the Delhi Darbar, King George V announced that the partition would be cancelled, and the capital of India would move from Calcutta to Delhi. The Muslims were deeply disappointed. They felt that the government had ignored their interests because of pressure from the stronger community. This experience convinced many Muslims that they needed their own political organisation, and it strengthened the All-India Muslim League, which had been founded at Dacca in 1906.",
 ["Why was it difficult to govern the province of Bengal before 1905?",
  "Which new province was created in 1905 and what was its capital?",
  "Why did the Muslims of East Bengal welcome the partition?",
  "How did the Hindu leaders react to the partition?",
  "What lesson did the Muslims learn when the partition was cancelled in 1911?"],
 "Bengal was too large to govern from Calcutta and the east was neglected; Eastern Bengal and Assam with Dacca as capital; Muslims hoped for schools, jobs and a fair share; Hindus protested and boycotted British goods; Muslims felt ignored and saw the need for their own political party (Muslim League, 1906)."),
("Women's Empowerment",
 "Women make up almost half of the population of Pakistan. No country can make real progress if half of its people are kept away from education, work and decision-making. Women's empowerment means giving women the knowledge, confidence and opportunities to make choices about their own lives and to take part fully in society.\n\nEducation is the first step towards empowerment. An educated woman can understand her rights, look after the health of her family and earn a living if she needs to. She also passes on the value of learning to her children. It is often said that when you educate a man you educate one person, but when you educate a woman you educate a whole family.\n\nToday Pakistani women are doing excellent work in many fields. They are doctors, teachers, engineers, pilots, police officers and members of parliament. Many women in villages run small businesses from their homes, such as embroidery and food preparation, and support their families with pride.\n\nYet many problems remain. In some areas girls are taken out of school at a young age, and women do not get equal pay or safe places to work. Some families still believe that a girl's education is a waste of money. These attitudes must change.\n\nThe government, schools and families all have a role to play. More schools for girls, safe transport and fair laws can open new doors. Most importantly, every family should treat its sons and daughters equally, because a strong nation is built by strong women and men working side by side.",
 ["What does women's empowerment mean?",
  "Why is education called the first step towards empowerment?",
  "In which fields are Pakistani women doing well today?",
  "What problems do women still face?",
  "What should families and the government do to empower women?"],
 "Empowerment gives women knowledge, confidence and opportunities to make choices; an educated woman knows her rights, cares for her family and can earn; women work as doctors, teachers, engineers, pilots, police officers, legislators and home-based entrepreneurs; problems include early school dropout, unequal pay, unsafe workplaces and old attitudes; more girls' schools, safe transport, fair laws and equal treatment at home."),
("Digital Media",
 "Not long ago, people got their news from newspapers, radio and television. Today, most young people get it from their mobile phones. Digital media includes websites, social media, video-sharing platforms, online newspapers and messaging apps. It has changed the way we learn, communicate and spend our free time.\n\nDigital media has many advantages. News reaches us within minutes of an event. Students can watch lessons, read books and take online courses from home. Families separated by long distances can see and talk to one another through video calls. Small businesses can advertise their products to thousands of customers at very little cost.\n\nHowever, digital media also has a darker side. False news and rumours spread very quickly because anyone can post anything without checking it. Many people spend long hours scrolling through their phones, which harms their sleep, eyesight and studies. Some users face online bullying, and others share personal information that can be misused by criminals.\n\nThe solution is not to stay away from digital media but to use it wisely. Before believing or sharing a message, we should check whether it comes from a reliable source. We should set limits on our screen time and keep our passwords and personal details private. Parents and teachers should guide children about safe online behaviour.\n\nDigital media is a powerful tool. Like fire, it can cook our food or burn our house. It is up to us whether we use it to learn and grow or allow it to waste our time and harm us.",
 ["What is included in digital media?",
  "Give two advantages of digital media mentioned in the passage.",
  "Why does false news spread quickly on digital media?",
  "How can we use digital media wisely?",
  "Why does the writer compare digital media to fire?"],
 "Websites, social media, video platforms, online newspapers and messaging apps; fast news, online learning, video calls, cheap advertising; anyone can post without checking; check sources, limit screen time, keep details private, guidance from elders; it can be useful or harmful depending on how it is used."),
("The Mountains of Pakistan",
 "Pakistan is blessed with some of the highest and most beautiful mountains in the world. In the far north, three great mountain ranges, the Karakoram, the Himalaya and the Hindu Kush, meet near Gilgit. Of the fourteen peaks on Earth that rise above 8,000 metres, five are in Pakistan.\n\nThe most famous of them is K2, which stands 8,611 metres high in the Karakoram Range. It is the second highest mountain in the world after Mount Everest, and climbers consider it even harder and more dangerous to climb. Nanga Parbat, in the western Himalaya, is another giant. Its huge walls of rock and ice have earned it the name 'Killer Mountain' among climbers.\n\nThe northern mountains also contain some of the longest glaciers outside the polar regions, such as the Baltoro and the Biafo. These glaciers store fresh water as ice. In summer they melt and feed the Indus and its tributaries, which provide water for farms and cities across the country. In this way the mountains are the water tanks of Pakistan.\n\nThe mountains are home to people with their own languages, crafts and traditions. Every year thousands of tourists visit valleys such as Hunza, Skardu and Swat to enjoy the fresh air, lakes and snow-covered peaks.\n\nHowever, rising temperatures are making the glaciers melt faster, and careless tourists leave behind plastic and litter. If we want future generations to enjoy these wonders, we must protect the mountains, keep them clean and use their resources wisely.",
 ["Which three mountain ranges meet in the north of Pakistan?",
  "Why is K2 famous?",
  "Why are the mountains called the 'water tanks' of Pakistan?",
  "Name two valleys of the north that tourists like to visit.",
  "What dangers do the mountains face today?"],
 "Karakoram, Himalaya and Hindu Kush; second highest peak (8,611 m), very hard to climb; glaciers store water and feed the Indus in summer; Hunza, Skardu or Swat; faster melting of glaciers and litter left by tourists."),
("Honesty in Business",
 "Every day millions of people buy and sell goods. A shopkeeper sells flour, a farmer sells vegetables, and a company sells mobile phones. All of this trade depends on one simple thing: trust. When customers trust a seller, they come back again and again. When that trust is broken, they go elsewhere and warn others too.\n\nAn honest trader gives full weight and correct measure. He does not hide the faults of his goods or mix bad items with good ones. He charges a fair price and keeps his promises about delivery and quality. Such a trader may not become rich overnight, but his business grows steadily because people value his name.\n\nDishonest traders try to earn quick money. Some sell fake medicines or add water to milk. Others store goods to create a shortage and then sell them at high prices. Such practices may bring profit for a short time, but they harm the health and wealth of the people and destroy the trader's reputation once the truth comes out.\n\nIslam gives great importance to honesty in trade. The Holy Prophet (PBUH) was himself a trader and was known as Al-Amin, the trustworthy, even before his prophethood. He taught that the truthful and trustworthy merchant will be with the prophets, the truthful and the martyrs on the Day of Judgement.\n\nIf honesty becomes the rule in our markets, customers will be safe, businesses will grow and the whole economy will become stronger. Honesty is not only a moral duty; it is also the best policy for long-term success.",
 ["On what does all trade depend, according to the passage?",
  "What are the qualities of an honest trader?",
  "Give two examples of dishonest practices in business.",
  "What was the Holy Prophet (PBUH) called before his prophethood and why?",
  "How does honesty in business help the whole country?"],
 "Trust; full weight, correct measure, no hidden faults, fair price, keeps promises; fake medicines, watered milk, hoarding; Al-Amin, the trustworthy, because he was honest as a trader; customers are safe, businesses grow and the economy becomes stronger."),
("Eco-tourism",
 "Tourism is one of the fastest-growing industries in the world. People travel to see new places, enjoy nature and learn about other cultures. But when large numbers of tourists visit a fragile area without care, they can damage the very beauty they came to enjoy. Eco-tourism offers a better way.\n\nEco-tourism means responsible travel to natural areas. It aims to protect the environment, respect local culture and benefit the people who live there. An eco-tourist stays in small local guest houses rather than large hotels, eats local food and hires local guides. In this way the money from tourism stays in the community and gives people a reason to protect their forests, rivers and wildlife.\n\nThe northern areas of Pakistan are ideal for eco-tourism. Valleys such as Hunza, Skardu, Naran and Chitral offer mountains, glaciers, lakes and ancient traditions. Every summer, however, some visitors leave behind plastic bottles and wrappers, play loud music and drive vehicles where they should not. New buildings are put up without planning, and waste flows into the rivers.\n\nEveryone can help. Tourists should carry their litter back with them, stay on marked paths and respect local customs. The government should control building near lakes and rivers and train young people from the area as guides. Local people should be partners in tourism, not only its servants.\n\nIf we follow the simple rule of taking nothing but pictures and leaving nothing but footprints, the beauty of our northern areas will last for generations to come.",
 ["What harm can careless tourism do?",
  "What is eco-tourism?",
  "How does eco-tourism help local people?",
  "What should tourists do to protect the northern areas?",
  "Explain the rule 'take nothing but pictures and leave nothing but footprints'."],
 "It damages the beauty it comes to enjoy; responsible travel that protects nature, respects culture and benefits local people; money stays in the community through guest houses, food and guides; carry litter back, stay on paths, respect customs; enjoy nature without taking or leaving anything that harms it."),
("Saying No to Drugs",
 "Drug abuse is one of the most serious problems facing young people today. It often begins with curiosity or with pressure from friends who say that a drug will make a person feel relaxed, confident or grown-up. Many young people take the first step without realising that it can lead to a trap from which it is very hard to escape.\n\nDrugs change the way the brain works. At first a person may feel pleasure, but soon the body begins to demand more and more. This is called addiction. An addict loses interest in studies, work and family. His health declines; he may suffer from heart and lung disease, loss of memory and depression. Some addicts turn to stealing to pay for drugs, and many die young.\n\nThe harm does not stop with the addict. Parents suffer shame and sorrow, and family savings are spent on treatment. Society loses the talent and energy of young people who could have become doctors, teachers, soldiers or engineers.\n\nPrevention is better than cure. Students should learn the facts about drugs and the courage to say no, even to close friends. Parents should spend time with their children, listen to their problems and notice any sudden change in behaviour. Schools can arrange awareness programmes, and sports and hobbies can keep young minds busy in healthy ways.\n\nThose who are already addicted should not be treated as criminals but as patients who need help. With proper treatment, care and support, many of them can return to a normal and useful life.",
 ["How does drug abuse often begin among young people?",
  "What is addiction?",
  "How does drug abuse harm society?",
  "What can parents and schools do to prevent drug abuse?",
  "How should addicts be treated, according to the writer?"],
 "Curiosity or pressure from friends; the body demands more and more of the drug; society loses the talent and energy of youth and families suffer; parents spend time and notice changes, schools arrange awareness programmes, sports and hobbies; as patients who need treatment and support, not as criminals."),
("Artificial Intelligence in Our Lives",
 "A few years ago, the idea of talking to a machine and getting a sensible answer seemed like science fiction. Today it is part of daily life. When a mobile phone suggests the next word as we type, when a map app finds the fastest route through traffic, or when a website recommends a video we might like, Artificial Intelligence is at work.\n\nArtificial Intelligence, or AI, is the ability of computer programs to perform tasks that usually need human intelligence, such as understanding language, recognising faces or making decisions. AI systems learn from huge amounts of information. The more examples they study, the better they become at their tasks.\n\nAI is helping people in many fields. Doctors use it to spot signs of disease in X-rays and scans. Farmers use it to predict the weather and check the health of their crops. Students use it to practise languages and get explanations of difficult topics. Banks use it to detect fraud.\n\nBut AI also brings challenges. Machines can make mistakes, and some programs produce answers that sound correct but are false. Some jobs may be taken over by machines, so workers will need new skills. There are also concerns about privacy, because AI systems collect a great deal of personal information.\n\nAI is a tool, and like every tool it depends on the person who uses it. Students should learn how it works, use it to support their own thinking rather than replace it, and always check important information from reliable sources.",
 ["Give two examples of AI in daily life from the passage.",
  "What is Artificial Intelligence?",
  "How do AI systems become better at their tasks?",
  "Name two fields in which AI is helping people.",
  "What advice does the writer give to students about using AI?"],
 "Word suggestions while typing, map routes, video recommendations; programs that do tasks needing human intelligence; by learning from many examples; medicine, farming, education or banking; learn how it works, use it to support thinking, and check information from reliable sources."),
]

# TOURDU: ([7 English sentences], model Urdu translations, one per line) — "Translate any six into Urdu."
TOURDU = [
(["I get up early in the morning.", "My mother is cooking food in the kitchen.", "We should respect our teachers.",
  "The children are playing in the park.", "He did not go to school yesterday.", "Please close the door.",
  "It has been raining since morning."],
 "میں صبح سویرے اٹھتا ہوں۔\nمیری والدہ باورچی خانے میں کھانا پکا رہی ہیں۔\nہمیں اپنے اساتذہ کا احترام کرنا چاہیے۔\nبچے پارک میں کھیل رہے ہیں۔\nوہ کل اسکول نہیں گیا۔\nبراہِ مہربانی دروازہ بند کر دیجیے۔\nصبح سے بارش ہو رہی ہے۔"),
(["Quetta is a beautiful city.", "It is very cold here in winter.", "My brother has bought a new bicycle.",
  "Do you know his address?", "The shops close at nine o'clock.", "She will visit her grandmother tomorrow.",
  "Never tell a lie."],
 "کوئٹہ ایک خوبصورت شہر ہے۔\nیہاں سردیوں میں بہت ٹھنڈ ہوتی ہے۔\nمیرے بھائی نے ایک نئی سائیکل خریدی ہے۔\nکیا آپ اس کا پتا جانتے ہیں؟\nدکانیں نو بجے بند ہو جاتی ہیں۔\nوہ کل اپنی دادی سے ملنے جائے گی۔\nکبھی جھوٹ مت بولو۔"),
(["Water is a great blessing of Allah.", "Do not waste water.", "The farmer works hard in the fields.",
  "I have finished my homework.", "Where are you going?", "The train was two hours late.",
  "We will go to Ziarat in summer."],
 "پانی اللہ کی ایک بڑی نعمت ہے۔\nپانی ضائع نہ کرو۔\nکسان کھیتوں میں سخت محنت کرتا ہے۔\nمیں نے اپنا گھر کا کام ختم کر لیا ہے۔\nآپ کہاں جا رہے ہیں؟\nریل گاڑی دو گھنٹے لیٹ تھی۔\nہم گرمیوں میں زیارت جائیں گے۔"),
(["Honesty is the best policy.", "My father reads the newspaper every day.", "The sun sets in the west.",
  "Ali was writing a letter.", "Who broke this glass?", "Help the poor.", "She has been ill for a week."],
 "ایمانداری بہترین حکمتِ عملی ہے۔\nمیرے والد روزانہ اخبار پڑھتے ہیں۔\nسورج مغرب میں غروب ہوتا ہے۔\nعلی خط لکھ رہا تھا۔\nیہ گلاس کس نے توڑا؟\nغریبوں کی مدد کرو۔\nوہ ایک ہفتے سے بیمار ہے۔"),
(["Our school starts at eight o'clock.", "The students are listening to the teacher.", "I like mangoes very much.",
  "He cannot swim.", "Did you see the match yesterday?", "Keep your room clean.",
  "The guests will arrive in the evening."],
 "ہمارا اسکول آٹھ بجے شروع ہوتا ہے۔\nطلبہ استاد کی بات سن رہے ہیں۔\nمجھے آم بہت پسند ہیں۔\nوہ تیر نہیں سکتا۔\nکیا آپ نے کل میچ دیکھا؟\nاپنا کمرہ صاف رکھو۔\nمہمان شام کو پہنچیں گے۔"),
(["Books are our best friends.", "My sister is younger than me.", "The doctor gave me some medicine.",
  "It is very hot today.", "Why are you late?", "Do not make a noise.", "They had left before we reached."],
 "کتابیں ہماری بہترین دوست ہیں۔\nمیری بہن مجھ سے چھوٹی ہے۔\nڈاکٹر نے مجھے کچھ دوا دی۔\nآج بہت گرمی ہے۔\nتم دیر سے کیوں آئے ہو؟\nشور مت کرو۔\nہمارے پہنچنے سے پہلے وہ جا چکے تھے۔"),
(["Pakistan came into being on 14 August 1947.", "We love our country.", "The baby is sleeping.",
  "I have never seen the sea.", "How old are you?", "Always obey your parents.",
  "The rain stopped in the afternoon."],
 "پاکستان 14 اگست 1947ء کو معرضِ وجود میں آیا۔\nہم اپنے وطن سے محبت کرتے ہیں۔\nبچہ سو رہا ہے۔\nمیں نے کبھی سمندر نہیں دیکھا۔\nآپ کی عمر کتنی ہے؟\nہمیشہ اپنے والدین کی فرمانبرداری کرو۔\nدوپہر کو بارش رک گئی۔"),
]

# TOENGLISH: ([5 Urdu sentences], model English translations, one per line) — "Translate into English."
TOENGLISH = [
(["وہ روزانہ صبح سیر کرتا ہے۔", "ہم کل لاہور جائیں گے۔", "کیا تم نے اپنا سبق یاد کر لیا ہے؟",
  "بچے میدان میں فٹ بال کھیل رہے تھے۔", "وقت کی قدر کرو۔"],
 "He goes for a walk every morning.\nWe will go to Lahore tomorrow.\nHave you learnt your lesson?\nThe children were playing football in the ground.\nValue your time."),
(["میرا بھائی ڈاکٹر ہے۔", "اس نے مجھے ایک کتاب تحفے میں دی۔", "بارش کی وجہ سے ہم باہر نہ جا سکے۔",
  "براہِ مہربانی آہستہ بولیے۔", "سورج مشرق سے نکلتا ہے۔"],
 "My brother is a doctor.\nHe (or She) gave me a book as a gift.\nWe could not go out because of the rain.\nPlease speak slowly.\nThe sun rises in the east."),
(["میں دو سال سے اس اسکول میں پڑھ رہا ہوں۔", "جھوٹ بولنا بری عادت ہے۔", "استاد نے طلبہ کو ایک کہانی سنائی۔",
  "کیا آپ میری مدد کریں گے؟", "درخت ہمیں سایہ اور پھل دیتے ہیں۔"],
 "I have been studying in this school for two years.\nTelling lies is a bad habit.\nThe teacher told the students a story.\nWill you help me?\nTrees give us shade and fruit."),
(["میری امی نے مزیدار کھانا پکایا۔", "وہ کل سے بیمار ہے۔", "ہمیں اپنے ماحول کو صاف رکھنا چاہیے۔",
  "گاڑی اسٹیشن سے روانہ ہو چکی تھی۔", "شور مت کرو، بچہ سو رہا ہے۔"],
 "My mother cooked a delicious meal.\nHe (or She) has been ill since yesterday.\nWe should keep our environment clean.\nThe train had left the station.\nDo not make a noise; the baby is sleeping."),
(["کوئٹہ کے پھل پورے ملک میں مشہور ہیں۔", "میں نے کبھی برف باری نہیں دیکھی۔", "علی اپنے دوست کا انتظار کر رہا ہے۔",
  "محنت کامیابی کی کنجی ہے۔", "تم نے کل خط کیوں نہیں لکھا؟"],
 "The fruits of Quetta are famous all over the country.\nI have never seen snowfall.\nAli is waiting for his friend.\nHard work is the key to success.\nWhy did you not write the letter yesterday?"),
(["ہمارے گاؤں میں ایک خوبصورت مسجد ہے۔", "کسان صبح سویرے کھیتوں میں جاتا ہے۔", "کیا آپ انگریزی بول سکتے ہیں؟",
  "ہم نے امتحان کی تیاری مکمل کر لی ہے۔", "غریبوں پر رحم کرو۔"],
 "There is a beautiful mosque in our village.\nThe farmer goes to the fields early in the morning.\nCan you speak English?\nWe have completed our preparation for the examination.\nBe kind to the poor."),
(["پاکستان ایک زرعی ملک ہے۔", "وہ ہر روز قرآن پاک کی تلاوت کرتی ہے۔", "جب میں گھر پہنچا تو بارش ہو رہی تھی۔",
  "اپنا کام وقت پر ختم کرو۔", "کتابیں علم کا خزانہ ہیں۔"],
 "Pakistan is an agricultural country.\nShe recites the Holy Quran every day.\nIt was raining when I reached home.\nFinish your work on time.\nBooks are a treasure of knowledge."),
]

LETTER9 = [
"Write a letter to your friend about the importance of women's empowerment.",
"Write a letter to your younger brother advising him to stay away from drugs and bad company.",
"Write a letter to your friend describing a trip to the northern areas of Pakistan and the need to keep them clean.",
"Write a letter to your father telling him how you are managing the stress of the coming examinations.",
"Write a letter to your friend about the uses and dangers of Artificial Intelligence for students.",
"Write a letter to the Editor of a newspaper about the problem of litter in your city.",
"Write a letter to your mother telling her about the prize-distribution ceremony held at your school.",
]

DIALOGUE9 = [
"Write a dialogue between two students about exam stress and how to manage it. (school library)",
"Write a dialogue between a teacher and a student about the harms of drug addiction. (classroom)",
"Write a dialogue between two friends planning an eco-friendly trip to Hunza. (at home)",
"Write a dialogue between a brother and a sister about the use of AI apps for homework. (at home)",
"Write a dialogue between a father and his daughter about the importance of girls' education. (drawing room)",
"Write a dialogue between a shopkeeper and a customer about honesty in business. (grocery shop)",
"Write a dialogue between two friends about the advantages and disadvantages of social media. (school canteen)",
]
