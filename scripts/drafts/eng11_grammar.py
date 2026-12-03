# Class 11 English, unit 0 = English Grammar and Composition 11-12 (PECTAA): letters, applications, stories, pairs of words, essays.
# ALP 1239 model paper: Q5 letter OR application, Q6 story on a moral lesson (two topics), Q7(c) 5 of 8 pairs, Q8 essay for foreign /
# English-medium candidates instead of translation.

def S(kind, q, ans):
    return dict(kind=kind, ch=0, sec="0", page=1, q=q, ans=ans)

W = "Answers will vary; check format, content, organisation and language."

LETTER_T = [
 "Write a letter to your father requesting him to allow you to join the educational tour.",
 "Write a letter to your mother telling her about your hostel life.",
 "Write a letter to your friend congratulating him on his success in the examination.",
 "Write a letter to your younger brother advising him to take part in games.",
 "Write a letter to your father asking him to send you some extra money for books.",
 "Write a letter to your friend inviting him to spend the summer vacation with you.",
 "Write a letter to your sister about the importance of time.",
 "Write a letter to your friend condoling the death of his father.",
 "Write a letter to your friend describing a visit to a historical place.",
 "Write a letter to your mother who is worried about your health.",
 "Write a letter to your friend thanking him for the birthday gift he sent you.",
 "Write a letter to your younger brother advising him to avoid bad company.",
 "Write a letter to the editor of a newspaper about the problem of load-shedding in your area.",
 "Write a letter to the editor of a newspaper about the shortage of clean drinking water in your town.",
 "Write a letter to the editor of a newspaper about the dangers of air pollution in big cities.",
 "Write a letter to your friend about the importance of planting trees.",
]
APP_T = [
 "Write an application to the principal of your college for full fee concession.",
 "Write an application to the principal of your college for sick leave.",
 "Write an application to the principal of your college for a character certificate.",
 "Write an application to the principal of your college for the issuance of a college leaving certificate.",
 "Write an application to the principal of your college requesting him to arrange a study tour.",
 "Write an application to the principal of your college for remission of fine.",
 "Write an application to the principal of your college for leave to attend your sister's wedding.",
 "Write an application to the principal of your college for change of section.",
 "Write an application to the principal of your college requesting him to provide clean drinking water in the college.",
 "Write an application to the principal of your college for permission to set up a science club.",
 "Write an application to the Deputy Commissioner of your district about the bad condition of the roads in your area.",
 "Write an application to the principal of your college for a scholarship.",
]
STORY_T = ["Honesty is the Best Policy", "Union is Strength", "A Friend in Need is a Friend Indeed", "Greed is a Curse",
           "Pride Has a Fall", "Haste Makes Waste", "All That Glitters is not Gold", "As You Sow, So Shall You Reap",
           "Slow and Steady Wins the Race", "Where There is a Will, There is a Way", "Do Good and Have Good",
           "Tit for Tat", "Unity is Strength", "God Helps Those Who Help Themselves", "Look Before You Leap",
           "Little Knowledge is a Dangerous Thing"]
PAIRS = ["die, dye", "waste, waist", "principal, principle", "sight, site", "canvas, canvass", "bored, board", "elicit, illicit", "naval, navel",
         "accept, except", "advice, advise", "affect, effect", "allusion, illusion", "beside, besides", "berth, birth", "complement, compliment",
         "council, counsel", "desert, dessert", "eminent, imminent", "ensure, insure", "fair, fare", "formally, formerly", "human, humane",
         "industrial, industrious", "lose, loose", "personal, personnel", "precede, proceed", "stationary, stationery", "weather, whether",
         "access, excess", "alter, altar", "brake, break", "cite, site", "coarse, course", "dairy, diary", "emigrant, immigrant",
         "eligible, illegible", "faint, feint", "hoard, horde", "heal, heel", "later, latter", "moral, morale", "peace, piece",
         "plain, plane", "pray, prey", "quiet, quite", "role, roll", "sole, soul", "steal, steel", "suit, suite", "vain, vein",
         "wander, wonder", "tail, tale", "credible, creditable", "deceased, diseased", "beach, beech", "check, cheque"]
ESSAY_T = ["Village Life", "The Importance of Clean Water", "Global Warming", "My Ideal Personality", "The Role of Youth in Nation-Building",
           "Hazrat Muhammad (PBUH) as a Model of Character", "Quaid-e-Azam", "Allama Muhammad Iqbal", "Science and Technology",
           "Patriotism", "Pollution", "Uses and Abuses of the Mobile Phone", "Hard Work is the Key to Success", "Dignity of Labour",
           "Value of Time", "Tolerance", "Education of Women", "Social Media", "Climate Change in Pakistan", "A Visit to a Hill Station"]

SHORT = ([S("letter", t, W) for t in LETTER_T] + [S("application", t, W) for t in APP_T]
         + [S("story", f"“{t}”", W) for t in STORY_T]
         + [S("pair", p, "Sentences will vary; each word must be used correctly.") for p in PAIRS]
         + [S("essay", t, "Answers will vary; check introduction, body, conclusion, content and language.") for t in ESSAY_T])
MCQ = []
