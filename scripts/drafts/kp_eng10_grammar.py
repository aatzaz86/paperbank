# -*- coding: utf-8 -*-
"""KP (KPTBB Peshawar) English 10 — grammar/verb MCQs, comprehension passages, translations, letters and stories
are reused from the (class-agnostic) English 9 grammar bank; the poetry section uses a public-domain poem,
"A Psalm of Life" by Henry Wadsworth Longfellow (unit 9 = Poetry), so no copyrighted textbook poem is reproduced.
"""
import kp_eng9_grammar as g


def S(kind, ch, q, ans, **kw):
    d = dict(kind=kind, ch=ch, page=0, q=q, ans=ans); d.update(kw); return d


# ---- A Psalm of Life (public domain, H. W. Longfellow) — stanzas for paraphrase + questions ----
PSALM = [
 "Tell me not, in mournful numbers,\n  Life is but an empty dream!\nFor the soul is dead that slumbers,\n  And things are not what they seem.",
 "Life is real! Life is earnest!\n  And the grave is not its goal;\nDust thou art, to dust returnest,\n  Was not spoken of the soul.",
 "Lives of great men all remind us\n  We can make our lives sublime,\nAnd, departing, leave behind us\n  Footprints on the sands of time.",
 "Let us, then, be up and doing,\n  With a heart for any fate;\nStill achieving, still pursuing,\n  Learn to labour and to wait.",
]

STANZA = [S("stanza", 9, t, "Reference: 'A Psalm of Life' by H. W. Longfellow. Paraphrase in simple English; restate the poet's meaning in your own words.",
            title=f"A Psalm of Life (stanza {i})") for i, t in enumerate(PSALM, 1)]

POEMQ = [
 S("poemq", 9, PSALM[0],
   "(i) The main idea is that the poet rejects the sad view that life is only an empty dream. "
   "(ii) He says that such a view belongs to a soul that is spiritually asleep ('slumbers'). "
   "(iii) 'Mournful numbers' means sad verses or sorrowful songs. "
   "(iv) 'Things are not what they seem' means life has a deeper, real meaning beyond its dull surface.",
   qs=["What is the main idea of this stanza?", "To whom does the view 'life is an empty dream' belong?",
       "What is meant by 'mournful numbers'?", "Explain the line 'things are not what they seem'."],
   title="A Psalm of Life (stanza 1)"),
 S("poemq", 9, PSALM[1],
   "(i) The main idea is that life is real and serious and has a higher purpose than the grave. "
   "(ii) 'Life is earnest' means life is serious and meaningful, to be lived with purpose. "
   "(iii) 'The grave is not its goal' means the end of the body is not the real aim of life. "
   "(iv) The last lines mean that the saying 'dust to dust' is true only of the body, not of the soul, which lives on.",
   qs=["What is the main idea of this stanza?", "What is meant by 'Life is earnest'?",
       "Explain 'the grave is not its goal'.", "What do the last two lines tell us about the soul?"],
   title="A Psalm of Life (stanza 2)"),
 S("poemq", 9, PSALM[2],
   "(i) The main idea is that the lives of great people show us that we too can make our lives noble and leave a lasting mark. "
   "(ii) 'Make our lives sublime' means to make our lives noble, great and inspiring. "
   "(iii) 'Footprints on the sands of time' means the lasting good influence or achievements we leave behind in history. "
   "(iv) The stanza teaches us to live a purposeful life so that we are remembered for our good deeds.",
   qs=["What is the main idea of this stanza?", "What is meant by 'make our lives sublime'?",
       "Explain 'footprints on the sands of time'.", "What lesson does this stanza give us?"],
   title="A Psalm of Life (stanza 3)"),
 S("poemq", 9, PSALM[3],
   "(i) The main idea is a call to be active and keep working bravely whatever happens. "
   "(ii) 'Be up and doing' means to get up and work hard, not to waste time. "
   "(iii) 'With a heart for any fate' means to face whatever comes with courage. "
   "(iv) 'Learn to labour and to wait' means to work hard and be patient for the results.",
   qs=["What is the main idea of this stanza?", "What is meant by 'be up and doing'?",
       "Explain 'with a heart for any fate'.", "What does 'learn to labour and to wait' mean?"],
   title="A Psalm of Life (stanza 4)"),
]

# ---- Grade-10 composition and grammar topics (reused generic content) ----
# Forms of verbs + Parts of Speech MCQs come from the English 9 grammar bank.
# Essay/Paragraph writing, Direct & Indirect Speech (narration), Pair of Words, and translation of
# an Urdu paragraph into English come from the shared (class-agnostic) grammar-and-composition bank.
import eng10_grammar as pg  # noqa: E402

NARR = [S("narration", 0, d, i) for d, i in pg.NARR]
PAIR = [S("pair", 0, p, "Sentences will vary; each word must be used correctly.") for p in pg.PAIRS]
URDU_P = [S("urdu_para", 0, u, e) for u, e in pg.URDU_P]

MCQ = g.GRAMMAR + g.VERB
SHORT = STANZA + POEMQ + g.PASSAGES + pg.ESSAY + pg.PARAGRAPH + NARR + PAIR + URDU_P
