# -*- coding: utf-8 -*-
"""Explanations for the empty-'why' grammar (mostly preposition) MCQs of Punjab Class 12 English, in bank order.
Items that already have a 'why' (vocabulary and other grammar) are left unchanged."""
import json, subprocess

WHYS = [
 "'Message of' takes 'of' — the message about/belonging to Islam.",
 "'Pelt with' takes 'with' to show what is thrown.",
 "'From' shows the place a person originally belongs to.",
 "'Complain of' uses 'of' when stating what one suffers from.",
 "'Prefer X to Y' always takes 'to'.",
 "'On foot' is the fixed phrase for walking.",
 "'Take pity on' takes 'on'.",
 "'To' shows the blood reached down as far as his shoes.",
 "'With' shows possession — anyone who has an internet connection.",
 "'Them' is the object pronoun referring back to the learners.",
 "'Add to' takes 'to'.",
 "'Without' means 'not having'; 'not without' means they do have challenges.",
 "'On' is used with platforms and media (on Twitter).",
 "'Filter/separate X from Y' takes 'from'.",
 "'Lead to' takes 'to' to show a result.",
 "'Away' shows distance — the world is only a click away.",
 "'Too + adjective + to + verb' uses 'to' (too busy to climb).",
 "'Swing on' takes 'on'.",
 "'From' shows the point one swings or hangs from.",
 "'In the shade' is the fixed phrase.",
 "'In the city' shows the place where they are sold.",
 "'Away from' takes 'from'.",
 "'Good for + -ing' shows purpose (good for sitting).",
 "'For' is used with a length of time (for a long time).",
 "'And' joins the two passengers — Ourselves and Immortality.",
 "'At' marks the time or point (strove at recess).",
 "'Before' here means 'in front of' the house.",
 "'Toward' shows direction (heads toward Eternity).",
 "'In the Ground' shows position.",
 "'Come to' takes 'to' (no harm could come to it).",
 "'At the side' shows position.",
 "'For + noun + to + verb' shows purpose (the way for a house to open).",
 "'In the middle of' is the fixed phrase.",
 "'Under' shows position beneath the pine trees.",
 "'Daughters of' takes 'of' to show the relationship.",
 "'On' shows resting on a surface (on a drain-pipe).",
 "'Made from' shows the material something is made of.",
 "'In the arms' is the fixed phrase.",
 "'To' is used in this set phrase from the passage (made to his mistress' eyebrow).",
 "'In the cannon's mouth' shows position.",
 "'On (the) nose' shows position (spectacles on nose).",
 "'To school' shows the destination.",
 "'Toward' shows the direction of scanning (toward the northeast).",
 "'Rain on' takes 'on'.",
 "'In the middle of' is the fixed phrase.",
 "'In his career' shows the period of time.",
 "'Through the mail' shows the means of sending.",
 "'For' shows the purpose or reason (for an act of charity).",
 "'In an envelope' shows location.",
 "'With' shows the instrument or means (with a blow of his fist).",
 "'Into' shows movement inside (feet into sandals).",
 "'Toward' shows direction (toward the box).",
 "'Splash of' takes 'of'.",
 "In the passive, 'followed by' takes 'by' for the doer.",
 "'To the east' shows direction.",
 "'Toward' shows direction (hand went toward the scorpion).",
]

key = "punjab-12-english"
bank = json.load(open(f"src/data/banks/{key}.json", encoding="utf-8"))
targets = [m for m in bank["mcq"] if m["sec"] == "g" and not (m["why"] or "").strip()]
assert len(WHYS) == len(targets), f"{len(WHYS)} whys but {len(targets)} targets"
out = {m["q"]: WHYS[i] for i, m in enumerate(targets)}
assert len(out) == len(targets), "duplicate target question text"
json.dump(out, open(f"scripts/drafts/why_{key}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(subprocess.run(["python3", "scripts/apply_whys.py", key], capture_output=True, text=True).stdout.strip())
