# -*- coding: utf-8 -*-
"""Balochistan (BTBB) English 10 — task paper (language paper, 75 marks). Curriculum-based with UNSEEN texts,
like the Federal SLO paper, to stay clear of copyright on textbook lessons. Passages, sentences and writing
prompts are original (written by PaperBank). Poems are public domain (published before 1929: Wordsworth,
Tennyson, Frost 1923, Davies 1911, Blake). Units: 1 Reading, 2 Poetry, 3 Vocabulary and Grammar, 4 Writing.
MCQ: (topic, q, [correct, w, w, w], why); PASSAGES: (title, text, [5 q], ans); STANZAS: (title, poet, lines, ans);
POEMQ: (title, poet, lines, [3 q], ans); TRANS: (words, text, ans); SENT: (q, ans); PUNCT: (q, ans)."""

SUMMARY = "Write down a summary of the passage and suggest a suitable title."

MCQ = [
("pos", "Identify the verb: The children played happily in the garden.", ["played", "children", "happily", "garden"], "'Played' is the action word."),
("pos", "Choose the abstract noun:", ["honesty", "table", "boy", "river"], "Honesty names a quality, so it is abstract."),
("pos", "Choose the pronoun in: 'She gave him a book.'", ["She", "gave", "book", "a"], "'She' replaces a noun."),
("prep", "Fill in the blank: He is interested ____ science.", ["in", "at", "on", "for"], "'Interested in' is the correct collocation."),
("prep", "Fill in the blank: The cat jumped ____ the wall.", ["over", "in", "at", "of"], "'Over' shows movement across the top."),
("prep", "Fill in the blank: We have lived here ____ ten years.", ["for", "since", "from", "by"], "'For' with a period of time."),
("article", "Choose the correct article: She is ____ university student.", ["a", "an", "the", "no article"], "'University' begins with a consonant sound /j/."),
("article", "Choose the correct article: ____ Quaid-e-Azam founded Pakistan.", ["No article", "A", "An", "The"], "Proper nouns usually take no article."),
("tense", "Choose the correct tense: By next year, he ____ his degree.", ["will have completed", "completes", "completed", "is completing"], "Future perfect for an action finished before a future time."),
("tense", "Choose the correct tense: The train ____ before we reached the station.", ["had left", "leaves", "has left", "leaving"], "Past perfect for the earlier of two past actions."),
("tense", "Choose the correct tense: Look! It ____ outside.", ["is raining", "rains", "rained", "has rained"], "Present continuous for an action happening now."),
("voice", "Choose the passive voice of: 'They are building a new school.'", ["A new school is being built.", "A new school was built.", "A new school is built.", "A new school has built."], "Present continuous passive."),
("voice", "Choose the active voice of: 'The work has been completed by them.'", ["They have completed the work.", "They complete the work.", "They had completed the work.", "The work completed them."], "Present perfect active."),
("agree", "Choose the correct verb: Neither of the boys ____ ready.", ["is", "are", "were", "have"], "'Neither' takes a singular verb."),
("agree", "Choose the correct verb: Mathematics ____ my favourite subject.", ["is", "are", "were", "have"], "'Mathematics' is singular."),
("conj", "Choose the correct word: He is poor ____ honest.", ["but", "or", "nor", "so"], "Contrast between poor and honest."),
("conj", "Choose the correct word: Hurry up, ____ you will miss the bus.", ["or", "and", "but", "so"], "'Or' warns of a consequence."),
("vocab", "Choose the synonym of 'famous':", ["renowned", "unknown", "hidden", "ordinary"], "Same meaning."),
("vocab", "Choose the antonym of 'victory':", ["defeat", "success", "win", "triumph"], "Opposite meaning."),
("vocab", "Choose the correctly spelt word:", ["committee", "commitee", "comittee", "committe"], "Correct spelling."),
("vocab", "The idiom 'a piece of cake' means something that is:", ["very easy", "very sweet", "very hard", "very small"], "Idiomatic meaning."),
]

PASSAGES = [
("The Importance of Reading",
 "Reading is one of the best habits a person can develop. Books are like faithful friends that never leave us; they entertain us, teach us and open before us a world far larger than the one we live in. A good reader can travel to distant lands, meet great people and learn from the experiences of others, all while sitting quietly in a corner of a room.\n\nThe benefits of reading are many. First, it increases our knowledge. Every book, whether on science, history or literature, adds something to what we already know. Second, reading improves our language. A person who reads regularly builds a rich vocabulary and learns to express ideas clearly and correctly. Third, reading strengthens the mind. Just as exercise keeps the body fit, reading keeps the brain active and sharpens our power of thinking and imagination.\n\nReading is also a source of great pleasure. After a tiring day, a few pages of an interesting book can calm the mind and lift the spirits. Unlike many other pastimes, it costs little and can be enjoyed anywhere.\n\nUnfortunately, in the age of mobile phones and television, the habit of reading is slowly disappearing. Young people spend hours on screens but rarely open a book. This is a great loss, for no screen can give the deep and lasting benefits that books provide. We should therefore set aside some time every day for reading and build small personal libraries at home. A nation of readers is always a nation of thinkers and leaders.",
 [SUMMARY,
  "Why does the writer call books 'faithful friends'?\n(OR) How can a reader 'travel to distant lands'?",
  "What are the main benefits of reading mentioned in the passage?\n(OR) How does reading improve our language?",
  "Why is the habit of reading disappearing today?\n(OR) Why can no screen replace books?",
  "What does the writer advise us to do?\n(OR) Why is 'a nation of readers' important?"],
 "Answers should be based on the passage: reading increases knowledge, improves language, strengthens the mind and gives pleasure, and should be made a daily habit."),
("Pollution",
 "Pollution has become one of the greatest problems of the modern world. It means the addition of harmful substances to our air, water and land, making them dirty and dangerous for living things. As cities grow and factories multiply, pollution increases, threatening the health of people, animals and plants alike.\n\nAir pollution is caused mainly by the smoke of vehicles and factories and the burning of fuels. This polluted air causes diseases of the lungs and heart and also leads to problems such as acid rain and global warming. Water pollution is equally serious. When factory waste, sewage and chemicals are thrown into rivers and seas, the water becomes unfit for drinking and kills fish and other water life. Land, too, is polluted by heaps of plastic and other waste that do not rot away for hundreds of years.\n\nThe effects of pollution are alarming. It spreads disease, destroys wildlife, spoils the beauty of nature and upsets the balance of the environment. If it is not controlled, life on earth will become more and more difficult.\n\nFortunately, pollution can be reduced. Factories should treat their waste before releasing it, and vehicles should be kept in good condition. People should plant more trees, avoid plastic bags and never throw rubbish into water. Above all, everyone must realise that a clean environment is the shared duty of all. Only by working together can we save our planet for the generations to come.",
 [SUMMARY,
  "What is meant by pollution?\n(OR) Why does pollution increase as cities grow?",
  "What are the main causes of air and water pollution?\n(OR) Why is water pollution described as serious?",
  "What are the harmful effects of pollution?\n(OR) Why is plastic waste a special problem?",
  "How can pollution be reduced?\n(OR) Why is a clean environment called a shared duty?"],
 "Answers should be based on the passage: pollution harms air, water and land, spreads disease and destroys nature, and can be reduced by treating waste, planting trees and avoiding plastic."),
]

STANZAS = [
("Stopping by Woods on a Snowy Evening", "Robert Frost",
 "Whose woods these are I think I know.\nHis house is in the village though;\nHe will not see me stopping here\nTo watch his woods fill up with snow.",
 "The traveller pauses by some woods on a snowy evening. He thinks he knows who owns them, but the owner lives in the village and will not see him stop to enjoy the quiet, beautiful sight of the woods filling up with snow."),
("The Solitary Reaper", "William Wordsworth",
 "Behold her, single in the field,\nYon solitary Highland Lass!\nReaping and singing by herself;\nStop here, or gently pass!",
 "The poet asks us to look at a lonely Highland girl working alone in a field, cutting the grain and singing to herself. Her song is so touching that he asks the reader either to stop and listen or to pass by quietly without disturbing her."),
("Crossing the Bar", "Alfred Lord Tennyson",
 "Sunset and evening star,\nAnd one clear call for me!\nAnd may there be no moaning of the bar,\nWhen I put out to sea,",
 "Using the image of a ship leaving the harbour at sunset, the poet speaks of his own approaching death. He hopes that when his time comes (the 'clear call') he will depart calmly and peacefully, without sorrow or lamentation."),
]

POEMQ = [
("Leisure", "William Henry Davies",
 "What is this life if, full of care,\nWe have no time to stand and stare.\nNo time to stand beneath the boughs\nAnd stare as long as sheep or cows.",
 ["According to the poet, what is wrong with our life?", "What does 'stand and stare' mean here?", "What is the central idea of these lines?"],
 "The poet says our life is of little worth if we are so full of worries and work that we have no time to stop and enjoy the beauty of nature; 'stand and stare' means to pause and look calmly at the world around us. The central idea is that we should take time to appreciate nature."),
("The Charge of the Light Brigade", "Alfred Lord Tennyson",
 "Theirs not to make reply,\nTheirs not to reason why,\nTheirs but to do and die:\nInto the valley of Death\nRode the six hundred.",
 ["What was the duty of the soldiers?", "What does 'the valley of Death' refer to?", "What quality of the soldiers is praised?"],
 "The soldiers' duty was not to question or argue but simply to obey orders, even at the cost of their lives. 'The valley of Death' refers to the deadly battlefield into which they charged. The lines praise the soldiers' obedience, courage and sense of duty."),
("A Poison Tree", "William Blake",
 "I was angry with my friend;\nI told my wrath, my wrath did end.\nI was angry with my foe:\nI told it not, my wrath did grow.",
 ["What happened when the poet told his anger to his friend?", "What happened to the anger he hid from his foe?", "What lesson do these lines teach?"],
 "When the poet expressed his anger to his friend, the anger ended at once. But the anger he kept hidden from his enemy kept growing inside him. The lines teach that anger expressed and settled dies away, while anger hidden and nursed grows dangerous."),
]

TRANS = [
("however, because, therefore, finally, first",
 "______, the committee discussed the main problems. ______ the issue was urgent, a quick decision was needed. Funds were limited; ______, the plan had to be simple. There were many objections; ______, an agreement was reached. ______, the project was approved.",
 "Suggested: First, Because, therefore, however, Finally."),
("although, so, and, but, as",
 "The weather was stormy, ______ the match was postponed. ______ the players were disappointed, they understood the decision. They practised hard ______ remained hopeful. The next day was clear, ______ the pitch was still wet. ______ a result, the match began late.",
 "Suggested: so, Although, and, but, As."),
]

SENT = [
("Change into passive voice: 'The students are reading the lesson.'", "The lesson is being read by the students."),
("Change into indirect speech: She said, \"I have finished my work.\"", "She said that she had finished her work."),
("Change the tense to future simple: 'He writes a letter.'", "He will write a letter."),
("Fill in the correct preposition: She is afraid ____ the dark.", "of — She is afraid of the dark."),
("Change into negative: 'They have won the match.'", "They have not won the match."),
("Change into interrogative: 'The sun rises in the east.'", "Does the sun rise in the east?"),
("Change into passive voice: 'People speak English all over the world.'", "English is spoken all over the world."),
("Change into indirect speech: He said, \"I am going home now.\"", "He said that he was going home then."),
("Correct the sentence: 'She don't like coffee.'", "She does not like coffee."),
("Change into exclamatory: 'It is a very hot day.'", "What a hot day it is!"),
]

PUNCT = [
("rewrite with correct punctuation and capital letters:\nahmed said to his mother i will bring milk bread and eggs from the market",
 "Ahmed said to his mother, \"I will bring milk, bread and eggs from the market.\""),
("rewrite with correct punctuation and capital letters:\nhow beautiful this garden is exclaimed sara lets sit here for a while",
 "\"How beautiful this garden is!\" exclaimed Sara. \"Let's sit here for a while.\""),
]

LETTER = [
"Write a letter to your friend congratulating him/her on passing the examination.",
"Write an application to the Principal requesting a fee concession.",
"Write a letter to your brother advising him to work hard in his studies.",
"Write an application to the Headmaster for a school-leaving certificate.",
]

PARAGRAPH = [
"Write a paragraph of about 100 words on 'The Importance of Discipline'.",
"Write a paragraph of about 100 words on 'Science in Everyday Life'.",
"Write a paragraph of about 100 words on 'A Rainy Day'.",
"Write a paragraph of about 100 words on 'The Value of Time'.",
]

DIALOGUE = [
"Write a dialogue between two friends about the harms of using mobile phones too much. (at home)",
"Write a dialogue between a teacher and a student about choosing a career. (staff room)",
"Write a dialogue between a customer and a chemist about buying medicine. (pharmacy)",
"Write a dialogue between two students about the importance of cleanliness. (school ground)",
]
