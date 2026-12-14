# -*- coding: utf-8 -*-
"""PCTB English Grade 8 — middle-school term paper (task engine, English only). Skill-based, own words, Grade 8 level.
VERB/MEANING/GMCQ: (q, [correct, w, w, w], why)  — first option correct.
DIRECT: (q, answer)   WORDS: "word"   PASSAGES: (text, [5 qs], answer_key)   TRANS: (english, urdu)
STORY/LETTER/ESSAY: "prompt"."""

VERB = [
 ("Had I known the truth, I ___ differently. (act)", ["would have acted", "will act", "act", "acted"],
  "A third-conditional sentence takes 'would have' + past participle."),
 ("The bridge ___ by the engineers last year. (build)", ["was built", "is built", "built", "has built"],
  "A completed past passive takes 'was' + past participle 'built'."),
 ("She said she ___ the letter the day before. (post)", ["had posted", "has posted", "posts", "will post"],
  "In reported speech, a past action before the reporting takes the past perfect 'had posted'."),
 ("By next year, he ___ his degree. (complete)", ["will have completed", "completes", "completed", "is completing"],
  "An action finished by a future time takes the future perfect 'will have completed'."),
 ("The children ___ for two hours when it started to rain. (play)", ["had been playing", "play", "are playing", "have play"],
  "An action continuing up to a past moment takes the past perfect continuous."),
 ("Each of the students ___ a book. (have)", ["has", "have", "are having", "having"],
  "'Each of' takes a singular verb, so 'has'."),
]

MEANING = [
 ("The committee reached a **unanimous** decision.", ["agreed by all", "divided", "delayed", "secret"],
  "'Unanimous' means agreed by everyone."),
 ("His **persistent** effort finally brought success.", ["continuing firmly", "lazy", "sudden", "careless"],
  "'Persistent' means continuing firmly without giving up."),
 ("The old manuscript was **fragile** and torn.", ["easily broken", "strong", "new", "heavy"],
  "'Fragile' means easily broken or damaged."),
 ("The speaker gave a **concise** summary.", ["short and clear", "very long", "confusing", "false"],
  "'Concise' means short and clear."),
 ("Floods caused **tremendous** damage to the crops.", ["very great", "very little", "no", "slight"],
  "'Tremendous' means very great in amount or degree."),
 ("The scientist was praised for her **remarkable** discovery.", ["worthy of notice", "ordinary", "doubtful", "useless"],
  "'Remarkable' means worthy of notice, extraordinary."),
]

GMCQ = [
 ("Choose the correct sentence.", ["Neither of the answers is correct.", "Neither of the answers are correct.", "Neither of the answer are correct.", "Neither of the answers were correct."],
  "'Neither of' takes a singular verb, so 'is correct'."),
 ("The antonym of 'scarce' is:", ["plentiful", "rare", "few", "empty"], "'Scarce' means in short supply; its opposite is 'plentiful'."),
 ("He apologized ___ his mistake.", ["for", "to", "with", "about of"], "We 'apologize for' a mistake."),
 ("'The work was finished by the workers.' This sentence is in the:", ["passive voice", "active voice", "future tense", "imperative"],
  "The subject receives the action, so it is passive voice."),
 ("Identify the conjunction: 'He was tired, yet he kept working.'", ["yet", "he", "working", "tired"], "'Yet' joins the two clauses, so it is a conjunction."),
 ("The correctly spelled word is:", ["necessary", "neccessary", "necesary", "necessery"], "The correct spelling is 'necessary'."),
]

DIRECT = [
 ("She has completed the project. (Change into passive voice)", "The project has been completed by her."),
 ("He said, \"I will help you tomorrow.\" (Change into indirect speech)", "He said that he would help me the next day."),
 ("They were playing football. (Change into interrogative)", "Were they playing football?"),
 ("If you study hard, you will succeed. (Identify the type of conditional)", "It is a first conditional sentence."),
 ("The weather is pleasant today. (Change into exclamatory)", "How pleasant the weather is today!"),
 ("the earth revolves around the sun (Insert capital letters and a full stop)", "The earth revolves around the sun."),
 ("This is the ___ (good) book I have read. (Use the correct degree)", "This is the best book I have read."),
 ("He is intelligent ___ hardworking. (Fill with a suitable conjunction)", "He is intelligent as well as hardworking."),
 ("The train had left before we reached the station. (Name the tense of 'had left')", "Past perfect tense."),
 ("Honesty is the best policy. (Change into a negative sentence without changing the meaning)", "No policy is better than honesty."),
 ("Everybody ___ (respect) an honest person. (Fill with the correct verb)", "Everybody respects an honest person."),
 ("Open the door. (Change into passive voice)", "Let the door be opened."),
 ("She sings well. (Add a question tag)", "She sings well, doesn't she?"),
 ("The boys have done their work. (Change into negative)", "The boys have not done their work."),
]

WORDS = ["in the long run", "to make up for", "a blessing in disguise", "to keep an eye on", "bring about",
         "turn down", "get along with", "at the eleventh hour", "to burn the midnight oil", "call off"]

PASSAGES = [
 ("Forests are often called the lungs of the Earth. Like our lungs, they take in carbon dioxide and give out oxygen, "
  "which keeps the air fit to breathe. Forests are also the home of countless animals, birds and insects, and they "
  "protect the soil from being washed away by rain. The roots of trees hold the soil firmly and help rainwater soak "
  "into the ground, which keeps rivers and wells full. Sadly, people cut down forests for wood and farmland, and this "
  "causes floods, loss of wildlife and a rise in temperature. It is therefore our duty to protect the forests and to "
  "plant new trees wherever we can.",
  ["Why are forests called the lungs of the Earth?",
   "In what two ways do forests protect the soil and water?",
   "What harm is caused by cutting down forests?",
   "According to the passage, what is our duty?",
   "Suggest a suitable title for the passage."],
  "1) Because, like lungs, they take in carbon dioxide and give out oxygen, keeping the air fit to breathe. "
  "2) The roots of trees hold the soil firmly so it is not washed away, and they help rainwater soak into the ground, "
  "keeping rivers and wells full. 3) It causes floods, loss of wildlife and a rise in temperature. 4) To protect the "
  "forests and plant new trees wherever we can. 5) 'Forests' or 'The Importance of Forests'."),
]

TRANS = [
 ("Knowledge is a light that removes the darkness of ignorance. A person who seeks knowledge is respected everywhere. "
  "We should read good books and learn something useful every day, for knowledge is a treasure that never decreases by sharing.",
  "علم ایک روشنی ہے جو جہالت کا اندھیرا دور کرتی ہے۔ جو شخص علم حاصل کرتا ہے اس کی ہر جگہ عزت کی جاتی ہے۔ "
  "ہمیں اچھی کتابیں پڑھنی چاہئیں اور روزانہ کوئی کارآمد بات سیکھنی چاہیے، کیونکہ علم ایک ایسا خزانہ ہے جو بانٹنے سے کبھی کم نہیں ہوتا۔"),
 ("Discipline is very important in our lives. A disciplined student uses his time well, respects his teachers and "
  "finishes his work on time. Nations that follow discipline make rapid progress, while those that ignore it fall behind.",
  "نظم و ضبط ہماری زندگی میں بہت اہم ہے۔ ایک بااصول طالب علم اپنے وقت کو اچھی طرح استعمال کرتا ہے، اپنے اساتذہ کا احترام کرتا ہے "
  "اور اپنا کام وقت پر مکمل کرتا ہے۔ جو قومیں نظم و ضبط اختیار کرتی ہیں وہ تیزی سے ترقی کرتی ہیں، اور جو اسے نظر انداز کرتی ہیں وہ پیچھے رہ جاتی ہیں۔"),
]

STORIES = ["Write a story with the moral 'Pride goes before a fall'.",
           "Write a story with the moral 'Where there is a will, there is a way'."]
LETTERS = ["Write a letter to the editor of a newspaper about the problem of load-shedding in your area.",
           "Write a letter to your friend congratulating him on his success in the examination."]
ESSAYS = ["Write ten sentences about 'Science in the Service of Man'.",
          "Write ten sentences about 'The Value of Time'.",
          "Write ten sentences about 'My Aim in Life'."]
