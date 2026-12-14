# -*- coding: utf-8 -*-
"""PCTB English Grade 6 — middle-school term paper content (task engine, English only).
Skill-based, written in our own words at Grade 6 level. No specific copyrighted textbook lesson is reproduced.
All items live in unit 0 (Grammar, Comprehension and Composition).
VERB / MEANING / GMCQ: (q, [correct, w, w, w], why)   — first option is the correct answer.
DIRECT: (q_with_instruction, answer)
WORDS:  "word or phrase"
PASSAGES: (passage_text, [5 questions], answer_key_text)
TRANS:  (english_paragraph, urdu_translation)
STORY / LETTER / ESSAY: "prompt / topic"
"""

# ── Q1(a) Choose the correct form of the verb ──
VERB = [
 ("She ___ a letter to her friend yesterday. (write)", ["wrote", "writes", "written", "writing"],
  "The word 'yesterday' shows past time, so the past simple 'wrote' is correct."),
 ("Look! The baby ___ at us. (smile)", ["is smiling", "smiled", "smiles", "smile"],
  "'Look!' shows the action is happening now, so the present continuous 'is smiling' is used."),
 ("Water ___ at 100 degrees Celsius. (boil)", ["boils", "boiled", "is boiling", "boil"],
  "A general truth takes the present simple, and the singular 'water' needs 'boils'."),
 ("They ___ cricket every Sunday. (play)", ["play", "plays", "played", "playing"],
  "'Every Sunday' shows a habit, so the present simple is used; the plural 'they' takes 'play'."),
 ("He has already ___ his homework. (finish)", ["finished", "finish", "finishing", "finishes"],
  "After 'has already' we use the past participle 'finished' for the present perfect tense."),
 ("The sun ___ in the east. (rise)", ["rises", "rose", "is rising", "rise"],
  "A universal fact takes the present simple, and the singular subject needs 'rises'."),
]

# ── Q1(b) Choose the correct meaning of the underlined word ──
MEANING = [
 ("The soldiers were very **brave** during the battle.", ["courageous", "fearful", "lazy", "selfish"],
  "'Brave' means showing courage, so 'courageous' is the correct meaning."),
 ("We must **protect** our environment from pollution.", ["guard", "harm", "ignore", "waste"],
  "'Protect' means to keep something safe, which matches 'guard'."),
 ("The old man walked **slowly** towards the mosque.", ["at a low speed", "quickly", "angrily", "happily"],
  "'Slowly' means not fast, i.e. at a low speed."),
 ("Her kind words gave me great **comfort**.", ["ease and relief", "pain", "fear", "anger"],
  "'Comfort' means a feeling of ease and relief."),
 ("The teacher **praised** the honest student.", ["spoke well of", "scolded", "ignored", "punished"],
  "'Praised' means to speak well of someone for a good act."),
 ("A **generous** person always helps the needy.", ["willing to give", "greedy", "rude", "careless"],
  "'Generous' means willing to give and share with others."),
]

# ── Q1(c) Choose the correct option according to grammar ──
GMCQ = [
 ("She is good ___ mathematics.", ["at", "in", "on", "to"],
  "We say 'good at' a subject or skill."),
 ("There ___ many books on the table.", ["are", "is", "was", "has"],
  "'Books' is plural, so the plural verb 'are' is correct."),
 ("___ honest man is respected everywhere.", ["An", "A", "The", "No article"],
  "'Honest' begins with a vowel sound, so 'an' is used."),
 ("He is the tallest boy ___ the class.", ["in", "on", "at", "of"],
  "We use 'in' for a place or group such as a class."),
 ("Neither Ali nor his brothers ___ present.", ["were", "was", "is", "has"],
  "With 'neither...nor', the verb agrees with the nearer subject 'brothers', so 'were'."),
 ("I have been living here ___ 2019.", ["since", "for", "from", "by"],
  "'Since' is used with a point of time such as a year."),
]

# ── Q3 Do as directed (grammar production) ──
DIRECT = [
 ("He is writing a letter. (Change into simple past tense)", "He wrote a letter."),
 ("The girl sings sweetly. (Change into present continuous tense)", "The girl is singing sweetly."),
 ("She bought a book. (Change into negative sentence)", "She did not buy a book."),
 ("They are playing in the park. (Change into interrogative sentence)", "Are they playing in the park?"),
 ("The children ___ (go) to school every day. (Fill in with the correct verb)", "The children go to school every day."),
 ("He is very honest. (Add a suitable question tag)", "He is very honest, isn't he?"),
 ("my friend lives in lahore (Rewrite with capital letters and a full stop)", "My friend lives in Lahore."),
 ("The cat sat ___ the chair. (Fill in with a suitable preposition)", "The cat sat on the chair."),
 ("She is the ___ (clever) girl in the class. (Use the correct degree)", "She is the cleverest girl in the class."),
 ("Ali and I ___ (be) good friends. (Fill in with the correct verb)", "Ali and I are good friends."),
 ("The teacher teaches us English. (Change into passive voice)", "We are taught English by the teacher."),
 ("He said, \"I am tired.\" (Change into indirect speech)", "He said that he was tired."),
 ("one two three (Write the plural of 'child' and 'tooth')", "children; teeth"),
 ("The sky is blue. (Change into exclamatory sentence)", "How blue the sky is!"),
]

# ── Q4 Use any FIVE of the following words / phrases in sentences of your own ──
WORDS = ["honesty", "hard work", "friendship", "a piece of advice", "to take care of",
         "early in the morning", "look after", "give up", "proud of", "as soon as"]

# ── Q2 Comprehension ──
PASSAGES = [
 ("The camel is called the ship of the desert. It can live for many days without water. "
  "Its wide feet do not sink in the soft sand, and its long eyelashes keep the sand out of its eyes. "
  "People of the desert use the camel to carry goods and to travel long distances. Its milk is a healthy food, "
  "and its hair is used to make warm cloth. For these reasons the camel is a true friend of the desert people.",
  ["Why is the camel called the ship of the desert?",
   "How is the camel able to walk on soft sand?",
   "What keeps the sand out of the camel's eyes?",
   "Name two things the desert people get from the camel.",
   "Give a suitable title to the passage."],
  "1) Because it carries people and goods across the desert as a ship carries them across the sea. "
  "2) Its wide feet do not sink in the soft sand. 3) Its long eyelashes. 4) Milk (food) and hair (for warm cloth). "
  "5) 'The Camel' or 'The Ship of the Desert'."),
]

# ── Q5 Translate ONE paragraph into Urdu ──
TRANS = [
 ("Hard work is the key to success. A student who works hard every day learns his lessons well. "
  "He respects his teachers and helps his friends. One day he becomes a useful person for his country.",
  "محنت کامیابی کی کنجی ہے۔ جو طالب علم روزانہ محنت کرتا ہے وہ اپنے سبق اچھی طرح یاد کرتا ہے۔ "
  "وہ اپنے اساتذہ کا احترام کرتا ہے اور اپنے دوستوں کی مدد کرتا ہے۔ ایک دن وہ اپنے ملک کے لیے ایک کارآمد انسان بن جاتا ہے۔"),
 ("Our country is very beautiful. It has high mountains, green fields and long rivers. "
  "We should love our country and keep it clean. It is our duty to serve it with honesty.",
  "ہمارا ملک بہت خوبصورت ہے۔ اس میں اونچے پہاڑ، سرسبز کھیت اور لمبے دریا ہیں۔ "
  "ہمیں اپنے ملک سے محبت کرنی چاہیے اور اسے صاف رکھنا چاہیے۔ ایمانداری سے اس کی خدمت کرنا ہمارا فرض ہے۔"),
]

# ── Q6 Composition: attempt ONE ──
STORIES = ["Write a short story with the moral 'Honesty is the best policy'.",
           "Write a short story with the moral 'Unity is strength'."]
LETTERS = ["Write a letter to your father asking for some pocket money for books.",
           "Write a letter to your friend inviting him to your birthday party."]
ESSAYS = ["Write ten sentences about 'My School'.",
          "Write ten sentences about 'A Rainy Day'.",
          "Write ten sentences about 'My Best Friend'."]
