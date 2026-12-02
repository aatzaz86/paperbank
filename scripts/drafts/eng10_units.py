# Class 10 English (PECTAA new book 2026-27, ALP 2026-27): tasks from the textbook units.
# Units 4, 7 and 10 are removed for 2027 and have no questions here. Page = printed page number (= PDF page - 4).
# The book PDF is image-only; the text was read by OCR (tesseract) and checked by hand.
# Units: 1 Hazrat Muhammad's (PBUH) Social Reforms for the Rights of Women, Orphans and Slaves; 2 My Beloved Pakistan (poem);
# 3 Digital Globalisation Transforming the English Language; 5 The Happy Prince (Oscar Wilde); 6 Drug Abuse;
# 8 Pollution-Free Pakistan with Greenery All Around; 9 The Road Not Taken (poem, Robert Frost).

def M(kind, ch, page, q, o, a, why=""):
    return dict(kind=kind, ch=ch, sec=str(ch), page=page, q=q, o=o, a=a, why=why)

def S(kind, ch, page, q, ans, **kw):
    d = dict(kind=kind, ch=ch, sec=str(ch), page=page, q=q, ans=ans); d.update(kw); return d

# ---- spellings: (unit, page, correct, three wrong spellings)
SP = [
 (1, 2, "patriarchal", "patriarcal", "patrirchal", "patriarkal"), (1, 6, "emancipation", "emansipation", "emancipasion", "emencipation"),
 (1, 6, "accountable", "acountable", "accountible", "accauntable"), (1, 6, "inseparable", "inseperable", "inseparible", "insepparable"),
 (1, 6, "prominent", "prominant", "promenent", "promminent"), (1, 6, "oppressed", "opressed", "oppresed", "oppresd"),
 (1, 6, "widespread", "wideaspread", "widspread", "widesprade"), (1, 6, "emphasized", "emphesized", "emphasised", "emfasized"),
 (2, 17, "beacon", "beecon", "becon", "baecon"), (2, 17, "blooming", "bloming", "bluming", "bloomming"),
 (2, 17, "glowing", "gloing", "glowwing", "gloweing"), (2, 18, "strive", "strieve", "stirve", "streive"),
 (3, 29, "fascinating", "facsinating", "fassinating", "fascineting"), (3, 29, "abbreviations", "abreviations", "abbreveations", "abbrevations"),
 (3, 29, "controversial", "contraversial", "controversal", "controvercial"), (3, 30, "hieroglyphs", "heiroglyphs", "hieroglifs", "hieroglyps"),
 (3, 30, "profound", "profaund", "proffound", "profownd"), (3, 30, "inclusive", "inclusiv", "inclosive", "incclusive"),
 (3, 29, "flexibility", "flexability", "flexibilty", "flexibillity"), (3, 30, "traditional", "tradisional", "traditonal", "tradditional"),
 (5, 55, "agility", "agillity", "agilety", "aggility"), (5, 55, "drenched", "drensched", "drencht", "dreanched"),
 (5, 55, "furnace", "furnice", "fernace", "furnase"), (5, 56, "Ornithology", "Ornitology", "Ornithalogy", "Ornithollogy"),
 (5, 56, "slumber", "slumbar", "slummber", "slumbre"), (5, 55, "determined", "determind", "detirmined", "determened"),
 (6, 66, "addicted", "adicted", "addictted", "addected"), (6, 66, "awareness", "awarness", "awereness", "awarenes"),
 (6, 67, "rehabilitation", "rehabilatation", "rehabilitasion", "rehabbilitation"), (6, 67, "violence", "voilence", "violance", "vialence"),
 (6, 66, "confusion", "confution", "confussion", "confusoin"), (6, 66, "deserves", "deservs", "dezerves", "deserfs"),
 (8, 84, "biodiversity", "biodeversity", "biodivercity", "bioddiversity"), (8, 84, "deforestation", "deforrestation", "deforestasion", "diforestation"),
 (8, 84, "garbage", "garbege", "garbige", "garbagge"), (8, 84, "necessity", "necesity", "neccessity", "necessety"),
 (8, 84, "sustainable", "sustanable", "sustainible", "susstainable"), (8, 84, "urbanization", "urbanisasion", "urbenization", "urbanizetion"),
 (8, 84, "renewable", "renewible", "renuable", "reneweble"), (8, 84, "immediate", "imediate", "immidiate", "immediat"),
 (9, 92, "diverged", "deverged", "diverjed", "divirged"), (9, 93, "trodden", "troden", "trodenn", "troddan"),
 (9, 93, "undergrowth", "undergroth", "undergrouth", "undregrowth"), (9, 93, "doubted", "douted", "doubtted", "dowted"),
]
SPELLING = []
for i, (u, p, ok, *bad) in enumerate(SP):
    opts = [b.strip() for b in bad]; k = i % 4; opts.insert(k, ok)
    SPELLING.append(M("spelling", u, p, "", opts, k, f"Correct spelling: {ok}."))

# ---- meanings: (unit, page, question with **word**, right meaning, three wrong ones)
MN = [
 (1, 2, "Before the **advent** of Islam, Arabian society was marked by a strong tribal structure.", "arrival or beginning", "departure or leaving", "celebration or festival", "adventure or journey"),
 (1, 2, "He uplifted the most marginalized and **oppressed** groups of his time.", "treated cruelly or unfairly", "very rich", "well educated", "highly respected"),
 (1, 3, "Islam introduced measures that promoted **emancipation**.", "freedom from slavery", "punishment", "taxation", "trade"),
 (1, 4, "Guardians were held **accountable** for their treatment of orphans.", "responsible", "rewarded", "ignored", "excused"),
 (1, 5, "Hazrat Bilal (R.A.) became a **prominent** sahabi.", "well-known", "hidden", "ordinary", "weak"),
 (1, 4, "His reforms **elevated** the status of orphans within the community.", "raised", "lowered", "ignored", "ended"),
 (1, 3, "Women were given the right to **inherit** property.", "receive after someone's death", "sell", "rent", "donate"),
 (1, 5, "His reforms remain **relevant** even today.", "closely connected", "useless", "forgotten", "old-fashioned"),
 (1, 2, "Slavery was **widespread** in Arabia.", "found over a large area", "very rare", "secret", "illegal"),
 (2, 17, "Your flag shines like a **beacon** in the night.", "a guiding light", "a flower", "a cloud", "a wall"),
 (2, 17, "Your spirit **soars** beyond the sky.", "rises high", "falls down", "sleeps", "hides"),
 (2, 17, "For all who serve and **strive** with grace.", "make great efforts", "give up", "complain", "relax"),
 (2, 17, "Each grain of soil, each **blooming** tree.", "producing flowers", "dying", "cutting", "bending"),
 (2, 17, "From deserts **glowing** in the South.", "shining", "freezing", "flooding", "shaking"),
 (3, 28, "Emoji use has **added** a visual element to language.", "included", "removed", "ignored", "replaced"),
 (3, 27, "English **evolves** in fascinating and sometimes controversial ways.", "develops gradually", "disappears", "stops", "breaks"),
 (3, 28, "Users often **omit** articles and punctuation.", "leave out", "add", "underline", "repeat"),
 (3, 29, "Digital globalisation has had a **profound** impact on English.", "very great", "very small", "temporary", "false"),
 (3, 28, "Online speech has created **hybrid** dialects like Taglish.", "combining two different elements", "very old", "pure", "secret"),
 (3, 27, "English has become the **dominant** medium of digital communication.", "most powerful", "weakest", "rarest", "newest"),
 (3, 27, "The world has **witnessed** a rapid expansion of digital technologies.", "seen", "stopped", "forgotten", "refused"),
 (5, 49, "He was **gilded** all over with thin leaves of fine gold.", "covered with a thin layer of gold", "painted black", "made of wood", "wrapped in cloth"),
 (5, 49, "So, he **alighted** just between the feet of the Happy Prince.", "landed", "flew away", "cried", "slept"),
 (5, 50, "\"You have quite **drenched** me.\"", "completely wet", "dried", "frightened", "warmed"),
 (5, 51, "He sank into a delicious **slumber**.", "deep sleep", "meal", "dream", "song"),
 (5, 50, "She has **coarse**, red hands, all pricked by the needle.", "rough", "soft", "small", "clean"),
 (5, 49, "Asked a **sensible** mother of her little boy.", "practical and reasonable", "foolish", "angry", "careless"),
 (5, 55, "Then they melted the statue in a **furnace**.", "an enclosed structure for melting things", "a river", "a garden", "a church"),
 (5, 51, "I come of a family famous for its **agility**.", "ability to move quickly", "laziness", "beauty", "wealth"),
 (6, 64, "People who become **addicted** to these substances may find it hard to stop.", "unable to stop using something harmful", "cured", "careless", "rich"),
 (6, 65, "There are also **rehabilitation** centres.", "recovery from addiction", "punishment", "entertainment", "trade"),
 (6, 64, "Drug abuse can **destroy** health and future.", "completely damage", "improve", "protect", "check"),
 (6, 64, "Drugs can cause mood swings and **confusion**.", "not understanding what is happening", "happiness", "strength", "calmness"),
 (6, 66, "Everyone **deserves** a chance to live a healthy life.", "is worthy of", "refuses", "loses", "fears"),
 (6, 64, "They may turn to drugs to **escape** from their problems.", "get away", "face", "solve", "create"),
 (6, 64, "Drug abuse also leads to crimes, accidents and **violence**.", "physical force to hurt someone", "kindness", "peace", "progress"),
 (8, 81, "Let's try to **explore** the causes of pollution.", "investigate", "ignore", "destroy", "create"),
 (8, 81, "A pollution-free Pakistan is a **necessity** for survival.", "something very important to have", "luxury", "dream", "problem"),
 (8, 82, "Trees support **biodiversity**.", "variety of living things in a place", "industry", "rainfall", "pollution"),
 (8, 82, "Promoting **renewable** energy sources can reduce damage.", "can be used again and again", "very costly", "harmful", "rare"),
 (8, 81, "**Immediate** action is required.", "without any delay", "late", "slow", "unnecessary"),
 (8, 83, "These examples **prove** that change is possible.", "show to be true", "deny", "hide", "doubt"),
 (8, 81, "Pakistan's rapid **urbanization** has contributed to pollution.", "growth of cities", "growth of forests", "growth of villages", "farming"),
 (8, 83, "Let us build a **sustainable** environment.", "lasting without harming the environment", "temporary", "polluted", "crowded"),
 (9, 92, "Two roads **diverged** in a yellow wood.", "split or branched off", "joined", "ended", "disappeared"),
 (9, 92, "In leaves no step had **trodden** black.", "walked on", "burnt", "painted", "covered"),
 (9, 92, "To where it bent in the **undergrowth**.", "bushes under larger trees", "mountain", "river", "village"),
 (9, 92, "I shall be telling this with a **sigh**.", "a deep breath expressing emotion", "a smile", "a song", "a shout"),
 (9, 92, "Because it was grassy and wanted **wear**.", "use by walking", "clothing", "repair", "water"),
 (9, 92, "Somewhere **ages** and ages hence.", "a very long time", "a short while", "a place", "a crowd"),
 (5, 52, "Synonym of **suffer**:", "endure", "enjoy", "celebrate", "ignore"),
 (8, 83, "Antonym of **prove**:", "refute", "verify", "conceal", "apply"),
]
MEANING = []
for i, (u, p, q, ok, *bad) in enumerate(MN):
    opts = list(bad); k = (i * 3 + 1) % 4; opts.insert(k, ok)
    MEANING.append(M("meaning", u, p, q, opts, k, ok))

# ---- textbook grammar points (Q1 (d) may also come from the textbook)
GRAMMAR_U = [
 M("grammar", 1, 8, "\"He is as brave as a lion.\" This is a/an:", ["simile", "metaphor", "personification", "hyperbole"], 0),
 M("grammar", 1, 8, "\"Time is a thief that steals our moments.\" This is a/an:", ["simile", "metaphor", "oxymoron", "alliteration"], 1),
 M("grammar", 1, 8, "\"The wind whispered through the trees.\" This is:", ["personification", "simile", "hyperbole", "onomatopoeia"], 0),
 M("grammar", 1, 8, "\"I've told you a million times!\" This is a/an:", ["hyperbole", "metaphor", "simile", "idiom"], 0),
 M("grammar", 1, 8, "\"Deafening silence filled the room.\" This is a/an:", ["oxymoron", "simile", "alliteration", "personification"], 0),
 M("grammar", 1, 8, "\"The piece of meat sizzled on the pan.\" \"Sizzled\" is an example of:", ["onomatopoeia", "metaphor", "oxymoron", "hyperbole"], 0),
 M("grammar", 1, 11, "\"Break the ice\" means:", ["to start a conversation in a relaxed way", "to break something", "to feel cold", "to stop talking"], 0),
 M("grammar", 1, 11, "\"Actions speak louder than words\" is a/an:", ["proverb", "simile", "metaphor", "oxymoron"], 0),
 M("grammar", 2, 22, "The noun form of \"decide\" is:", ["decision", "decisive", "decisively", "decided"], 0),
 M("grammar", 2, 22, "The adjective form of \"beauty\" is:", ["beautiful", "beautify", "beautifully", "beauties"], 0),
 M("grammar", 2, 22, "The verb form of \"strength\" is:", ["strengthen", "strong", "strongly", "strengthful"], 0),
 M("grammar", 3, 33, "\"The girl **with the red scarf** is my cousin.\" The underlined part is a/an:", ["adjectival prepositional phrase", "adverb phrase", "noun phrase", "verb phrase"], 0),
 M("grammar", 3, 33, "\"English is often used as a global **lingua franca**.\" The underlined words are a:", ["noun", "adverb", "gerund", "adjective"], 0),
 M("grammar", 3, 33, "\"She sang **with great joy**.\" The underlined part is a/an:", ["adverbial phrase", "adjectival phrase", "noun phrase", "clause"], 0),
 M("grammar", 3, 34, "The word \"home\" has a warm ------ meaning beyond its dictionary meaning.", ["connotative", "denotative", "literal", "technical"], 0),
 M("grammar", 5, 58, "\"He stood **in front of** the statue.\" The underlined words are a:", ["compound preposition", "conjunction", "adverb", "verb"], 0),
 M("grammar", 5, 58, "Which of these is a compound preposition?", ["according to", "under", "in", "at"], 0),
 M("grammar", 5, 58, "The Swallow stayed ------ the cold weather.", ["in spite of", "because", "although", "unless"], 0),
 M("grammar", 5, 59, "\"What is the use of a statue if it cannot keep the rain off?\" This is a/an:", ["rhetorical question", "exclamation", "command", "simple statement"], 0),
 M("grammar", 6, 68, "\"This **damages** their education.\" The underlined word is a/an:", ["verb", "modal verb", "adjective", "adverb"], 0),
 M("grammar", 6, 68, "He was tired, ------ he kept working.", ["but", "and", "so", "because"], 0),
 M("grammar", 6, 68, "\"However\", \"moreover\" and \"therefore\" are:", ["transitional devices", "prepositions", "articles", "pronouns"], 0),
 M("grammar", 6, 68, "She stayed at home ------ she was ill.", ["because", "but", "or", "although"], 0),
 M("grammar", 8, 81, "\"It must go hand in hand with **environmental** protection.\" The underlined word is a/an:", ["adjective", "noun", "verb", "adverb"], 0),
 M("grammar", 8, 87, "\"Trees absorb carbon dioxide.\" The tense is:", ["simple present", "present continuous", "simple past", "present perfect"], 0),
 M("grammar", 8, 87, "\"Youth groups have organized clean-up drives.\" The tense is:", ["present perfect", "simple past", "past perfect", "simple present"], 0),
 M("grammar", 8, 86, "Which sentence is correctly punctuated?", ["Islamabad, the capital, is green.", "Islamabad the capital, is green.", "islamabad, the capital is green", "Islamabad the capital is, green."], 0),
 M("grammar", 9, 97, "\"He speaks the **truth**.\" Here \"truth\" is a/an:", ["noun", "adjective", "verb", "pronoun"], 0),
 M("grammar", 9, 97, "\"I took the one less traveled by.\" The sentence pattern is:", ["S + V + O", "S + V", "S + V + C", "S + V + IO + DO"], 0),
 M("grammar", 9, 98, "\"Because it was grassy, I chose it.\" This is a ------ sentence.", ["complex", "simple", "compound", "imperative"], 0),
]

# ---- short questions (Q2): units 1, 2, 3, 5 and 6, 8, 9
QA = [S("qa", u, p, q, a) for u, p, q, a in [
 (1, 6, "What was the social condition of women, orphans, and slaves in pre-Islamic Arabia?", "Women were deprived of basic rights and newborn girls were sometimes buried alive; orphans were exploited and left without care; slaves were treated as subhuman with no rights."),
 (1, 6, "What are the three specific rights that Hazrat Muhammad (PBUH) introduced for women?", "The right to own and inherit property, consent to marriage, fair treatment in divorce with maintenance, and the right to education."),
 (1, 7, "What role did the Qur'an play in guiding the Rasoolullah's (PBUH) social reforms? Give two examples.", "His reforms were based on the Qur'an: it gave women a share in inheritance (An-Nisa 4:7) and warned that consuming orphans' property is like eating fire (4:10)."),
 (1, 7, "How did Hazrat Muhammad (PBUH) promote the emancipation of slaves?", "He made freeing slaves a virtuous act and an expiation for sins, freed many of his own slaves and allowed slaves to buy their freedom (mukataba)."),
 (1, 7, "What steps did the Rasoolullah (PBUH) take to ensure the humane treatment of slaves?", "He told Muslims to treat slaves like brothers, feed and clothe them as themselves, forbade their mistreatment and gave them legal protection."),
 (1, 7, "What values in the Rasoolullah's (PBUH) reforms are still relevant today?", "Justice, equality, mercy, human dignity, care for the weak and brotherhood are still relevant to modern societies."),
 (1, 4, "How did Islam protect the property of orphans?", "Guardians were held accountable and grabbing an orphan's property was declared a major sin; the property is handed over when the orphan becomes mature."),
 (1, 5, "Who was Hazrat Bilal (R.A.)?", "Hazrat Bilal ibn Rabah (R.A.) was a former slave who became the Rasoolullah's muazzin and a prominent sahabi; his life shows Islam's equality."),
 (1, 4, "What did the Rasoolullah (PBUH) say about the one who looks after an orphan?", "He said that he and the one who looks after an orphan will be together in Paradise like two fingers held together."),
 (2, 18, "What is the overall message of the poem \"My Beloved Pakistan\"?", "The poem expresses deep love for Pakistan and urges the young to work, learn and stand united with peace and love for its bright future."),
 (2, 18, "How does the poet show love for Pakistan?", "The poet praises its green land, blue rivers, high mountains and flag, calls it our pride and sacred place and promises to serve it forever."),
 (2, 18, "Which natural features of Pakistan have been mentioned in the poem?", "Green land, wide skies, blue rivers, high mountains, snowy peaks of the North, glowing deserts of the South, soil and blooming trees."),
 (2, 18, "What symbols in the poem represent unity and patriotism?", "The green flag with a white star, held high in every heart, and the people who stand as one."),
 (2, 18, "How can students express patriotism in their daily life?", "By studying hard, obeying laws, keeping the country clean, respecting the flag and serving people honestly."),
 (2, 17, "What does the poet compare the flag to?", "The poet compares the flag to a beacon shining in the night."),
 (3, 30, "What is digital globalisation, and how is it connected to the English language?", "It is the rapid spread of digital technologies and global connectivity; it has changed English's vocabulary, grammar, style and cultural identity."),
 (3, 30, "Give examples of vocabulary that emerged through digital globalisation.", "Hashtag, selfie, unfriend, meme and abbreviations like LOL, BTW and DM."),
 (3, 30, "What is code-switching, and how does it appear in online communication?", "Code-switching is mixing English with one's native language; online it creates hybrid dialects like Taglish and Singlish."),
 (3, 30, "How has digital communication affected traditional grammar rules?", "Texting and tweeting brought a relaxed approach: users omit articles, punctuation and capitals, e.g. \"goin 2 store\"."),
 (3, 30, "What concerns does the author raise about the dominance of English on digital platforms?", "Non-native speakers feel pressured to adopt English, local languages are marginalized and may die out, and regional accents may be lost."),
 (3, 30, "How do emojis and memes function as a new kind of language?", "They add a visual element and sometimes replace words; a heart or fire emoji carries complex emotions like modern hieroglyphs."),
 (5, 56, "Why is the statue of the Happy Prince crying?", "From his high place he can see all the ugliness and misery of his city, which he never saw in his happy life in the palace."),
 (5, 56, "What motivates the Swallow to delay his journey to Egypt and help the Happy Prince?", "The Prince's sadness and the suffering of the poor fill him with pity; he has a good heart and grows to love the Prince."),
 (5, 56, "Describe the first act of kindness that the Happy Prince and the Swallow performed together.", "The Swallow took the ruby from the Prince's sword to a poor seamstress whose son was ill with fever and fanned the boy with his wings."),
 (5, 56, "What does the Prince mean when he says, \"There is no Mystery so great as Misery\"?", "The suffering of men and women is more wonderful and hard to understand than all the marvellous things of the world."),
 (5, 56, "Why does the Prince ask the Swallow to strip off his gold leaf by leaf?", "To give it to the poor; their children's faces grew rosier and they had bread to eat."),
 (5, 56, "What message does Oscar Wilde convey about wealth, beauty and true value?", "True happiness and value come from kindness and sacrifice, not wealth or outward beauty."),
 (5, 53, "Why does the Happy Prince ask the Swallow to give his other eye to the match-girl?", "Her matches had fallen in the gutter; her father would beat her if she brought no money home."),
 (5, 54, "What happened to the Swallow at the end?", "He grew colder and colder, kissed the Prince and fell down dead at his feet."),
 (6, 67, "What is drug abuse, and how does it affect individuals and society?", "It is the harmful use of drugs that damages health, behaviour and life; it leads to family stress, crime, accidents and violence."),
 (6, 67, "What are the common causes of drug abuse in Pakistan?", "Lack of awareness, curiosity, peer pressure, unemployment, stress, family problems and easy access to drugs."),
 (6, 67, "How does drug abuse negatively impact a person's health and behaviour?", "It damages the brain, heart, lungs and liver, may cause death by overdose, and brings mood swings, depression, anger and confusion."),
 (6, 67, "Why is drug abuse considered dangerous especially among the youth?", "Many teenagers and students start at parties thinking it is fun, become addicted and ruin their education, health and future."),
 (6, 67, "What role can the government play in controlling drug abuse?", "The ANF stops smuggling and sale of drugs; the government runs awareness campaigns and rehabilitation centres."),
 (6, 67, "What role can families and schools play in preventing drug abuse?", "Parents should talk openly and create a loving home; teachers should watch for signs of drug use and guide students with care."),
 (6, 67, "What are some of the harmful effects of drug abuse?", "Damage to body organs, serious diseases, overdose deaths, poor studies, family stress, crime and insecurity."),
 (6, 67, "What are rehabilitation centres?", "Places where people get medical care and counselling to recover from drug addiction."),
 (8, 85, "What are the main causes of pollution in Pakistan?", "Smoke from vehicles and factories, plastic and chemicals in rivers, deforestation, rapid urbanization and poor waste management."),
 (8, 85, "How does greenery help reduce pollution and improve the quality of life in cities?", "Trees absorb carbon dioxide and release oxygen, trap dust, reduce heat and support biodiversity; parks are places to relax and exercise."),
 (8, 85, "How can public awareness and education in schools help build a cleaner Pakistan?", "People learn to recycle, reuse and reduce waste; students join tree plantation and clean-up campaigns and become responsible citizens."),
 (8, 85, "What actions can individuals and families take for a pollution-free environment?", "Keep surroundings clean, use eco-friendly products and cloth bags, plant trees, avoid burning garbage and turn off extra lights."),
 (8, 85, "Why is it important to improve public transport systems?", "Good public transport makes people rely less on private vehicles, which release harmful gases."),
 (8, 85, "What examples show successful environmental efforts in Pakistan?", "Tree plantation drives in Islamabad, rooftop gardens in schools and clean-up drives by youth groups in parks and riversides."),
 (8, 85, "What role do renewable energy sources play in reducing pollution?", "Solar and wind power can be used again and again and reduce environmental damage."),
 (9, 93, "Where does the speaker find himself at the beginning of the poem?", "In a yellow (autumn) wood where two roads go in different directions."),
 (9, 93, "Why is the speaker sorry he cannot travel both the roads?", "Being one traveller, he can follow only one road; he cannot know where the other would have led."),
 (9, 93, "How does the speaker describe the two roads?", "One bent into the undergrowth; the other was just as fair, grassy and wanted wear, though both were really worn about the same."),
 (9, 93, "What does the speaker mean by \"I doubted if I should ever come back\"?", "One way leads on to another, so he knows he will probably never return to try the first road."),
 (9, 93, "Why does the speaker save the first road for another day?", "He hopes to try it later, though he knows it is unlikely."),
 (9, 93, "What emotions does the speaker express when he imagines telling this story ages hence?", "A mix of regret and satisfaction (\"with a sigh\"): his choice of the less travelled road made all the difference."),
]]

# ---- paragraphs to translate into Urdu / rewrite in simple English (Q3)
PARA = [S("para", u, p, t, "Translation / rewriting: answers will vary.") for u, p, t in [
 (1, 2, "Before the advent of Islam, Arabian society was marked by a strong tribal structure, patriarchal norms, and social inequality. Women were deprived of their basic human rights and even in some cases, newborn girls were buried alive. Orphans were a subject to exploitation and often left without care or protection."),
 (1, 3, "Orphans were very helpless in the time before Islam. Hazrat Muhammad (PBUH) said that those who care for orphans will be close to him in Paradise. Through his teachings and actions, he encouraged people to treat orphans with love, respect, and kindness."),
 (1, 5, "Hazrat Muhammad's (PBUH) reforms were not mere policies; they were part of a broader vision for a just and compassionate society. By raising the status of women, protecting orphans, and granting dignity to slaves, he laid the foundation for a civilization that valued human rights and moral responsibility."),
 (3, 27, "One of the most obvious effects of digital globalisation on English is the explosion of new vocabulary. The internet has given rise to hundreds of neologisms, newly coined words, that are now commonly used in everyday communication."),
 (3, 28, "Furthermore, emoji use has added a visual element to language, sometimes replacing words entirely. A heart emoji or a fire symbol can now carry complex emotional meanings, acting like modern-day hieroglyphs."),
 (3, 28, "Digital globalisation has also influenced how English is spoken. Pronunciation and intonation are being shaped by global media, especially YouTube. Accents are slowly blending, and new speech patterns are emerging, especially among younger generations."),
 (5, 49, "High above the city, on a tall column, stood the statue of the Happy Prince. He was gilded all over with thin leaves of fine gold, for eyes he had two bright sapphires, and a large red ruby glowed on his sword-hilt."),
 (5, 53, "So, the Swallow flew over the great city, and saw the rich making merry in their beautiful houses, while the beggars were sitting at the gates. He flew into dark lanes, and saw the white faces of starving children looking out listlessly at the black streets."),
 (5, 54, "The poor little Swallow grew colder and colder, but he would not leave the Prince, he loved him too well. He picked up crumbs outside the baker's door when the baker was not looking and tried to keep himself warm by flapping his wings."),
 (6, 65, "One of the most worrying things is that many drug users are young people. Teenagers and university students are especially at risk. Some students start using drugs at parties or with friends, thinking it is fun. But later, they become addicted and cannot stop."),
 (6, 64, "There are many reasons why people start using drugs. One of the biggest reasons is lack of awareness. Many young people do not fully understand how dangerous drugs can be. They may try drugs out of curiosity or due to peer pressure from friends."),
 (6, 65, "There are also rehabilitation centers where the people can go to get help against drug addiction. These centers provide medical care and counseling to help the people recover. The fight against drug abuse cannot be won by the government alone."),
 (8, 81, "On the other hand, greenery plays a vital role in reducing pollution and improving the quality of life. Trees absorb carbon dioxide and release oxygen, which is essential for human survival. Besides, they also trap dust, reduce heat, and support biodiversity."),
 (8, 82, "Moreover, creating awareness among the public is equally important. People need to understand that their daily choices can either harm or help the environment. For instance, burning garbage or using plastic bags might seem easy, but these actions pollute the air and water."),
 (8, 83, "As we look around, we can observe some examples of progress. In the capital city, Islamabad, tree plantation drives have increased green areas. Some schools have started rooftop gardens, while youth groups have organized clean-up drives in parks and riversides."),
]]

# ---- poems (Q4): summary of one poem OR a stanza of the other
POEM = [
 S("poem", 2, 17, "Write down the summary of the poem “My Beloved Pakistan”.", "The poet celebrates the beauty, strength and spirit of Pakistan: its green land, wide skies, blue rivers, high mountains, northern peaks and southern deserts. Its flag shines like a beacon and lives in every heart. The poet promises to work, learn and stand united, and to serve the homeland with peace and love forever.", title="My Beloved Pakistan"),
 S("poem", 9, 92, "Write down the summary of the poem “The Road Not Taken” by Robert Frost.", "A traveller stands where two roads part in a yellow wood. Sorry he cannot travel both, he looks down one and then takes the other, which seems less worn, though both are about the same. He keeps the first for another day but doubts he will return. Years later he will say with a sigh that taking the road less travelled made all the difference: our choices shape our lives.", title="The Road Not Taken"),
]
# "My Beloved Pakistan" is a recent textbook poem: stanzas are named by their first line (the teacher copies the stanza from the book).
MBP = ["O land of green, so rich and true,", "From snowy peaks of mighty North,", "Your flag of green and star so white,",
       "For all who serve and strive with grace,", "O Pakistan, my home, my land,"]
ROAD = ["Two roads diverged in a yellow wood,\nAnd sorry I could not travel both\nAnd be one traveler, long I stood\nAnd looked down one as far as I could\nTo where it bent in the undergrowth;",
        "Then took the other, as just as fair,\nAnd having perhaps the better claim,\nBecause it was grassy and wanted wear;\nThough as for that the passing there\nHad worn them really about the same,",
        "And both that morning equally lay\nIn leaves no step had trodden black.\nOh, I kept the first for another day!\nYet knowing how way leads on to way,\nI doubted if I should ever come back.",
        "I shall be telling this with a sigh\nSomewhere ages and ages hence:\nTwo roads diverged in a wood, and I—\nI took the one less traveled by,\nAnd that has made all the difference."]
STANZA = ([S("stanza", 2, 17, f"The stanza of “My Beloved Pakistan” beginning: “{t}”", "Reference: “My Beloved Pakistan” (Anonymous), English 10, Unit 2. Paraphrase in simple English; answers will vary.", title="My Beloved Pakistan") for t in MBP]
          + [S("stanza", 9, 92, t, "Reference: “The Road Not Taken” by Robert Frost. Paraphrase in simple English; answers will vary.", title="The Road Not Taken") for t in ROAD])

MCQ = SPELLING + MEANING + GRAMMAR_U
SHORT = QA + PARA + POEM + STANZA

# the right option of the textbook grammar MCQs moves to a different place each time
for _i, _q in enumerate(GRAMMAR_U):
    _ok = _q["o"].pop(_q["a"]); _k = _i % 4; _q["o"].insert(_k, _ok); _q["a"] = _k
