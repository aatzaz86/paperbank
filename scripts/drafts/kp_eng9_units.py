# -*- coding: utf-8 -*-
"""KP (KPTBB Peshawar) English 9 — textbook lessons: short questions (qa) and word-meaning MCQs.
Book: A Textbook of English, Grade 9, Khyber Pakhtunkhwa Textbook Board, Peshawar (Test Edition).
Questions written in our own words from the lessons; never copied. English-only task-engine subject.
Units: 1 Prophet Muhammad (PBUH) the Model of Tolerance, 2 Iqbal's Message to Youth, 3 Quaid - A Great Leader,
4 The Daffodils (poem), 5 The Madina Charter, 6 Nasiruddin, 7 The Two Bargains.
  MCQ:   M(kind, ch, q, [options], a_index)
  SHORT: S(kind, ch, q, ans)
"""

def M(kind, ch, q, o, a, why=""):
    return dict(kind=kind, ch=ch, page=0, q=q, o=o, a=a, why=why)

def S(kind, ch, q, ans, **kw):
    d = dict(kind=kind, ch=ch, page=0, q=q, ans=ans); d.update(kw); return d

# ============================ lesson short questions (qa) ============================
QA = [
 # Unit 1 — Prophet Muhammad (PBUH) the Model of Tolerance
 S("qa", 1, "What does the word 'tolerance' mean?",
   "Tolerance means the willingness to accept and respect beliefs, opinions and behaviour that are different from one's own, and to treat others with patience and kindness even when we disagree with them."),
 S("qa", 1, "How did the Holy Prophet (PBUH) treat the people of Taif?",
   "Although the people of Taif insulted the Holy Prophet (PBUH) and had him stoned until he bled, he did not curse them. Instead he prayed for their guidance and hoped that their coming generations would accept the truth."),
 S("qa", 1, "How did the Holy Prophet (PBUH) behave at the conquest of Makkah?",
   "At the conquest of Makkah the Holy Prophet (PBUH) forgave even those who had been his bitterest enemies. He announced a general pardon and said that no one would be blamed for the past, showing the highest example of tolerance and mercy."),
 S("qa", 1, "Why is the Holy Prophet (PBUH) called a model of tolerance?",
   "He is called a model of tolerance because throughout his life he met cruelty with patience, forgave his enemies, respected the beliefs of others and taught his followers to live with people of all faiths in peace and harmony."),
 # Unit 2 — Iqbal's Message to Youth
 S("qa", 2, "What is Iqbal's message to the youth?",
   "Iqbal's message to the youth is to recognise their own worth, to develop self-respect and self-confidence (khudi), to work hard, and to shape their own destiny instead of depending on others."),
 S("qa", 2, "Why does Iqbal place his hopes in the young generation?",
   "Iqbal places his hopes in the young generation because the youth have energy, courage and fresh ideas. He believes that a nation can rise again only when its young people awaken, act with purpose and use their abilities for the good of the country."),
 S("qa", 2, "What does Iqbal mean by self-respect (khudi)?",
   "By khudi Iqbal means self-respect and self-realisation: knowing one's own strength and value, having faith in oneself, and never bowing before falsehood. A person with khudi works with dignity and rises above fear and greed."),
 S("qa", 2, "According to Iqbal, how can the youth serve their nation?",
   "According to Iqbal the youth can serve their nation by gaining knowledge, staying united, keeping high moral character, working hard and sacrificing their personal comfort for the honour and progress of their country."),
 # Unit 3 — Quaid – A Great Leader
 S("qa", 3, "What qualities made the Quaid-e-Azam a great leader?",
   "The Quaid-e-Azam was a great leader because of his honesty, firm determination, discipline, hard work and unshakable faith in his cause. He never told a lie, never lost courage and always kept the interest of his people above his own."),
 S("qa", 3, "What was the Quaid-e-Azam's message of 'Unity, Faith and Discipline'?",
   "Through 'Unity, Faith and Discipline' the Quaid-e-Azam taught the nation that the Muslims must stay united, keep firm faith in God and their aim, and act with discipline in every field of life, for only in this way could the new country survive and progress."),
 S("qa", 3, "Why do we call the Quaid-e-Azam a role model for the youth?",
   "We call him a role model because his life teaches the youth the value of honesty, hard work, punctuality and devotion to duty. He achieved a great goal by constitutional means, showing that determination and principle can change history."),
 # Unit 5 — The Madina Charter
 S("qa", 5, "What was the Madina Charter?",
   "The Madina Charter was the first written constitution of the world, drawn up by the Holy Prophet (PBUH) after migration to Madina. It laid down the rights and duties of the Muslims, the Jews and other tribes living together in the city."),
 S("qa", 5, "What rights did the Madina Charter give to non-Muslims?",
   "The Madina Charter gave non-Muslims full religious freedom, protection of their lives and property, and equal rights of citizenship. They were free to follow their own faith and were treated as members of one community with the Muslims."),
 S("qa", 5, "How did the Madina Charter promote peace and harmony?",
   "The Charter united the different tribes of Madina into a single nation, bound them to defend the city together, forbade injustice and made the Holy Prophet (PBUH) the final judge in disputes, so that people of different faiths could live together in peace."),
 S("qa", 5, "Why is the Madina Charter important even today?",
   "It is important today because it is the earliest example of a written agreement that guarantees religious freedom, equal rights and peaceful co-existence. Its principles of justice and tolerance are a model for building a harmonious society."),
 # Unit 6 — Nasiruddin
 S("qa", 6, "Who was Nasiruddin?",
   "Nasiruddin was a wise but humorous character of folk tales. His short, funny stories carry a clever point or lesson, and he is remembered for turning difficult situations into jokes that still make people think."),
 S("qa", 6, "What kind of lessons do the stories of Nasiruddin teach?",
   "The stories of Nasiruddin teach lessons about wisdom, common sense and human weakness in a light and humorous way. Behind the laughter each tale gives a gentle moral about honesty, patience or clever thinking."),
 S("qa", 6, "Why are the tales of Nasiruddin still popular?",
   "The tales are still popular because they are short, funny and easy to remember, yet they contain real wisdom. People of every age enjoy the humour and at the same time learn something useful from Nasiruddin's clever replies."),
 # Unit 7 — The Two Bargains
 S("qa", 7, "What is the theme of the lesson 'The Two Bargains'?",
   "The theme of 'The Two Bargains' is justice and honesty in dealings. It shows that a fair and honest bargain brings peace of mind and respect, while a selfish or unjust one brings loss and regret in the end."),
 S("qa", 7, "What lesson do we learn from 'The Two Bargains'?",
   "We learn that we should be just and honest in all our dealings with others. Cheating or taking unfair advantage may bring short-term gain, but honesty and fairness bring lasting benefit and a clear conscience."),
 S("qa", 7, "How does justice bring benefit to people, according to the lesson?",
   "According to the lesson, justice builds trust between people and keeps society peaceful. When everyone deals fairly, no one is wronged, disputes are avoided, and both sides of a bargain are satisfied and secure."),
]

# ============================ word-meaning MCQs (vocabulary from the lessons) ============================
MN = [
 # (unit, question with word, correct meaning, three wrong)
 (1, "tolerance", "the willingness to accept differences", "anger at differences", "fear of others", "love of power"),
 (1, "compassion", "deep sympathy and kindness", "hatred", "jealousy", "pride"),
 (1, "forgive", "to stop blaming or punishing", "to take revenge", "to forget a name", "to reward"),
 (1, "harmony", "peaceful agreement", "a loud quarrel", "a long war", "a heavy loss"),
 (1, "mercy", "kindness and forgiveness", "cruelty", "laziness", "greed"),
 (2, "youth", "young people", "old people", "children only", "teachers"),
 (2, "self-respect", "a proper regard for oneself", "respect for money", "fear of work", "love of comfort"),
 (2, "destiny", "what will happen in the future", "a past event", "a daily habit", "a short journey"),
 (2, "courage", "the quality of being brave", "the habit of running away", "a feeling of fear", "a kind of weakness"),
 (2, "awaken", "to make active or alert", "to put to sleep", "to make afraid", "to make tired"),
 (3, "leader", "a person who guides others", "a person who follows", "a person who hides", "a person who sells"),
 (3, "honesty", "the quality of being truthful", "the habit of lying", "the love of praise", "the fear of loss"),
 (3, "determination", "firmness of purpose", "a change of mind", "a sudden fear", "a short rest"),
 (3, "discipline", "orderly and controlled behaviour", "careless behaviour", "noisy play", "a kind of game"),
 (3, "devotion", "deep loyalty and dedication", "quick anger", "careless neglect", "idle talk"),
 (4, "wander", "to move about without a fixed path", "to stand still", "to run fast", "to sleep"),
 (4, "host", "a very large number", "a single flower", "a small house", "a quiet guest"),
 (4, "jocund", "cheerful and merry", "sad and gloomy", "tired and dull", "angry and fierce"),
 (4, "solitude", "the state of being alone", "a noisy crowd", "a busy market", "a large party"),
 (4, "glee", "great delight and joy", "deep sorrow", "cold fear", "quiet boredom"),
 (5, "charter", "a written statement of rights", "a spoken promise", "a secret plan", "a short poem"),
 (5, "co-existence", "living together peacefully", "fighting constantly", "living far apart", "ruling over others"),
 (5, "citizen", "a member of a state", "a visitor", "a prisoner", "a soldier"),
 (6, "humour", "the quality of being amusing", "the quality of being sad", "the quality of being cruel", "the quality of being lazy"),
 (6, "witty", "clever and amusing in speech", "slow and dull", "rude and harsh", "shy and silent"),
 (7, "bargain", "an agreement to buy or sell", "a free gift", "a punishment", "a kind of festival"),
 (7, "justice", "fair and right treatment", "unfair treatment", "quick profit", "idle rest"),
 (7, "honest", "truthful and fair", "false and unfair", "proud and selfish", "weak and afraid"),
]
MEANING = []
for i, (u, word, ok, *bad) in enumerate(MN):
    opts = [b for b in bad]
    k = i % 4
    opts.insert(k, ok)
    MEANING.append(M("meaning", u, f"The word '{word}' means:", opts, k, f"'{word}' means {ok}."))

MCQ = MEANING
SHORT = QA
