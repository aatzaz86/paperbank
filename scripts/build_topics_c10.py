"""Topics of the Class 10 Chemistry book (PECTAA 2026-27 English medium), with ALP 2026-27 (Notification 1266) removals marked.
Page = printed page number. Some section names are short forms where the scan hid the heading. x.0 = chapter introduction."""
import json
X = "removed"
T = {
 14: [("14.1","Kinetic particle theory and internal energy",1),("14.2","Interconversion of physical states",2),("14.3","Heating and cooling curves",4,X),
      ("14.4","Evaporation and boiling",6),("14.5","Sublimation and deposition",7),("14.6","Applications of sublimation",8),
      ("14.7","Kinetic theory and the gas laws",9),("14.8","Diffusion",11),("14.9","Diffusion of medicines in the human body",12,X)],
 15: [("15.1","Molar volume of gases",16),("15.2","Concentration of a solution",17),("15.3","Concentration from titration data",19),
      ("15.4","Percentage composition by mass",20),("15.5","Empirical and molecular formula; calculations from equations",22),
      ("15.6","Limiting reactant",25,X),("15.7","Yield and percentage purity",27,X)],
 16: [("16.1","Oxidation numbers",32),("16.2","Formulas using oxidation numbers",34),("16.3","Formulas using ionic charges",34),
      ("16.4","Oxidation and reduction",36),("16.5","Oxidation-reduction reactions",38,X),("16.6","Electrolysis",39),
      ("16.7","Electrolysis of brine",40),("16.8","Electrolysis of dilute and concentrated metal halides",41,X),
      ("16.9","Electrolysis of concentrated metal halides",43,X),("16.10","Electrolysis of molten lead(II) chloride",44,X),
      ("16.11","Electrolysis of dilute sulphuric acid",44,X),("16.12","Electrolysis of copper sulphate",45,X),("16.13","Fuel cells",45),
      ("16.14","Corrosion",47,X),("16.15","Electroplating",48),("16.16","Galvanic cells (Daniell cell)",50),
      ("16.17","Order of reactivity from voltage data",52,X)],
 17: [("17.1","Collision theory of reaction rate",55),("17.2","Change in mass during a reaction",57,X),("17.3","Change in temperature during a reaction",58,X),
      ("17.4","Factors affecting the rate of reaction",59,X),("17.5","Chemical kinetics in the food industry",63,X)],
 18: [("18.1","Arrangement of ions in salts",68),("18.2","Melting points of ionic compounds",68),("18.3","Conduction of electricity by ionic compounds",69),
      ("18.4","Soluble and insoluble salts",69),("18.5","Preparation of soluble salts (titration)",70),("18.5R","Acids with insoluble bases",71,X)],
 19: [("19.1","Ammonia (Haber process)",75),("19.2","Sulphuric acid (Contact process)",76,X),("19.3","Oxides",78),("19.4","Metals",80),
      ("19.5","Reactivity series of metals",82,X),("19.6","Oxides of nitrogen and air pollution",82,X)],
 20: [("20.1","Test for water",88),("20.2","Purity of water",88),("20.3","Distilled water and tap water",89),
      ("20.4","Substances in water from natural sources",90),("20.5","Treatment of domestic water supply",91,X),
      ("20.6","Effects of water pollutants and water-borne diseases",92),("20.7","Water scarcity in Pakistan",94,X),
      ("20.8","Elements essential for plant growth",94,X),("20.9","Fertilizers",95)],
 21: [("21.1","Classification of organic compounds",99),("21.2","Structural formula",102),("21.3","Homologous series",104),
      ("21.4","Isomerism",105,X),("21.5","Functional groups",106,X),("21.6","Naming alkanes, alkyl groups and alkenes",108),
      ("21.6R","Naming alcohols, carboxylic acids and esters",111,X)],
 22: [("22.1","Alkenes and their preparation",117),("22.2","Reactions of alkenes",118),("22.3","Alkynes",120),
      ("22.4","Sources of organic compounds",120,X),("22.5","Refining of petroleum",121,X)],
 23: [("23.1","Manufacture of ethanol",127),("23.2","Combustion of alcohols",129),("23.3","Alcohols as fuels",129,X),
      ("23.4","Ethanol in industries",130,X),("23.5","Alcohols in daily life",131,X)],
 24: [("24.0","Carboxylic acids (introduction)",134),("24.1","Preparation of ethanoic acid",135),("24.2","Reactions of carboxylic acids as acids",136),
      ("24.3","Esterification",137),("24.4","Industrial applications of acids and esters",137,X),("24.5","Carboxylic acids and esters in daily life",138,X)],
 25: [("25.0","Biochemistry (introduction)",143),("25.1","Importance of nutrition",143),("25.2","Carbohydrates",144),("25.3","Proteins",146),
      ("25.4","Lipids",147),("25.5","Vitamins",148,X),("25.6","Nucleic acids",149),("25.7","Applications of biochemistry",149,X)],
 26: [("26.0","Polymers (introduction)",153),("26.1","Addition and condensation polymers",154),("26.2","Monomer from polymer",157),
      ("26.3","Plastics",158,X),("26.4","Polymers in the textile industry",158,X),("26.5","Adverse effects of plastics",159,X)],
}
out = {"book": "Chemistry 10 (PECTAA 2026-27 English medium)",
       "note": "Topics marked removed are excluded by the ALP 2026-27 notification (1266); some exercise questions in live topics are excluded too.",
       "chapters": {str(c): [{"sec": t[0], "label": t[0].rstrip("R"), "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-10-chemistry.json", "w"), indent=1)
print(sum(len(v) for v in T.values()), "topics,", sum(1 for v in T.values() for t in v if len(t) > 3), "removed")
