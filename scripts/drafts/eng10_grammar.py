# Class 10 English (Punjab, 2027): tasks set from "English Grammar and Composition 9-10" (PCTB). Unit 0 = the grammar book.
# Verb forms, grammar MCQs and ten-sentence topics are shared with Class 9 (same grammar book, see eng9_grammar.py).
# New for the Class 10 pattern (ALP 2026-27): indirect narration (Q6), pairs of words (Q7), essays / paragraphs (Q5)
# and Urdu paragraphs to translate into English (Q8). Written in the grammar book's style; the ALP model paper items are included.
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import eng9_grammar as g9

def S(kind, q, ans, ch=0, page=0, **kw):
    d = dict(kind=kind, ch=ch, sec=str(ch), page=page, q=q, ans=ans); d.update(kw); return d

VERB, GRAMMAR, ESSAY10 = g9.VERB, g9.GRAMMAR, g9.ESSAY10

# Q6: change into indirect narration (direct sentence, indirect answer)
NARR = [
 ('She said, “May you prosper!”', "She prayed that I might prosper."),
 ('She said, “What a beautiful piece of art!”', "She exclaimed that it was a very beautiful piece of art."),
 ('He said, “Alas! I am ruined.”', "He exclaimed with sorrow that he was ruined."),
 ('Afshan said, “Let us go for a picnic on Friday.”', "Afshan proposed that they should go for a picnic on Friday."),
 ('The judge said, “Call the next witness.”', "The judge ordered to call the next witness."),
 ('The teacher said, “Do not make a noise.”', "The teacher forbade us to make a noise."),
 ('Raza said, “Where are you going?”', "Raza asked me where I was going."),
 ('They said, “We have done our duty.”', "They said that they had done their duty."),
 ('He said to me, “I am ill.”', "He told me that he was ill."),
 ('She said, “I am writing a letter.”', "She said that she was writing a letter."),
 ('He said, “I bought a new pen yesterday.”', "He said that he had bought a new pen the previous day."),
 ('The boy said, “I will go to Lahore tomorrow.”', "The boy said that he would go to Lahore the next day."),
 ('My father said, “Honesty is the best policy.”', "My father said that honesty is the best policy."),
 ('The teacher said, “The earth moves round the sun.”', "The teacher said that the earth moves round the sun."),
 ('She said to me, “Can you help me?”', "She asked me if I could help her."),
 ('He said to her, “Do you like tea?”', "He asked her if she liked tea."),
 ('I said to him, “Why are you late?”', "I asked him why he was late."),
 ('The stranger said to me, “Where do you live?”', "The stranger asked me where I lived."),
 ('Ali said to Ahmad, “Have you finished your work?”', "Ali asked Ahmad if he had finished his work."),
 ('The mother said to her son, “Did you go to school yesterday?”', "The mother asked her son if he had gone to school the previous day."),
 ('The officer said to the soldiers, “March on.”', "The officer ordered the soldiers to march on."),
 ('He said to me, “Please lend me your book.”', "He requested me to lend him my book."),
 ('The doctor said to the patient, “Take this medicine twice a day.”', "The doctor advised the patient to take that medicine twice a day."),
 ('I said to my servant, “Bring me a glass of water.”', "I ordered my servant to bring me a glass of water."),
 ('She said to her brother, “Do not waste your time.”', "She advised her brother not to waste his time."),
 ('He said, “Let us play cricket.”', "He proposed that they should play cricket."),
 ('The old man said, “May Allah bless you!”', "The old man prayed that Allah might bless me."),
 ('He said, “Hurrah! We have won the match.”', "He exclaimed with joy that they had won the match."),
 ('She said, “How clever you are!”', "She exclaimed that I was very clever."),
 ('They said, “Alas! Our leader is dead.”', "They exclaimed with sorrow that their leader was dead."),
 ('He said to me, “You are my best friend.”', "He told me that I was his best friend."),
 ('She said, “I have seen this film.”', "She said that she had seen that film."),
 ('The students said, “We are going on a trip.”', "The students said that they were going on a trip."),
 ('He said, “I can solve this problem.”', "He said that he could solve that problem."),
 ('Asma said to me, “What is your name?”', "Asma asked me what my name was."),
 ('The teacher said to the boy, “Why did you not come yesterday?”', "The teacher asked the boy why he had not come the previous day."),
 ('He said to his friend, “Will you come with me?”', "He asked his friend if he would come with him."),
 ('The captain said, “Bravo! You have played well.”', "The captain applauded them, saying that they had played well."),
 ('He said, “Good morning, sir.”', "He wished his teacher good morning."),
 ('She said to the children, “Be quiet and listen to me.”', "She ordered the children to be quiet and listen to her."),
 ('The beggar said, “Have mercy on me.”', "The beggar implored to have mercy on him."),
 ('He said, “I was reading a book.”', "He said that he had been reading a book."),
]

# Q7: pairs of words to use in sentences (grammar book list of words often confused)
PAIRS = ["affect, effect", "bare, bear", "cool, cold", "diary, dairy", "elder, older", "flour, floor", "meet, meat", "sail, sale",
         "accept, except", "advice, advise", "beside, besides", "berth, birth", "brake, break", "canon, cannon", "cease, seize",
         "coarse, course", "council, counsel", "dear, deer", "desert, dessert", "die, dye", "fair, fare", "feat, feet", "hair, hare",
         "heal, heel", "hole, whole", "loose, lose", "mail, male", "pain, pane", "peace, piece", "plain, plane", "pray, prey",
         "principal, principle", "quiet, quite", "role, roll", "sole, soul", "stationary, stationery", "steal, steel", "tail, tale",
         "waist, waste", "weak, week", "wait, weight", "weather, whether", "access, excess", "alter, altar", "beach, beech",
         "ceiling, sealing", "check, cheque", "fowl, foul", "lesson, lessen", "moral, morale"]

# Q5: essays (150-200 words) and paragraphs (100-150 words), three topics a choice
ESSAY_T = ["A True Muslim", "Health", "Tolerance", "My Hobby", "My Favourite Personality", "Allama Muhammad Iqbal", "Quaid-e-Azam",
           "The Holy Prophet (PBUH)", "My Last Day at School", "A Visit to a Historical Place", "Pollution", "Science in Everyday Life",
           "Patriotism", "Respect for Parents", "Hard Work", "A Hockey Match", "Road Accidents", "Uses of Computer",
           "Value of Time", "Education of Women"]
PARA_T = ["The Pakistani Women", "My Neighbour", "A Pleasant Dream", "My Best Friend", "A Rainy Day", "Television", "Mobile Phone",
          "My School Library", "A Village Fair", "Early Rising", "Load Shedding", "Courtesy", "Dignity of Labour", "Our Postman",
          "A Visit to a Zoo", "My Favourite Teacher", "Spring Season", "Social Media", "Traffic Problems", "Cleanliness"]

def _triples(ts):
    return [ts[i:i + 3] for i in range(0, len(ts) - 2, 3)] + [[ts[-2], ts[-1], ts[0]]]

W = "Answers will vary; check introduction, body, conclusion, content and language."
ESSAY = [S("essay", "Write an essay of 150-200 words on any ONE of the following topics: " + "  ".join(f"({r}) {t}" for r, t in zip(("i", "ii", "iii"), tr)), W)
         for tr in _triples(ESSAY_T)]
PARAGRAPH = [S("paragraph", "Write a paragraph of 100-150 words on any ONE of the following topics: " + "  ".join(f"({r}) {t}" for r, t in zip(("i", "ii", "iii"), tr)), W)
             for tr in _triples(PARA_T)]

# Q8: Urdu paragraphs to translate into English (model answer given)
URDU_P = [
 ("آدمی اپنی قسمت خود بنا سکتا ہے۔ اسے چاہیے کہ محنت کرے اور لگن سے کام کرے۔ اگر وہ محنت کرتا ہے تو وہ اپنی زندگی میں کامیاب ہو سکتا ہے۔ محنت اس دنیا کی سب سے بڑی حقیقت ہے جسے جھٹلایا نہیں جا سکتا۔ تمام عظیم آدمیوں نے محنت سے کام لیا اور اپنی قسمت سنواری۔",
  "Man can make his own destiny. He should work hard and with devotion. If he works hard, he can succeed in his life. Hard work is the greatest truth of this world which cannot be denied. All great men worked hard and made their fortune."),
 ("قائداعظم محمد علی جناح پاکستان کے بانی تھے۔ وہ پچیس دسمبر 1876ء کو کراچی میں پیدا ہوئے۔ انھوں نے انگلستان سے قانون کی تعلیم حاصل کی۔ وہ ایک دیانت دار اور اصول پسند رہنما تھے۔ انھوں نے مسلمانوں کے لیے ایک الگ وطن حاصل کیا۔",
  "Quaid-e-Azam Muhammad Ali Jinnah was the founder of Pakistan. He was born in Karachi on 25th December, 1876. He got his education in law from England. He was an honest and principled leader. He won a separate homeland for the Muslims."),
 ("صبح سویرے اٹھنا صحت کے لیے بہت مفید ہے۔ صبح کی ہوا تازہ اور صاف ہوتی ہے۔ جو لوگ صبح سویرے اٹھتے ہیں وہ دن بھر چست رہتے ہیں۔ ہمارے پیارے نبی ﷺ بھی صبح سویرے اٹھتے تھے۔ ہمیں بھی یہ اچھی عادت اپنانی چاہیے۔",
  "Early rising is very useful for health. The morning air is fresh and clean. Those who rise early remain active all day. Our Holy Prophet (PBUH) also used to get up early. We should also adopt this good habit."),
 ("وقت بہت قیمتی چیز ہے۔ گزرا ہوا وقت کبھی واپس نہیں آتا۔ جو لوگ وقت کی قدر کرتے ہیں وہ زندگی میں کامیاب ہوتے ہیں۔ طالب علموں کو چاہیے کہ وہ اپنا وقت ضائع نہ کریں۔ وقت کی پابندی ایک اچھی عادت ہے۔",
  "Time is a very precious thing. Time once lost never comes back. Those who value time succeed in life. Students should not waste their time. Punctuality is a good habit."),
 ("ہمارا ملک پاکستان ایک خوب صورت ملک ہے۔ اس میں اونچے پہاڑ، سرسبز میدان اور دریا ہیں۔ یہاں کے لوگ محنتی اور مہمان نواز ہیں۔ ہمیں اپنے ملک سے محبت کرنی چاہیے۔ ہمیں اس کی ترقی کے لیے دن رات کام کرنا چاہیے۔",
  "Our country Pakistan is a beautiful country. It has high mountains, green plains and rivers. Its people are hard-working and hospitable. We should love our country. We should work day and night for its progress."),
 ("کتابیں انسان کی بہترین دوست ہیں۔ یہ ہمیں علم دیتی ہیں اور ہمارے ذہن کو روشن کرتی ہیں۔ اچھی کتابیں ہمیں اچھا انسان بناتی ہیں۔ ہمیں روزانہ کچھ وقت مطالعے کے لیے نکالنا چاہیے۔ کتب خانے علم کا خزانہ ہیں۔",
  "Books are the best friends of man. They give us knowledge and enlighten our minds. Good books make us good human beings. We should spare some time daily for study. Libraries are treasures of knowledge."),
 ("صفائی نصف ایمان ہے۔ ہمیں اپنے گھر، گلی اور محلے کو صاف رکھنا چاہیے۔ گندگی سے بیماریاں پھیلتی ہیں۔ ہمیں کوڑا کرکٹ مقررہ جگہ پر پھینکنا چاہیے۔ صاف ستھرا ماحول صحت مند زندگی کی ضمانت ہے۔",
  "Cleanliness is half of faith. We should keep our house, street and locality clean. Dirt spreads diseases. We should throw rubbish at the proper place. A clean environment is a guarantee of a healthy life."),
 ("والدین اللہ تعالیٰ کی بہت بڑی نعمت ہیں۔ وہ ہماری پرورش کے لیے دن رات محنت کرتے ہیں۔ ہمیں ان کا ادب اور احترام کرنا چاہیے۔ ہمیں ان کا ہر جائز حکم ماننا چاہیے۔ جو اولاد والدین کی خدمت کرتی ہے وہ دونوں جہانوں میں کامیاب ہوتی ہے۔",
  "Parents are a great blessing of Allah. They work day and night to bring us up. We should respect and honour them. We should obey their every lawful order. The children who serve their parents succeed in both the worlds."),
 ("درخت ہمارے دوست ہیں۔ یہ ہمیں سایہ، پھل اور لکڑی دیتے ہیں۔ یہ ہوا کو صاف کرتے ہیں اور آلودگی کم کرتے ہیں۔ ہمیں زیادہ سے زیادہ درخت لگانے چاہییں۔ درخت کاٹنا ماحول کے لیے نقصان دہ ہے۔",
  "Trees are our friends. They give us shade, fruit and wood. They clean the air and reduce pollution. We should plant as many trees as possible. Cutting trees is harmful for the environment."),
 ("ایک دن ایک پیاسا کوا پانی کی تلاش میں اڑ رہا تھا۔ اسے ایک گھڑا نظر آیا جس میں تھوڑا سا پانی تھا۔ اس نے کنکر اٹھا کر گھڑے میں ڈالنے شروع کیے۔ پانی اوپر آ گیا اور کوے نے پانی پی لیا۔ جہاں چاہ وہاں راہ۔",
  "One day a thirsty crow was flying in search of water. He saw a pitcher which had a little water in it. He began to pick up pebbles and drop them into the pitcher. The water came up and the crow drank it. Where there is a will, there is a way."),
]

SHORT = ([S("narration", d, i) for d, i in NARR] + [S("pair", p, "Sentences will vary; each word must be used correctly.") for p in PAIRS]
         + ESSAY + PARAGRAPH + [S("urdu_para", u, e) for u, e in URDU_P] + ESSAY10)
MCQ = VERB + GRAMMAR
