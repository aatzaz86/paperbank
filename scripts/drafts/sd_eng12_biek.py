# -*- coding: utf-8 -*-
"""English (Compulsory) XII (HSSC-II) — Sindh boards, BIEK Karachi Model Paper 2026 (new book).
Paper pattern (100 marks): Section A 20 MCQ; Section B-I any 6 of 10 short questions on the textbook and B-II any 4 of
5 grammar tasks (x4); Section C (x10): Q3 personal statement OR formal email, Q4 essay (one of four topics), Q5
translate a paragraph into Urdu or Sindhi, Q6 unseen comprehension OR précis.
The new STBB book is not online: questions are written in our own words about the content of each text; no textbook
passage, poem or speech is reproduced (poems are named by title only). Comprehension, précis and translation passages,
model answers and essays are original. English only, except the Urdu model translations in TRANSLATE.

List shapes:
CMCQ:       (unit, q, [correct, w, w, w], why)              textbook content MCQs, 6 per unit
MEANING:    (unit, q, [correct, w, w, w], why)              word-meaning MCQs on words used in the units
GMCQ:       (q, [correct, w, w, w], why)                    grammar MCQs
QA:         (unit, q, ans)                                  textbook short questions (Section B-I), 7 per unit
DIRECT:     (q, ans)                                        'do as directed' four-part sets (B-II)
NARRATION:  (q, ans)                                        change of narration four-part sets (B-II)
VOICE:      (q, ans)                                        change of voice four-part sets (B-II)
PUNCT:      (q, ans)                                        punctuation tasks (B-II)
PASSAGES:   (text, [5 questions], answers_note)             unseen comprehension (Q6)
PRECIS:     (title, passage, precis)                        précis with a model précis; title = suggested title (Q6)
PSTATEMENT: (task, model)                                   personal statement tasks with a model answer (Q3)
EMAILS:     (task, model)                                   formal email tasks with a model answer (Q3)
ESSAYS:     (title, model)                                  essay topics with an outline and model essay (Q4)
TRANSLATE:  (passage, urdu)                                 English paragraph with a model Urdu translation (Q5)
In every MCQ list the correct option is FIRST (the builder shuffles)."""

UNITS = {1: "I Have a Dream (Martin Luther King Jr.)", 2: "Icarus and Daedalus",
         3: "How Much Land Does a Man Need? (Leo Tolstoy)", 4: "Funeral Blues (W. H. Auden)",
         5: "Iqbal: The Age of Infancy", 6: "If (Rudyard Kipling)", 7: "Great Expectations (Charles Dickens)"}

# textbook content MCQs: (unit, q, [correct, w, w, w], why)
CMCQ = [
(1, "Martin Luther King Jr. delivered his 'I Have a Dream' speech in:", ["1963", "1945", "1968", "1955"],
 "It was delivered on 28 August 1963."),
(1, "The speech was delivered during the:", ["March on Washington for Jobs and Freedom", "Montgomery bus boycott", "American Civil War", "signing of the Emancipation Proclamation"],
 "King spoke to the huge crowd of the March on Washington."),
(1, "King delivered the speech from the steps of the:", ["Lincoln Memorial", "White House", "Statue of Liberty", "Capitol building"],
 "The crowd gathered before the Lincoln Memorial in Washington, D.C."),
(1, "In the speech, the promise of freedom made to all Americans is compared to a:", ["cheque or promissory note that has not been honoured", "locked door", "broken bridge", "fading lamp"],
 "King says America has given Black people a 'bad cheque' marked insufficient funds."),
(1, "King urged his followers to struggle for their rights through:", ["peaceful, non-violent means", "armed rebellion", "leaving the country", "silence and patience only"],
 "He warned against bitterness and physical violence."),
(1, "King dreamed that his children would be judged by:", ["their character, not the colour of their skin", "their wealth", "their family name", "their education alone"],
 "The best-known part of the speech is about judging people by character."),
(2, "Daedalus was famous as a:", ["skilful craftsman and inventor", "king of Crete", "sea captain", "poet"],
 "Daedalus was the great inventor and builder of Greek legend."),
(2, "Daedalus and Icarus were kept as prisoners on the island of Crete by:", ["King Minos", "King Midas", "Zeus", "Theseus"],
 "Minos would not allow Daedalus to leave Crete."),
(2, "Daedalus made the wings from feathers fastened together with:", ["wax and thread", "glue and nails", "iron wire", "leather straps"],
 "Feathers were joined with thread and wax."),
(2, "Daedalus warned Icarus not to fly too high because:", ["the sun would melt the wax", "the wind would blow him away", "the birds would attack him", "he would lose his way"],
 "Too near the sun, the wax would soften and the feathers fall."),
(2, "Icarus fell into the sea because he:", ["flew too close to the sun, forgetting his father's advice", "fell asleep in the air", "was struck by lightning", "flew too low and got wet"],
 "Delighted by flight, he soared too high."),
(2, "The main lesson of the story is that:", ["ignoring wise advice and going to extremes leads to ruin", "flying is easy", "kings should be obeyed", "inventors are always rewarded"],
 "Icarus's pride and disobedience caused his fall."),
(3, "'How Much Land Does a Man Need?' was written by:", ["Leo Tolstoy", "Anton Chekhov", "Charles Dickens", "Maxim Gorky"],
 "It is a famous short story by the Russian writer Leo Tolstoy."),
(3, "The main character of the story, a peasant, is called:", ["Pahom", "Ivan", "Pip", "Gregor"],
 "Pahom is the peasant who longs for more land."),
(3, "Pahom boasted that if he had plenty of land he would not fear even:", ["the Devil", "the landlord", "death", "the Tsar"],
 "The Devil overhears the boast and decides to test him."),
(3, "The Bashkirs agreed to give Pahom as much land as he could:", ["walk round in one day", "plough in a week", "see from a hill", "buy with his savings"],
 "He could have all the land he walked round from sunrise to sunset."),
(3, "The price the Bashkirs asked for the land was:", ["a thousand roubles a day", "a hundred roubles an acre", "a horse and a cart", "nothing at all"],
 "Their price was a fixed sum for a day's walk."),
(3, "In the end, the land Pahom really needed was:", ["just enough for his grave", "the whole Bashkir steppe", "a large farm", "his old village plot"],
 "His servant buried him in a grave about six feet long."),
(4, "'Funeral Blues' was written by:", ["W. H. Auden", "W. B. Yeats", "John Keats", "Rudyard Kipling"],
 "It is a well-known poem by W. H. Auden."),
(4, "'Funeral Blues' is mainly a poem of:", ["grief at the death of a loved one", "joy at a wedding", "praise of nature", "patriotism"],
 "The speaker mourns the loss of someone very dear."),
(4, "At the start of the poem the speaker wants the everyday world to:", ["stop and fall silent in mourning", "celebrate loudly", "go on as usual", "forget the dead"],
 "He asks for clocks, telephones and music to be stopped."),
(4, "The speaker says the dead person had been his whole world, his:", ["north, south, east and west", "house and garden", "money and fame", "school and college"],
 "The compass points show that the loved one was everything to him."),
(4, "In the last stanza the speaker feels that the stars, moon and sun are:", ["no longer wanted, since nothing can be good again", "more beautiful than ever", "a sign of hope", "a source of comfort"],
 "His despair makes even the universe seem useless."),
(4, "The poem became widely known to the public after it was read in the film:", ["Four Weddings and a Funeral", "Titanic", "Gone with the Wind", "Gandhi"],
 "The 1994 film introduced the poem to a wide audience."),
(5, "Allama Muhammad Iqbal was born in:", ["Sialkot", "Lahore", "Karachi", "Delhi"],
 "Iqbal was born in Sialkot in 1877."),
(5, "Iqbal was born in the year:", ["1877", "1857", "1899", "1905"],
 "His date of birth is 9 November 1877."),
(5, "Iqbal's father was:", ["Sheikh Noor Muhammad", "Sir Syed Ahmad Khan", "Maulana Mir Hassan", "Sheikh Abdul Qadir"],
 "Sheikh Noor Muhammad was a pious man of Sialkot."),
(5, "The teacher who had the greatest influence on young Iqbal at Sialkot was:", ["Maulana Syed Mir Hassan", "Sir Thomas Arnold", "Maulana Hali", "Shibli Nomani"],
 "Mir Hassan taught him Arabic, Persian and a love of literature."),
(5, "As a child, Iqbal first learnt to read the Holy Quran at:", ["a mosque school (maktab) in Sialkot", "Government College Lahore", "Cambridge", "Aligarh"],
 "Like most Muslim children of his time, he began with the Quran at a maktab."),
(5, "After his early education in Sialkot, Iqbal went for higher studies to:", ["Government College, Lahore", "Aligarh College", "Dhaka University", "Sindh Madressah"],
 "He took his BA and MA from Government College, Lahore."),
(6, "The poem 'If' was written by:", ["Rudyard Kipling", "W. H. Auden", "William Wordsworth", "Robert Frost"],
 "'If' is Rudyard Kipling's best-known poem."),
(6, "In 'If', the speaker is giving advice to his:", ["son", "pupil", "soldier", "friend"],
 "The poem ends by addressing 'my son'."),
(6, "According to the poem, a person should treat triumph and disaster:", ["in the same calm way, as both are deceptive", "with great joy and great sorrow", "as signs of fate", "as rewards and punishments"],
 "Kipling calls both of them impostors."),
(6, "The poem is mainly about:", ["the qualities that make a balanced, mature person", "the beauty of nature", "the horrors of war", "the life of a king"],
 "It lists virtues such as patience, self-control and courage."),
(6, "The poem advises that while talking with kings a person should:", ["not lose touch with ordinary people", "flatter them", "avoid them", "copy their manners"],
 "He should stay humble and keep the common touch."),
(6, "The whole poem is built as:", ["one long conditional sentence of 'if' clauses", "a dialogue", "a sonnet", "a story in prose"],
 "A series of 'if' clauses leads to the final promise."),
(7, "'Great Expectations' was written by:", ["Charles Dickens", "Thomas Hardy", "Jane Austen", "George Eliot"],
 "It is one of Charles Dickens's most famous novels."),
(7, "The narrator and hero of 'Great Expectations' is:", ["Pip", "Joe", "Herbert", "Magwitch"],
 "Philip Pirrip, called Pip, tells his own story."),
(7, "Pip was brought up by his sister and her husband Joe Gargery, who was a:", ["blacksmith", "lawyer", "farmer", "sailor"],
 "Joe is a kind-hearted village blacksmith."),
(7, "Miss Havisham had stopped all the clocks in her house at the moment she:", ["was jilted on her wedding day", "lost her fortune", "heard of her father's death", "met Pip"],
 "She still wears her wedding dress years later."),
(7, "Pip's secret benefactor turned out to be:", ["Magwitch, the convict", "Miss Havisham", "Mr Jaggers", "Joe Gargery"],
 "The convict Pip helped as a boy made a fortune and paid for Pip's education."),
(7, "Estella is the adopted daughter of:", ["Miss Havisham", "Mrs Joe", "Mr Jaggers", "Biddy"],
 "Miss Havisham brought Estella up to be cold to men."),
]

# word-meaning MCQs: (unit, q, [correct, w, w, w], why)
MEANING = [
(1, "King said that the struggle must be carried on with dignity and discipline. 'Dignity' means:", ["self-respect", "anger", "speed", "wealth"], "'Dignity' = a calm, self-respecting manner."),
(1, "The marchers protested against segregation. 'Segregation' means:", ["separation of people by race", "joining together", "election of leaders", "payment of taxes"], "'Segregation' = keeping groups apart, especially by race."),
(1, "King spoke against the injustice and oppression of his people. 'Oppression' means:", ["cruel and unjust treatment", "kind help", "free education", "good luck"], "'Oppression' = harsh, unjust control."),
(2, "Daedalus was an ingenious craftsman. 'Ingenious' means:", ["clever and inventive", "lazy", "careless", "cruel"], "'Ingenious' = full of clever ideas."),
(2, "Icarus soared high into the sky. 'Soared' means:", ["flew upwards", "fell down", "swam", "stopped"], "'Soar' = rise high in the air."),
(2, "The prisoners longed to escape from the island. 'Longed' means:", ["wished very much", "refused", "forgot", "feared"], "'Long for' = desire strongly."),
(3, "Pahom's greed for land grew day by day. 'Greed' means:", ["selfish desire for more", "kindness", "fear", "laziness"], "'Greed' = wanting more than one needs."),
(3, "The Bashkirs lived on the wide steppe. 'Steppe' means:", ["a vast grassy plain", "a thick forest", "a high mountain", "a busy town"], "'Steppe' = large treeless grassland, as in Russia."),
(3, "Pahom was exhausted when he reached the hillock. 'Exhausted' means:", ["extremely tired", "very happy", "fully rested", "angry"], "'Exhausted' = completely worn out."),
(4, "The poem is an elegy for a lost friend. 'Elegy' means:", ["a poem of mourning for the dead", "a comic poem", "a love letter", "a war song"], "'Elegy' = a sad poem lamenting a death."),
(4, "The speaker's grief is overwhelming. 'Overwhelming' means:", ["too strong to bear", "slight", "pleasant", "hidden"], "'Overwhelming' = very great, crushing."),
(5, "As a boy, Iqbal showed a precocious love of poetry. 'Precocious' means:", ["developed unusually early", "very slow", "false", "forgotten"], "'Precocious' = showing ability earlier than usual."),
(6, "The poem advises us never to give way to hatred. 'Give way to' means:", ["yield or surrender to", "fight against", "forget", "explain"], "'Give way to' = allow oneself to be overcome by."),
(7, "Pip felt deep remorse for treating Joe badly. 'Remorse' means:", ["deep regret for a wrong done", "pride", "joy", "anger"], "'Remorse' = sorrow for one's wrong actions."),
(7, "Miss Havisham's house was dark and gloomy. 'Gloomy' means:", ["dull and depressing", "bright", "noisy", "modern"], "'Gloomy' = dark and sad."),
]

# grammar MCQs: (q, [correct, w, w, w], why)
GMCQ = [
("Choose the correct form: If I ____ rich, I would help the poor.", ["were", "am", "will be", "have been"], "Unreal present condition takes 'were'."),
("Choose the correct form: If it rains, we ____ at home.", ["will stay", "would stay", "stayed", "would have stayed"], "First conditional: present + will."),
("Choose the correct form: Had he worked hard, he ____ passed.", ["would have", "will have", "would", "has"], "Third conditional: had + past participle, would have + past participle."),
("Choose the correct preposition: She is good ____ mathematics.", ["at", "in", "on", "for"], "We say 'good at' a subject or skill."),
("Choose the correct preposition: He has been ill ____ Monday.", ["since", "for", "from", "by"], "'Since' marks a point in time."),
("Choose the correct preposition: The train arrived ____ time.", ["on", "in", "at", "by"], "'On time' = punctually."),
("Choose the correct article: He is ____ honest man.", ["an", "a", "the", "no article"], "'Honest' begins with a vowel sound."),
("Choose the correct article: ____ Indus is the longest river of Pakistan.", ["The", "A", "An", "No article"], "Names of rivers take 'the'."),
("Choose the correct verb: Neither the teacher nor the students ____ present.", ["were", "was", "is", "has been"], "With 'neither…nor' the verb agrees with the nearer subject."),
("Choose the correct verb: Each of the boys ____ a prize.", ["has received", "have received", "were receiving", "receive"], "'Each' takes a singular verb."),
("Choose the correct verb: The news ____ very encouraging.", ["is", "are", "were", "have been"], "'News' is singular."),
("Choose the correct tense: I ____ my homework before he came.", ["had finished", "have finished", "finish", "was finish"], "Past perfect for the earlier of two past actions."),
("Choose the correct tense: She ____ in this college for three years.", ["has been teaching", "is teaching", "teach", "was teach"], "Present perfect continuous with a period ('for')."),
("Choose the correct question tag: He can swim, ____?", ["can't he", "can he", "doesn't he", "isn't he"], "Positive statement takes a negative tag with the same auxiliary."),
("Choose the correct question tag: They didn't come, ____?", ["did they", "didn't they", "do they", "were they"], "Negative statement takes a positive tag."),
("Choose the correct degree: This is the ____ book I have ever read.", ["best", "better", "good", "most good"], "Superlative after 'the' with 'ever'."),
("Choose the correct word: He is senior ____ me.", ["to", "than", "from", "over"], "'Senior', 'junior', 'superior' take 'to'."),
("Choose the correct conjunction: Work hard ____ you will fail.", ["or", "and", "but", "because"], "'Or' introduces the alternative result."),
("Choose the correct form: I am looking forward to ____ you.", ["meeting", "meet", "met", "have met"], "'To' here is a preposition, so a gerund follows."),
("Choose the correct modal: You ____ respect your elders.", ["should", "may", "can", "might"], "'Should' expresses duty or advice."),
("Choose the correctly spelt word:", ["necessary", "neccessary", "necesary", "neccesary"], "One c, double s."),
("Which of the following words is spelt correctly?", ["accommodation", "acommodation", "accomodation", "acomodation"], "Double c and double m."),
("The plural of 'criterion' is:", ["criteria", "criterions", "criterias", "criterion"], "A Greek plural: criterion → criteria."),
("Choose the synonym of 'diligent':", ["hard-working", "lazy", "clever", "rude"], "'Diligent' = careful and hard-working."),
("Choose the antonym of 'transparent':", ["opaque", "clear", "bright", "thin"], "Opaque lets no light through."),
]

# textbook short questions (Section B-I): (unit, q, ans)
QA = [
(1, "When and where did Martin Luther King Jr. deliver 'I Have a Dream'?", "He delivered it on 28 August 1963 from the steps of the Lincoln Memorial in Washington, D.C., to a huge crowd at the March on Washington for Jobs and Freedom."),
(1, "Why does King say that America has given Black people a 'bad cheque'?", "The American Constitution and the Declaration of Independence promised life, liberty and equal rights to every citizen. For Black Americans this promise had not been kept, so King compares it to a cheque returned unpaid for 'insufficient funds'."),
(1, "How was the condition of Black Americans a hundred years after the end of slavery, according to King?", "Although the Emancipation Proclamation had freed the slaves, Black Americans were still not free. They suffered from segregation and discrimination, lived in poverty in a land of plenty, and felt like exiles in their own country."),
(1, "What warning does King give to his own people about the methods of struggle?", "He tells them not to satisfy their thirst for freedom by bitterness and hatred. They must struggle with dignity and discipline, never turning to physical violence, and must not distrust all white people, as many of them supported the cause."),
(1, "What is meant by the 'urgency of the moment' in the speech?", "King says that the time for change is now. Black Americans cannot wait patiently any longer or accept slow, gradual improvement; justice must be achieved immediately, or the nation will face unrest."),
(1, "Describe any two dreams King expresses in his speech.", "He dreams that one day the nation will truly live by its creed that all men are created equal. He also dreams that his four little children will live in a nation where they are judged by their character and not by the colour of their skin, and that Black and white children will join hands as brothers and sisters."),
(1, "What is the central message of 'I Have a Dream'?", "The speech calls for an end to racism and for equal rights and freedom for all Americans. It urges peaceful struggle and expresses hope for a future of brotherhood, in which people of all races live together in justice and harmony."),
(2, "Who was Daedalus and why was he kept a prisoner in Crete?", "Daedalus was a famous craftsman and inventor who had built the Labyrinth for King Minos of Crete. Minos did not want him to leave and share his skill or secrets with others, so he kept Daedalus and his son Icarus prisoners on the island."),
(2, "How did Daedalus plan to escape from Crete?", "Since Minos controlled the land and the sea, Daedalus decided to escape through the air. Watching the birds, he collected feathers and made two pairs of wings, joining the feathers with thread and wax, for himself and his son."),
(2, "What advice did Daedalus give Icarus before the flight?", "He told Icarus to follow him and fly on a middle course: not too high, because the heat of the sun would melt the wax, and not too low, because the dampness of the sea would make the feathers heavy."),
(2, "Why did Icarus forget his father's advice?", "Icarus was young and full of joy at the new experience of flying. The thrill of freedom and the delight of rising in the air made him careless and proud, and he climbed higher and higher towards the sun."),
(2, "What happened to Icarus in the end?", "As he flew close to the sun, the wax holding his feathers melted and the wings came apart. He fell into the sea and drowned. His grief-stricken father found his body and buried it, and that sea was later named after Icarus."),
(2, "Describe the feelings of Daedalus after the death of his son.", "Daedalus was heartbroken. He blamed his own skill and invention for his son's death, and though he flew on to safety, his success brought him no joy, because he had lost his son."),
(2, "What lessons can we learn from the story of Icarus and Daedalus?", "The story teaches us to listen to the advice of elders and to follow the middle path. Over-ambition, pride and carelessness lead to destruction. It also shows that human inventions must be used wisely."),
(3, "What was the argument between the two sisters at the beginning of the story?", "The elder sister, a tradesman's wife living in town, praised town life for its comforts and fine things. The younger sister, Pahom's wife, defended the simple, secure life of peasants, saying that though they were not rich they were free from worry and temptation."),
(3, "What boast did Pahom make, and who heard it?", "Pahom said that the only trouble of peasants was that they had too little land, and if he had plenty of land he would not fear even the Devil himself. The Devil overheard this boast and decided to tempt Pahom with land."),
(3, "Why did Pahom leave his first village?", "After buying land, Pahom became quarrelsome and harsh with his neighbours, fining them for trespassing on his land. This led to bitter disputes, and when he heard that there was plenty of good land elsewhere, he sold his farm and moved."),
(3, "What were the terms of the Bashkirs' offer to Pahom?", "For a fixed price of a thousand roubles a day, Pahom could have all the land he could walk round in one day, from sunrise. But he had to return to the starting point before sunset; otherwise he would lose both the money and the land."),
(3, "Describe Pahom's dream before he set out to mark his land.", "He dreamt that the Bashkir chief was laughing outside the tent; then the figure changed into the dealer, then into the peasant from the Volga, and finally into the Devil himself, who was laughing at a dead man lying barefoot on the ground. Pahom saw that the dead man was himself."),
(3, "How did Pahom die?", "Greed made him walk too far, marking more and more land. When he saw the sun sinking he ran desperately back towards the hillock, exhausted and in pain. He reached the starting point just as the sun set, but fell down dead from exhaustion."),
(3, "What is the moral of 'How Much Land Does a Man Need?'", "The story shows that greed has no end and destroys a person. Pahom always wanted more land, but in the end he needed only a small grave about six feet long. We should be content with what we have."),
(4, "What is the theme of 'Funeral Blues'?", "The poem expresses the overwhelming grief of a person who has lost someone he loved deeply. It shows how death makes the whole world seem meaningless to the mourner."),
(4, "What does the speaker want people to do in the first stanza?", "He wants all ordinary life to stop: the clocks should be stopped, the telephone cut off, the dog kept from barking, the pianos silenced, and the coffin brought out so the mourners can come."),
(4, "How does the speaker want the death to be announced publicly?", "He wants aeroplanes to circle overhead and write the message of death in the sky, the white necks of public doves to be tied with black crepe bows, and traffic policemen to wear black gloves, so that the whole world mourns."),
(4, "What did the dead person mean to the speaker?", "The dead person was everything to him: his direction in life (all four points of the compass), his working days and his day of rest, his daytime and night, and his talk and his song. He believed their love would last for ever."),
(4, "Why does the speaker want the stars, moon and sun to be put away?", "In his despair he feels that nothing in the universe can ever bring him joy again. Since his loved one is gone, even the most beautiful things in nature have lost their meaning for him."),
(4, "What is the tone of 'Funeral Blues'?", "The tone is deeply sad, bitter and despairing. It moves from a calm, solemn request for public mourning to private, hopeless grief at the end."),
(4, "What poetic devices does Auden use in 'Funeral Blues'?", "He uses hyperbole (asking to stop the clocks and dismantle the sun), metaphor (the loved one as the compass points), imagery of mourning, repetition and a regular rhyme scheme (AABB) in four four-line stanzas."),
(5, "When and where was Allama Iqbal born?", "Allama Muhammad Iqbal was born on 9 November 1877 in Sialkot, in the Punjab, in a family of Kashmiri origin."),
(5, "What kind of man was Iqbal's father?", "His father, Sheikh Noor Muhammad, was a pious, simple and God-fearing man who had little formal education but deep religious feeling. He had a great influence on the religious and moral character of his son."),
(5, "How did Iqbal's early education begin?", "Like other Muslim children of his time, Iqbal began his education by learning to read the Holy Quran at a mosque school (maktab) in Sialkot. Later he joined the Scotch Mission School in Sialkot."),
(5, "What role did Maulana Syed Mir Hassan play in Iqbal's early life?", "Maulana Mir Hassan, a learned scholar of Arabic and Persian, recognised the boy's talent. He taught him Persian and Arabic literature and gave him a love of poetry and learning, which shaped his whole intellectual life."),
(5, "What qualities did Iqbal show as a child?", "He was intelligent, thoughtful and quick to learn, with a strong memory and an early love of poetry. He was also respectful to his parents and teachers and was influenced by the religious atmosphere of his home."),
(5, "Where did Iqbal study after finishing his early education in Sialkot?", "After passing his intermediate examination in Sialkot, he went to Government College, Lahore, where he obtained his BA and later an MA in Philosophy."),
(5, "What can students learn from the early life of Iqbal?", "Students learn that a pious home, good teachers and hard work shape a great personality. Iqbal's respect for his parents and teachers and his love of learning in childhood prepared him to become a great poet and thinker."),
(6, "What is the main theme of Kipling's poem 'If'?", "The poem describes the qualities a person needs to become a mature, balanced and good human being: self-control, patience, honesty, courage, humility and perseverance. It is advice from a father to his son."),
(6, "How should a person behave when others lose their heads and blame him, according to 'If'?", "He should stay calm and keep his self-control. He should trust himself even when others doubt him, but should also consider their doubts fairly."),
(6, "Why does the poet call triumph and disaster 'impostors'?", "Both success and failure are temporary and can deceive us: success can make us proud and failure can make us despair. A wise person treats them both in the same calm way and is not ruled by either."),
(6, "What does the poet say about dreams and thoughts?", "A person should dream and think, but must not let dreams control him or make thinking an end in itself. Dreams and thoughts must lead to sensible action."),
(6, "What advice does the poem give about losing everything?", "If a person loses all that he has built or won, he should not complain. He should start again from the beginning with courage, using whatever strength he has left."),
(6, "What is meant by keeping the 'common touch' while walking with kings?", "It means that even when a person rises high and mixes with powerful people, he should remain humble and not lose his sympathy for and connection with ordinary people."),
(6, "What reward does the father promise his son at the end of 'If'?", "He says that if the son develops all these qualities, the whole world will be his, and, more importantly, he will become a true man."),
(7, "Who was Pip and how was he brought up?", "Pip (Philip Pirrip) was an orphan who lived in the marsh country of Kent. He was brought up 'by hand' by his harsh elder sister, Mrs Joe, and her gentle husband Joe Gargery, the village blacksmith."),
(7, "How did Pip help the convict Magwitch?", "One evening in the churchyard Pip met an escaped convict who frightened him into bringing food and a file. Out of fear and pity, Pip stole food and a file from his sister's house and took them to the convict on the marshes."),
(7, "Describe Miss Havisham and her house.", "Miss Havisham was a rich, strange old lady who had been deserted by her bridegroom on her wedding day. She had stopped all the clocks at that moment and still wore her yellowed wedding dress, while the wedding cake rotted on the table in her dark house, Satis House."),
(7, "What were Pip's 'great expectations'?", "The lawyer Mr Jaggers told Pip that an unnamed person had given him a large fortune and wanted him to be brought up as a gentleman in London. These hopes of wealth and rising in society were his 'great expectations'."),
(7, "How did Pip's character change after he went to London?", "In London Pip became a snob. He spent money carelessly, ran into debt, and felt ashamed of the simple, loving Joe and his humble background, treating his old friends coldly."),
(7, "Who was Pip's real benefactor, and how did Pip feel when he found out?", "His real benefactor was Magwitch, the convict he had helped as a child, who had made a fortune in Australia. Pip was at first shocked and disgusted, since he had believed Miss Havisham was his patron, but later he came to respect and care for Magwitch."),
(7, "What lessons does 'Great Expectations' teach?", "The novel teaches that wealth and social rank do not make a true gentleman; goodness, loyalty, gratitude and kindness do. It also shows the folly of snobbery and the value of true friends like Joe."),
]

# 'do as directed' four-part sets (B-II, 4 marks): (q, ans)
DIRECT = [
("Do as directed:\n(a) She speaks English fluently. (Change into negative)\n(b) They have completed the project. (Change into interrogative)\n(c) If he ____ (come), I will meet him. (Correct form of verb)\n(d) Give the antonym of 'generous'.",
 "(a) She does not speak English fluently. (b) Have they completed the project? (c) comes (d) mean / miserly."),
("Do as directed:\n(a) He is too weak to walk. (Remove 'too')\n(b) Fill in: The Quaid was born ____ 25 December 1876. (preposition)\n(c) Write the noun form of 'decide'.\n(d) Use 'look after' in a sentence.",
 "(a) He is so weak that he cannot walk. (b) on (c) decision (d) A nurse looks after the patients."),
("Do as directed:\n(a) No other city in Pakistan is as large as Karachi. (Change into superlative degree)\n(b) Add a question tag: You have seen the Badshahi Mosque, ____?\n(c) Give one word for 'a person who cannot read or write'.\n(d) Pick out the adjective: The tired traveller sat under a shady tree.",
 "(a) Karachi is the largest city in Pakistan. (b) haven't you? (c) illiterate (d) tired, shady."),
("Do as directed:\n(a) As soon as the bell rang, the students left. (Use 'no sooner … than')\n(b) Write the plural of 'phenomenon'.\n(c) Fill in the correct article: He wants to become ____ engineer.\n(d) Make an adverb from 'happy'.",
 "(a) No sooner had the bell rung than the students left. (b) phenomena (c) an (d) happily."),
("Do as directed:\n(a) Everybody loves a good student. (Change into interrogative, keeping the meaning)\n(b) Fill in: She has been waiting ____ two hours. (since / for)\n(c) Give the synonym of 'courage'.\n(d) Join: He is poor. He is honest. (Use 'though')",
 "(a) Who does not love a good student? (b) for (c) bravery (d) Though he is poor, he is honest."),
("Do as directed:\n(a) The sun ____ (set) in the west. (Correct form of verb)\n(b) Name the part of speech of the underlined word: He ran FAST.\n(c) Write the past and past participle of 'bring'.\n(d) Change into exclamatory: It is a very beautiful garden.",
 "(a) sets (b) adverb (c) brought, brought (d) What a beautiful garden it is!"),
("Do as directed:\n(a) He was so tired that he could not work. (Use 'too … to')\n(b) Add a prefix to make the opposite of 'responsible'.\n(c) Fill in: Pakistan is rich ____ minerals. (preposition)\n(d) Use 'give up' in a sentence.",
 "(a) He was too tired to work. (b) irresponsible (c) in (d) He gave up smoking for the sake of his health."),
("Do as directed:\n(a) Only a fool would do this. (Change into negative without changing the meaning)\n(b) Write the comparative and superlative of 'bad'.\n(c) Give one word for 'a place where books are kept for reading'.\n(d) Identify the tense: They had been living in Hyderabad for ten years.",
 "(a) None but a fool would do this. (b) worse, worst (c) library (d) past perfect continuous."),
("Do as directed:\n(a) Unless you work hard, you will not pass. (Use 'if')\n(b) Fill in: He is fond ____ reading novels. (preposition)\n(c) Write the feminine of 'hero'.\n(d) Combine: This is the boy. He won the prize. (Use a relative pronoun)",
 "(a) If you do not work hard, you will not pass. (b) of (c) heroine (d) This is the boy who won the prize."),
("Do as directed:\n(a) He said that he would come. (Pick out the noun clause)\n(b) Make a verb from 'strong'.\n(c) Add a question tag: Let us go for a walk, ____?\n(d) Give the antonym of 'ancient'.",
 "(a) that he would come (b) strengthen (c) shall we? (d) modern."),
]

# change of narration four-part sets (B-II, 4 marks): (q, ans)
NARRATION = [
("Change the narration:\n(a) He said, \"I am writing a letter.\"\n(b) She said to me, \"Have you finished your work?\"\n(c) The doctor said to the patient, \"Take this medicine regularly.\"\n(d) They said, \"Hurrah! We have won the match.\"",
 "(a) He said that he was writing a letter. (b) She asked me if I had finished my work. (c) The doctor advised the patient to take that medicine regularly. (d) They exclaimed with joy that they had won the match."),
("Change the narration:\n(a) Ali said, \"I will go to Karachi tomorrow.\"\n(b) The teacher said to the boys, \"Do not make a noise.\"\n(c) He said to her, \"Where do you live?\"\n(d) She said, \"May Allah bless you!\"",
 "(a) Ali said that he would go to Karachi the next day. (b) The teacher told the boys not to make a noise. (c) He asked her where she lived. (d) She prayed that Allah might bless me / him."),
("Change the narration:\n(a) He said to me, \"I saw you yesterday.\"\n(b) Father said, \"Honesty is the best policy.\"\n(c) The officer said to the soldiers, \"March forward.\"\n(d) She said, \"Alas! My purse is lost.\"",
 "(a) He told me that he had seen me the day before. (b) Father said that honesty is the best policy. (c) The officer ordered the soldiers to march forward. (d) She exclaimed with sorrow that her purse was lost."),
("Change the narration:\n(a) The boy said, \"I can solve this sum.\"\n(b) I said to him, \"Why are you crying?\"\n(c) He said to me, \"Please help me.\"\n(d) My friend said, \"What a lovely day it is!\"",
 "(a) The boy said that he could solve that sum. (b) I asked him why he was crying. (c) He requested me to help him. (d) My friend exclaimed that it was a very lovely day."),
("Change the narration:\n(a) She said, \"I have been ill for a week.\"\n(b) He said to us, \"Let us go to the park.\"\n(c) The mother said to her son, \"Don't go out in the sun.\"\n(d) He said to me, \"Did you meet the principal?\"",
 "(a) She said that she had been ill for a week. (b) He proposed to us that we should go to the park. (c) The mother told her son not to go out in the sun. (d) He asked me if I had met the principal."),
("Change the narration:\n(a) The teacher said, \"The earth moves round the sun.\"\n(b) She said to me, \"Will you lend me your book?\"\n(c) He said, \"Bravo! You have done well.\"\n(d) The captain said to his men, \"Be ready to fight.\"",
 "(a) The teacher said that the earth moves round the sun. (b) She asked me if I would lend her my book. (c) He applauded me, saying that I had done well. (d) The captain ordered his men to be ready to fight."),
("Change the narration:\n(a) Hamid said, \"My brother is coming today.\"\n(b) He said to the servant, \"Bring me a glass of water.\"\n(c) She said to him, \"Who taught you English?\"\n(d) The old man said, \"I wish I were young again!\"",
 "(a) Hamid said that his brother was coming that day. (b) He ordered the servant to bring him a glass of water. (c) She asked him who had taught him English. (d) The old man wished that he were young again."),
("Change the narration:\n(a) They said, \"We were playing cricket then.\"\n(b) The beggar said to me, \"Please give me some food.\"\n(c) I said to her, \"Do you like poetry?\"\n(d) He said, \"Good morning, sir!\"",
 "(a) They said that they had been playing cricket then. (b) The beggar requested me to give him some food. (c) I asked her if she liked poetry. (d) He wished his teacher / the gentleman good morning."),
("Change the narration:\n(a) She said, \"I must leave now.\"\n(b) He said to me, \"How did you reach here?\"\n(c) The principal said, \"Students, keep the college clean.\"\n(d) He said to her, \"Thank you for your help.\"",
 "(a) She said that she had to leave then. (b) He asked me how I had reached there. (c) The principal told the students to keep the college clean. (d) He thanked her for her help."),
("Change the narration:\n(a) Sara said, \"I shall never forget this day.\"\n(b) He said to his friend, \"Are you going to the library?\"\n(c) The coach said to the players, \"Never give up.\"\n(d) She said, \"How foolish I have been!\"",
 "(a) Sara said that she would never forget that day. (b) He asked his friend if he was going to the library. (c) The coach advised the players never to give up. (d) She exclaimed that she had been very foolish."),
]

# change of voice four-part sets (B-II, 4 marks): (q, ans)
VOICE = [
("Change the voice:\n(a) The farmer grows wheat.\n(b) Ali wrote a poem.\n(c) They will complete the bridge next year.\n(d) Do not tease the animals.",
 "(a) Wheat is grown by the farmer. (b) A poem was written by Ali. (c) The bridge will be completed by them next year. (d) Let the animals not be teased."),
("Change the voice:\n(a) The police have arrested the thief.\n(b) She is cooking the dinner.\n(c) Who invented the telephone?\n(d) We must obey the laws.",
 "(a) The thief has been arrested by the police. (b) The dinner is being cooked by her. (c) By whom was the telephone invented? (d) The laws must be obeyed (by us)."),
("Change the voice:\n(a) The storm uprooted many trees.\n(b) Does he read the newspaper?\n(c) The workers were repairing the road.\n(d) Help the needy.",
 "(a) Many trees were uprooted by the storm. (b) Is the newspaper read by him? (c) The road was being repaired by the workers. (d) Let the needy be helped."),
("Change the voice:\n(a) Everyone respects an honest man.\n(b) The teacher had checked the papers.\n(c) I shall have finished the work by noon.\n(d) Why did you beat the dog?",
 "(a) An honest man is respected by everyone. (b) The papers had been checked by the teacher. (c) The work will have been finished by me by noon. (d) Why was the dog beaten by you?"),
("Change the voice:\n(a) The cat killed the rat.\n(b) They do not play hockey.\n(c) The government is building new schools.\n(d) Shut the window.",
 "(a) The rat was killed by the cat. (b) Hockey is not played by them. (c) New schools are being built by the government. (d) Let the window be shut."),
("Change the voice:\n(a) My father bought a new car.\n(b) Has she sent the email?\n(c) Nobody can solve this problem.\n(d) The gardener will water the plants.",
 "(a) A new car was bought by my father. (b) Has the email been sent by her? (c) This problem cannot be solved by anybody. (d) The plants will be watered by the gardener."),
("Change the voice:\n(a) Iqbal wrote many poems.\n(b) They are watching a film.\n(c) The principal will distribute the prizes.\n(d) Did the boy break the window?",
 "(a) Many poems were written by Iqbal. (b) A film is being watched by them. (c) The prizes will be distributed by the principal. (d) Was the window broken by the boy?"),
("Change the voice:\n(a) A letter was posted by me.\n(b) The match has been won by our team.\n(c) English is spoken all over the world.\n(d) The patient was being examined by the doctor.",
 "(a) I posted a letter. (b) Our team has won the match. (c) People speak English all over the world. (d) The doctor was examining the patient."),
("Change the voice:\n(a) The mason is building a wall.\n(b) We should not waste water.\n(c) The thief stole her purse.\n(d) Please lend me your pen.",
 "(a) A wall is being built by the mason. (b) Water should not be wasted (by us). (c) Her purse was stolen by the thief. (d) You are requested to lend me your pen."),
("Change the voice:\n(a) Someone has picked my pocket.\n(b) The company employs two hundred workers.\n(c) Will they invite us to the wedding?\n(d) The children had decorated the hall.",
 "(a) My pocket has been picked. (b) Two hundred workers are employed by the company. (c) Shall we be invited to the wedding by them? (d) The hall had been decorated by the children."),
]

# punctuation tasks (B-II, 4 marks): (q, ans)
PUNCT = [
("Punctuate the following:\nmartin luther king said i have a dream that one day this nation will rise up",
 "Martin Luther King said, \"I have a dream that one day this nation will rise up.\""),
("Punctuate the following:\nfly the middle course said daedalus to his son do not go too near the sun",
 "\"Fly the middle course,\" said Daedalus to his son. \"Do not go too near the sun.\""),
("Punctuate the following:\npahom a peasant wanted more and more land but in the end he needed only six feet",
 "Pahom, a peasant, wanted more and more land, but in the end he needed only six feet."),
("Punctuate the following:\nwhat a terrible storm it was cried the old man we must find shelter at once",
 "\"What a terrible storm it was!\" cried the old man. \"We must find shelter at once.\""),
("Punctuate the following:\nkarachi lahore and islamabad are the major cities of pakistan arent they",
 "Karachi, Lahore and Islamabad are the major cities of Pakistan, aren't they?"),
("Punctuate the following:\nmy dear son said the father always keep calm in success and in failure",
 "\"My dear son,\" said the father, \"always keep calm in success and in failure.\""),
("Punctuate the following:\nwhere is miss havishams house asked pip it is beyond the church replied joe",
 "\"Where is Miss Havisham's house?\" asked Pip. \"It is beyond the church,\" replied Joe."),
("Punctuate the following:\nallama iqbal who was born in sialkot in 1877 is called the poet of the east",
 "Allama Iqbal, who was born in Sialkot in 1877, is called the Poet of the East."),
("Punctuate the following:\nthe teacher asked ahmed have you read great expectations by charles dickens",
 "The teacher asked Ahmed, \"Have you read 'Great Expectations' by Charles Dickens?\""),
("Punctuate the following:\nalas said the poor woman i have lost my only son what shall i do now",
 "\"Alas!\" said the poor woman. \"I have lost my only son. What shall I do now?\""),
]

# unseen comprehension passages (original, Q6): (text, [5 questions], answers_note)
_RD = "Read the following passage carefully and answer the questions given at the end.\n\n"
PASSAGES = [
(_RD +
 "High in the mountains of northern Pakistan lie some of the largest glaciers found anywhere outside the polar regions. "
 "These great rivers of ice are the true water tanks of the country. Every summer, as the snow and ice melt, they feed "
 "the Indus and its tributaries, which in turn water the fields of the Punjab and Sindh and supply drinking water to "
 "millions. In recent decades, however, rising temperatures have begun to change this ancient pattern. Many glaciers "
 "are shrinking, and in some valleys lakes have formed behind walls of loose rock and ice. When such a wall suddenly "
 "gives way, a flood of water and mud rushes down the valley, sweeping away bridges, homes and crops. Scientists warn "
 "that in the short term melting ice may bring more floods, while in the long term the rivers may carry less water. "
 "Pakistan produces only a very small share of the world's greenhouse gases, yet it is among the countries most "
 "exposed to the effects of a warming climate. The answer lies partly in global action and partly at home: planting "
 "trees, building early-warning systems in mountain villages, storing water wisely and using it without waste.",
 ["Why are the glaciers of northern Pakistan called the country's 'water tanks'?",
  "How are rising temperatures affecting the glaciers?",
  "What happens when the wall holding back a glacial lake gives way?",
  "What is the difference between the short-term and long-term effects of melting ice?",
  "Suggest two steps Pakistan can take at home to face this problem."],
 "Answers from the passage: (1) their melting ice feeds the Indus and its tributaries, which water the fields and supply drinking water; (2) many are shrinking, and lakes form behind walls of loose rock and ice; (3) a flood of water and mud rushes down the valley, destroying bridges, homes and crops; (4) in the short term more floods, in the long term less water in the rivers; (5) any two: planting trees, early-warning systems, storing water wisely, using water without waste."),
(_RD +
 "Abdul Sattar Edhi began his life of service with almost nothing. As a young man in Karachi he saw how the poor "
 "suffered when they fell ill or died with no one to care for them, and he decided to help them himself. He started "
 "with a small dispensary and an old van, which he often drove himself as an ambulance. Slowly people began to trust "
 "him, because he lived simply, owned only a few sets of clothes and spent every rupee he received on the needy. "
 "From these humble beginnings grew the Edhi Foundation, with a vast network of ambulances, homes for orphans and the "
 "elderly, shelters for women and centres for the mentally ill. Edhi never asked whether a person was rich or poor, "
 "Muslim or non-Muslim; for him, every human being deserved care and dignity. He refused large grants from "
 "governments, preferring the small gifts of ordinary citizens. When he died in Karachi in 2016, the whole nation "
 "mourned him. His life shows that one determined person, armed with honesty and compassion, can change the lives of "
 "millions.",
 ["What made Edhi decide to serve the poor?",
  "How did Edhi begin his work?",
  "Why did people trust Edhi?",
  "What principle did Edhi follow in helping people?",
  "What lesson does Edhi's life teach us?"],
 "Answers from the passage: (1) he saw how the poor suffered with no one to care for them when they fell ill or died; (2) with a small dispensary and an old van that he drove as an ambulance; (3) because he lived simply and spent every rupee on the needy; (4) he helped everyone without asking whether they were rich or poor, Muslim or non-Muslim — every human deserved care and dignity; (5) one determined person with honesty and compassion can change millions of lives."),
(_RD +
 "Reading is to the mind what exercise is to the body. A person who reads regularly gains not only information but "
 "also the power to think clearly, to imagine and to understand others. A good book takes us to places we may never "
 "visit and lets us share the thoughts of people who lived centuries ago. Unfortunately, the habit of reading is "
 "declining among young people. Many spend hours scrolling through short videos and messages, which give quick "
 "pleasure but leave little behind. Such constant distraction weakens the ability to concentrate on a long argument or "
 "a serious story. Reading a book, on the other hand, demands patience and attention, and rewards us with deeper "
 "understanding. Parents and teachers can do much to revive this habit. Homes should have shelves of books, schools "
 "should have active libraries, and children should see adults reading for pleasure. Even fifteen minutes a day spent "
 "with a good book can, over a year, open a whole new world.",
 ["How is reading compared with exercise?",
  "Name any two benefits of regular reading mentioned in the passage.",
  "Why is the reading habit declining among young people?",
  "How is reading a book different from watching short videos?",
  "What can parents and teachers do to revive the reading habit?"],
 "Answers from the passage: (1) reading strengthens the mind as exercise strengthens the body; (2) any two: information, clear thinking, imagination, understanding others, sharing thoughts of people from the past; (3) many spend hours on short videos and messages; (4) videos give quick pleasure and weaken concentration, while reading demands patience and gives deeper understanding; (5) keep books at home, run active school libraries, and set an example by reading for pleasure."),
(_RD +
 "The honeybee is one of the most useful insects on earth. A single colony may contain tens of thousands of bees, "
 "each with its own duty. The queen lays eggs, the drones mate with young queens, and the worker bees do almost "
 "everything else: they build the wax comb, clean the hive, care for the young, guard the entrance and fly out in "
 "search of nectar and pollen. When a worker finds a rich patch of flowers, she returns to the hive and performs a "
 "kind of dance that tells the others the direction and distance of the food. As bees move from flower to flower, "
 "they carry pollen with them and so help plants to produce fruits and seeds. A large part of the food we eat, from "
 "apples and almonds to many vegetables, depends on this silent service. Sadly, bee populations in many countries are "
 "falling because of the heavy use of pesticides, the loss of wild flowers and the spread of diseases. Protecting bees "
 "is therefore not only a matter of saving honey; it is a matter of protecting our own food supply.",
 ["What are the duties of the worker bees?",
  "How does a worker bee tell the others where food is?",
  "How do bees help plants?",
  "Why are bee populations falling?",
  "Why is protecting bees important for human beings?"],
 "Answers from the passage: (1) building the comb, cleaning the hive, caring for the young, guarding the entrance and collecting nectar and pollen; (2) by performing a dance that shows the direction and distance of the food; (3) they carry pollen from flower to flower, helping plants produce fruits and seeds; (4) heavy use of pesticides, loss of wild flowers and the spread of diseases; (5) much of our food depends on their pollination, so protecting them protects our food supply."),
(_RD +
 "More than four thousand years ago, on the banks of the Indus in what is now Sindh, stood one of the most advanced "
 "cities of the ancient world, Moenjodaro. Its people planned their city with remarkable care. Streets were laid out "
 "in straight lines, crossing each other at right angles, and houses were built of baked bricks of standard size. "
 "Most houses had their own wells and bathrooms, and covered drains carried waste water away from the streets — a "
 "system more advanced than that of many towns thousands of years later. The famous Great Bath, a large brick tank "
 "made watertight with a layer of natural tar, may have been used for religious ceremonies. The people of the Indus "
 "valley traded with distant lands, used seals carved with animals and a script that has still not been read. "
 "Moenjodaro is now a World Heritage Site, but its ancient bricks are threatened by salt, rising groundwater and "
 "neglect. Preserving it is a duty we owe both to our history and to the world.",
 ["Where was Moenjodaro situated?",
  "How do we know that the city was carefully planned?",
  "What was special about the drainage system of Moenjodaro?",
  "What was the Great Bath and how was it made watertight?",
  "What dangers does Moenjodaro face today?"],
 "Answers from the passage: (1) on the banks of the Indus in present-day Sindh; (2) its streets were straight and met at right angles, and houses were built of standard baked bricks; (3) covered drains carried waste water away, more advanced than many later towns; (4) a large brick tank, perhaps for religious ceremonies, made watertight with natural tar; (5) salt, rising groundwater and neglect."),
(_RD +
 "Social media has changed the way people communicate. A student in Hyderabad can share ideas with a friend in Canada "
 "in seconds, small businesses can reach customers without costly advertising, and news of a disaster can bring help "
 "within hours. Yet the same tools have a darker side. False news spreads faster than the truth because shocking "
 "stories are shared without thought. Many young people measure their worth by the number of likes they receive, and "
 "compare their ordinary lives with the carefully edited pictures of others, which can lead to anxiety and low "
 "self-esteem. Hours lost online are hours taken away from study, sleep, exercise and family. The solution is not to "
 "abandon these platforms but to use them wisely. Before sharing a post, we should check its source. We should limit "
 "our screen time, protect our personal information and remember that a kind word online matters as much as one "
 "spoken face to face. Used with judgement, social media can be a servant; used carelessly, it becomes a master.",
 ["Mention two advantages of social media given in the passage.",
  "Why does false news spread quickly on social media?",
  "How can social media affect the self-esteem of young people?",
  "What does the writer suggest to use social media wisely?",
  "Explain: 'Used with judgement, social media can be a servant; used carelessly, it becomes a master.'"],
 "Answers from the passage: (1) any two: instant contact with people far away, cheap reach for small businesses, quick help in disasters; (2) shocking stories are shared without thought; (3) they measure their worth by likes and compare their lives with edited pictures, causing anxiety and low self-esteem; (4) check sources before sharing, limit screen time, protect personal information, be kind online; (5) if used sensibly it serves our needs, but if used carelessly it controls our time and life."),
(_RD +
 "Before the middle of the fifteenth century, books in Europe were copied by hand. A single copy of a large book "
 "could take a scribe many months, so books were rare and costly, and only the rich and the clergy could own them. "
 "Around 1440, Johannes Gutenberg, a craftsman of Mainz in Germany, developed a printing press that used movable metal "
 "letters. These letters could be arranged to form a page, inked, pressed onto paper and then rearranged for the next "
 "page. Hundreds of copies could now be made in the time it once took to copy one. The effects were enormous. Books "
 "became cheaper, more people learnt to read, and new ideas in religion, science and politics spread quickly across "
 "the continent. Scholars could compare the same text in many cities, which helped knowledge grow more accurate. It is "
 "no exaggeration to say that the printing press prepared the way for the modern world, much as the computer and the "
 "internet are shaping our own age.",
 ["How were books produced before the printing press?",
  "Why were books rare and costly in those days?",
  "What was new about Gutenberg's printing press?",
  "Write any two effects of the printing press.",
  "How does the writer compare the printing press with modern inventions?"],
 "Answers from the passage: (1) they were copied by hand by scribes; (2) copying a large book took months, so few copies existed; (3) it used movable metal letters that could be arranged, inked, printed and rearranged; (4) any two: cheaper books, more readers, rapid spread of new ideas, more accurate knowledge; (5) just as the press prepared the way for the modern world, the computer and internet are shaping ours."),
(_RD +
 "Volunteering means giving one's time and effort for the good of others without expecting payment. In every society "
 "there are tasks that neither the government nor business can fully perform: teaching a child who cannot afford "
 "tuition, comforting a patient in hospital, cleaning a neglected park or helping families after a flood. Volunteers "
 "fill these gaps. But volunteering does not benefit only those who are helped. Young volunteers learn to work in "
 "teams, to plan, to speak with confidence and to understand people from different backgrounds. Many discover talents "
 "they did not know they had. Studies have also found that people who help others regularly tend to feel happier and "
 "more satisfied with their lives. Colleges can encourage this spirit by organising blood donation camps, literacy "
 "programmes and tree-plantation drives, and by recognising students who serve the community. A nation in which "
 "citizens care for one another is stronger than one that depends only on laws and money.",
 ["What is meant by volunteering?",
  "Give two examples of tasks that volunteers perform.",
  "What skills do young volunteers learn?",
  "How does volunteering affect the volunteers themselves?",
  "How can colleges encourage volunteering?"],
 "Answers from the passage: (1) giving time and effort for others' good without expecting payment; (2) any two: teaching poor children, comforting patients, cleaning parks, helping flood victims; (3) teamwork, planning, confident speaking and understanding different people; (4) they discover talents and tend to feel happier and more satisfied; (5) by organising blood donation camps, literacy programmes and tree-plantation drives, and recognising students who serve."),
]

# précis passages (original, Q6): (title, passage, precis)
PRECIS = [
("The Dignity of Labour",
 "In many societies, including our own, people look down upon manual work. A young man would often rather remain "
 "unemployed than work as a mechanic, a carpenter or a farmer, because he feels that such work lowers his status. This "
 "attitude is both foolish and harmful. Every honest occupation serves society, and without the labour of the "
 "farmer, the mason and the sweeper, the comfortable life of the office worker would be impossible. The great nations "
 "of the world respect work of every kind; there, a student may wash dishes in a restaurant to pay his fees without "
 "feeling ashamed. Our own religion teaches that earning a living with one's own hands is honourable, and the Holy "
 "Prophet (PBUH) himself mended his clothes and helped in household work. If we wish to progress, we must give up the "
 "false pride that makes us despise physical labour. We should teach our children that what matters is not the kind "
 "of work a person does, but whether he does it honestly and well. Only then will skilled workers receive the respect "
 "they deserve, and only then will the wheels of our economy turn smoothly.",
 "Many people wrongly despise manual work and prefer unemployment to it. Yet every honest job serves society, and "
 "office life depends on the labour of farmers and workers. Advanced nations respect all work, and Islam honours "
 "earning by one's own hands, as the Holy Prophet (PBUH) showed. For progress we must give up false pride and judge "
 "work by honesty and quality, not by its kind."),
("The Value of Trees",
 "Trees are among the oldest and most generous friends of mankind. They provide timber for our houses and furniture, "
 "fuel for our kitchens, fruit for our tables and medicines for our sick. Their roots hold the soil together and "
 "prevent it from being washed away by floods or blown away by winds. Through their leaves they release water vapour "
 "into the air, which helps to bring rain, and they absorb carbon dioxide while giving out the oxygen that all living "
 "things need. In the heat of summer, a single large tree can cool the air around it like several air conditioners. "
 "Birds nest in their branches and countless insects and animals depend on them for food and shelter. In spite of "
 "these blessings, forests are being cut down at an alarming rate to make room for farms, roads and housing "
 "schemes, or simply for firewood. Pakistan has a very small area under forest compared with what experts consider "
 "necessary for a healthy environment. If we continue to destroy trees without replacing them, we shall face more "
 "floods, more droughts and hotter cities. Every citizen should therefore plant trees and care for them until they "
 "grow strong.",
 "Trees give us timber, fuel, fruit and medicine, protect the soil, help bring rain, purify the air, cool the "
 "surroundings and shelter wildlife. Yet forests are being cleared rapidly, and Pakistan has far too little forest "
 "cover. Unless trees are replaced, we shall suffer more floods, droughts and heat. Every citizen should plant trees "
 "and look after them."),
("Discipline in Student Life",
 "Discipline means training the mind and body to obey rules and to act in an orderly way. It is necessary in every "
 "walk of life, but it is especially important for students, because the habits formed in youth tend to last for a "
 "lifetime. A disciplined student rises on time, attends classes regularly, completes his work punctually and "
 "respects his teachers and fellow students. He knows how to divide his time between study, rest and recreation, and "
 "he does not waste his precious hours in idle gossip. Such a student not only performs well in examinations but also "
 "grows into a responsible citizen. Some young people think that discipline is a kind of slavery that kills freedom. "
 "This is a mistake. True freedom is not the right to do whatever one likes; it is the power to choose what is right "
 "and to carry it out. Without discipline, freedom turns into disorder. An army without discipline is only a crowd, "
 "and a nation without discipline cannot progress. The Quaid-e-Azam rightly named discipline as one of the three "
 "principles on which our nation must stand.",
 "Discipline, the habit of obeying rules and acting in an orderly way, is vital for students because youthful habits "
 "last for life. A disciplined student uses his time well, works punctually and respects others, so he succeeds and "
 "becomes a responsible citizen. Discipline is not slavery but the basis of true freedom; without it, armies and "
 "nations fail, which is why the Quaid stressed it."),
("The Importance of Women's Education",
 "It is often said that if you educate a man, you educate an individual, but if you educate a woman, you educate a "
 "whole family. This saying contains a deep truth. A mother is a child's first teacher. An educated mother can look "
 "after the health of her children, guide them in their studies and give them sound moral values. She understands the "
 "importance of cleanliness, a balanced diet and timely vaccination, and so her family is healthier. Education also "
 "enables a woman to earn a living, which strengthens the family's income and gives her confidence and independence. "
 "In a country like Pakistan, where women make up about half of the population, a nation cannot progress if half of "
 "its people remain uneducated. Islam itself makes the seeking of knowledge a duty for every Muslim, man and woman "
 "alike. In spite of this, many girls, especially in rural areas, still do not go to school because of poverty, the "
 "distance of schools and old customs. The government must open more schools for girls, and parents must realise that "
 "educating a daughter is one of the best investments they can make.",
 "Educating a woman educates a whole family, since a mother is the child's first teacher. An educated mother keeps "
 "her family healthy and guides its studies and values, and education lets her earn and gain confidence. Pakistan "
 "cannot progress with half its people uneducated, and Islam requires knowledge for all. More girls' schools and "
 "aware parents are needed to overcome poverty, distance and custom."),
("Honesty in Daily Life",
 "Honesty is the quality of being truthful and fair in word and deed. It is the foundation on which trust is built, "
 "and trust is the cement that holds every society together. A shopkeeper who gives full measure, a student who does "
 "not cheat in an examination, an official who refuses a bribe and a worker who does his job carefully when no one is "
 "watching are all practising honesty. Some people believe that honesty does not pay in today's world, and point to "
 "dishonest people who have become rich. But wealth gained by unfair means brings no peace of mind; it is always "
 "accompanied by fear of being exposed. Moreover, a dishonest person soon loses the confidence of others, and once "
 "lost, trust is very hard to regain. An honest person, on the other hand, may progress slowly, but he enjoys the "
 "respect of all and a clear conscience. When honesty spreads through a society, business flourishes, justice is "
 "done and corruption declines. Therefore honesty is not only a personal virtue but also a national need.",
 "Honesty, being truthful and fair in word and deed, builds the trust that holds society together. Some think it does "
 "not pay, but dishonest wealth brings fear, not peace, and lost trust is hard to regain. The honest may rise slowly "
 "but enjoy respect and a clear conscience. Widespread honesty helps business and justice and reduces corruption, so it "
 "is a national need."),
("The Problem of Road Accidents",
 "Every day newspapers report road accidents in which precious lives are lost. Many of these accidents could easily "
 "be avoided. The most common cause is careless and reckless driving. Drivers exceed speed limits, overtake on blind "
 "turns, jump traffic signals and use mobile phones while driving. Many young people ride motorcycles without helmets "
 "and drive without a proper licence. Poorly maintained vehicles with worn tyres and faulty brakes add to the danger, "
 "as do broken roads and the lack of proper signs and lighting. Pedestrians, too, often cross busy roads carelessly "
 "instead of using zebra crossings and overhead bridges. The results are tragic: families lose their breadwinners, "
 "children are left orphans and many survivors are disabled for life. To reduce accidents, traffic laws must be "
 "strictly enforced and licences issued only after proper tests. Roads should be repaired and well marked, and "
 "vehicles should be checked regularly for fitness. Above all, every road user must develop a sense of "
 "responsibility, remembering that a moment of carelessness can destroy a life.",
 "Most road accidents are avoidable. They are caused mainly by reckless driving, unlicensed and helmetless riders, "
 "unfit vehicles, poor roads and careless pedestrians, and they leave families without breadwinners and many people "
 "disabled. Strict enforcement of traffic laws, proper licensing tests, better roads and regular vehicle checks are "
 "needed, but above all every road user must act responsibly."),
("Science and Human Responsibility",
 "Science has given mankind powers that earlier generations could only dream of. Diseases that once killed millions "
 "can now be prevented by vaccines, machines do the hardest work, and messages travel round the world in an instant. "
 "Farmers grow more food on the same land, and doctors can see inside the human body without cutting it open. Yet "
 "science is like a sharp knife: it can be used by a surgeon to save a life or by a criminal to take one. The same "
 "knowledge that produces electricity can produce weapons of mass destruction, and the factories that supply our "
 "needs also pollute the air and water. The fault lies not with science itself, which is neutral, but with the way "
 "human beings choose to use it. Greed, hatred and the desire for power can turn its blessings into curses. It is "
 "therefore necessary that scientific progress be guided by moral values. Scientists, governments and ordinary "
 "citizens must ask not only what can be done, but also what ought to be done. Only then will science remain a "
 "servant of humanity rather than a threat to it.",
 "Science has conquered disease, eased labour, sped up communication and increased food production. But like a knife "
 "it can heal or harm: it also creates deadly weapons and pollution. Science itself is neutral; human greed and hatred "
 "misuse it. Its progress must therefore be guided by moral values, so that it serves humanity instead of threatening "
 "it."),
("Patience and Perseverance",
 "Nothing great in this world has ever been achieved without patience and perseverance. The farmer sows his seed and "
 "waits for months before he can reap the harvest; the student studies for years before he earns his degree; the "
 "scientist may fail a hundred times before a single experiment succeeds. History is full of people who became "
 "famous not because they never failed, but because they refused to give up after failing. Those who want quick "
 "results often lose heart at the first difficulty and leave their work unfinished. They then blame their luck, "
 "when in fact it is their own lack of steady effort that has defeated them. Patience does not mean sitting idle "
 "and waiting for things to happen; it means continuing to work calmly and steadily in spite of delays and "
 "disappointments. Perseverance means pressing on towards one's goal however slow the progress may seem. A small "
 "stream, flowing constantly, can cut its way through solid rock. In the same way, a person of ordinary ability who "
 "works with patience and perseverance can achieve far more than a gifted person who gives up easily.",
 "Great achievements require patience and perseverance, as the farmer, student and scientist show. Famous people "
 "succeeded because they did not give up after failure, while those wanting quick results lose heart and blame luck. "
 "Patience is calm, steady work despite delays, and perseverance is pressing on towards the goal. Steady effort lets "
 "even ordinary people outdo gifted ones who quit."),
]

# personal statement tasks (Q3): (task, model)
PSTATEMENT = [
("Write a personal statement for admission to the MBBS programme of a medical university.",
 "Ever since I watched a young doctor calmly treat my grandfather during a heart attack, I have wanted to study "
 "medicine. That night I saw how knowledge, skill and kindness together can save a life, and I decided that I wanted "
 "to serve people in the same way.\n"
 "I have prepared myself seriously for this goal. I studied Biology, Chemistry and Physics in my intermediate "
 "classes and enjoyed practical work, especially dissection and laboratory experiments. To learn what medical work "
 "is really like, I spent my summer holidays volunteering at a welfare hospital, where I helped patients find their "
 "way, assisted with registration and watched how doctors and nurses dealt with long queues of poor patients. This "
 "experience taught me that medicine needs patience and compassion as much as scientific knowledge.\n"
 "Outside the classroom, I am a member of my college's first-aid society and have organised two blood donation "
 "camps. These activities have improved my teamwork, communication and organising skills.\n"
 "I am aware that medical studies are long and demanding, but I am hard-working, disciplined and willing to learn. "
 "My aim is to become a skilled doctor and one day work in the rural areas of Sindh, where good health care is badly "
 "needed. I hope to be given the opportunity to begin this journey at your university."),
("Write a personal statement for admission to a Bachelor's programme in Computer Science.",
 "My interest in computers began when I tried to find out how a simple mobile game worked. That curiosity led me to "
 "online tutorials, and by the age of fifteen I had written my first small program to help my younger brother "
 "practise multiplication tables. Since then, I have been fascinated by the way logical instructions can solve real "
 "problems.\n"
 "In my intermediate studies I chose Mathematics and Computer Science, and I have consistently achieved good grades "
 "in both. I enjoy solving problems step by step, and I have learnt the basics of Python and C++. Last year I worked "
 "with two classmates to build a simple website for our college library, which allows students to check whether a "
 "book is available. This project taught me the importance of planning, testing and teamwork.\n"
 "I also take part in my college's science society and have participated in an inter-college coding competition, "
 "where our team reached the final round. These experiences showed me both my strengths and the areas in which I "
 "still need to grow.\n"
 "I wish to study Computer Science to gain a deep understanding of programming, data and artificial intelligence. In "
 "the future I hope to develop software that improves education and health services in Pakistan. I believe your "
 "university, with its strong faculty and laboratories, is the right place for me to achieve this aim."),
("Write a personal statement for admission to a Bachelor's programme in Electrical Engineering.",
 "I have always been the person at home who repairs a broken fan or a faulty switch. What began as a hobby has grown "
 "into a serious interest in how electricity is produced, controlled and used. Pakistan's frequent power shortages "
 "have made me even more eager to study electrical engineering and contribute to solving the country's energy "
 "problems.\n"
 "During my intermediate studies in the Pre-Engineering group, Physics and Mathematics were my favourite subjects. I "
 "particularly enjoyed the chapters on current electricity and electromagnetism, and I scored high marks in my "
 "practical examinations. For our college science exhibition, I built a small model of a solar-powered water pump, "
 "which won second prize and made me interested in renewable energy.\n"
 "Apart from my studies, I am the captain of my college cricket team. This role has taught me leadership, "
 "responsibility and the value of working under pressure, qualities that I believe every engineer needs.\n"
 "I know that engineering requires hard work, accuracy and creative thinking, and I am ready to give my best. My "
 "goal is to specialise in power systems and renewable energy, so that I can help bring reliable and affordable "
 "electricity to towns and villages across Pakistan. I would be grateful for the chance to study at your respected "
 "institution."),
("Write a personal statement for a scholarship for deserving students.",
 "I am writing to apply for your scholarship for deserving students. I come from a family of limited means: my "
 "father is a small shopkeeper and my mother looks after our home and my three younger sisters. Despite our "
 "difficulties, my parents have always given great importance to education, and I have tried to repay their "
 "sacrifices through hard work.\n"
 "I passed my matriculation examination with an A-1 grade and expect similar results in my intermediate "
 "examination. To support my studies, I tutor younger children in my neighbourhood in the evenings. This has taught "
 "me time management and responsibility, and it has also given me the joy of helping others learn.\n"
 "I wish to study Business Administration, because I want to understand how businesses grow and how they can create "
 "jobs. Watching my father struggle to manage his shop without any formal training has shown me how valuable "
 "business knowledge can be for ordinary families.\n"
 "Without financial help, however, it will be very difficult for me to pay university fees. This scholarship would "
 "allow me to concentrate fully on my studies instead of worrying about money. I promise to make the best use of "
 "this opportunity, to maintain excellent grades, and, in the future, to help other deserving students in the same "
 "way that I am hoping to be helped today."),
("Write a personal statement to become the president of your college's literary society.",
 "I wish to be considered for the post of President of our college's Literary Society. Literature has been my "
 "companion since childhood, when my grandmother read Urdu stories to me every night. Today I read widely in both "
 "Urdu and English, and I believe that books and debate can make us better thinkers and better citizens.\n"
 "For the past year I have served as the society's secretary. In that role I helped organise a debate competition, "
 "a poetry evening in memory of Allama Iqbal and a book exchange that collected over two hundred books for our "
 "library. I also represented the college in two inter-college declamation contests and won a prize in one of them.\n"
 "If elected, I plan to make the society more active and open to all students. I would like to start a monthly book "
 "club, hold creative writing workshops, invite writers to speak at the college and publish a small magazine of "
 "students' writing. I also want to encourage shy students, who often have excellent ideas but lack the confidence "
 "to speak.\n"
 "I am organised, punctual and able to work with people of different views. I believe I can lead the society with "
 "energy and fairness, and I would be honoured to serve my fellow students in this role."),
("Write a personal statement for admission to a Bachelor's programme in English Literature.",
 "Stories have always shaped the way I see the world. Reading Dickens's 'Great Expectations' in class made me think "
 "deeply about ambition, gratitude and what it really means to be a gentleman, and I realised that literature is not "
 "only about beautiful words but also about understanding human life.\n"
 "English has been my strongest subject throughout school and college. I enjoy analysing poems, discussing the "
 "motives of characters and writing essays that present clear arguments. I regularly read novels, short stories and "
 "poetry, both classic and modern, and I keep a reading journal in which I write my responses to each book.\n"
 "I have also tried to use my love of language outside the classroom. I write for my college magazine, take part in "
 "debates, and volunteer to teach basic English to children in a local community centre. Teaching has shown me how "
 "language opens doors for young people.\n"
 "I want to study English Literature to develop my skills in critical thinking, research and writing. In the future I "
 "hope to become a university teacher or a writer, helping others to enjoy and understand literature. I believe your "
 "department, with its wide range of courses and experienced teachers, will help me achieve these goals."),
("Write a personal statement for selection in an international student exchange programme.",
 "I am applying for the student exchange programme because I believe that understanding other cultures is one of "
 "the most important skills a young person can develop today. Living and studying in another country would allow me "
 "to learn from others and to share the rich culture of Pakistan with them.\n"
 "I am a second-year student in the Pre-Medical group with consistently good grades. I am also an active member of "
 "my college's debating society and environment club. Through the environment club I have helped organise "
 "tree-plantation drives and awareness campaigns about plastic pollution, which taught me how to plan events and work "
 "with people from different backgrounds.\n"
 "I am open-minded, adaptable and eager to learn. I enjoy meeting new people, and I have taken part in online "
 "discussions with students from other countries on topics such as climate change and education. These conversations "
 "showed me how much we can learn from one another despite our differences.\n"
 "During the exchange I hope to improve my academic knowledge, my communication skills and my independence. I would "
 "also like to present the true picture of Pakistan — its hospitality, history and young talent — to my hosts. On "
 "my return, I plan to share my experiences with my classmates and encourage them to look beyond their own "
 "surroundings."),
("Write a personal statement for an internship at a newspaper.",
 "I am applying for a summer internship at your newspaper because I hope to build a career in journalism. I have "
 "always been curious about the events around me, and I believe that honest reporting plays a vital role in a "
 "healthy society by informing citizens and holding those in power accountable.\n"
 "As a student of the Humanities group, I have studied English, Civics and Economics, which have helped me understand "
 "how society works. I am the student editor of my college magazine, where I write reports on college events, "
 "interview teachers and guests, and edit the work of other students. This has improved my writing, my ability to "
 "meet deadlines and my attention to accuracy.\n"
 "Last year I carried out a small survey of students' reading habits and wrote an article about the results, which "
 "was published in a local magazine. The project taught me how to collect information, check facts and present "
 "findings clearly and fairly.\n"
 "I am hard-working, confident in speaking with people and comfortable using computers for research and writing. "
 "During the internship I hope to learn how a professional newsroom works, how stories are selected and checked, and "
 "how reporters maintain high standards of truth. I would be grateful for the chance to learn from your experienced "
 "team."),
]

# formal email tasks (Q3): (task, model)
EMAILS = [
("Write an email to the principal of your college requesting three days' leave to attend your sister's wedding.",
 "To: principal@xyzcollege.edu.pk\nSubject: Request for three days' leave\n\n"
 "Respected Sir,\n\n"
 "I am a student of Class XII (Pre-Engineering, Section B), Roll No. 45. I respectfully request leave from 12 to 14 "
 "March, as my elder sister's wedding is taking place in Hyderabad and my presence is required with my family.\n\n"
 "I assure you that I will cover the lessons I miss by borrowing notes from my classmates and consulting my teachers "
 "on my return. I have already informed my class teacher about this request.\n\n"
 "I shall be grateful if you kindly grant me leave for these three days.\n\n"
 "Yours obediently,\nAhmed Raza\nClass XII-B, Roll No. 45"),
("Write an email to a company complaining about a faulty mobile phone you bought from its online store.",
 "To: support@xyzphones.com.pk\nSubject: Complaint about faulty mobile phone (Order No. 58213)\n\n"
 "Dear Sir or Madam,\n\n"
 "I am writing to complain about a mobile phone that I bought from your online store on 2 May (Order No. 58213). "
 "Within a week of delivery, the phone began to switch off by itself, and its battery now lasts only two hours even "
 "after a full charge. The screen also flickers when the phone is in use.\n\n"
 "As the phone is still under warranty, I request you either to replace it with a new set or to refund the full "
 "amount. I have attached a copy of the receipt and a short video showing the fault.\n\n"
 "I hope you will look into this matter promptly. I look forward to your early reply.\n\n"
 "Yours faithfully,\nSana Ali\nPhone: 0300-0000000"),
("Write an email to the admissions office of a university asking for information about its BS Computer Science programme.",
 "To: admissions@xyzuniversity.edu.pk\nSubject: Enquiry about BS Computer Science admissions\n\n"
 "Dear Sir or Madam,\n\n"
 "I am a student of Class XII in Karachi and will appear in my intermediate examination this year. I am interested "
 "in applying for the BS Computer Science programme at your university, and I would be grateful if you could provide "
 "the following information:\n"
 "1. the eligibility criteria and the minimum marks required;\n"
 "2. the date and pattern of the entry test;\n"
 "3. the fee structure and any scholarships available;\n"
 "4. the last date for submitting applications.\n\n"
 "I would also like to know whether hostel accommodation is available for students from outside the city.\n\n"
 "Thank you for your time. I look forward to hearing from you.\n\n"
 "Yours faithfully,\nHamza Khan"),
("Write an email to the municipal officer of your area about uncollected garbage in your street.",
 "To: complaints@xyzmunicipal.gov.pk\nSubject: Uncollected garbage in Street 7, Block C\n\n"
 "Dear Sir,\n\n"
 "I wish to draw your attention to the piles of garbage that have not been collected from Street 7, Block C, for the "
 "past two weeks. The heaps are growing every day, giving off a bad smell and attracting flies, mosquitoes and stray "
 "dogs. Residents, especially children and elderly people, are worried about the spread of diseases such as dengue "
 "and diarrhoea.\n\n"
 "I request you to arrange for the immediate removal of the garbage and to ensure that it is collected regularly in "
 "future. Placing proper bins in the street would also help to keep the area clean.\n\n"
 "I hope you will take prompt action in this matter.\n\n"
 "Yours faithfully,\nMaria Ahmed\nOn behalf of the residents of Street 7, Block C"),
("Write an email to a company applying for a summer internship in its marketing department.",
 "To: hr@xyzcompany.com.pk\nSubject: Application for summer internship in Marketing\n\n"
 "Dear Hiring Manager,\n\n"
 "I am writing to apply for a summer internship in your marketing department, as advertised on your website. I have "
 "just completed my intermediate examination in Commerce and plan to study Business Administration.\n\n"
 "I have a keen interest in marketing and have managed the social media page of my college's commerce society, "
 "where I designed posts for events and increased the number of followers. I am comfortable using computers, "
 "communicate well in English and Urdu, and enjoy working in a team.\n\n"
 "An internship with your company would give me valuable practical experience, and I am confident that I can "
 "contribute with energy and enthusiasm. My CV is attached for your consideration.\n\n"
 "Thank you for considering my application. I would welcome the opportunity of an interview.\n\n"
 "Yours sincerely,\nZainab Hussain"),
("Write an email to your teacher requesting a letter of recommendation for university admission.",
 "To: mr.saleem@xyzcollege.edu.pk\nSubject: Request for a letter of recommendation\n\n"
 "Respected Sir,\n\n"
 "I hope you are well. I am applying for admission to the BS Physics programme at a university in Karachi, and the "
 "application requires a letter of recommendation from a teacher who knows my academic work.\n\n"
 "As you taught me Physics for two years and supervised my science exhibition project on solar energy, I would be "
 "very grateful if you could write a letter for me. The last date for the application is 30 June. I have attached my "
 "CV and the details of the programme for your reference.\n\n"
 "Please let me know if you need any further information. Thank you very much for your guidance and support.\n\n"
 "Yours respectfully,\nBilal Ahmed"),
("Write an email to a bookshop complaining that books you ordered have not been delivered.",
 "To: orders@xyzbooks.pk\nSubject: Non-delivery of books (Order No. 4471)\n\n"
 "Dear Sir or Madam,\n\n"
 "On 5 April I ordered three books from your website (Order No. 4471) and paid the full amount online. I was told "
 "that the books would be delivered within five working days. However, more than two weeks have passed and I have "
 "still not received them. The tracking link on your website has not been updated, and my calls to your helpline "
 "have gone unanswered.\n\n"
 "I need these books for my examination preparation. Kindly inform me of the status of my order and arrange delivery "
 "at the earliest. If the books are not available, please refund my payment.\n\n"
 "I look forward to your prompt reply.\n\n"
 "Yours faithfully,\nAyesha Siddiqui"),
("Write an email to the editor of a newspaper about the problem of loadshedding in your area.",
 "To: editor@xyzdailynews.com.pk\nSubject: Long hours of loadshedding in our area\n\n"
 "Dear Editor,\n\n"
 "Through the columns of your esteemed newspaper, I wish to draw the attention of the authorities to the long hours "
 "of loadshedding in our area. For the past month, electricity has been cut for eight to ten hours a day, often "
 "without any schedule.\n\n"
 "Students preparing for their annual examinations cannot study at night, patients and elderly people suffer badly "
 "in the heat, and small businesses are losing their income. Water supply has also been affected because the pumps "
 "cannot run.\n\n"
 "I request the electricity company to announce a fixed schedule, reduce the hours of loadshedding and repair the "
 "faulty transformers in our area.\n\n"
 "Yours faithfully,\nUsman Tariq\nKarachi"),
]

# essays (Q4): (title, model) — model = outline + model essay of about 300 words
ESSAYS = [
("The Role of Youth in Nation-Building",
 "Outline: introduction — youth as the future; Pakistan's young population; roles: education, honesty, skills and "
 "enterprise, social service, tolerance; obstacles: unemployment, lack of guidance; conclusion.\n\n"
 "The youth of a nation are its most valuable asset. They are full of energy, fresh ideas and the courage to take "
 "risks, and the future of every country depends on how its young people think and act. This is especially true of "
 "Pakistan, where a very large share of the population is under the age of thirty.\n"
 "The first duty of the young is to educate themselves. A nation can progress only if its youth gain knowledge and "
 "useful skills in science, technology, business and the arts. Education must also build character, because skill "
 "without honesty can do more harm than good. Young people who refuse to cheat, to bribe or to waste public property "
 "set an example that can change the culture of a whole society.\n"
 "Secondly, the youth can build the economy. Instead of waiting only for government jobs, educated young men and "
 "women can start small businesses, work as freelancers and develop new ideas that create employment for others.\n"
 "Thirdly, the youth can serve the community. In floods and earthquakes, young volunteers have often been the first "
 "to reach the victims. They can teach poor children, run blood donation camps, plant trees and spread awareness "
 "about health and cleanliness. They can also promote tolerance and unity by respecting people of different "
 "languages, sects and provinces.\n"
 "Of course, our youth face many obstacles: unemployment, lack of career guidance, drug abuse and the misuse of "
 "social media. The government and society must provide quality education, sports facilities and opportunities for "
 "skill development.\n"
 "Allama Iqbal placed great hope in the young, and the Quaid-e-Azam called on students to prepare themselves for the "
 "service of the nation. If our youth combine knowledge with character and hard work, they can make Pakistan a "
 "strong, prosperous and respected nation."),
("Climate Change and Pakistan",
 "Outline: meaning of climate change; causes; effects on Pakistan — floods, heatwaves, glaciers, water and "
 "agriculture; Pakistan's small share of emissions; solutions — global and national; conclusion.\n\n"
 "Climate change refers to the long-term rise in the earth's average temperature and the changes in weather patterns "
 "that come with it. It is caused mainly by the burning of coal, oil and gas, which releases carbon dioxide and other "
 "greenhouse gases that trap heat in the atmosphere. Cutting down forests adds to the problem, because trees absorb "
 "carbon dioxide.\n"
 "Pakistan is among the countries most affected by climate change, although it produces only a small share of the "
 "world's emissions. In recent years the country has suffered severe floods that drowned villages, destroyed crops "
 "and left millions homeless. Heatwaves have become more frequent and intense, putting the lives of labourers, "
 "children and the elderly at risk in cities such as Karachi and Jacobabad. The glaciers of the north, which feed "
 "the Indus, are melting faster, and glacial lakes threaten mountain valleys with sudden floods.\n"
 "Agriculture, the backbone of our economy, is especially vulnerable. Changes in rainfall and temperature reduce "
 "crop yields, while water shortages threaten food security. Rising sea levels and sea intrusion are damaging the "
 "land of the Indus delta in Sindh.\n"
 "The problem needs action at two levels. Globally, rich industrial nations must cut their emissions and help "
 "vulnerable countries adapt. At home, Pakistan must plant and protect forests, build dams and store rainwater, "
 "improve irrigation to save water, shift to solar and wind energy, and develop early-warning systems for floods and "
 "heatwaves. Cities need better drainage and more green spaces.\n"
 "Individuals, too, can help by saving electricity and water, using public transport and avoiding plastic. Climate "
 "change is not a distant danger; it is already at our door. Only by acting together and without delay can we "
 "protect our land and the future of our children."),
("Science: A Blessing or a Curse?",
 "Outline: introduction — wonders of science; blessings in medicine, communication, transport, agriculture, daily "
 "life; curses — weapons, pollution, unemployment, moral decline; science is neutral; conclusion.\n\n"
 "We live in an age of science. From the moment we wake to the sound of an alarm on our mobile phones until we switch "
 "off the lights at night, we depend on the inventions of science. The question is whether these inventions have "
 "been a blessing or a curse for mankind.\n"
 "There is no doubt that science has brought countless blessings. In medicine, vaccines have controlled deadly "
 "diseases such as smallpox and polio, and modern surgery and medicines have greatly increased human life expectancy. "
 "In communication, the telephone, television and internet have turned the world into a global village. Cars, trains "
 "and aeroplanes have made travel fast and comfortable. In agriculture, better seeds, fertilisers and machinery have "
 "increased food production. At home, electricity, fans, refrigerators and washing machines have made life easier.\n"
 "Yet science has a dark side as well. The same knowledge that produces electricity has produced nuclear and "
 "chemical weapons capable of destroying whole cities. Factories and vehicles pollute the air, water and soil, and "
 "the burning of fossil fuels is changing the earth's climate. Machines have replaced many workers, and excessive "
 "use of screens has reduced physical activity and family contact.\n"
 "If we look closely, however, we find that science itself is neither good nor bad. It is a tool, like a knife that "
 "can be used by a surgeon to save life or by a murderer to take it. The blessings or curses depend on the purposes "
 "for which human beings use it.\n"
 "Therefore, the need of the hour is to combine scientific progress with moral values. If science is guided by "
 "wisdom, justice and concern for humanity, it will remain a great blessing. If it is driven by greed and hatred, it "
 "can become the greatest curse in human history."),
("The Importance of Education",
 "Outline: education as light; personal benefits; national progress; character building; Islam and knowledge; "
 "state of education in Pakistan; suggestions; conclusion.\n\n"
 "Education is the light that drives away the darkness of ignorance. It enables a person to understand the world, to "
 "think clearly and to live a useful life. No individual and no nation can progress without it.\n"
 "For the individual, education opens the door to better opportunities. An educated person can earn a respectable "
 "living, take care of his family's health and make sensible decisions. Education also develops confidence, "
 "curiosity and the ability to solve problems.\n"
 "For the nation, education is the key to progress. The developed countries of the world owe their strength to their "
 "schools, universities and research centres. Educated citizens produce new ideas, build industries, run "
 "institutions efficiently and take part responsibly in democracy by voting wisely.\n"
 "True education is not only the collection of degrees; it also builds character. It should teach honesty, "
 "discipline, tolerance and respect for others. An educated person who is dishonest is more dangerous than an "
 "ignorant one.\n"
 "Islam places the highest value on knowledge. The first word revealed to the Holy Prophet (PBUH) was 'Iqra' — read — "
 "and he declared seeking knowledge an obligation upon every Muslim.\n"
 "Unfortunately, the state of education in Pakistan is not satisfactory. Millions of children are out of school, "
 "many government schools lack teachers and basic facilities, and the literacy rate, especially among women in rural "
 "areas, is low. Education often depends on rote learning rather than understanding.\n"
 "To improve the situation, the government must increase the education budget, build and properly staff schools, "
 "train teachers, and modernise the curriculum. Technical and vocational education should be promoted, and parents "
 "must be encouraged to send both sons and daughters to school.\n"
 "In short, education is the foundation of a prosperous, peaceful and respected nation, and investing in it is "
 "investing in our future."),
("Social Media: Uses and Abuses",
 "Outline: introduction; uses — communication, information, education, business, social causes; abuses — fake news, "
 "addiction, cyberbullying, privacy, wasted time; responsible use; conclusion.\n\n"
 "Social media platforms have become a central part of modern life. Millions of Pakistanis use them every day to "
 "chat, share pictures, watch videos and follow the news. Like every invention, social media has both uses and "
 "abuses.\n"
 "Its first great use is communication. Families separated by thousands of miles can see and talk to one another "
 "free of cost. Secondly, it is a quick source of information; news and announcements reach people within minutes. "
 "Thirdly, it supports education: students can join online lectures, discussion groups and tutorials. Fourthly, it "
 "helps business, as small traders and home-based workers can reach customers without expensive advertising. "
 "Finally, it gives ordinary people a voice and has been used to raise funds for flood victims and to draw attention "
 "to social problems.\n"
 "Unfortunately, social media is often misused. False news and rumours spread rapidly and can create panic or even "
 "violence. Many young people become addicted, spending hours scrolling, which harms their studies, sleep and health. "
 "Cyberbullying and online harassment cause deep distress, and careless sharing of personal information can lead to "
 "fraud. Constant comparison with the polished lives of others can make users feel anxious and unhappy. Hateful "
 "content can also divide society along religious, ethnic or political lines.\n"
 "The solution lies in responsible use. Users should verify information before sharing it, set limits on their "
 "screen time, protect their privacy and treat others with respect online. Parents and teachers should guide young "
 "people, and the authorities should act against cybercrime while protecting freedom of expression.\n"
 "Social media is a powerful tool. In wise hands it can connect, educate and empower; in careless hands it can "
 "mislead and harm. The choice lies with us."),
("Allama Iqbal: The Poet of the East",
 "Outline: introduction; birth and early education in Sialkot; higher education in Lahore and Europe; poetry and "
 "message — khudi, action, unity; political role and the Allahabad Address; death; conclusion.\n\n"
 "Allama Muhammad Iqbal is one of the greatest poets and thinkers of the Muslim world. He is called the Poet of the "
 "East and is honoured as the national poet of Pakistan.\n"
 "Iqbal was born in Sialkot on 9 November 1877. His father, Sheikh Noor Muhammad, was a pious man whose deep faith "
 "left a lasting mark on his son. Iqbal received his early education in Sialkot, where the learned scholar Maulana "
 "Syed Mir Hassan taught him Arabic and Persian and encouraged his love of poetry.\n"
 "He then studied at Government College, Lahore, where he earned an MA in Philosophy and came under the influence of "
 "Sir Thomas Arnold. Later he went to Europe, studied at Cambridge, received a doctorate from Munich in Germany and "
 "qualified as a barrister in London.\n"
 "Iqbal wrote in both Urdu and Persian. His famous works include Bang-e-Dara, Bal-e-Jibril, Zarb-e-Kalim, "
 "Asrar-e-Khudi and Payam-e-Mashriq. The central idea of his poetry is khudi, or selfhood: he urged Muslims to "
 "recognise their own worth, rely on themselves, work hard and live by the teachings of Islam. He warned them against "
 "laziness, blind imitation and disunity, and he addressed the youth with great hope, comparing them to the eagle "
 "(shaheen).\n"
 "Iqbal also played an important political role. In his presidential address at the annual session of the All-India "
 "Muslim League at Allahabad in 1930, he put forward the idea of a separate Muslim state in the north-west of the "
 "subcontinent. He also encouraged Quaid-e-Azam Muhammad Ali Jinnah to lead the Muslims.\n"
 "Iqbal died in Lahore on 21 April 1938 and is buried beside the Badshahi Mosque. He did not live to see Pakistan, "
 "but his dream came true in 1947. His message of self-respect, faith and action is as important today as it was in "
 "his own time."),
("The Value of Time",
 "Outline: time as a precious gift; it never returns; examples of successful people; how students waste time; how to "
 "use time well; Islam and time; conclusion.\n\n"
 "Time is the most precious gift that Allah has given to human beings. Wealth that is lost may be earned again, and "
 "health that is lost may be regained, but time that has passed never returns. Every moment, once gone, is gone for "
 "ever.\n"
 "All successful people have understood the value of time. Great scientists, leaders and scholars achieved what they "
 "did by using every hour wisely. The Quaid-e-Azam was famous for his punctuality and his habit of working long hours "
 "with complete discipline. Nations, too, rise when their people respect time and fall when they waste it.\n"
 "Students in particular need to value time, because the years of youth decide the course of their whole lives. "
 "Unfortunately, many students waste their hours in idle talk, aimless use of mobile phones and late-night "
 "entertainment, and then try to prepare for examinations at the last moment. The result is stress, poor "
 "performance and regret.\n"
 "Using time well does not mean working all the time. It means planning the day sensibly, giving the right time to "
 "study, rest, exercise, family and worship. A timetable, clear goals and the habit of doing important work first "
 "can make a great difference. We must also avoid procrastination, the habit of putting off today's work until "
 "tomorrow, because tomorrow brings its own tasks.\n"
 "Islam teaches us to value time. The five daily prayers at fixed times train Muslims in punctuality, and the Holy "
 "Prophet (PBUH) advised us to value our youth before old age, health before sickness and free time before becoming "
 "busy.\n"
 "In conclusion, time is life itself. Those who waste time waste their lives, and those who use it wisely build a "
 "bright future for themselves and their nation."),
("Women Empowerment in Pakistan",
 "Outline: meaning; Islamic teachings; role of women in the Pakistan Movement; present situation — education, "
 "health, work, safety; obstacles; steps needed; conclusion.\n\n"
 "Women empowerment means giving women the education, rights, opportunities and confidence to make decisions about "
 "their own lives and to contribute fully to society. Since women make up about half of Pakistan's population, no "
 "real progress is possible without them.\n"
 "Islam gave women rights fourteen centuries ago: the right to life, to education, to own property, to inherit and "
 "to choose a husband. The Holy Prophet (PBUH) treated women with great respect, and Hazrat Khadijah (RA) was a "
 "successful businesswoman.\n"
 "Women played an important role in the creation of Pakistan. Fatima Jinnah stood beside her brother, the "
 "Quaid-e-Azam, and many women took part in the Pakistan Movement. The Quaid said that no nation can rise to the "
 "height of glory unless its women are side by side with its men.\n"
 "Today Pakistani women are working successfully as doctors, teachers, engineers, pilots, entrepreneurs, athletes and "
 "politicians. Yet many problems remain. Female literacy, especially in rural areas, is low. Many girls are married "
 "early and denied education. Women often face harassment, domestic violence and discrimination at work, and many "
 "are unaware of their legal rights.\n"
 "Empowering women requires several steps. Girls' education must be the first priority, with more schools, safe "
 "transport and scholarships. Health care for mothers must be improved. Laws against harassment, forced marriage and "
 "violence must be strictly enforced. Women should be given equal pay, training and opportunities for jobs and "
 "business, including access to loans and technology. Above all, social attitudes must change so that daughters are "
 "valued as much as sons.\n"
 "An empowered woman strengthens her family, her community and her nation. By giving women their due rights and "
 "opportunities, Pakistan can unlock the talents of half its people and move rapidly towards progress."),
("Corruption: Causes and Cures",
 "Outline: meaning and forms; causes — greed, poverty, weak accountability, lack of moral values; effects on economy "
 "and society; cures; conclusion.\n\n"
 "Corruption is the misuse of power or position for personal gain. It takes many forms: bribery, nepotism, embezzlement "
 "of public funds, tax evasion, adulteration and favouritism in appointments. It is like a termite that slowly eats "
 "away the foundations of a society.\n"
 "There are many causes of corruption. The first is greed and the desire to become rich quickly. The second is low "
 "salaries and poverty, which tempt some officials to take bribes. The third is weak accountability: when the corrupt "
 "are rarely punished, others are encouraged to follow them. Complicated procedures and delays in government offices "
 "also push people to pay bribes to get their work done. Above all, the decline of moral and religious values has "
 "made many people treat dishonesty as normal.\n"
 "The effects of corruption are disastrous. Public money meant for schools, hospitals and roads ends up in private "
 "pockets. Foreign and local investors lose confidence, and the economy suffers. Merit is ignored, so incompetent "
 "people occupy important posts while talented young people lose hope. The poor suffer the most, because they cannot "
 "afford to pay bribes for justice or services. Corruption also destroys people's trust in institutions.\n"
 "Corruption can be controlled through a combination of measures. Strong and independent anti-corruption bodies and "
 "courts must punish the guilty without discrimination. Government services should be made simple, transparent and "
 "digital, reducing direct contact between citizens and officials. Appointments must be made on merit, and salaries "
 "should be fair. The media and citizens should expose corruption. Most importantly, families and educational "
 "institutions must build honesty in the young.\n"
 "Islam strongly condemns bribery and cheating. If every citizen decides to be honest in his own sphere, corruption "
 "will lose its roots, and Pakistan will move towards justice and prosperity."),
("Population Growth: A Challenge for Pakistan",
 "Outline: introduction; causes of rapid growth; effects on resources, education, health, jobs, environment and "
 "cities; solutions; conclusion.\n\n"
 "Pakistan is one of the most populous countries in the world, and its population continues to grow rapidly. While a "
 "large population can be a strength if it is educated and productive, uncontrolled growth has become one of the "
 "country's biggest challenges.\n"
 "Several factors are responsible. Many families, especially in rural areas, believe that more children mean more "
 "hands to work and more support in old age. Early marriages, low literacy, particularly among women, and limited "
 "access to health services also contribute. Improvements in medicine have reduced death rates, but birth rates have "
 "not fallen at the same pace.\n"
 "The effects are visible everywhere. Resources such as water, food and energy are under pressure. Schools are "
 "overcrowded, and millions of children remain out of school. Hospitals cannot cope with the number of patients. The "
 "economy cannot create enough jobs for the young people entering the labour market each year, leading to "
 "unemployment and frustration. Cities such as Karachi and Lahore are expanding without planning, producing slums, "
 "traffic jams, pollution and shortages of housing and clean water. Forests and farmland are being cleared for "
 "housing.\n"
 "The problem must be tackled wisely. Education, especially of girls, is the most effective long-term solution, as "
 "educated parents tend to plan their families better. Health services for mothers and children must be improved and "
 "made available in villages. Awareness campaigns, with the help of scholars, doctors and the media, can encourage "
 "smaller, healthier families. At the same time, the government must invest in technical skills so that the "
 "population becomes a productive workforce rather than a burden.\n"
 "Population growth is not only a matter of numbers; it is about the quality of life of every citizen. With planning "
 "and education, Pakistan can turn this challenge into an opportunity."),
("The Importance of Sports and Games",
 "Outline: introduction; physical benefits; mental and emotional benefits; moral lessons — discipline, teamwork, fair "
 "play; national benefits; situation in Pakistan; suggestions; conclusion.\n\n"
 "Sports and games are not merely a means of entertainment; they are an essential part of a healthy and balanced "
 "life. A sound mind lives in a sound body, and sports help to build both.\n"
 "The first benefit of sports is physical fitness. Regular games strengthen the heart, lungs and muscles, improve "
 "stamina and help prevent diseases such as obesity, diabetes and high blood pressure. In an age when young people "
 "spend long hours in front of screens, physical activity is more important than ever.\n"
 "Sports also benefit the mind. Exercise reduces stress and anxiety and improves concentration, so students who play "
 "games often study better. Winning brings confidence, and losing teaches us to accept defeat gracefully and try "
 "again.\n"
 "Games teach valuable moral lessons. A player learns discipline, punctuality and obedience to rules. Team games such "
 "as cricket, hockey and football teach cooperation, leadership and putting the team's interest above one's own. The "
 "spirit of fair play teaches honesty and respect for opponents.\n"
 "Sports also bring honour to the nation. Pakistan's victories in cricket, hockey and squash have brought joy to the "
 "whole country and made its name known around the world. Sporting events bring people of all provinces and classes "
 "together.\n"
 "Unfortunately, sports facilities in Pakistan are limited. Many schools have no playgrounds, and talented young "
 "players in small towns lack coaching and equipment. Parents sometimes consider games a waste of time.\n"
 "The government should build playgrounds and sports complexes, especially in schools and colleges, organise regular "
 "competitions and support talented athletes. Parents and teachers should encourage children to play.\n"
 "In conclusion, sports build healthy bodies, sharp minds and strong characters. A nation that plays well also works "
 "well."),
("Unemployment Among Educated Youth",
 "Outline: introduction; causes — population growth, mismatch between education and jobs, lack of industry, "
 "preference for government jobs, nepotism; effects — frustration, brain drain, crime; solutions; conclusion.\n\n"
 "Every year hundreds of thousands of young men and women graduate from colleges and universities in Pakistan with "
 "hopes of a good career. Unfortunately, many of them fail to find suitable work. Unemployment among educated youth "
 "has become a serious social and economic problem.\n"
 "One major cause is the rapid growth of population, which means that the number of job seekers is rising faster "
 "than the number of jobs. Another is the mismatch between education and the needs of the job market: many degrees "
 "are theoretical, while employers want practical and technical skills. Slow industrial growth, the energy crisis "
 "and an uncertain economic climate have limited new investment. Many graduates also prefer government jobs and "
 "look down upon technical or private-sector work. Finally, nepotism and favouritism sometimes deny jobs to deserving "
 "candidates.\n"
 "The effects are serious. Unemployed young people feel frustrated and hopeless, and their families suffer "
 "financially. Some turn to crime or drugs, while many talented graduates leave the country in search of "
 "opportunities, causing a brain drain. The nation loses the energy and skills of its most productive generation.\n"
 "To solve this problem, education must be linked with the needs of the economy. Technical and vocational training "
 "should be expanded, and universities should teach practical skills, including information technology. The "
 "government should encourage industry, agriculture-based businesses and foreign investment. Young people should be "
 "given easy loans and training to start their own businesses, and freelancing and online work should be promoted. "
 "Jobs must be given strictly on merit.\n"
 "Young people, too, must change their attitude. They should be willing to learn new skills, accept private and "
 "technical work, and think of creating jobs rather than only seeking them. With combined efforts, the energy of our "
 "educated youth can become the engine of national progress."),
]

# translation into Urdu (Q5): (passage, urdu) — original passages with a model Urdu translation
TRANSLATE = [
("Cleanliness is the first step towards good health. Most common diseases, such as diarrhoea, typhoid and malaria, "
 "spread because of dirty water, uncovered food and heaps of garbage. If we keep our bodies, homes and streets clean, "
 "we can protect ourselves and our families from many illnesses. We should wash our hands before eating, drink clean "
 "water and cover our food. We must also throw rubbish into dustbins instead of on the roads. A clean environment is "
 "not the duty of the government alone; it is the responsibility of every citizen.",
 "صفائی اچھی صحت کی طرف پہلا قدم ہے۔ زیادہ تر عام بیماریاں، جیسے اسہال، ٹائیفائیڈ اور ملیریا، گندے پانی، کھلے کھانے اور "
 "کوڑے کے ڈھیروں کی وجہ سے پھیلتی ہیں۔ اگر ہم اپنے جسم، گھر اور گلیاں صاف رکھیں تو اپنے آپ کو اور اپنے گھر والوں کو بہت سی "
 "بیماریوں سے بچا سکتے ہیں۔ ہمیں کھانے سے پہلے ہاتھ دھونے چاہئیں، صاف پانی پینا چاہیے اور کھانا ڈھانپ کر رکھنا چاہیے۔ ہمیں "
 "کوڑا سڑکوں پر پھینکنے کے بجائے کوڑے دان میں ڈالنا چاہیے۔ صاف ستھرا ماحول صرف حکومت کی ذمہ داری نہیں بلکہ ہر شہری کا فرض ہے۔"),
("The Quaid-e-Azam was a man of strong will and great honesty. He never told a lie and never broke a promise. Even "
 "his opponents admitted that he could not be bought or frightened. He worked day and night for the Muslims of the "
 "subcontinent, although his health was very poor. He believed in unity, faith and discipline, and he wanted Pakistan "
 "to be a country where every citizen, whatever his religion, would enjoy equal rights. We can pay tribute to him only "
 "by following his principles in our daily lives.",
 "قائدِ اعظم مضبوط ارادے اور بے مثال دیانت داری کے مالک تھے۔ انہوں نے کبھی جھوٹ نہیں بولا اور کبھی وعدہ نہیں توڑا۔ ان کے "
 "مخالفین بھی تسلیم کرتے تھے کہ انہیں نہ خریدا جا سکتا تھا اور نہ ڈرایا جا سکتا تھا۔ اپنی صحت بہت خراب ہونے کے باوجود انہوں نے "
 "برصغیر کے مسلمانوں کے لیے دن رات کام کیا۔ وہ اتحاد، ایمان اور تنظیم پر یقین رکھتے تھے اور چاہتے تھے کہ پاکستان ایسا ملک ہو "
 "جہاں ہر شہری کو، خواہ اس کا مذہب کچھ بھی ہو، برابر کے حقوق حاصل ہوں۔ ہم انہیں صرف اسی طرح خراجِ عقیدت پیش کر سکتے ہیں کہ "
 "اپنی روزمرہ زندگی میں ان کے اصولوں پر عمل کریں۔"),
("Water is a gift of nature without which life is impossible. Pakistan is fast becoming a water-scarce country. Our "
 "population is increasing, but our rivers and underground water are not. A great deal of water is wasted through "
 "leaking pipes, careless use at home and old methods of irrigation. We must learn to save every drop. Taps should be "
 "closed when not in use, leaks should be repaired at once, and rainwater should be stored. If we do not change our "
 "habits today, our children will face a serious shortage tomorrow.",
 "پانی قدرت کا ایسا عطیہ ہے جس کے بغیر زندگی ناممکن ہے۔ پاکستان تیزی سے پانی کی کمی والا ملک بنتا جا رہا ہے۔ ہماری آبادی بڑھ "
 "رہی ہے لیکن ہمارے دریا اور زیرِ زمین پانی نہیں بڑھ رہے۔ رستے ہوئے پائپوں، گھروں میں لاپروائی سے استعمال اور آب پاشی کے پرانے "
 "طریقوں کی وجہ سے بہت سا پانی ضائع ہو جاتا ہے۔ ہمیں ایک ایک قطرہ بچانا سیکھنا ہوگا۔ استعمال نہ ہونے پر نل بند رکھنے چاہئیں، "
 "رساؤ فوراً ٹھیک کروانا چاہیے اور بارش کا پانی جمع کرنا چاہیے۔ اگر ہم نے آج اپنی عادتیں نہ بدلیں تو کل ہمارے بچوں کو پانی کی "
 "شدید قلت کا سامنا کرنا پڑے گا۔"),
("A true friend is a great blessing. He stands by us in times of trouble and shares our joys and sorrows. He tells us "
 "the truth even when it is bitter, and he corrects our mistakes without making fun of us. Flatterers praise us when "
 "we are rich and successful, but they disappear as soon as bad times arrive. That is why it is said that a friend in "
 "need is a friend indeed. We should choose our friends carefully, because the company we keep shapes our character "
 "and our future.",
 "سچا دوست ایک بڑی نعمت ہے۔ وہ مشکل وقت میں ہمارا ساتھ دیتا ہے اور ہماری خوشیوں اور غموں میں شریک ہوتا ہے۔ وہ ہمیں سچ بتاتا ہے "
 "چاہے وہ کڑوا ہی کیوں نہ ہو، اور ہمارا مذاق اڑائے بغیر ہماری غلطیوں کی اصلاح کرتا ہے۔ خوشامدی لوگ ہماری دولت اور کامیابی کے وقت "
 "تو ہماری تعریف کرتے ہیں مگر برا وقت آتے ہی غائب ہو جاتے ہیں۔ اسی لیے کہا جاتا ہے کہ دوست وہی جو مصیبت میں کام آئے۔ ہمیں اپنے "
 "دوست احتیاط سے چننے چاہئیں کیونکہ ہماری صحبت ہی ہمارے کردار اور مستقبل کو بناتی ہے۔"),
("Karachi is the largest city of Pakistan and its main seaport. People from every part of the country live here, "
 "which is why it is often called a mini-Pakistan. The city is the centre of trade, industry and banking, and it "
 "provides jobs to millions of people. However, Karachi also faces many problems, such as traffic jams, shortage of "
 "water, heaps of garbage and load-shedding. If the government and the citizens work together, this city of lights "
 "can once again become one of the cleanest and most beautiful cities of the region.",
 "کراچی پاکستان کا سب سے بڑا شہر اور اس کی سب سے بڑی بندرگاہ ہے۔ یہاں ملک کے ہر حصے سے تعلق رکھنے والے لوگ آباد ہیں، اسی لیے "
 "اسے اکثر منی پاکستان کہا جاتا ہے۔ یہ شہر تجارت، صنعت اور بینکاری کا مرکز ہے اور لاکھوں لوگوں کو روزگار فراہم کرتا ہے۔ تاہم "
 "کراچی کو بہت سے مسائل کا بھی سامنا ہے، جیسے ٹریفک جام، پانی کی کمی، کوڑے کے ڈھیر اور لوڈشیڈنگ۔ اگر حکومت اور شہری مل کر کام "
 "کریں تو روشنیوں کا یہ شہر ایک بار پھر خطے کے صاف ترین اور خوب صورت ترین شہروں میں شامل ہو سکتا ہے۔"),
("Books are our best companions. They never quarrel with us and are always ready to help us. When we are sad, they "
 "comfort us; when we are lonely, they keep us company; and when we are confused, they guide us. Through books we can "
 "meet the great thinkers, poets and scientists of every age. A good library is therefore a treasure for any school "
 "or town. Students should make a habit of reading at least one good book every month besides their textbooks.",
 "کتابیں ہماری بہترین ساتھی ہیں۔ یہ کبھی ہم سے جھگڑا نہیں کرتیں اور ہر وقت ہماری مدد کے لیے تیار رہتی ہیں۔ جب ہم اداس ہوتے ہیں "
 "تو یہ ہمیں تسلی دیتی ہیں، جب ہم اکیلے ہوتے ہیں تو ہمارا ساتھ دیتی ہیں اور جب ہم الجھن میں ہوتے ہیں تو ہماری رہنمائی کرتی ہیں۔ "
 "کتابوں کے ذریعے ہم ہر دور کے عظیم مفکرین، شاعروں اور سائنس دانوں سے مل سکتے ہیں۔ اس لیے ایک اچھا کتب خانہ کسی بھی اسکول یا "
 "شہر کے لیے خزانہ ہوتا ہے۔ طلبہ کو چاہیے کہ نصابی کتابوں کے علاوہ ہر مہینے کم از کم ایک اچھی کتاب پڑھنے کی عادت ڈالیں۔"),
("Trees are very useful for human beings. They give us fruit, wood and shade, and they make the air clean by taking "
 "in carbon dioxide and giving out oxygen. Their roots hold the soil and protect it from floods. Birds build their "
 "nests in their branches. Sadly, trees are being cut down rapidly in our country to make room for houses and roads. "
 "Every year, during the plantation season, each of us should plant at least one tree and look after it until it "
 "grows strong.",
 "درخت انسانوں کے لیے بہت مفید ہیں۔ یہ ہمیں پھل، لکڑی اور سایہ دیتے ہیں اور کاربن ڈائی آکسائیڈ جذب کر کے اور آکسیجن خارج کر کے "
 "ہوا کو صاف کرتے ہیں۔ ان کی جڑیں مٹی کو جکڑے رکھتی ہیں اور اسے سیلاب سے بچاتی ہیں۔ پرندے ان کی شاخوں میں گھونسلے بناتے ہیں۔ "
 "افسوس کی بات ہے کہ ہمارے ملک میں مکانات اور سڑکوں کے لیے جگہ بنانے کی خاطر درخت تیزی سے کاٹے جا رہے ہیں۔ ہر سال شجرکاری کے "
 "موسم میں ہم میں سے ہر ایک کو کم از کم ایک درخت لگانا چاہیے اور اس وقت تک اس کی دیکھ بھال کرنی چاہیے جب تک وہ مضبوط نہ ہو جائے۔"),
("Respect for parents is one of the most important teachings of Islam. Our parents bring us up with great love and "
 "sacrifice. They work hard so that we may have food, clothes and a good education. When they grow old, they need our "
 "care, patience and kindness. We should never speak to them rudely or hurt their feelings. We should obey them, serve "
 "them and pray for them. A person who pleases his parents wins the pleasure of Allah, and his life is full of "
 "blessings.",
 "والدین کا احترام اسلام کی اہم ترین تعلیمات میں سے ہے۔ ہمارے والدین بڑی محبت اور قربانی سے ہماری پرورش کرتے ہیں۔ وہ سخت محنت "
 "کرتے ہیں تاکہ ہمیں کھانا، کپڑا اور اچھی تعلیم مل سکے۔ جب وہ بوڑھے ہو جاتے ہیں تو انہیں ہماری دیکھ بھال، صبر اور مہربانی کی "
 "ضرورت ہوتی ہے۔ ہمیں کبھی ان سے بدتمیزی سے بات نہیں کرنی چاہیے اور نہ ان کا دل دکھانا چاہیے۔ ہمیں ان کی اطاعت کرنی چاہیے، ان کی "
 "خدمت کرنی چاہیے اور ان کے لیے دعا کرنی چاہیے۔ جو شخص اپنے والدین کو خوش رکھتا ہے وہ اللہ کی رضا حاصل کر لیتا ہے اور اس کی زندگی "
 "برکتوں سے بھر جاتی ہے۔"),
("The computer has changed every field of modern life. In offices it keeps records and does calculations in seconds. "
 "In hospitals it helps doctors to diagnose diseases, and in banks it handles millions of transactions every day. "
 "Students use it to search for information, prepare assignments and attend online classes. However, the computer is "
 "only a machine; it cannot think for itself. It is useful only when people use it wisely. Spending too many hours in "
 "front of a screen can harm our eyes, our health and our studies.",
 "کمپیوٹر نے جدید زندگی کے ہر شعبے کو بدل دیا ہے۔ دفاتر میں یہ ریکارڈ محفوظ رکھتا ہے اور سیکنڈوں میں حساب کتاب کر دیتا ہے۔ "
 "اسپتالوں میں یہ ڈاکٹروں کو بیماریوں کی تشخیص میں مدد دیتا ہے اور بینکوں میں روزانہ لاکھوں لین دین سنبھالتا ہے۔ طلبہ اسے معلومات "
 "تلاش کرنے، اسائنمنٹ تیار کرنے اور آن لائن کلاسیں لینے کے لیے استعمال کرتے ہیں۔ تاہم کمپیوٹر محض ایک مشین ہے؛ یہ خود سوچ نہیں "
 "سکتا۔ یہ اسی وقت مفید ہے جب لوگ اسے سمجھ داری سے استعمال کریں۔ اسکرین کے سامنے بہت زیادہ گھنٹے گزارنا ہماری آنکھوں، صحت اور "
 "پڑھائی کو نقصان پہنچا سکتا ہے۔"),
("Hard work is the key to success. There is no short cut to achievement in life. A farmer who works hard in his "
 "fields gets a rich harvest, and a student who studies regularly passes his examination with good marks. Lazy people "
 "always depend on luck and blame others for their failures. History tells us that great men were not born great; "
 "they became great through constant effort. If we wish to see our country prosperous, every one of us must do his "
 "work honestly and with full devotion.",
 "محنت کامیابی کی کنجی ہے۔ زندگی میں کامیابی کا کوئی مختصر راستہ نہیں۔ جو کسان اپنے کھیتوں میں محنت کرتا ہے اسے بھرپور فصل ملتی "
 "ہے اور جو طالب علم باقاعدگی سے پڑھتا ہے وہ اچھے نمبروں سے امتحان پاس کرتا ہے۔ سست لوگ ہمیشہ قسمت پر بھروسا کرتے ہیں اور اپنی "
 "ناکامیوں کا الزام دوسروں کو دیتے ہیں۔ تاریخ ہمیں بتاتی ہے کہ عظیم لوگ پیدائشی طور پر عظیم نہیں تھے بلکہ وہ مسلسل کوشش سے عظیم "
 "بنے۔ اگر ہم اپنے ملک کو خوشحال دیکھنا چاہتے ہیں تو ہم میں سے ہر ایک کو اپنا کام ایمان داری اور پوری لگن سے کرنا ہوگا۔"),
]
