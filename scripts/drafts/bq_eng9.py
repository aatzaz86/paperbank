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
