# -*- coding: utf-8 -*-
"""Explanations for Punjab Class 10 English MCQs. The verb-tense and grammar items are identical to Class 9, so their
explanations are reused from why_punjab-9-english.json; the 'g' items (figures of speech, phrases, etc.) are new."""
import json, subprocess

G10 = [
 "A simile compares two things using 'as' or 'like' ('as brave as a lion').",
 "A metaphor calls one thing another directly, without 'as' or 'like' (time = a thief).",
 "Personification gives human qualities (whispering) to a non-human thing (the wind).",
 "Hyperbole is a deliberate exaggeration for effect ('a million times').",
 "An oxymoron puts two opposite words together ('deafening' and 'silence').",
 "Onomatopoeia is a word that imitates the sound it names ('sizzled').",
 "'Break the ice' is an idiom meaning to start a conversation and ease the tension.",
 "A well-known saying that gives advice or a truth is a proverb.",
 "The noun form of the verb 'decide' is 'decision'.",
 "The adjective form of the noun 'beauty' is 'beautiful'.",
 "The verb form of the noun 'strength' is 'strengthen' (to make strong).",
 "This prepositional phrase describes the noun 'girl', so it is an adjectival (adjective) phrase.",
 "'Lingua franca' (a shared common language) names a thing, so it works as a noun.",
 "The phrase tells how she sang, so it is an adverbial phrase.",
 "The connotative meaning is the feeling a word carries beyond its literal (dictionary) meaning.",
 "A preposition made of more than one word ('in front of') is a compound preposition.",
 "'According to' is several words acting as one preposition, so it is a compound preposition.",
 "'In spite of' means 'despite' and shows contrast — it stayed although it was cold.",
 "A rhetorical question is asked for effect, not to get a real answer.",
 "'Damages' names an action here, so it is a verb.",
 "'But' shows contrast — tired, yet he kept working.",
 "'However', 'moreover' and 'therefore' link ideas between sentences, so they are transitional devices.",
 "'Because' introduces the reason for staying at home.",
 "'Environmental' describes the noun 'protection', so it is an adjective.",
 "A general scientific truth uses the simple present tense.",
 "'Have organized' (have + past participle) is the present perfect tense.",
 "The appositive 'the capital' is correctly set off with a comma on each side.",
 "'Truth' names a thing or idea (what he speaks), so it is a noun.",
 "Subject (I) + Verb (took) + Object (the one...) is the S + V + O pattern.",
 "A main clause with a dependent clause ('Because...') makes a complex sentence.",
]

key = "punjab-10-english"
eng9 = json.load(open("scripts/drafts/why_punjab-9-english.json", encoding="utf-8"))
bank = json.load(open(f"src/data/banks/{key}.json", encoding="utf-8"))
out, gi = {}, 0
for m in bank["mcq"]:
    if m["sec"] in ("verb", "grammar"):
        assert m["q"] in eng9, "missing in eng9: " + m["q"]
        out[m["q"]] = eng9[m["q"]]
    elif m["sec"] == "g":
        out[m["q"]] = G10[gi]; gi += 1
assert gi == len(G10), f"{gi} g-items but {len(G10)} whys"
json.dump(out, open(f"scripts/drafts/why_{key}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(subprocess.run(["python3", "scripts/apply_whys.py", key], capture_output=True, text=True).stdout.strip())
