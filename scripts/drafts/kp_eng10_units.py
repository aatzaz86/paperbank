# -*- coding: utf-8 -*-
"""KP (KPTBB Peshawar) English 10 — textbook lessons: short questions (qa) and word-meaning MCQs.
Book: A Textbook of English, Grade 10, Khyber Pakhtunkhwa Textbook Board, Peshawar (National Curriculum 2006).
Questions written in our own words from the lessons; never copied. English-only task-engine subject.
Units: 1 Simplicity and Humility of Hazrat Muhammad (PBUH), 2 The Champions, 3 Dreams, 4 Population Growth and
its Impact on Environment, 5 The Great Masjid of Cordoba and Iqbal, 6 In Spite of War, 7 The Aged Mother,
8 Women's Role in the Pakistan Movement.
  MCQ:   M(kind, ch, q, [options], a_index)
  SHORT: S(kind, ch, q, ans)
"""

def M(kind, ch, q, o, a, why=""):
    return dict(kind=kind, ch=ch, page=0, q=q, o=o, a=a, why=why)

def S(kind, ch, q, ans, **kw):
    d = dict(kind=kind, ch=ch, page=0, q=q, ans=ans); d.update(kw); return d

QA = [
 # Unit 1 — Simplicity and Humility of Hazrat Muhammad (PBUH)
 S("qa", 1, "How did the Holy Prophet (PBUH) show simplicity in his daily life?",
   "The Holy Prophet (PBUH) lived a very simple life: he wore plain clothes, ate simple food, sat on the ground, mended his own shoes and clothes, and never took pride in his high position. He disliked show and extravagance."),
 S("qa", 1, "Give an example of the humility of the Holy Prophet (PBUH).",
   "The Holy Prophet (PBUH) was extremely humble: he shared in the work of his companions, helped in digging the trench, greeted children and the poor, never let anyone stand up for him out of pride, and treated servants and the weak with kindness and respect."),
 S("qa", 1, "What lesson do we learn from the simple life of the Holy Prophet (PBUH)?",
   "We learn that true greatness lies in simplicity and humility, not in wealth or show. We should live modestly, avoid pride and waste, respect others whatever their rank, and serve the poor and the weak."),
 # Unit 2 — The Champions
 S("qa", 2, "Who were the two friends in the story 'The Champions'?",
   "The two friends were young boxers from the same neighbourhood who had grown up together and were close companions. They became rivals only in the boxing ring, where they had to fight each other for the championship."),
 S("qa", 2, "What problem did the two friends face before the fight?",
   "Although they were best friends, they had to fight each other in the championship bout. Each wanted to win, yet neither wanted to hurt or lose the friendship of the other, so they faced the difficult conflict between friendship and competition."),
 S("qa", 2, "What is the main lesson of the lesson 'The Champions'?",
   "The main lesson is that true sportsmanship means giving your best in a fair contest while still respecting and valuing your opponent; friendship and healthy competition can go together, and winning should never destroy human relations."),
 # Unit 3 — Dreams (theme only; poem not reproduced)
 S("qa", 3, "What is the central theme of the poem 'Dreams'?",
   "The central theme of the poem is the importance of holding on to one's dreams and ambitions. It teaches that dreams give life meaning, hope and direction, and that a life without dreams becomes empty and lifeless."),
 S("qa", 3, "Why, according to the poem, should we hold fast to our dreams?",
   "According to the poem we should hold fast to our dreams because they give purpose and energy to life. Without dreams a person loses hope and the will to strive, and life becomes dull and barren, like a field of frozen snow."),
 S("qa", 3, "What does the poet compare a life without dreams to?",
   "The poet suggests that a life without dreams is like a bird that cannot fly (a broken-winged bird) and like a cold, barren field, i.e. something helpless and lifeless; dreams are what keep life moving and full of hope."),
 # Unit 4 — Population Growth and its Impact on Environment
 S("qa", 4, "What is meant by population growth?",
   "Population growth is the increase in the number of people living in an area or a country over a period of time. Rapid population growth means that the number of people rises faster than the resources available for them."),
 S("qa", 4, "How does rapid population growth affect the environment?",
   "Rapid population growth puts great pressure on the environment: it leads to cutting of forests, more pollution of air and water, shortage of clean water and food, overcrowding in cities, and the fast using up of natural resources."),
 S("qa", 4, "Suggest any two ways to control population growth.",
   "Population growth can be controlled by spreading education, especially for women, by creating awareness about family planning, by improving health facilities, and by raising the living standard of people so that families choose to be smaller (any two)."),
 # Unit 5 — The Great Masjid of Cordoba and Iqbal
 S("qa", 5, "What is the Great Masjid of Cordoba famous for?",
   "The Great Masjid of Cordoba in Spain is famous for its magnificent architecture, its forest of beautiful arches and pillars, and as a grand symbol of the glory and artistic achievement of Muslim rule in Spain."),
 S("qa", 5, "Why did the mosque of Cordoba inspire Allama Iqbal?",
   "The mosque of Cordoba inspired Iqbal because it reminded him of the greatness, faith and love of the Muslims who built it. It moved him so deeply that he wrote his famous poem on it, seeing in it the power of true faith and devotion."),
 S("qa", 5, "What does the Masjid of Cordoba symbolise for Muslims?",
   "For Muslims the Masjid of Cordoba symbolises their rich history, their contribution to art and learning, and the heights that a nation can reach through faith, unity and hard work; it is a source of pride and inspiration."),
 # Unit 6 — In Spite of War (theme only; poem not reproduced)
 S("qa", 6, "What is the central idea of the poem 'In Spite of War'?",
   "The central idea of the poem is hope and optimism: even in the darkness and suffering of war, the beauty of life and nature continues, and the human spirit must keep faith, courage and hope instead of giving in to despair."),
 S("qa", 6, "What message of hope does the poet give in 'In Spite of War'?",
   "The poet's message is that in spite of the destruction and sorrow caused by war, we must not lose heart. Life, beauty and love go on; we should keep our spirits high, look for the good that remains, and hold on to hope."),
 S("qa", 6, "How does nature continue 'in spite of war'?",
   "The poet points out that even while war brings death and ruin, nature carries on as before: the sun still rises, flowers still bloom, birds still sing and seasons still change, reminding us that life and beauty are stronger than destruction."),
 # Unit 7 — The Aged Mother
 S("qa", 7, "What cruel order had the ruler given in 'The Aged Mother'?",
   "The ruler had given a cruel order that all very old people should be left in the mountains to die, because he thought the aged were useless. A young farmer, however, could not bear to abandon his old mother."),
 S("qa", 7, "How did the old mother help her son find the way back?",
   "As her son carried her up the mountain, the wise old mother quietly broke small twigs from the trees and dropped them along the path, so that her son could follow the trail of twigs and find his way safely back home."),
 S("qa", 7, "What lesson does 'The Aged Mother' teach us?",
   "The story teaches that the elderly are not useless; their experience and wisdom are valuable. It teaches us to love, respect and care for our old parents and elders, for their guidance can save us in times of difficulty."),
 # Unit 8 — Women's Role in the Pakistan Movement
 S("qa", 8, "What role did women play in the Pakistan Movement?",
   "Women played an active and important role in the Pakistan Movement: they took part in meetings, processions and the civil disobedience movement, spread awareness, collected funds, and stood beside the men in the struggle for a separate homeland."),
 S("qa", 8, "Name any two women who took part in the Pakistan Movement.",
   "Famous women of the Pakistan Movement include Fatima Jinnah, Begum Ra'ana Liaquat Ali Khan, Begum Salma Tassaduq Hussain and Lady Abdullah Haroon (any two); they worked tirelessly for the cause of Pakistan."),
 S("qa", 8, "Why is the role of women in the Pakistan Movement important for us today?",
   "Their role is important because it shows that women can take part fully in national life and serve their country. It inspires today's women to get education and play their part in the progress of Pakistan."),
]

MEANING = [
 M("meaning", 1, "The word 'humility' means:", ["humbleness", "pride", "anger", "wealth"], 0),
 M("meaning", 1, "The word 'simplicity' means:", ["plainness", "luxury", "cleverness", "fear"], 0),
 M("meaning", 2, "The word 'champion' means:", ["winner", "loser", "coward", "spectator"], 0),
 M("meaning", 2, "The word 'rival' means:", ["opponent", "friend", "helper", "teacher"], 0),
 M("meaning", 3, "The word 'dream' means:", ["ambition", "sleep only", "fear", "quarrel"], 0),
 M("meaning", 3, "The word 'barren' means:", ["unproductive", "fertile", "green", "crowded"], 0),
 M("meaning", 4, "The word 'environment' means:", ["surroundings", "building", "machine", "language"], 0),
 M("meaning", 4, "The word 'resources' means:", ["useful supplies", "problems", "crowds", "diseases"], 0),
 M("meaning", 5, "The word 'magnificent' means:", ["splendid", "ordinary", "ugly", "tiny"], 0),
 M("meaning", 5, "The word 'inspire' means:", ["encourage", "discourage", "forbid", "destroy"], 0),
 M("meaning", 6, "The word 'optimism' means:", ["hopefulness", "sadness", "fear", "anger"], 0),
 M("meaning", 6, "The word 'despair' means:", ["hopelessness", "joy", "courage", "wealth"], 0),
 M("meaning", 7, "The word 'aged' means:", ["very old", "very young", "healthy", "clever"], 0),
 M("meaning", 7, "The word 'wisdom' means:", ["good sense", "foolishness", "weakness", "wealth"], 0),
 M("meaning", 8, "The word 'struggle' means:", ["hard effort", "rest", "sleep", "play"], 0),
 M("meaning", 8, "The word 'awareness' means:", ["knowledge", "ignorance", "fear", "silence"], 0),
]

MCQ = MEANING
SHORT = QA
