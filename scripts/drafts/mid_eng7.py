# -*- coding: utf-8 -*-
"""PCTB English Grade 7 — middle-school term paper (task engine, English only). Skill-based, own words, Grade 7 level.
VERB/MEANING/GMCQ: (q, [correct, w, w, w], why)  — first option correct.
DIRECT: (q, answer)   WORDS: "word"   PASSAGES: (text, [5 qs], answer_key)   TRANS: (english, urdu)
STORY/LETTER/ESSAY: "prompt"."""

VERB = [
 ("By the time we reached, the match ___ already ___. (begin)", ["had already begun", "has already begun", "begins", "begun"],
  "A past action completed before another past action takes the past perfect 'had begun'."),
 ("If it rains tomorrow, we ___ at home. (stay)", ["will stay", "stayed", "stay", "have stayed"],
  "A first-conditional 'if' sentence about the future uses 'will + base verb' in the main clause."),
 ("She ___ English for five years. (learn)", ["has been learning", "learns", "learned", "is learn"],
  "An action continuing up to now takes the present perfect continuous 'has been learning'."),
 ("The work ___ by the students yesterday. (do)", ["was done", "did", "is done", "has done"],
  "A past passive sentence takes 'was' + past participle 'done'."),
 ("He asked me where I ___. (live)", ["lived", "live", "am living", "will live"],
  "In reported speech after a past verb, present simple changes to past simple 'lived'."),
 ("Neither of the boys ___ the answer. (know)", ["knows", "know", "are knowing", "have known"],
  "'Neither of' takes a singular verb, so 'knows' is correct."),
]

MEANING = [
 ("The scientist made an **accurate** measurement.", ["exact and correct", "wrong", "quick", "careless"],
  "'Accurate' means exact and correct."),
 ("The king was known for his **generosity**.", ["willingness to give", "greed", "cruelty", "laziness"],
  "'Generosity' means the quality of being willing to give and share."),
 ("The road was **hazardous** after the heavy rain.", ["dangerous", "smooth", "clean", "narrow"],
  "'Hazardous' means dangerous or risky."),
 ("Our teacher gave us **valuable** advice.", ["very useful", "useless", "cheap", "funny"],
  "'Valuable' means very useful or important."),
 ("The soldiers showed great **courage** in the flood.", ["bravery", "fear", "weakness", "anger"],
  "'Courage' means bravery."),
 ("He spoke in a **polite** manner to the elders.", ["respectful", "rude", "loud", "angry"],
  "'Polite' means showing good manners and respect."),
]

GMCQ = [
 ("Choose the correct sentence.", ["She has been working since morning.", "She has been work since morning.", "She has working since morning.", "She been working since morning."],
  "'Has been working' is the correct present perfect continuous form."),
 ("The opposite of 'ancient' is:", ["modern", "old", "huge", "quiet"], "'Ancient' means very old; its opposite is 'modern'."),
 ("She is fond ___ reading books.", ["of", "at", "in", "to"], "We say 'fond of' something."),
 ("'The sun rises in the east.' This sentence is in the:", ["present simple tense", "past tense", "future tense", "present continuous tense"],
  "A general truth is written in the present simple tense."),
 ("Pick the adverb in: 'He ran quickly.'", ["quickly", "he", "ran", "ran quickly"], "'Quickly' describes how he ran, so it is an adverb."),
 ("The plural of 'leaf' is:", ["leaves", "leafs", "leafes", "leave"], "The plural of 'leaf' is 'leaves'."),
]

DIRECT = [
 ("She writes a letter. (Change into present continuous tense)", "She is writing a letter."),
 ("They have finished the work. (Change into negative)", "They have not finished the work."),
 ("The teacher punished the boy. (Change into passive voice)", "The boy was punished by the teacher."),
 ("He said, \"I am busy today.\" (Change into indirect speech)", "He said that he was busy that day."),
 ("You have done your homework. (Change into interrogative)", "Have you done your homework?"),
 ("The sky is very clear. (Change into exclamatory)", "How clear the sky is!"),
 ("if you work hard you will pass (Insert capital letters and punctuation)", "If you work hard, you will pass."),
 ("She is ___ (intelligent) girl in the class. (Use the correct degree)", "She is the most intelligent girl in the class."),
 ("He is poor ___ honest. (Fill with a suitable conjunction)", "He is poor but honest."),
 ("The train ___ (leave) before we arrived. (Use the correct tense)", "The train had left before we arrived."),
 ("Everyone ___ (be) present in the hall. (Fill with the correct verb)", "Everyone is present in the hall."),
 ("I bought a book. (Change into a question beginning with 'What')", "What did you buy?"),
 ("He works hard. (Add a suitable question tag)", "He works hard, doesn't he?"),
 ("The children are playing. (Change into past continuous)", "The children were playing."),
]

WORDS = ["take part in", "look forward to", "make up one's mind", "by and by", "in spite of",
         "a bone of contention", "put off", "come across", "break the ice", "once in a blue moon"]

PASSAGES = [
 ("Libraries are among the most useful places in any city. A library is a collection of books, magazines and other "
  "materials that people may read or borrow. In a good library the books are arranged by subject, so a reader can "
  "find what he needs quickly. Reading in a quiet library helps students concentrate and learn new ideas. Many modern "
  "libraries also have computers and give readers access to the Internet. By sharing books among many readers, a "
  "library saves money and spreads knowledge to everyone, rich or poor.",
  ["What is a library?",
   "Why are the books in a good library arranged by subject?",
   "How does a quiet library help students?",
   "What do many modern libraries also provide?",
   "Give a suitable title to the passage."],
  "1) A library is a collection of books, magazines and other materials that people may read or borrow. "
  "2) So that a reader can find what he needs quickly. 3) It helps them concentrate and learn new ideas. "
  "4) Computers and access to the Internet. 5) 'The Library' or 'The Usefulness of Libraries'."),
]

TRANS = [
 ("Time is more valuable than wealth. We can earn wealth again if we lose it, but lost time never comes back. "
  "A wise person uses every hour in useful work and never delays today's task until tomorrow.",
  "وقت دولت سے زیادہ قیمتی ہے۔ اگر ہم دولت کھو دیں تو دوبارہ کما سکتے ہیں، لیکن گزرا ہوا وقت کبھی واپس نہیں آتا۔ "
  "عقل مند انسان ہر گھڑی کو کارآمد کام میں لگاتا ہے اور آج کے کام کو کل پر کبھی نہیں ٹالتا۔"),
 ("Cleanliness is a part of our faith. A clean body, clean clothes and clean surroundings keep us healthy and happy. "
  "We should throw rubbish only in the dustbin and keep our streets and school neat and tidy.",
  "صفائی ہمارے ایمان کا حصہ ہے۔ صاف جسم، صاف لباس اور صاف ماحول ہمیں صحت مند اور خوش رکھتے ہیں۔ "
  "ہمیں کوڑا صرف کوڑے دان میں ڈالنا چاہیے اور اپنی گلیوں اور اسکول کو صاف ستھرا رکھنا چاہیے۔"),
]

STORIES = ["Write a short story with the moral 'Slow and steady wins the race'.",
           "Write a short story with the moral 'Greed is a curse'."]
LETTERS = ["Write a letter to your friend describing a book you have recently read.",
           "Write a letter to your headmaster requesting leave for three days."]
ESSAYS = ["Write ten sentences about 'The Importance of Trees'.",
          "Write ten sentences about 'My Favourite Hobby'.",
          "Write ten sentences about 'A Visit to a Historical Place'."]
