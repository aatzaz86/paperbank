# -*- coding: utf-8 -*-
"""KP (KPTBB Peshawar) English 9 — grammar MCQs, verb forms, Daffodils stanzas (paraphrase + questions),
unseen comprehension passages, translation sentences (English<->Urdu), applications/letters and stories.
Grammar follows the book's syllabus: nouns, pronouns, articles, verbs, tenses, adjectives, adverbs,
participles, gerunds and phrases. Composition items are original; the poem is public domain (Wordsworth).
  MCQ:   M(kind, q, [options], a_index)        # unit 0
  SHORT: S(kind, q, ans, **kw)                  # unit 0 (stanza/poemq: unit 4)
"""

def M(kind, q, o, a, why=""):
    return dict(kind=kind, ch=0, page=0, q=q, o=o, a=a, why=why)

def S(kind, ch, q, ans, **kw):
    d = dict(kind=kind, ch=ch, page=0, q=q, ans=ans); d.update(kw); return d

# ============================ grammar MCQs ============================
GRAMMAR = [
 M("grammar", "Choose the collective noun: ___ of players.", ["A team", "A player", "A game", "A ground"], 0, "A team is a collective noun."),
 M("grammar", "Which word is an abstract noun?", ["Honesty", "Table", "Boy", "River"], 0, "Honesty names a quality, so it is an abstract noun."),
 M("grammar", "The plural of 'leaf' is:", ["Leaves", "Leafs", "Leafes", "Leave"], 0, "'Leaf' becomes 'leaves' in the plural."),
 M("grammar", "Choose the correct relative pronoun: The man ___ called is my uncle.", ["who", "which", "whose", "whom"], 0, "'Who' is used for a person as the subject."),
 M("grammar", "Which is an indefinite pronoun?", ["Someone", "He", "They", "This"], 0, "'Someone' does not point to a particular person, so it is indefinite."),
 M("grammar", "Choose the correct article: He is ___ honest man.", ["an", "a", "the", "no article"], 0, "'Honest' begins with a vowel sound, so 'an' is used."),
 M("grammar", "Choose the correct article: ___ sun rises in the east.", ["The", "A", "An", "No article"], 0, "'The sun' is unique, so the definite article 'the' is used."),
 M("grammar", "Which is a modal verb?", ["Should", "Run", "Table", "Quickly"], 0, "'Should' is a modal (helping) verb."),
 M("grammar", "Choose the irregular verb:", ["Go", "Walk", "Play", "Talk"], 0, "'Go' becomes 'went' (an irregular form)."),
 M("grammar", "In 'She reads a book', the verb 'reads' is:", ["Transitive", "Intransitive", "A noun", "An adjective"], 0, "'Reads' takes the object 'a book', so it is transitive."),
 M("grammar", "In 'The baby sleeps', the verb 'sleeps' is:", ["Intransitive", "Transitive", "A modal", "A gerund"], 0, "'Sleeps' takes no object, so it is intransitive."),
 M("grammar", "Choose the comparative degree of 'good':", ["better", "best", "gooder", "more good"], 0, "The comparative of 'good' is 'better'."),
 M("grammar", "Choose the correct adjective: This is the ___ book of all.", ["best", "better", "good", "well"], 0, "The superlative 'best' is used when comparing all."),
 M("grammar", "Which word is an adverb?", ["Quickly", "Quick", "Quickness", "Quicken"], 0, "'Quickly' tells how an action is done, so it is an adverb."),
 M("grammar", "Choose the present participle:", ["running", "run", "ran", "runner"], 0, "The present participle ends in -ing: 'running'."),
 M("grammar", "Choose the gerund in: 'Swimming is good exercise.'", ["Swimming", "is", "good", "exercise"], 0, "'Swimming' acts as a noun here, so it is a gerund."),
 M("grammar", "Choose the infinitive: 'He wants ___ a doctor.'", ["to be", "being", "been", "be"], 0, "An infinitive is 'to + base verb': 'to be'."),
 M("grammar", "Identify the adverb of time:", ["yesterday", "here", "slowly", "very"], 0, "'Yesterday' tells when, so it is an adverb of time."),
 M("grammar", "The adjective formed from the noun 'beauty' is:", ["beautiful", "beautify", "beautifully", "beautician"], 0, "'Beautiful' is the adjective from 'beauty'."),
 M("grammar", "Choose the material noun:", ["Gold", "Crowd", "Courage", "Boy"], 0, "'Gold' names a material, so it is a material noun."),
]

# ============================ verb-form MCQs (Section A, correct form of verb) ============================
VERB = [
 M("verb", "She ___ to school every day.", ["goes", "go", "going", "gone"], 0),
 M("verb", "They ___ cricket at the moment.", ["are playing", "plays", "played", "play"], 0),
 M("verb", "He ___ his work before sunset yesterday.", ["finished", "finishes", "finish", "has finished"], 0),
 M("verb", "I ___ here since morning.", ["have been waiting", "wait", "waited", "am wait"], 0),
 M("verb", "Water ___ at 100 degrees Celsius.", ["boils", "boil", "boiled", "is boiling"], 0),
 M("verb", "When I arrived, the train ___ already left.", ["had", "has", "have", "having"], 0),
 M("verb", "Look! It ___ outside.", ["is raining", "rains", "rained", "rain"], 0),
 M("verb", "She said that she ___ come the next day.", ["would", "will", "shall", "can"], 0),
 M("verb", "He ___ in this city for ten years.", ["has lived", "live", "living", "is live"], 0),
 M("verb", "The sun ___ in the west.", ["sets", "set", "setting", "is set"], 0),
 M("verb", "They ___ their homework when the teacher came in.", ["were doing", "do", "does", "did"], 0),
 M("verb", "I ___ never seen such a beautiful place before.", ["had", "have", "has", "having"], 0),
]

# ============================ Daffodils — stanzas (public domain, William Wordsworth) ============================
DAFF = [
 "I wandered lonely as a cloud\nThat floats on high o'er vales and hills,\nWhen all at once I saw a crowd,\nA host, of golden daffodils;\nBeside the lake, beneath the trees,\nFluttering and dancing in the breeze.",
 "Continuous as the stars that shine\nAnd twinkle on the milky way,\nThey stretched in never-ending line\nAlong the margin of a bay:\nTen thousand saw I at a glance,\nTossing their heads in sprightly dance.",
 "The waves beside them danced; but they\nOut-did the sparkling waves in glee:\nA poet could not but be gay,\nIn such a jocund company:\nI gazed—and gazed—but little thought\nWhat wealth the show to me had brought:",
 "For oft, when on my couch I lie\nIn vacant or in pensive mood,\nThey flash upon that inward eye\nWhich is the bliss of solitude;\nAnd then my heart with pleasure fills,\nAnd dances with the daffodils.",
]
STANZA = [S("stanza", 4, t, "Reference: 'The Daffodils' by William Wordsworth. Paraphrase in simple English; restate the poet's meaning in your own words.", title=f"The Daffodils (stanza {i})") for i, t in enumerate(DAFF, 1)]

POEMQ = [
 S("poemq", 4, DAFF[0],
   "(i) The main idea is that the poet, wandering alone, suddenly comes upon a large number of golden daffodils by a lake and is filled with joy. "
   "(ii) The poet compares himself to a lonely cloud (a simile). "
   "(iii) 'A host of golden daffodils' means a very large number of daffodils. "
   "(iv) 'Golden' and 'lonely' are adjectives used in the stanza.",
   qs=["What is the main idea of this stanza?", "What does the poet compare himself to?",
       "What is the meaning of 'a host of golden daffodils'?", "Pick out two adjectives from the stanza."],
   title="The Daffodils (stanza 1)"),
 S("poemq", 4, DAFF[1],
   "(i) The daffodils are so many that they seem endless, like the stars of the milky way. "
   "(ii) The daffodils are compared to the stars that shine and twinkle (a simile). "
   "(iii) 'Never-ending line' means a line of flowers that seems to have no end. "
   "(iv) 'Tossing their heads in sprightly dance' is an example of personification.",
   qs=["What is the main idea of this stanza?", "To what are the daffodils compared?",
       "What does 'never-ending line' mean?", "Identify the figure of speech in the last line."],
   title="The Daffodils (stanza 2)"),
 S("poemq", 4, DAFF[2],
   "(i) The daffodils dance even more joyfully than the sparkling waves of the lake, filling the poet with happiness. "
   "(ii) 'Jocund company' means cheerful, merry company. "
   "(iii) The daffodils are personified as a joyful 'company' that outdoes the waves. "
   "(iv) 'Sparkling' and 'jocund' are adjectives in the stanza.",
   qs=["What is the main idea of this stanza?", "What is the meaning of 'jocund company'?",
       "Which literary device is used for the daffodils?", "Pick out two adjectives from the stanza."],
   title="The Daffodils (stanza 3)"),
 S("poemq", 4, DAFF[3],
   "(i) The memory of the daffodils returns to the poet in quiet moments and fills his heart with pleasure. "
   "(ii) 'Inward eye' is a metaphor for the poet's memory or imagination. "
   "(iii) 'The bliss of solitude' means the joy of being pleasantly alone. "
   "(iv) The last line, 'And dances with the daffodils', shows the poet's heart sharing the joy of the flowers.",
   qs=["What is the main idea of this stanza?", "What does 'inward eye' stand for?",
       "What is meant by 'the bliss of solitude'?", "Explain the last line of the stanza."],
   title="The Daffodils (stanza 4)"),
]

# ============================ unseen comprehension passages ============================
PASSAGES = [
 S("passage", 0,
   "Water is one of the greatest gifts of nature. All living things need water to stay alive. We use it for drinking, "
   "cooking, washing and growing crops. Although most of the earth is covered with water, only a small part of it is fit "
   "for human use. In many areas people do not have enough clean water, and dirty water spreads disease. We should therefore "
   "not waste water. We can save it by repairing leaking taps, by using only as much as we need, and by keeping our rivers "
   "and canals clean.",
   "(1) Water is important because all living things need it to stay alive. "
   "(2) We use water for drinking, cooking, washing and growing crops. "
   "(3) Only a small part of the earth's water is fit for human use. "
   "(4) Dirty water spreads disease. "
   "(5) We can save water by repairing leaking taps, using only what we need and keeping rivers and canals clean.",
   qs=["Why is water important?", "Name two uses of water mentioned in the passage.",
       "How much of the earth's water is fit for human use?", "What does dirty water do?",
       "How can we save water?"]),
 S("passage", 0,
   "Reading is a very useful habit. Books are our best friends because they never leave us alone. A good book gives us "
   "knowledge, pleasure and good company. Through reading we can travel to distant lands and learn about people of the past "
   "without leaving our homes. Reading also improves our language and widens our thinking. Students who read regularly do "
   "better in their studies. We should make reading a daily habit and choose books that teach us something good.",
   "(1) Reading is called a useful habit because it gives us knowledge, pleasure and good company. "
   "(2) Books are called our best friends because they never leave us alone. "
   "(3) Through reading we can travel to distant lands and learn about the past. "
   "(4) Reading improves our language and widens our thinking. "
   "(5) We should choose books that teach us something good.",
   qs=["Why is reading called a useful habit?", "Why are books called our best friends?",
       "What can we do through reading?", "How does reading help our language?",
       "What kind of books should we choose?"]),
 S("passage", 0,
   "Exercise is necessary for good health. A person who takes regular exercise stays fit and active. Exercise makes the "
   "muscles strong, improves the working of the heart and keeps the mind fresh. Walking, running, swimming and games like "
   "hockey and cricket are all good forms of exercise. People who do not exercise often become weak and fall ill easily. "
   "We should spend some time every day in physical activity and avoid sitting idle for long hours.",
   "(1) Exercise is necessary because it keeps a person fit, active and healthy. "
   "(2) Exercise makes the muscles strong, improves the heart and keeps the mind fresh. "
   "(3) Walking, running, swimming and games such as hockey and cricket are good forms of exercise. "
   "(4) People who do not exercise become weak and fall ill easily. "
   "(5) We should spend some time every day in physical activity.",
   qs=["Why is exercise necessary?", "What are the benefits of exercise?",
       "Name two good forms of exercise.", "What happens to people who do not exercise?",
       "What should we do every day?"]),
 S("passage", 0,
   "Trees are very useful to us. They give us fresh air to breathe by taking in carbon dioxide and giving out oxygen. "
   "They provide us with fruit, wood, shade and shelter. Trees also hold the soil together and prevent floods. Birds and "
   "many animals make their homes in trees. Sadly, people cut down forests for wood and land, which harms the environment. "
   "To keep our country green and healthy, we should plant more trees and stop cutting them without need.",
   "(1) Trees give us fresh air by taking in carbon dioxide and giving out oxygen. "
   "(2) Trees provide us with fruit, wood, shade and shelter. "
   "(3) Trees hold the soil together and prevent floods. "
   "(4) Birds and many animals make their homes in trees. "
   "(5) We should plant more trees and stop cutting them without need.",
   qs=["How do trees give us fresh air?", "Name two things trees provide us.",
       "How do trees protect the soil?", "Who make their homes in trees?",
       "How can we keep our country green?"]),
 S("passage", 0,
   "Honesty is the best policy. An honest person always speaks the truth and deals fairly with others. People trust an "
   "honest person and like to do business with him. Though a dishonest person may gain something for a short time, he loses "
   "his good name and the trust of others in the end. Honesty brings peace of mind and self-respect. We should be honest in "
   "our words and actions, for honesty is the foundation of a good character.",
   "(1) An honest person always speaks the truth and deals fairly with others. "
   "(2) People trust an honest person and like to do business with him. "
   "(3) A dishonest person loses his good name and the trust of others in the end. "
   "(4) Honesty brings peace of mind and self-respect. "
   "(5) Honesty is called the foundation of a good character.",
   qs=["What does an honest person always do?", "Why do people trust an honest person?",
       "What happens to a dishonest person in the end?", "What does honesty bring?",
       "Why should we be honest?"]),
]

# ============================ translation: English -> Urdu (Q6) ============================
TRANS_EU = [
 S("trans_eu", 0, "Honesty is the best policy.", "سچائی سب سے بہترین پالیسی ہے۔"),
 S("trans_eu", 0, "We should respect our teachers.", "ہمیں اپنے اساتذہ کا احترام کرنا چاہیے۔"),
 S("trans_eu", 0, "The sun rises in the east.", "سورج مشرق سے طلوع ہوتا ہے۔"),
 S("trans_eu", 0, "Hard work is the key to success.", "محنت کامیابی کی کنجی ہے۔"),
 S("trans_eu", 0, "He is reading a book.", "وہ ایک کتاب پڑھ رہا ہے۔"),
 S("trans_eu", 0, "Pakistan is my dear country.", "پاکستان میرا پیارا ملک ہے۔"),
 S("trans_eu", 0, "We should not waste water.", "ہمیں پانی ضائع نہیں کرنا چاہیے۔"),
 S("trans_eu", 0, "Birds build their nests in trees.", "پرندے درختوں پر اپنے گھونسلے بناتے ہیں۔"),
 S("trans_eu", 0, "Always speak the truth.", "ہمیشہ سچ بولو۔"),
 S("trans_eu", 0, "She goes to school every day.", "وہ روزانہ اسکول جاتی ہے۔"),
 S("trans_eu", 0, "Knowledge is a great blessing.", "علم ایک بہت بڑی نعمت ہے۔"),
 S("trans_eu", 0, "We must obey our parents.", "ہمیں اپنے والدین کی اطاعت کرنی چاہیے۔"),
]

# ============================ translation: Urdu -> English (Q9) ============================
URDU = [
 S("urdu", 0, "محنت کرنے والے کبھی ناکام نہیں ہوتے۔", "Those who work hard never fail."),
 S("urdu", 0, "ہمیں اپنے وطن سے محبت کرنی چاہیے۔", "We should love our country."),
 S("urdu", 0, "وقت بہت قیمتی ہے۔", "Time is very precious."),
 S("urdu", 0, "وہ ہر روز صبح سویرے اٹھتا ہے۔", "He gets up early every morning."),
 S("urdu", 0, "صحت دولت سے زیادہ قیمتی ہے۔", "Health is more precious than wealth."),
 S("urdu", 0, "بچے باغ میں کھیل رہے ہیں۔", "The children are playing in the garden."),
 S("urdu", 0, "ہمیں صاف ستھرا رہنا چاہیے۔", "We should keep ourselves clean."),
 S("urdu", 0, "سچ بولنا ایک اچھی عادت ہے۔", "Speaking the truth is a good habit."),
 S("urdu", 0, "اس نے اپنا کام مکمل کر لیا ہے۔", "He has completed his work."),
 S("urdu", 0, "ہمیں غریبوں کی مدد کرنی چاہیے۔", "We should help the poor."),
 S("urdu", 0, "بارش زوروں سے ہو رہی ہے۔", "It is raining heavily."),
 S("urdu", 0, "علم حاصل کرنا ہر مسلمان پر فرض ہے۔", "Seeking knowledge is a duty on every Muslim."),
]

# ============================ applications / letters (Q7) ============================
W = "Write it in the proper form with heading, greeting, body and closing; the wording may vary."
LETTERS = [
 S("letter", 0, "Write an application to the Principal requesting a few days' leave because of illness.", W),
 S("letter", 0, "Write an application to the Principal for the grant of a fee concession.", W),
 S("letter", 0, "Write an application to the Principal requesting a character certificate.", W),
 S("letter", 0, "Write a letter to your father telling him how you are managing your time for studies.", W),
 S("letter", 0, "Write a letter to your friend inviting him to spend the summer holidays with you.", W),
 S("letter", 0, "Write a letter to your younger brother advising him to work hard in his studies.", W),
 S("letter", 0, "Write an application to the Principal requesting permission to arrange a science exhibition.", W),
 S("letter", 0, "Write a letter to your mother about your progress in the new school.", W),
 S("letter", 0, "Write an application to the Principal requesting the issue of your school leaving certificate.", W),
 S("letter", 0, "Write an application to the Principal for remission of the fine imposed on you.", W),
 S("letter", 0, "Write an application to the Principal requesting a change of your subject/section.", W),
 S("letter", 0, "Write a letter to your friend congratulating him on his success in the examination.", W),
 S("letter", 0, "Write a letter to your friend thanking him for the gift he sent you.", W),
 S("letter", 0, "Write a letter to your father requesting him to send you some money for books.", W),
 S("letter", 0, "Write a letter of condolence to a friend on the death of his father.", W),
 S("letter", 0, "Write an application to the Principal requesting permission for a study tour.", W),
]

# ============================ stories from outlines (Q8) ============================
ST = "Develop the outline into a short story in your own words and add a suitable moral at the end."
STORY = [
 S("story", 0, "Write a story on the outline: A thirsty crow — finds a pot with little water — drops pebbles — water rises — drinks and flies away. (Moral: Where there is a will, there is a way.)", ST),
 S("story", 0, "Write a story on the outline: A greedy dog — a piece of meat — crosses a stream — sees his shadow — barks for the other piece — loses his meat. (Moral: Greed is a curse.)", ST),
 S("story", 0, "Write a story on the outline: A shepherd boy — cries 'wolf' for fun — villagers come twice — a real wolf comes — no one believes him. (Moral: A liar is not believed even when he tells the truth.)", ST),
 S("story", 0, "Write a story on the outline: An ant and a grasshopper — the ant works in summer — the grasshopper plays — winter comes — the grasshopper starves. (Moral: Work today to save for tomorrow.)", ST),
 S("story", 0, "Write a story on the outline: A hare and a tortoise — a race — the hare sleeps — the tortoise keeps moving — the tortoise wins. (Moral: Slow and steady wins the race.)", ST),
 S("story", 0, "Write a story on the outline: A wise farmer — his lazy sons — a hidden treasure in the field — the sons dig the whole field — a rich harvest. (Moral: Hard work is the real treasure.)", ST),
 S("story", 0, "Write a story on the outline: A lion caught in a net — a little mouse — gnaws the net — frees the lion. (Moral: A friend in need is a friend indeed / small creatures can help the great.)", ST),
 S("story", 0, "Write a story on the outline: A fox falls into a well — a thirsty goat — the fox tricks the goat — jumps out on its back — the goat is left behind. (Moral: Look before you leap.)", ST),
 S("story", 0, "Write a story on the outline: A crow with a piece of cheese — a clever fox — flatters the crow — the crow sings — drops the cheese. (Moral: Beware of flatterers.)", ST),
 S("story", 0, "Write a story on the outline: Two friends in a forest — a bear appears — one climbs a tree — the other lies still — the bear leaves. (Moral: A true friend never deserts you in danger.)", ST),
 S("story", 0, "Write a story on the outline: A golden egg — a greedy man — kills the hen to get all the gold — loses everything. (Moral: Greed is a curse.)", ST),
 S("story", 0, "Write a story on the outline: A proud rose — a humble weed — a storm — the rose is uprooted — the weed survives. (Moral: Pride hath a fall.)", ST),
]

# ============================ active and passive voice (Parts of Speech) ============================
VOICE = [
 M("grammar", "Change into passive voice: 'The teacher teaches the lesson.'",
   ["The lesson is taught by the teacher.", "The lesson was taught by the teacher.", "The lesson is being taught.", "The teacher is taught the lesson."], 0),
 M("grammar", "Change into passive voice: 'He wrote a letter.'",
   ["A letter was written by him.", "A letter is written by him.", "A letter has written by him.", "He was written a letter."], 0),
 M("grammar", "Change into active voice: 'The work is done by Ali.'",
   ["Ali does the work.", "Ali did the work.", "Ali is doing the work.", "Ali has done the work."], 0),
 M("grammar", "Change into passive voice: 'They are playing a match.'",
   ["A match is being played by them.", "A match is played by them.", "A match was being played.", "A match has been played."], 0),
 M("grammar", "Change into passive voice: 'Open the door.'",
   ["Let the door be opened.", "The door is opened.", "The door was opened.", "The door has been opened."], 0),
]

# ============================ invitations (Q7) ============================
INVITES = [
 S("letter", 0, "Write a letter inviting your friend to attend your sister's wedding.", W),
 S("letter", 0, "Write a letter inviting a friend to the annual sports day of your school.", W),
 S("letter", 0, "Write a short note inviting your cousin to spend Eid holidays with your family.", W),
]

# ============================ dialogue writing (Q8 option) ============================
DW = "Write the dialogue in your own words with 8-10 natural exchanges between the two speakers."
DIALOGUES = [
 S("dialogue", 0, "Write a dialogue between a teacher and a student about the importance of games.", DW),
 S("dialogue", 0, "Write a dialogue between two friends about the choice of a profession.", DW),
 S("dialogue", 0, "Write a dialogue between a shopkeeper and a customer.", DW),
 S("dialogue", 0, "Write a dialogue between two students about the importance of early rising.", DW),
 S("dialogue", 0, "Write a dialogue between a father and a son about the use of mobile phones.", DW),
 S("dialogue", 0, "Write a dialogue between a doctor and a patient.", DW),
 S("dialogue", 0, "Write a dialogue between a passenger and a ticket clerk at a railway station.", DW),
 S("dialogue", 0, "Write a dialogue between two friends about preparing for the examination.", DW),
 S("dialogue", 0, "Write a dialogue between a teacher and a student about absence from school.", DW),
]

MCQ = GRAMMAR + VERB + VOICE
SHORT = STANZA + POEMQ + PASSAGES + TRANS_EU + URDU + LETTERS + INVITES + STORY + DIALOGUES
