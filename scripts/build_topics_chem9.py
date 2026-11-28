"""Topics (textbook sections) of the Class 9 Chemistry book (PCTB, new curriculum), with ALP 2026-27 removals marked.
Page = printed page number (PDF page - 4). 'R' sections are the removed part of a section that is otherwise in the syllabus."""
import json
X = "removed"
T = {
 1: [("1.1","What is chemistry? (branches of chemistry)",2),("1.2","States of matter",4,X),("1.3","Element, compound and mixture",6),("1.4","Allotropic forms of substances",8,X),
     ("1.5","Differences between elements, compounds and mixtures",9),("1.6","Solution, colloid and suspension",10),("1.7","Unsaturated and saturated solutions",11),
     ("1.8","Effect of temperature on solubility",11,X)],
 2: [("2.1","Structure of the atom (particles, models, shells)",19),("2.2","Atomic number and mass number",22),("2.3","Isotopes and their masses",24),
     ("2.3R","Radioactive isotopes and their uses",25,X),("2.4","Relative atomic mass",26)],
 3: [("3.1","Why do atoms form chemical bonds?",33),("3.2","Ionic bond",33),("3.2.2","Covalent bond",36),("3.2.3","Coordinate covalent bond",39),
     ("3.3","Metallic bond",41),("3.4","Electropositive character of metals",43),("3.5","Electronegative character of non-metals",43),
     ("3.6","Properties of ionic and covalent compounds",44,X),("3.7","Intermolecular forces of attraction",44),("3.8","Nature of bonding and properties",46,X)],
 4: [("4.1","Chemical formula",53),("4.2","Empirical formula",53),("4.3","Formulas of binary ionic compounds",54),("4.4","Formulas of compounds (radicals, valency)",55),
     ("4.5","Molecular formula from structural formula",56),("4.6","Avogadro's number",57),("4.7","The mole and molar mass",58),
     ("4.8","Chemical equations and chemical reactions",60),("4.9","Calculations based on chemical equations",61)],
 5: [("5.1","System and surroundings",68),("5.2","Enthalpy",69),("5.3","Exothermic and endothermic reactions",70),
     ("5.3R","Uses of exothermic reactions; bond breaking and bond making energy",71,X),("5.4","How does a reaction take place? (activation energy)",75),
     ("5.5","Aerobic and anaerobic respiration",77)],
 6: [("6.1","Reversible and irreversible changes",83),("6.2","Dynamic equilibrium",85),("6.3","Changing the conditions of a reaction",86,X)],
 7: [("7.1","Acids and bases",93),("7.2","Arrhenius concept of acids and bases",95),("7.3","Bronsted-Lowry concept of acids and bases",98),
     ("7.4","Properties of acids and bases",100),("7.5","Acid rain and its effects",102,X)],
 8: [("8.1","Modern periodic table",105),("8.2","Salient features of the modern periodic table",106),("8.3","Similarities in chemical properties of elements",109),
     ("8.4","Variation of periodic properties (atomic radius, ionization energy, electron affinity, electronegativity)",110),("8.5","Metallic character and reactivity",114,X)],
 9: [("9.1","Properties of Group 1 elements",120),("9.2","Properties of Group 17 elements",121),("9.3","Transition elements",122),("9.4","Noble gases",123),
     ("9.5","Physical properties of metals and non-metals",124,X)],
 10: [("10.1","Composition of the atmosphere",131),("10.2","Air pollutants",131),("10.3","Acid rain",134),("10.4","Global warming (greenhouse effect)",136,X),
      ("10.5","Strategies to reduce environmental issues",139,X)],
 11: [("11.1","Hydrocarbons",146),("11.2","Alkanes (formulas, naming, isomers)",147),("11.3","Preparation of alkanes",150),("11.4","Important reactions of alkanes",151,X)],
}
out = {"book": "Chemistry 9 (PCTB, new curriculum; 2025-26 English medium edition)",
       "note": "Chapters 12 and 13 are removed completely for 2027. 2.3R and 5.3R are removed parts of sections 2.3 and 5.3.",
       "chapters": {str(c): [{"sec": t[0], "label": t[0].rstrip("R"), "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-9-chemistry.json", "w"), indent=1)
print(sum(len(v) for v in T.values()), "topics,", sum(1 for v in T.values() for t in v if len(t) > 3), "removed")
