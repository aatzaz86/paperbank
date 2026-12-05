"""Federal Board Chemistry 10 (SSC-II, NCP 2022-23), FBISE Assessment Framework 2025; units are the 14 content domains of the
model paper's Table of Specification: 1 History of Chemistry, 2 Matter, 3 Stoichiometry, 4 Electrochemistry, 5 Kinetics, 6 Salts,
7 Nitrogen, Sulphur and Metals, 8 Oxides, 9 Basics of Organic Chemistry, 10 Hydrocarbons, 11 Hydroxy Compounds,
12 Carbonyl Compounds, 13 Polymers, 14 Biochemistry and Energy.
SLO keys are topic keys of this bank (A to D physical/inorganic, E organic, F biochemistry, as in the AF domains).
MCQ: (slo, diff, q, [correct, w, w, w], why); SRQ (3 marks) / ERQ (4 or 6 marks): (slo, diff, q, ans)."""

U = {}

U[1] = dict(MCQ=[
("A-01", "easy", "Jabir bin Hayyan is known as the father of:", ["Chemistry", "Physics", "Algebra", "Medicine"], "Early experimental chemistry."),
("A-01", "medium", "Which Muslim scientist introduced distillation and crystallisation as laboratory methods?", ["Jabir bin Hayyan", "Al-Khwarizmi", "Ibn al-Haytham", "Al-Biruni"], "Lab techniques."),
("A-01", "medium", "Who proposed the modern atomic theory in 1803?", ["John Dalton", "J. J. Thomson", "Niels Bohr", "Antoine Lavoisier"], "Dalton's theory."),
("A-01", "medium", "Antoine Lavoisier is famous for the law of:", ["Conservation of mass", "Definite proportions", "Multiple proportions", "Octaves"], "Mass is conserved."),
("A-01", "medium", "Al-Razi classified substances into:", ["Animal, vegetable and mineral", "Metals and non-metals only", "Acids and bases only", "Elements and compounds only"], "Early classification."),
], SRQ=[
("A-01", "easy", "Write the contributions of Jabir bin Hayyan and Al-Razi to chemistry.", "Jabir: experimental method, distillation, crystallisation, preparation of acids (nitric, hydrochloric). Al-Razi: classified substances into animal, vegetable, mineral; prepared alcohol and used chemistry in medicine."),
("A-01", "medium", "How did the work of Lavoisier change chemistry into a modern science?", "He used careful measurement of mass, proved the law of conservation of mass, explained combustion with oxygen (rejecting phlogiston) and named many elements."),
], ERQ=[])

U[2] = dict(MCQ=[
("A-02", "medium", "Dry ice placed in a closed container makes it expand and may burst it, because the dry ice:", ["Sublimes, producing gas that increases pressure", "Melts into a liquid", "Reacts with oxygen", "Absorbs external heat and expands as a solid"], "CO₂(s) → CO₂(g)."),
("A-02", "easy", "The change of a solid directly into a gas is called:", ["Sublimation", "Evaporation", "Condensation", "Melting"], "No liquid stage."),
("A-02", "medium", "According to Boyle's law, at constant temperature the volume of a gas is:", ["Inversely proportional to pressure", "Directly proportional to pressure", "Independent of pressure", "Proportional to temperature"], "PV = constant."),
("A-02", "medium", "Milk is an example of a:", ["Colloid", "True solution", "Suspension", "Pure substance"], "Dispersed fat droplets."),
("A-02", "medium", "The scattering of light by colloidal particles is called the:", ["Tyndall effect", "Brownian motion", "Diffusion", "Osmosis"], "Visible beam."),
("A-02", "medium", "Diffusion is fastest in:", ["Gases", "Liquids", "Solids", "All equally"], "Particles move freely."),
], SRQ=[
("A-02", "medium", "Explain, using kinetic particle theory, why a balloon left in the Sun expands.", "Heating increases the kinetic energy of gas particles; they move faster and hit the walls more often and harder, increasing pressure, so the balloon expands (Charles's law)."),
("A-02", "easy", "Differentiate between a solution, a colloid and a suspension.", "Solution: particles < 1 nm, transparent, do not settle (salt water). Colloid: 1-1000 nm, show Tyndall effect, do not settle (milk). Suspension: > 1000 nm, opaque, settle on standing (muddy water)."),
("A-02", "medium", "A gas occupies 4 dm³ at 100 kPa. Find its volume at 200 kPa at constant temperature.", "P₁V₁ = P₂V₂ → V₂ = 100 × 4 ÷ 200 = 2 dm³."),
("A-02", "medium", "What is the purpose of evaporation and crystallisation in separating a salt from its solution?", "Evaporation removes the solvent to concentrate the solution; crystallisation lets pure crystals form on cooling, leaving impurities in the solution."),
("A-02", "medium", "Why does a drop of ink spread in water? Name the process and one factor that speeds it up.", "Diffusion: ink particles move randomly from high to low concentration; higher temperature makes it faster."),
], ERQ=[])

U[3] = dict(MCQ=[
("B-01", "easy", "One mole of any substance contains:", ["6.02 × 10²³ particles", "6.02 × 10²² particles", "22.4 particles", "1000 particles"], "Avogadro's number."),
("B-01", "medium", "The molar volume of a gas at room temperature and pressure is:", ["24 dm³", "22.4 dm³", "1 dm³", "12 dm³"], "RTP."),
("B-01", "medium", "The number of moles in 44 g of CO₂ is:", ["1", "2", "0.5", "44"], "M = 44 g mol⁻¹."),
("B-01", "medium", "Molarity is expressed in:", ["mol dm⁻³", "g dm⁻³ only", "mol kg⁻¹", "g mol⁻¹"], "Moles per dm³."),
("B-01", "hard", "The mass of 0.25 mol of NaOH (M = 40 g mol⁻¹) is:", ["10 g", "40 g", "160 g", "4 g"], "n × M."),
("B-01", "medium", "In 2H₂ + O₂ → 2H₂O, the mole ratio of H₂ to H₂O is:", ["1 : 1", "2 : 1", "1 : 2", "2 : 3"], "2 : 2."),
], SRQ=[
("B-01", "medium", "A gas sample has a volume of 72 dm³ at room temperature and pressure. How many moles does it contain?", "n = V ÷ 24 = 72 ÷ 24 = 3 mol."),
("B-01", "medium", "What is molarity? How can you convert molarity to g dm⁻³? Find the molarity of a solution of 98 g H₂SO₄ in 1 dm³. (M = 98 g mol⁻¹)", "Moles of solute per dm³ of solution; g dm⁻³ = molarity × molar mass. 98 ÷ 98 = 1 mol in 1 dm³ = 1 mol dm⁻³."),
("B-01", "hard", "A sample of calcium carbonate contains 20 g of calcium. What mass of CO₂ is produced when it is heated?", "Moles Ca = 20 ÷ 40 = 0.5 = moles CaCO₃ = moles CO₂ (CaCO₃ → CaO + CO₂); mass CO₂ = 0.5 × 44 = 22 g."),
("B-01", "medium", "Calculate the number of molecules in 9 g of water.", "n = 9 ÷ 18 = 0.5 mol; molecules = 0.5 × 6.02 × 10²³ = 3.01 × 10²³."),
("B-01", "medium", "Calculate the percentage of nitrogen in ammonium nitrate, NH₄NO₃. (N = 14, H = 1, O = 16)", "M = 80; N = 28; % = 28 ÷ 80 × 100 = 35%."),
("B-01", "medium", "What volume of CO₂ at RTP is produced when 12 g of carbon burns completely?", "C + O₂ → CO₂; 12 g = 1 mol C → 1 mol CO₂ = 24 dm³."),
], ERQ=[
("B-01", "medium", "28 g of CO reacts with excess oxygen: 2CO + O₂ → 2CO₂. Find (a) moles of CO (b) moles of CO₂ (c) mass of CO₂ (d) volume of CO₂ at RTP (24 dm³ mol⁻¹).", "(a) 28 ÷ 28 = 1 mol. (b) 1 mol (ratio 2 : 2). (c) 44 g. (d) 24 dm³."),
("B-01", "hard", "4.6 g of sodium reacts with excess water: 2Na + 2H₂O → 2NaOH + H₂. Calculate (a) moles of Na (b) mass of NaOH formed (c) volume of H₂ at RTP. Also define limiting reactant.", "(a) 4.6 ÷ 23 = 0.2 mol. (b) 0.2 × 40 = 8 g. (c) 0.1 mol × 24 = 2.4 dm³. Limiting reactant: the reactant that is used up first and limits the amount of product."),
])

U[4] = dict(MCQ=[
("C-01", "medium", "In an electrolytic cell, electrons flow in the external circuit from:", ["Anode to cathode", "Cathode to anode", "Anode to cathode through the solution", "Cathode to anode in the solution"], "Oxidation at anode releases electrons."),
("C-01", "easy", "Oxidation takes place at the:", ["Anode", "Cathode", "Salt bridge", "Electrolyte"], "An Ox."),
("C-01", "medium", "During electrolysis of dilute CuSO₄ with copper electrodes, the anode:", ["Dissolves and becomes thinner", "Gets copper deposited", "Releases oxygen", "Releases hydrogen"], "Cu → Cu²⁺ + 2e⁻."),
("C-01", "medium", "The reactants in a hydrogen-oxygen fuel cell are:", ["Hydrogen and oxygen", "Hydrogen and nitrogen", "Water and carbon dioxide", "Oxygen and carbon"], "Product is water."),
("C-01", "medium", "Coating iron with zinc to prevent rusting is called:", ["Galvanising", "Tin plating", "Anodising", "Alloying"], "Sacrificial protection."),
("C-01", "hard", "Using E° values Mg²⁺/Mg = -2.37 V, Ni²⁺/Ni = -0.25 V and Cu²⁺/Cu = +0.34 V, the most reactive metal is:", ["Mg", "Ni", "Cu", "All equal"], "Most negative E°."),
], SRQ=[
("C-01", "medium", "Using E° values (Mg -2.37 V, Ni -0.25 V, Cu +0.34 V), arrange the metals in order of increasing reactivity and explain how electrode potential relates to reactivity.", "Cu < Ni < Mg. The more negative the E°, the more easily the metal loses electrons (is oxidised), so the more reactive it is."),
("C-01", "medium", "What are the reactants in a hydrogen-oxygen fuel cell? Which electrode undergoes oxidation? Write the overall reaction.", "Hydrogen and oxygen; the anode (hydrogen electrode) is oxidised; 2H₂ + O₂ → 2H₂O."),
("C-01", "medium", "Zinc plating is used to protect iron from corrosion. Describe the process with reactions.", "Iron object as cathode, zinc as anode, zinc salt (ZnSO₄) as electrolyte. Anode: Zn → Zn²⁺ + 2e⁻; cathode: Zn²⁺ + 2e⁻ → Zn deposits on iron. Zinc protects iron even when scratched."),
("C-01", "easy", "Differentiate between electrolytic and galvanic (voltaic) cells.", "Electrolytic: electrical energy drives a non-spontaneous reaction (electroplating). Galvanic: spontaneous reaction produces electrical energy (dry cell, Daniel cell)."),
("C-01", "medium", "What are the products at the electrodes when molten sodium chloride is electrolysed? Write the half equations.", "Cathode: Na⁺ + e⁻ → Na (sodium metal). Anode: 2Cl⁻ → Cl₂ + 2e⁻ (chlorine gas)."),
], ERQ=[
("C-01", "medium", "(a) Draw a labelled diagram for the electrolysis of dilute copper(II) sulphate using copper electrodes. (b) Describe the observations and products at each electrode.", "Diagram: Cu anode (+), Cu cathode (-), CuSO₄ solution, Cu²⁺ moving to cathode, SO₄²⁻ to anode. Cathode: Cu²⁺ + 2e⁻ → Cu, pink copper deposits, cathode gets heavier. Anode: Cu → Cu²⁺ + 2e⁻, anode dissolves; blue colour stays the same."),
("C-01", "medium", "What is corrosion? Explain the rusting of iron and describe three methods of preventing it.", "Corrosion: slow destruction of metals by reaction with air and water. Rusting: 4Fe + 3O₂ + xH₂O → 2Fe₂O₃·xH₂O (needs both water and oxygen). Prevention: painting/greasing, galvanising, tin plating/sacrificial protection with Mg or Zn."),
])

U[5] = dict(MCQ=[
("C-02", "medium", "For N₂ + 3H₂ ⇌ 2NH₃, which factor has the greatest effect on the reaction rate as the reaction progresses?", ["Concentration", "Catalyst", "Temperature", "Volume"], "Reactants are used up."),
("C-02", "easy", "A catalyst increases the rate of reaction by:", ["Lowering the activation energy", "Increasing the temperature", "Increasing the concentration", "Being used up"], "Alternative pathway."),
("C-02", "medium", "Powdered marble reacts faster with HCl than marble chips because of greater:", ["Surface area", "Mass", "Temperature", "Volume"], "More collisions."),
("C-02", "medium", "The rate of reaction is measured in:", ["mol dm⁻³ s⁻¹", "mol dm⁻³", "s", "dm³"], "Change in concentration per time."),
("C-02", "medium", "As a reaction proceeds, its rate generally:", ["Decreases", "Increases", "Stays constant", "Becomes infinite"], "Reactants decrease."),
("C-02", "medium", "Increasing temperature increases the rate mainly because:", ["More particles have energy equal to or greater than the activation energy", "Particles become heavier", "Activation energy increases", "The catalyst is destroyed"], "Collision theory."),
], SRQ=[
("C-02", "easy", "State three factors that affect the rate of a chemical reaction.", "Concentration (or pressure of gases), temperature, surface area of solids, catalyst (any three)."),
("C-02", "medium", "Use collision theory to explain why increasing concentration increases reaction rate.", "More particles per unit volume, so more frequent collisions; more effective collisions per second, so faster reaction."),
("C-02", "medium", "What is activation energy? How does a catalyst affect it?", "Minimum energy colliding particles need to react. A catalyst provides an alternative pathway with lower activation energy, so more collisions succeed."),
("C-02", "medium", "Describe how the rate of reaction between marble chips and hydrochloric acid can be measured.", "Measure volume of CO₂ collected in a gas syringe (or loss of mass on a balance) at regular time intervals; plot against time; slope gives rate."),
], ERQ=[
("C-02", "medium", "(a) What does rate of reaction mean and how can it be measured? (b) How can a graph of time vs reactant concentration be used to find the rate? (c) Explain how the rate changes over time.", "(a) Change in concentration of a reactant or product per unit time; measured by gas volume, mass loss or colour change. (b) Slope of the tangent at a point gives the rate at that time. (c) The curve is steep at first and flattens: rate is highest at the start and decreases as reactants are used up, zero at the end."),
("C-02", "medium", "Explain the effect of temperature, surface area and catalyst on the rate of reaction using collision theory. Give one example of each.", "Temperature: faster particles, more and more energetic collisions (food cooks faster). Surface area: more exposed particles (powdered fuel burns quickly). Catalyst: lowers activation energy (iron in Haber process, MnO₂ with H₂O₂)."),
])

U[6] = dict(MCQ=[
("C-03", "medium", "Which cations generally form soluble salts in water?", ["Na⁺, K⁺ and NH₄⁺", "Ag⁺, Pb²⁺ and Hg²⁺", "Ba²⁺, Ca²⁺ and Sr²⁺", "Fe²⁺, Cu²⁺ and Zn²⁺"], "Group 1 and ammonium salts are soluble."),
("C-03", "medium", "Which salt is insoluble in water?", ["Silver chloride", "Sodium chloride", "Potassium nitrate", "Ammonium sulphate"], "AgCl precipitate."),
("C-03", "medium", "An insoluble salt is best prepared by:", ["Precipitation", "Titration", "Reaction of metal with acid", "Crystallisation of solution only"], "Mixing two solutions."),
("C-03", "easy", "A salt is formed when an acid reacts with a:", ["Base", "Non-metal", "Noble gas", "Halogen"], "Neutralisation."),
("C-03", "medium", "Which method is used to prepare sodium chloride from NaOH and HCl?", ["Titration", "Precipitation", "Reaction with excess insoluble base", "Electrolysis"], "Soluble base."),
], SRQ=[
("C-03", "medium", "Describe how a pure dry sample of copper(II) sulphate crystals can be prepared from copper(II) oxide.", "Add excess CuO to warm dilute H₂SO₄, filter off excess; evaporate filtrate to saturation, cool to crystallise, filter and dry crystals. CuO + H₂SO₄ → CuSO₄ + H₂O."),
("C-03", "medium", "How does the lattice structure of an ionic salt affect its melting point and solubility?", "Strong electrostatic forces in the giant ionic lattice need much energy to break, so high melting point; water molecules attract and separate ions, so many salts dissolve in water."),
("C-03", "medium", "Write the general solubility rules for nitrates, chlorides and sulphates.", "All nitrates soluble; chlorides soluble except AgCl, PbCl₂; sulphates soluble except BaSO₄, PbSO₄ (CaSO₄ slightly)."),
("C-03", "medium", "How would you prepare insoluble barium sulphate? Write the equation.", "Mix solutions of BaCl₂ and Na₂SO₄; filter, wash and dry the white precipitate. BaCl₂ + Na₂SO₄ → BaSO₄ + 2NaCl."),
], ERQ=[
("C-03", "medium", "A student is asked to prepare (a) a soluble salt from an insoluble base and (b) an insoluble salt. Describe the method for each with an example and equation.", "(a) Excess insoluble base/carbonate added to acid, filter, crystallise: CuO + H₂SO₄ → CuSO₄ + H₂O. (b) Precipitation: mix two soluble salt solutions, filter, wash, dry: AgNO₃ + NaCl → AgCl + NaNO₃."),
("C-03", "medium", "Explain the three methods of preparing salts: metal + acid, titration and precipitation. Which method is used for each of ZnSO₄, KNO₃ and PbI₂?", "Metal + acid (excess metal, filter, crystallise) for ZnSO₄; titration (acid + alkali with indicator, repeat without indicator, crystallise) for KNO₃; precipitation for PbI₂ (Pb(NO₃)₂ + 2KI)."),
])

U[7] = dict(MCQ=[
("D-01", "medium", "The catalyst used in the Haber process is:", ["Iron", "Vanadium(V) oxide", "Platinum", "Nickel"], "Fe catalyst."),
("D-01", "medium", "The catalyst used in the Contact process is:", ["Vanadium(V) oxide", "Iron", "Nickel", "Copper"], "V₂O₅."),
("D-01", "easy", "Which metal reacts with cold water to produce hydrogen?", ["Sodium", "Copper", "Silver", "Gold"], "Reactive metal."),
("D-01", "medium", "Zinc reacts with steam to form:", ["Zinc oxide and hydrogen", "Zinc hydroxide and oxygen", "Zinc sulphate", "No reaction"], "Zn + H₂O(g) → ZnO + H₂."),
("D-01", "medium", "Ammonium salts are used mainly as:", ["Fertilisers", "Fuels", "Polymers", "Dyes"], "Source of nitrogen."),
("D-01", "medium", "Which metal is least reactive?", ["Gold", "Iron", "Magnesium", "Zinc"], "Reactivity series."),
], SRQ=[
("D-01", "medium", "The Contact process produces sulfuric acid. (a) Write the equation for conversion of SO₂ to SO₃. (b) Give sources of SO₂ and O₂. (c) State the conditions.", "(a) 2SO₂ + O₂ ⇌ 2SO₃. (b) SO₂ from burning sulfur or roasting sulfide ores; O₂ from air. (c) V₂O₅ catalyst, about 450 °C, 1-2 atm."),
("D-01", "medium", "Write equations for the reactions of (a) zinc with steam (b) magnesium with hydrochloric acid (c) sodium with cold water.", "(a) Zn + H₂O → ZnO + H₂. (b) Mg + 2HCl → MgCl₂ + H₂. (c) 2Na + 2H₂O → 2NaOH + H₂."),
("D-01", "medium", "Write the equation and conditions of the Haber process.", "N₂ + 3H₂ ⇌ 2NH₃; iron catalyst, about 450 °C, 200 atm."),
("D-01", "medium", "Give three uses of sulfuric acid.", "Making fertilisers (ammonium sulphate, superphosphate), car batteries, detergents/paints/dyes (also as a dehydrating agent)."),
("D-01", "medium", "Why are some metals found free (native) while others are found as compounds?", "Unreactive metals like gold and silver do not combine with oxygen or water, so they occur free; reactive metals like sodium and iron react readily and occur as ores (oxides, sulphides, carbonates)."),
], ERQ=[
("D-01", "medium", "Metals X, Y and Z were tested: X reacts with cold water to give hydrogen; Y does not react with water but gives hydrogen with HCl; Z reacts with neither. Arrange them in order of reactivity and explain how the observations support your answer.", "X > Y > Z. X is most reactive (like Na/K), displaces H from water; Y is moderately reactive (like Zn/Fe), displaces H only from acid; Z is least reactive (like Cu/Au), below hydrogen in the reactivity series."),
("D-01", "medium", "Describe the general chemical properties of metals with reference to their reaction with (i) dilute acids (ii) cold water (iii) steam (iv) oxygen. Give balanced equations.", "(i) Zn + 2HCl → ZnCl₂ + H₂. (ii) 2K + 2H₂O → 2KOH + H₂. (iii) Mg + H₂O(g) → MgO + H₂. (iv) 2Mg + O₂ → 2MgO; reactivity decides how vigorous each reaction is."),
("D-01", "medium", "Describe the manufacture of ammonia by the Haber process. Explain the effect of temperature and pressure on the yield.", "N₂ from air, H₂ from natural gas; mixed 1 : 3, compressed to 200 atm, passed over iron at 450 °C; ammonia liquefied and unreacted gases recycled. High pressure increases yield (fewer gas moles); low temperature increases yield but is slow, so 450 °C is a compromise."),
])

U[8] = dict(MCQ=[
("D-02", "easy", "An oxide that reacts with both acids and bases is called:", ["Amphoteric oxide", "Acidic oxide", "Basic oxide", "Neutral oxide"], "e.g. ZnO, Al₂O₃."),
("D-02", "medium", "Which is an acidic oxide?", ["SO₂", "Na₂O", "CaO", "MgO"], "Non-metal oxide."),
("D-02", "medium", "Carbon monoxide is:", ["A neutral oxide", "An acidic oxide", "A basic oxide", "An amphoteric oxide"], "No acid/base reaction."),
("D-02", "medium", "Acid rain is mainly caused by oxides of:", ["Sulphur and nitrogen", "Sodium and potassium", "Calcium and magnesium", "Iron and copper"], "SO₂, NO₂."),
("D-02", "medium", "Peroxyacetyl nitrates (PANs) are components of:", ["Photochemical smog", "Acid rain only", "Ozone layer", "Fertilisers"], "Secondary pollutants."),
], SRQ=[
("D-02", "medium", "Give reactions to show how unburned hydrocarbons contribute to the formation of peroxyacetyl nitrates (PANs).", "Car exhausts release NO and hydrocarbons; 2NO + O₂ → 2NO₂; in sunlight NO₂ → NO + O; O + O₂ → O₃; hydrocarbons react with O/O₃ to form peroxyacyl radicals which combine with NO₂ to give PAN (CH₃COOONO₂)."),
("D-02", "easy", "Classify oxides into acidic, basic, amphoteric and neutral with one example each.", "Acidic: CO₂/SO₂; basic: Na₂O/CaO; amphoteric: ZnO/Al₂O₃; neutral: CO/N₂O."),
("D-02", "medium", "Show with equations that zinc oxide is amphoteric.", "ZnO + 2HCl → ZnCl₂ + H₂O (as a base); ZnO + 2NaOH → Na₂ZnO₂ + H₂O (as an acid)."),
("D-02", "medium", "How are oxides of sulphur and nitrogen formed and how do they cause acid rain?", "SO₂ from burning sulfur-containing fuels; NO/NO₂ from car engines (N₂ + O₂ at high temperature). They dissolve in rain water forming H₂SO₄ and HNO₃."),
], ERQ=[])

U[9] = dict(MCQ=[
("E-01", "medium", "The functional group of carboxylic acids is:", ["-COOH", "-OH", "-CHO", "-CO-"], "Carboxyl."),
("E-01", "medium", "The IUPAC name of CH₃CH₂CH₂OH is:", ["Propan-1-ol", "Propanal", "Propanoic acid", "Propane"], "Three carbons, OH on C1."),
("E-01", "easy", "Compounds with the same molecular formula but different structures are:", ["Isomers", "Isotopes", "Allotropes", "Polymers"], "Isomerism."),
("E-01", "medium", "A homologous series differs by successive:", ["CH₂ units", "CH₃ units", "OH groups", "C atoms only"], "Definition."),
("E-01", "medium", "HCOOCH₃ contains the functional group of:", ["Esters", "Alcohols", "Ketones", "Ethers"], "-COO-."),
], SRQ=[
("E-01", "medium", "Draw the structural formulas of (a) pent-2-ene (b) butan-1-ol (c) pentanoic acid.", "(a) CH₃-CH=CH-CH₂-CH₃. (b) CH₃-CH₂-CH₂-CH₂-OH. (c) CH₃-CH₂-CH₂-CH₂-COOH."),
("E-01", "medium", "What is a homologous series? Give three of its characteristics.", "A family of organic compounds with the same functional group, differing by CH₂. Same general formula; similar chemical properties; gradual change in physical properties (boiling point)."),
("E-01", "medium", "Draw and name two structural isomers of C₄H₁₀.", "Butane CH₃CH₂CH₂CH₃ and 2-methylpropane CH₃CH(CH₃)CH₃."),
], ERQ=[
("E-01", "medium", "Identify the functional groups in: (a) HCOOCH₃ (b) CH₃-C≡C-CH₃ (c) C₃H₆ (d) C₄H₉OH.", "(a) Ester (-COO-). (b) Alkyne (C≡C). (c) Alkene (C=C) (or cycloalkane). (d) Alcohol (-OH)."),
("E-01", "medium", "Give the names and structures of the first four members of the alkanes and their general formula.", "CₙH₂ₙ₊₂: methane CH₄, ethane C₂H₆ (CH₃CH₃), propane C₃H₈, butane C₄H₁₀."),
])

U[10] = dict(MCQ=[
("E-02", "medium", "Ethene decolourises bromine water because it is:", ["Unsaturated", "Saturated", "An alcohol", "An acid"], "Addition reaction."),
("E-02", "easy", "The main component of natural gas is:", ["Methane", "Ethane", "Propane", "Butane"], "CH₄."),
("E-02", "medium", "Petroleum is separated into fractions by:", ["Fractional distillation", "Filtration", "Crystallisation", "Chromatography"], "Different boiling points."),
("E-02", "medium", "The general formula of alkenes is:", ["CₙH₂ₙ", "CₙH₂ₙ₊₂", "CₙH₂ₙ₋₂", "CₙHₙ"], "One double bond."),
("E-02", "medium", "Alkanes mainly undergo:", ["Substitution reactions", "Addition reactions", "Polymerisation", "Neutralisation"], "Saturated."),
], SRQ=[
("E-02", "medium", "Why is petroleum considered a mixture? Give three examples of hydrocarbons found in it.", "It contains many hydrocarbons with different boiling points that are not chemically combined and can be separated. Examples: methane, octane, hexane (also propane, butane)."),
("E-02", "medium", "Ethene and ethane belong to different classes. How can they be distinguished? Give two tests.", "Bromine water: ethene decolourises it, ethane does not. Acidified KMnO₄ (Baeyer's test): ethene decolourises purple solution, ethane does not."),
("E-02", "medium", "What are the primary fossil fuels? Which is mainly methane, and which is the cleanest-burning?", "Coal, petroleum and natural gas; natural gas is mainly methane and is the cleanest burning."),
("E-02", "medium", "Write equations for the complete and incomplete combustion of methane.", "Complete: CH₄ + 2O₂ → CO₂ + 2H₂O. Incomplete: 2CH₄ + 3O₂ → 2CO + 4H₂O (or C soot)."),
], ERQ=[
("E-02", "medium", "Compare alkanes and alkenes in general formula, bonding, reactivity and type of reactions. Give one reaction of each.", "Alkanes CₙH₂ₙ₊₂, single bonds, less reactive, substitution: CH₄ + Cl₂ → CH₃Cl + HCl (UV light). Alkenes CₙH₂ₙ, C=C, more reactive, addition: C₂H₄ + Br₂ → C₂H₄Br₂."),
])

U[11] = dict(MCQ=[
("E-03", "easy", "The functional group of alcohols is:", ["-OH", "-COOH", "-CHO", "-NH₂"], "Hydroxyl."),
("E-03", "medium", "Ethanol is produced commercially from sugar by:", ["Fermentation", "Cracking", "Polymerisation", "Distillation of air"], "Yeast enzymes."),
("E-03", "medium", "The complete combustion of ethanol gives:", ["CO₂ and H₂O", "CO and H₂", "C and H₂O", "CH₄ and O₂"], "Clean burning."),
("E-03", "medium", "Oxidation of ethanol with acidified K₂Cr₂O₇ gives:", ["Ethanoic acid", "Ethene", "Ethane", "Methanol"], "Primary alcohol → acid."),
], SRQ=[
("E-03", "medium", "Explain the combustion of alcohols and why they are considered cleaner fuels than fossil fuels.", "C₂H₅OH + 3O₂ → 2CO₂ + 3H₂O; they contain oxygen so burn more completely with less soot and CO, contain no sulphur, and come from renewable plant sources."),
("E-03", "medium", "Describe the preparation of ethanol by fermentation with equation and conditions.", "Glucose solution with yeast at about 30-35 °C without air: C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂; ethanol separated by fractional distillation."),
("E-03", "easy", "Give three uses of ethanol.", "Fuel (gasohol), solvent for medicines and perfumes, antiseptic/hand sanitiser."),
("E-03", "medium", "Write the reaction of ethanol with sodium metal and name the products.", "2C₂H₅OH + 2Na → 2C₂H₅ONa + H₂; sodium ethoxide and hydrogen."),
], ERQ=[])

U[12] = dict(MCQ=[
("E-04", "medium", "The functional group of aldehydes is:", ["-CHO", "-CO-", "-COOH", "-OH"], "Formyl."),
("E-04", "medium", "An ester is formed by the reaction of a carboxylic acid with an:", ["Alcohol", "Alkane", "Aldehyde", "Alkene"], "Esterification."),
("E-04", "easy", "Vinegar contains:", ["Ethanoic acid", "Methanoic acid", "Ethanol", "Propanone"], "Acetic acid."),
("E-04", "medium", "Propanone is an example of a:", ["Ketone", "Aldehyde", "Ester", "Alcohol"], "CH₃COCH₃."),
("E-04", "medium", "Esters are mainly known for their:", ["Fruity smell", "Bitter taste", "Blue colour", "Explosive nature"], "Used in flavours."),
], SRQ=[
("E-04", "medium", "What is esterification? Give a general equation. Why is it a condensation reaction?", "Reaction of a carboxylic acid with an alcohol (conc. H₂SO₄ catalyst) to form an ester and water: RCOOH + R'OH → RCOOR' + H₂O. Two molecules join with the loss of a small molecule (water), so it is condensation."),
("E-04", "medium", "Differentiate between aldehydes and ketones with one example each.", "Aldehydes: -CHO at the end of the chain (ethanal CH₃CHO). Ketones: C=O inside the chain (propanone CH₃COCH₃)."),
("E-04", "medium", "Write two reactions of ethanoic acid showing its acidic nature.", "CH₃COOH + NaOH → CH₃COONa + H₂O; 2CH₃COOH + Na₂CO₃ → 2CH₃COONa + H₂O + CO₂."),
], ERQ=[])

U[13] = dict(MCQ=[
("E-05", "easy", "The small units that join to form a polymer are called:", ["Monomers", "Isomers", "Isotopes", "Ions"], "Building blocks."),
("E-05", "medium", "Polythene is made from:", ["Ethene", "Ethane", "Ethanol", "Ethanoic acid"], "Addition polymer."),
("E-05", "medium", "Nylon is an example of a:", ["Condensation polymer", "Addition polymer", "Natural polymer", "Monomer"], "Amide links."),
("E-05", "medium", "Plastic drinking bottles are commonly made of:", ["PET (polyester)", "PVC", "Nylon", "Rubber"], "Polyethylene terephthalate."),
], SRQ=[
("E-05", "easy", "(a) What is a polymer? (b) Name the basic building blocks of polymers. (c) Which polymer is commonly used for plastic bottles?", "(a) A large molecule made of many repeating units. (b) Monomers. (c) PET (polyethylene terephthalate), a polyester."),
("E-05", "medium", "Differentiate between addition and condensation polymerisation with one example each.", "Addition: unsaturated monomers join without losing any molecule (polythene from ethene). Condensation: monomers join with loss of a small molecule such as water (nylon, polyester)."),
("E-05", "medium", "Give two problems caused by plastic waste and two solutions.", "Non-biodegradable, blocks drains and harms animals; burning gives toxic gases. Solutions: recycling, using biodegradable plastics and reducing use."),
], ERQ=[
("E-05", "medium", "A polymer is formed by reaction between a dicarboxylic acid and a diol. (a) Name the type of polymerisation and the polymer. (b) Show the linkage formed. (c) Give two uses.", "(a) Condensation polymerisation; a polyester (e.g. PET/Terylene). (b) -CO-O- ester linkage formed with loss of water. (c) Clothing fibres, plastic bottles."),
("E-05", "medium", "Explain addition polymerisation using ethene. Draw the structure of the repeating unit and give three uses of polythene.", "Many ethene molecules join by opening the double bond: n CH₂=CH₂ → (-CH₂-CH₂-)ₙ. Uses: plastic bags, bottles, insulation of wires."),
])

U[14] = dict(MCQ=[
("F-01", "easy", "Proteins are made of:", ["Amino acids", "Fatty acids", "Glucose", "Nucleotides"], "Monomers of proteins."),
("F-01", "medium", "The linkage joining amino acids in a protein is the:", ["Peptide linkage", "Ester linkage", "Glycosidic linkage", "Hydrogen bond"], "-CO-NH-."),
("F-01", "medium", "Vitamin C deficiency causes:", ["Scurvy", "Rickets", "Night blindness", "Beriberi"], "Gum bleeding."),
("F-01", "medium", "Starch is a polymer of:", ["Glucose", "Fructose", "Amino acids", "Glycerol"], "Polysaccharide."),
("F-01", "medium", "Which vitamin is fat-soluble?", ["Vitamin D", "Vitamin C", "Vitamin B1", "Vitamin B12"], "A, D, E, K."),
("F-02", "medium", "The cleanest-burning fossil fuel is:", ["Natural gas", "Coal", "Petroleum", "Wood"], "Least soot and SO₂."),
], SRQ=[
("F-01", "medium", "Draw the structure showing how a protein molecule is formed, highlighting the peptide linkage.", "H₂N-CHR-COOH + H₂N-CHR'-COOH → H₂N-CHR-CO-NH-CHR'-COOH + H₂O; the -CO-NH- group is the peptide linkage; many such links form a polypeptide."),
("F-01", "medium", "Vitamins are important for our health. Summarise their sources and importance.", "Sources: fruits, vegetables, milk, eggs, sunlight (vitamin D). Importance: needed in small amounts for growth and metabolism; vitamin A for eyes, C for gums and immunity, D for bones; deficiency causes diseases."),
("F-01", "medium", "Give three functions of carbohydrates, lipids and proteins (one each).", "Carbohydrates: main energy source. Lipids: energy store and insulation. Proteins: growth and repair of tissues (enzymes, hormones)."),
("F-02", "medium", "What are renewable and non-renewable energy sources? Give two examples of each.", "Renewable: replenished naturally (solar, wind). Non-renewable: limited and take millions of years to form (coal, petroleum)."),
("F-02", "medium", "Why is hydrogen called a fuel of the future? Give two reasons and one drawback.", "Burns to give only water (no pollution) and has high energy per gram; drawback: difficult and costly to store and transport safely."),
], ERQ=[
("F-01", "medium", "Describe carbohydrates, proteins, lipids and vitamins in terms of composition, sources and functions.", "Carbohydrates: C, H, O (sugars, starch) from cereals, energy. Proteins: amino acids with peptide links from meat, pulses, body building. Lipids: fatty acids and glycerol from oils, energy storage. Vitamins: various organic compounds from fruits and vegetables, regulate body functions."),
])
