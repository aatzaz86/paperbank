# Class 9 Chemistry - draft questions, chapters 5-11. Same format as chemistry9_ch1_4.py.
# ALP 2026-27 removed topics are avoided: part of 5.3 (uses of exothermic reactions, bond breaking/making energies, p71-74);
# 6.3; 7.5; 8.5; 9.5; 10.4; 10.5; 11.4. Chapters 12 and 13 are deleted completely.

def M(ch, sec, page, diff, q, o, a, why): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
def L(ch, sec, page, diff, q, ans, kind=None):
    d = dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
    if kind: d["kind"] = kind
    return d

MCQ = [
 # ---- Chapter 5: Energetics
 M(5, "5.1", 68, "easy", "Any physical or chemical change under study is called the:", ["surroundings", "system", "universe", "boundary"], 1, "Everything else is the surroundings."),
 M(5, "5.1", 69, "easy", "In an exothermic change, the surroundings:", ["get cooler", "get warmer", "stay at the same temperature", "lose mass"], 1, "Heat flows from the system to the surroundings."),
 M(5, "5.2", 68, "easy", "The total heat content of a system is called its:", ["entropy", "enthalpy", "activation energy", "temperature"], 1, "Enthalpy (H)."),
 M(5, "5.2", 68, "easy", "The unit of enthalpy change is usually:", ["kJ mol⁻¹", "J s⁻¹", "mol dm⁻³", "N m⁻²"], 0, "kJ mol⁻¹."),
 M(5, "5.2", 69, "medium", "Standard conditions for enthalpy are taken as:", ["0 °C and 760 mm pressure", "25 °C and 1 mm pressure", "100 °C and 760 mm pressure", "0 K and 1 atm"], 0, "As given in the book: 0 °C and 760 mm."),
 M(5, "5.3", 70, "easy", "A reaction in which heat is absorbed is called:", ["exothermic", "endothermic", "reversible", "neutralization"], 1, "Endothermic: heat absorbed."),
 M(5, "5.3", 70, "medium", "For an exothermic reaction, ΔH is:", ["positive", "negative", "zero", "always 100 kJ"], 1, "Energy is lost by the system, so ΔH < 0."),
 M(5, "5.3", 70, "medium", "2H₂ + O₂ → 2H₂O + 571.6 kJ. The value of ΔH for this reaction is:", ["+571.6 kJ", "−571.6 kJ", "+285.8 kJ", "0 kJ"], 1, "Heat evolved, so ΔH is negative."),
 M(5, "5.4", 75, "easy", "The minimum energy needed by reactant molecules to form the transition state is called:", ["enthalpy", "activation energy", "kinetic energy", "bond energy"], 1, "Activation energy, Eₐ."),
 M(5, "5.4", 76, "medium", "A catalyst increases the rate of reaction by:", ["increasing ΔH", "providing a path with lower activation energy", "raising the energy of products", "being used up"], 1, "Lower activation energy, no permanent change to itself."),
 M(5, "5.4", 77, "medium", "Nickel is used as a catalyst in the:", ["manufacture of sulphuric acid", "hydrogenation of oil to make banaspati ghee", "breakdown of ozone", "making of ammonia"], 1, "Book example."),
 M(5, "5.5", 77, "easy", "Respiration that takes place in the presence of oxygen is called:", ["anaerobic", "aerobic", "fermentation", "photosynthesis"], 1, "Aerobic respiration."),
 M(5, "5.5", 78, "medium", "In anaerobic respiration by yeast, glucose is converted into:", ["CO₂ and water", "ethanol and CO₂", "oxygen and water", "starch"], 1, "Glucose → ethanol + CO₂ + energy."),
 M(5, "5.5", 78, "easy", "The primary storage form of glucose in the liver and muscles is:", ["starch", "glycogen", "cellulose", "lipid"], 1, "Glycogen."),

 # ---- Chapter 6: Equilibria
 M(6, "6.1", 83, "easy", "A reaction which takes place in both forward and backward directions is called:", ["irreversible", "reversible", "exothermic", "neutralization"], 1, "Reversible reaction, shown by ⇌."),
 M(6, "6.1", 84, "medium", "N₂ + 3H₂ ⇌ 2NH₃ in a closed container:", ["goes to completion", "never goes to completion", "gives only N₂", "stops after 1 second"], 1, "All three species are present at any time."),
 M(6, "6.1", 84, "medium", "Heating CaCO₃ in an open container goes to completion because:", ["CaO is a gas", "CO₂ escapes into the air", "heat is evolved", "CaCO₃ melts"], 1, "Removing a product forces the reaction forward."),
 M(6, "6.1", 85, "medium", "Anhydrous cobalt chloride is blue. With enough moisture it becomes:", ["pink hexahydrate", "white", "green", "black"], 0, "CoCl₂·6H₂O is pink."),
 M(6, "6.1", 85, "easy", "On strong heating, blue copper sulphate crystals turn:", ["red", "white", "green", "black"], 1, "They lose water of crystallization."),
 M(6, "6.2", 85, "easy", "At dynamic equilibrium:", ["the forward reaction stops", "the rate of forward reaction = rate of backward reaction", "only products are present", "the backward reaction stops"], 1, "Both reactions continue at equal rates."),
 M(6, "6.2", 86, "medium", "Dynamic equilibrium can be set up only in a:", ["open container", "closed system", "beaker of water", "vacuum"], 1, "Nothing can escape or enter."),
 M(6, "6.1", 83, "easy", "The sign used to show a reversible reaction is:", ["→", "⇌", "=", "↑"], 1, "Double half-arrows."),
 M(6, "6.2", 86, "medium", "At equilibrium, the amounts of reactants and products:", ["keep changing", "remain constant", "become zero", "become equal always"], 1, "Rates are equal, so amounts stay constant (not necessarily equal)."),

 # ---- Chapter 7: Acid Base Chemistry
 M(7, "7.1", 94, "easy", "Citric acid is found in:", ["vinegar", "lemon and orange", "ant sting", "sour milk"], 1, "Table 7.1."),
 M(7, "7.1", 94, "easy", "Formic acid is found in:", ["tamarind", "tomato", "ant sting", "amla"], 2, "Table 7.1."),
 M(7, "7.1", 94, "easy", "Lactic acid is present in:", ["vinegar", "sour milk and curd", "lemon", "tamarind"], 1, "Table 7.1."),
 M(7, "7.1", 94, "easy", "A base that dissolves in water is called:", ["a salt", "an alkali", "an acid", "an indicator"], 1, "Alkali, e.g. NaOH."),
 M(7, "7.1", 94, "easy", "Bases turn red litmus:", ["blue", "colourless", "red", "yellow"], 0, "Bases turn red litmus blue."),
 M(7, "7.2", 95, "easy", "According to Arrhenius, an acid gives in water:", ["OH⁻ ions", "H⁺ (H₃O⁺) ions", "electrons", "neutrons"], 1, "Arrhenius definition."),
 M(7, "7.2", 97, "medium", "Which of these is a weak acid?", ["HCl", "HNO₃", "H₂SO₄", "CH₃COOH"], 3, "Organic acids ionize only slightly."),
 M(7, "7.2", 98, "medium", "Which of these is a weak base?", ["NaOH", "KOH", "NH₄OH", "Ba(OH)₂"], 2, "NH₄OH and Al(OH)₃ ionize partially."),
 M(7, "7.2", 97, "medium", "Sulphuric acid ionizes in two steps because it is:", ["monoprotic", "diprotic", "a base", "an organic acid"], 1, "It has two replaceable protons."),
 M(7, "7.3", 99, "easy", "According to Bronsted-Lowry, an acid is a:", ["proton acceptor", "proton donor", "electron donor", "OH⁻ donor"], 1, "Acid donates H⁺."),
 M(7, "7.3", 100, "medium", "A substance that can behave both as an acid and as a base is called:", ["neutral", "amphoteric", "alkaline", "saturated"], 1, "Water is amphoteric."),
 M(7, "7.3", 100, "medium", "In NH₃ + H₂O ⇌ NH₄⁺ + OH⁻, the conjugate acid is:", ["NH₃", "H₂O", "NH₄⁺", "OH⁻"], 2, "NH₄⁺ is formed when NH₃ accepts a proton."),
 M(7, "7.4", 100, "easy", "Reactive metals such as Mg and Zn react with dilute acids to give a salt and:", ["oxygen", "hydrogen", "chlorine", "carbon dioxide"], 1, "Metal + acid → salt + H₂."),
 M(7, "7.4", 101, "easy", "Acids react with metal carbonates to release:", ["H₂", "O₂", "CO₂", "NH₃"], 2, "Carbonate + acid → salt + water + CO₂."),
 M(7, "7.4", 101, "medium", "Alkalis react with ammonium salts to liberate:", ["hydrogen", "ammonia", "oxygen", "chlorine"], 1, "NH₄Cl + NaOH → NaCl + H₂O + NH₃."),

 # ---- Chapter 8: Periodic Table and Periodicity
 M(8, "8.1", 105, "easy", "In the modern periodic table, elements are arranged in increasing order of their:", ["atomic mass", "atomic number", "density", "valency"], 1, "Modern periodic law."),
 M(8, "8.2", 106, "easy", "The total number of periods in the modern periodic table is:", ["7", "8", "18", "9"], 0, "Seven periods."),
 M(8, "8.2", 107, "easy", "The total number of groups in the modern periodic table is:", ["7", "8", "16", "18"], 3, "Eighteen groups."),
 M(8, "8.2", 106, "easy", "Each period, except the first, starts with an alkali metal and ends with a:", ["halogen", "noble gas", "transition metal", "metalloid"], 1, "Each period completes a shell."),
 M(8, "8.2", 107, "medium", "Elements of group 2 are called:", ["alkali metals", "alkaline earth metals", "halogens", "noble gases"], 1, "Table 8.2."),
 M(8, "8.2", 107, "medium", "The outermost electronic configuration of group 17 elements is:", ["ns¹", "ns²", "ns² np⁵", "ns² np⁶"], 2, "Seven outer electrons."),
 M(8, "8.2", 107, "medium", "Transition metals are placed in groups:", ["1 and 2", "3 to 12", "13 to 17", "18"], 1, "d-block elements."),
 M(8, "8.2", 107, "medium", "An element with configuration 2, 8, 2 belongs to:", ["period 2, group 2", "period 3, group 2", "period 2, group 8", "period 3, group 12"], 1, "Three shells → period 3; two outer electrons → group 2."),
 M(8, "8.3", 110, "medium", "Group 1 elements form ions with a charge of:", ["+1", "+2", "−1", "−2"], 0, "They lose one electron."),
 M(8, "8.4", 111, "easy", "Atomic radius is half the distance between the nuclei of:", ["two different bonded atoms", "two identical bonded atoms", "an atom and an electron", "two molecules"], 1, "Definition used in the book."),
 M(8, "8.4", 111, "medium", "The covalent radius of carbon is:", ["154 pm", "77 pm", "186 pm", "37 pm"], 1, "Half of 154 pm."),
 M(8, "8.4", 111, "medium", "Moving from left to right in a period, the atomic radius generally:", ["increases", "decreases", "stays the same", "first increases then becomes zero"], 1, "Nuclear charge increases while electrons enter the same shell."),
 M(8, "8.4", 112, "medium", "The first ionization energy of sodium is:", ["+496 kJ mol⁻¹", "−328 kJ mol⁻¹", "+1312 kJ mol⁻¹", "+738 kJ mol⁻¹"], 0, "Book value."),
 M(8, "8.4", 112, "medium", "Down a group, ionization energy:", ["increases", "decreases", "stays constant", "becomes zero"], 1, "Atomic size increases, so outer electrons are held less strongly."),
 M(8, "8.4", 113, "medium", "The energy released when an electron is added to a fluorine atom is:", ["328 kJ mol⁻¹", "496 kJ mol⁻¹", "1680 kJ mol⁻¹", "77 kJ mol⁻¹"], 0, "Electron affinity of F."),
 M(8, "8.4", 113, "easy", "The most electronegative element is:", ["oxygen", "chlorine", "fluorine", "nitrogen"], 2, "Fluorine (4.0)."),

 # ---- Chapter 9: Group Properties and Elements
 M(9, "9.1", 120, "easy", "Group 1 elements are called:", ["halogens", "alkali metals", "noble gases", "transition metals"], 1, "They form alkalis with water."),
 M(9, "9.1", 120, "medium", "Which alkali metal reacts most violently with water?", ["Lithium", "Sodium", "Potassium", "All equally"], 2, "Reactivity increases down the group: Li steadily, Na vigorously, K violently."),
 M(9, "9.1", 120, "medium", "The first element of group 1 that is a gas and a non-metal is:", ["lithium", "hydrogen", "helium", "sodium"], 1, "Hydrogen."),
 M(9, "9.1", 121, "medium", "Down group 1, the density of the metals generally:", ["decreases", "increases", "stays the same", "becomes zero"], 1, "Mass increases more than volume."),
 M(9, "9.2", 121, "easy", "Halogens exist as:", ["monoatomic molecules", "diatomic molecules", "triatomic molecules", "metal crystals"], 1, "F₂, Cl₂, Br₂, I₂."),
 M(9, "9.2", 121, "easy", "The word halogen means:", ["salt-forming", "acid-forming", "noble", "light-giving"], 0, "They react with metals to form salts."),
 M(9, "9.2", 122, "medium", "The oxidising power of halogens:", ["increases down the group", "decreases down the group", "is the same for all", "is zero for chlorine"], 1, "Cl₂ > Br₂ > I₂."),
 M(9, "9.2", 122, "medium", "The hydrogen halide that is a liquid at ordinary temperature is:", ["HCl", "HBr", "HI", "HF"], 3, "HF is a liquid; others are gases."),
 M(9, "9.2", 122, "easy", "Water in swimming pools is sterilized with:", ["fluorine", "chlorine", "bromine", "iodine"], 1, "Book information box."),
 M(9, "9.3", 123, "medium", "In the Haber process for making ammonia, the catalyst used is:", ["platinum", "iron", "nickel", "vanadium pentoxide"], 1, "Iron, a transition metal."),
 M(9, "9.3", 123, "medium", "The catalyst now preferred in the contact process for sulphuric acid is:", ["V₂O₅", "Pt", "Fe", "Ni"], 0, "Platinum is poisoned by arsenic, so V₂O₅ is used."),
 M(9, "9.3", 123, "medium", "Catalysts used in the catalytic converter of a car are:", ["Fe, Co, Ni", "Pt, Pd and Rh", "Na, K and Li", "Cu, Ag and Au"], 1, "Platinum, palladium and rhodium."),
 M(9, "9.4", 123, "easy", "Noble gases show very little chemical reactivity because:", ["they are metals", "their outer shells are complete", "they are liquids", "they have no electrons"], 1, "Octet (He: duplet) is complete."),
 M(9, "9.4", 123, "easy", "Which noble gas has only two electrons in its outermost shell?", ["Neon", "Argon", "Helium", "Krypton"], 2, "He: 1s²."),

 # ---- Chapter 10: Environmental Chemistry
 M(10, "10.1", 131, "easy", "The most abundant gas in the atmosphere is:", ["oxygen", "nitrogen", "argon", "carbon dioxide"], 1, "About 78%."),
 M(10, "10.1", 131, "easy", "The percentage of oxygen in the air by volume is about:", ["78%", "21%", "1%", "0.04%"], 1, "Table 10.1."),
 M(10, "10.1", 131, "medium", "The percentage of carbon dioxide in the air is about:", ["0.04%", "0.934%", "21%", "1%"], 0, "Minor constituent."),
 M(10, "10.1", 131, "medium", "Argon makes up about ______ of the air.", ["0.04%", "0.934%", "21%", "78%"], 1, "Table 10.1."),
 M(10, "10.2", 133, "easy", "The gas that stops red blood cells from carrying oxygen is:", ["CO₂", "CO", "O₃", "N₂"], 1, "Carbon monoxide is extremely poisonous."),
 M(10, "10.2", 132, "medium", "Oxides of sulphur and oxides of nitrogen are collectively written as:", ["SOₓ and NOₓ", "SO and NO", "S₂O and N₂O", "SO₄ and NO₃"], 0, "SOₓ and NOₓ."),
 M(10, "10.2", 132, "medium", "The major source of air pollution is:", ["volcanoes only", "combustion of fossil fuels", "photosynthesis", "rain"], 1, "Burning oil, gas and coal."),
 M(10, "10.3", 134, "easy", "Rain water with a pH between 4.2 and 4.4 is called:", ["pure rain", "acid rain", "alkaline rain", "hard water"], 1, "Definition in the book."),
 M(10, "10.3", 134, "medium", "The 'Father of Acid Rain' is:", ["Robert Angus Smith", "Arrhenius", "Lowry", "Dalton"], 0, "He linked acid rain with pollution in Manchester (1852)."),
 M(10, "10.3", 135, "medium", "Acid rain damages buildings and statues because it is:", ["corrosive", "radioactive", "very cold", "alkaline"], 0, "Its corrosive nature."),

 # ---- Chapter 11: Hydrocarbons
 M(11, "11.1", 146, "easy", "The self-linking property of carbon is called:", ["isomerism", "catenation", "hydrogenation", "cracking"], 1, "Catenation lets carbon form chains and rings."),
 M(11, "11.1", 146, "easy", "Compounds in which carbon forms only single bonds are called:", ["unsaturated", "saturated", "aromatic", "ionic"], 1, "Saturated compounds, e.g. methane."),
 M(11, "11.2", 147, "easy", "The general formula of alkanes is:", ["CₙH₂ₙ", "CₙH₂ₙ₊₂", "CₙH₂ₙ₋₂", "CₙHₙ"], 1, "CₙH₂ₙ₊₂."),
 M(11, "11.2", 147, "easy", "The simplest alkane, also called the parent hydrocarbon, is:", ["ethane", "methane", "propane", "butane"], 1, "CH₄."),
 M(11, "11.2", 147, "medium", "The formula of the alkane having three carbon atoms is:", ["C₃H₆", "C₃H₈", "C₃H₄", "C₃H₁₀"], 1, "n = 3: C₃H₈ (propane)."),
 M(11, "11.2", 147, "medium", "Alkanes are called saturated hydrocarbons because:", ["they dissolve in water", "all four valencies of carbon are satisfied by single bonds", "they contain double bonds", "they are gases"], 1, "Only C–C and C–H single bonds."),
 M(11, "11.2", 148, "medium", "The IUPAC name of a four-carbon chain with one methyl branch on carbon 2 is:", ["2-methylbutane", "2-methylpropane", "n-pentane", "butane"], 0, "Book example: longest chain four carbons → butane; methyl on C-2."),
 M(11, "11.2", 147, "medium", "The system of naming organic compounds is devised by:", ["WHO", "IUPAC", "UNESCO", "NASA"], 1, "International Union of Pure and Applied Chemistry."),
 M(11, "11.3", 150, "medium", "Breaking of large hydrocarbon molecules into smaller ones by heating with a catalyst is called:", ["hydrogenation", "cracking", "combustion", "catenation"], 1, "Cracking."),
 M(11, "11.3", 150, "medium", "The catalyst used in the cracking of naphtha at about 500 °C is:", ["nickel", "zeolite", "iron", "platinum"], 1, "Zeolite."),
 M(11, "11.3", 150, "medium", "Alkanes can be prepared from alkenes and alkynes by adding hydrogen in the presence of:", ["nickel", "zeolite", "V₂O₅", "iron"], 0, "Hydrogenation with Ni catalyst at about 200 °C."),
 M(11, "11.3", 150, "hard", "Which alkane cannot be prepared by hydrogenation of an alkene or alkyne?", ["ethane", "propane", "methane", "butane"], 2, "No alkene or alkyne has only one carbon."),
]

SHORT = [
 # ---- Chapter 5
 S(5, "5.1", 68, "easy", "Define system and surroundings.", "System: any physical or chemical change (or part of the universe) under study. Surroundings: everything else outside the system."),
 S(5, "5.1", 69, "medium", "How do the surroundings change during exothermic and endothermic reactions?", "In an exothermic reaction heat flows to the surroundings, so they get warmer. In an endothermic reaction heat is taken from the surroundings, so they get cooler."),
 S(5, "5.2", 68, "easy", "Define enthalpy and give its unit.", "Enthalpy (H), or heat content, is the total thermal energy stored in a substance (system). Its change is measured in kJ mol⁻¹."),
 S(5, "5.2", 70, "medium", "How is enthalpy different from heat?", "Heat is energy that flows from a hot body to a cold body because of a temperature difference; it is not part of a system. Enthalpy is part of a system and depends on its composition and structure; heat entering or leaving changes the enthalpy."),
 S(5, "5.2", 69, "medium", "Why can the total enthalpy of a system not be measured?", "The total heat content of a system cannot be measured directly; only the change in enthalpy (ΔH) during a process can be measured."),
 S(5, "5.3", 70, "easy", "Define exothermic and endothermic reactions.", "Exothermic: heat is evolved (ΔH negative), e.g. 2H₂ + O₂ → 2H₂O, ΔH = −571.6 kJ. Endothermic: heat is absorbed (ΔH positive), e.g. decomposition of water 2H₂O → 2H₂ + O₂, ΔH = +571.6 kJ."),
 S(5, "5.3", 70, "medium", "Why is ΔH negative for an exothermic reaction?", "Heat leaves the system, so the enthalpy of the products is less than that of the reactants; ΔH = H(products) − H(reactants) is negative."),
 S(5, "5.4", 75, "easy", "What is activation energy?", "The energy that reactant molecules must absorb to reach the transition state so that the reaction can take place."),
 S(5, "5.4", 75, "medium", "What is a transition state?", "The high-energy arrangement formed when excited reactant molecules collide, in which old bonds are partly broken and new bonds partly formed; it changes into products."),
 S(5, "5.4", 77, "easy", "Define catalyst. Give an example.", "A substance that increases the rate of a reaction without itself undergoing any permanent chemical change, e.g. nickel in the hydrogenation of oil."),
 S(5, "5.5", 77, "easy", "Differentiate between aerobic and anaerobic respiration.", "Aerobic respiration occurs in the presence of oxygen; glucose gives CO₂, water and energy. Anaerobic respiration occurs without oxygen (e.g. yeast, bacteria); glucose gives ethanol, CO₂ and energy."),
 S(5, "5.5", 78, "medium", "How do lipids serve as an energy reserve in our body?", "Extra food is stored as lipids in adipose cells. Between meals and during exercise the body uses this store; about half of our fuel comes from lipids."),

 # ---- Chapter 6
 S(6, "6.1", 83, "easy", "Differentiate between reversible and irreversible reactions.", "An irreversible reaction goes in one direction only and to completion. A reversible reaction goes both ways (⇌) and does not go to completion in a closed container, e.g. N₂ + 3H₂ ⇌ 2NH₃."),
 S(6, "6.1", 84, "medium", "When does a reversible reaction go to completion?", "When a product is removed from the mixture, e.g. CO₂ escaping from heated CaCO₃ in an open container, so the backward reaction cannot occur."),
 S(6, "6.1", 85, "medium", "What happens when blue copper sulphate crystals are heated and then cooled with water added?", "On heating they lose water of crystallization and become white anhydrous CuSO₄. Adding water turns it blue again; the change is reversible."),
 S(6, "6.1", 85, "medium", "How can cobalt chloride be used to test for water?", "Anhydrous cobalt chloride is blue; with moisture it becomes pink (hexahydrate). This colour change shows the presence of water."),
 S(6, "6.2", 85, "easy", "Define dynamic equilibrium.", "The state of a reversible reaction in a closed system when the rate of the forward reaction equals the rate of the backward reaction, so concentrations stay constant while both reactions continue."),
 S(6, "6.2", 86, "medium", "Why is chemical equilibrium called dynamic?", "Because both forward and backward reactions continue at equal rates; the reaction has not stopped although the amounts of reactants and products remain constant."),
 S(6, "6.2", 86, "medium", "Give an example of dynamic equilibrium between physical states of water.", "In a closed bottle, water evaporates and vapour condenses at the same rate: H₂O(l) ⇌ H₂O(g), so the amount of liquid stays constant."),
 S(6, "6.1", 83, "easy", "Give one example each of a reversible and an irreversible reaction.", "Reversible: N₂ + 3H₂ ⇌ 2NH₃. Irreversible: AgNO₃ + NaCl → AgCl + NaNO₃ (goes to completion in solution)."),
 S(6, "6.2", 86, "medium", "Why must a system be closed for equilibrium to be set up?", "In an open system a product (often a gas) escapes, so the backward reaction cannot take place and the reaction goes to completion instead of reaching equilibrium."),

 # ---- Chapter 7
 S(7, "7.1", 94, "easy", "Differentiate between natural (organic) acids and mineral acids.", "Organic acids are obtained from natural sources, e.g. citric acid in lemon. Mineral acids are prepared from minerals, e.g. HCl, H₂SO₄, HNO₃."),
 S(7, "7.1", 94, "easy", "Name the acids present in vinegar, lemon and sour milk.", "Vinegar: acetic acid. Lemon: citric acid. Sour milk: lactic acid."),
 S(7, "7.1", 94, "easy", "What is an alkali? Give two examples.", "A base that dissolves in water, e.g. sodium hydroxide (caustic soda) and potassium hydroxide."),
 S(7, "7.2", 95, "easy", "Define acid and base according to Arrhenius.", "Acid: a substance that gives H⁺ (H₃O⁺) ions in water, e.g. HCl. Base: a substance that gives OH⁻ ions in water, e.g. NaOH."),
 S(7, "7.2", 96, "medium", "How does Arrhenius explain neutralization?", "A strong acid and a strong base dissociate completely in water; H₃O⁺ (H⁺) and OH⁻ ions combine to form water with the release of heat, while the salt ions stay in solution."),
 S(7, "7.2", 97, "medium", "Why is acetic acid a weak acid?", "It ionizes only slightly in water; glacial acetic acid ionizes only about 0.132%, so it gives few H₃O⁺ ions."),
 S(7, "7.2", 97, "medium", "Differentiate between strong and weak acids with examples.", "A strong acid ionizes completely in water (HCl, HNO₃, H₂SO₄). A weak acid ionizes only partially (acetic acid, other organic acids)."),
 S(7, "7.3", 99, "easy", "Define acid and base according to Bronsted-Lowry.", "Acid: a proton (H⁺) donor. Base: a proton acceptor."),
 S(7, "7.3", 100, "medium", "Why is water called amphoteric?", "Water can donate a proton (acting as an acid, e.g. with NH₃) and also accept a proton (acting as a base, e.g. with HCl)."),
 S(7, "7.3", 100, "medium", "What are conjugate acid-base pairs? Give an example.", "Species that differ by one proton. In NH₃ + H₂O ⇌ NH₄⁺ + OH⁻, NH₄⁺/NH₃ and H₂O/OH⁻ are conjugate pairs."),
 S(7, "7.4", 100, "easy", "Write any two reactions of acids.", "1) Acid + metal → salt + hydrogen: Zn + 2HCl → ZnCl₂ + H₂. 2) Acid + carbonate → salt + water + CO₂: CaCO₃ + 2HCl → CaCl₂ + H₂O + CO₂. (Also acid + base → salt + water.)"),
 S(7, "7.4", 101, "medium", "How do alkalis react with ammonium salts?", "On warming, an alkali liberates ammonia gas from an ammonium salt: NH₄Cl + NaOH → NaCl + H₂O + NH₃."),

 # ---- Chapter 8
 S(8, "8.1", 105, "easy", "State the modern periodic law.", "The properties of elements are periodic functions of their atomic numbers."),
 S(8, "8.1", 106, "medium", "What is periodicity?", "The repetition of similar properties of elements after regular intervals when they are arranged by atomic number."),
 S(8, "8.2", 106, "easy", "What are periods and groups?", "Periods are the horizontal rows (7 in all); groups are the vertical columns (18 in all) of the periodic table."),
 S(8, "8.2", 107, "medium", "Why do elements in the same group show similar chemical properties?", "They have the same number of electrons in their outermost shells, and chemical properties depend mainly on these electrons."),
 S(8, "8.2", 107, "medium", "Why are elements called s-block and p-block elements?", "Elements whose last electron enters an s sub-shell (groups 1 and 2) are s-block; those whose last electron enters a p sub-shell (groups 13 to 18) are p-block."),
 S(8, "8.2", 107, "medium", "Find the period and group of an element with electronic configuration 2, 8, 7.", "It has three shells, so period 3; seven outer electrons, so group 17. It is chlorine."),
 S(8, "8.3", 110, "medium", "Explain the relation between group number and the charge on ions.", "Group 1 elements lose one electron (+1), group 2 lose two (+2); group 17 gain one electron (−1), group 16 gain two (−2), to get the nearest noble gas configuration."),
 S(8, "8.4", 111, "easy", "Define atomic radius. Give its unit.", "Half the distance between the nuclei of two identical bonded atoms; measured in picometres (1 pm = 10⁻¹² m)."),
 S(8, "8.4", 111, "medium", "Why does the atomic radius decrease across a period?", "Electrons are added to the same shell while the nuclear charge increases, so the outer electrons are pulled closer to the nucleus."),
 S(8, "8.4", 112, "easy", "Define ionization energy.", "The energy needed to remove the most loosely bound electron from the valence shell of an isolated gaseous atom, in kJ mol⁻¹ (e.g. Na: +496 kJ mol⁻¹)."),
 S(8, "8.4", 112, "medium", "Why does ionization energy decrease down a group?", "Atomic size increases down the group, so the outer electron is farther from the nucleus and more shielded, and is removed more easily."),
 S(8, "8.4", 113, "easy", "Define electron affinity.", "The energy change when an electron is added to the outermost shell of an isolated gaseous atom, e.g. 328 kJ mol⁻¹ is released for fluorine."),
 S(8, "8.4", 113, "medium", "Define electronegativity. Which element has the highest value?", "The tendency of an atom in a molecule to attract the shared pair of electrons towards itself. Fluorine has the highest value (4.0)."),

 # ---- Chapter 9
 S(9, "9.1", 120, "easy", "Why are group 1 elements very reactive?", "They have one electron (ns¹) in their outermost shell, which they lose easily to form +1 ions."),
 S(9, "9.1", 120, "medium", "Why does the reactivity of alkali metals increase down the group?", "Atomic size increases, so the single outer electron is lost more easily; e.g. Li reacts steadily, Na vigorously and K violently with water."),
 S(9, "9.1", 120, "medium", "Write the reaction of sodium with water.", "2Na + 2H₂O → 2NaOH + H₂. Sodium reacts vigorously, giving a water-soluble hydroxide and hydrogen gas."),
 S(9, "9.2", 121, "easy", "Why are group 17 elements called halogens?", "They react with metals (alkali and alkaline earth metals) to form salts; 'halogen' means salt-forming."),
 S(9, "9.2", 121, "medium", "Why do the melting and boiling points of halogens increase down the group?", "Atoms get larger with more electrons, so the molecules attract each other more strongly; bromine and iodine therefore have higher melting and boiling points than fluorine and chlorine."),
 S(9, "9.2", 122, "medium", "Explain the displacement reaction of halogens with an example.", "A halogen with greater oxidising power displaces a less reactive halogen from its salt: Cl₂ + 2NaBr → 2NaCl + Br₂; Br₂ + 2NaI → 2NaBr + I₂."),
 S(9, "9.2", 122, "medium", "Why does the thermal stability of hydrogen halides decrease down the group?", "The halogen atom gets bigger, so the H–X bond becomes longer and weaker and needs less heat to break."),
 S(9, "9.3", 122, "easy", "What are transition elements? Give two examples.", "Elements present in the centre of the periodic table (groups 3 to 12, d-block), e.g. iron and copper."),
 S(9, "9.3", 123, "medium", "Give two uses of transition metals as catalysts.", "Iron in the Haber process for ammonia; nickel in the hydrogenation of oils to make margarine (also V₂O₅ in the contact process; Pt, Pd, Rh in catalytic converters)."),
 S(9, "9.3", 123, "medium", "What is a catalytic converter?", "A device in the exhaust of a vehicle that changes harmful gases from the engine into less harmful ones, using platinum, palladium and rhodium as catalysts."),
 S(9, "9.4", 123, "easy", "Why are noble gases unreactive?", "Their outermost shells are complete (8 electrons; helium 2), so they have little tendency to lose, gain or share electrons."),
 S(9, "9.4", 123, "easy", "Name four noble gases.", "Helium, neon, argon and krypton (also xenon, radon)."),

 # ---- Chapter 10
 S(10, "10.1", 131, "easy", "Name the major and minor constituents of air.", "Major: nitrogen (78%) and oxygen (21%). Minor: argon (0.934%), carbon dioxide (0.04%), other noble gases and water vapour (variable)."),
 S(10, "10.1", 131, "medium", "Why is the composition of air not exactly the same everywhere?", "The amounts of gases vary slightly from place to place, season to season and day to night; water vapour depends on humidity."),
 S(10, "10.2", 132, "easy", "Name any four major air pollutants.", "Carbon monoxide, oxides of nitrogen (NOₓ), oxides of sulphur (SOₓ) and particulates (also CO₂, hydrocarbons, ozone)."),
 S(10, "10.2", 133, "medium", "Why is carbon monoxide dangerous?", "It is extremely poisonous; it stops red blood cells from carrying oxygen, causing suffocation and death."),
 S(10, "10.2", 133, "medium", "Write two harmful effects of oxides of nitrogen.", "They damage the lungs and irritate the eyes; they damage vegetation and help cause acid rain."),
 S(10, "10.2", 134, "medium", "How does smog affect human health?", "Smog can cause allergies, asthma and lung infections; it also reduces plant growth by lowering photosynthesis."),
 S(10, "10.3", 134, "easy", "What is acid rain?", "Rain water with pH about 4.2 to 4.4, formed when oxides of sulphur and nitrogen from burning fossil fuels dissolve in moisture in the air."),
 S(10, "10.3", 135, "medium", "Write two effects of acid rain on soil and buildings.", "It makes soil more acidic and washes away plant nutrients; its corrosive nature damages buildings, monuments, statues and bridges."),

 # ---- Chapter 11
 S(11, "11.1", 146, "easy", "What are hydrocarbons?", "Organic compounds made of carbon and hydrogen only, e.g. methane CH₄, ethane C₂H₆."),
 S(11, "11.1", 146, "easy", "What is catenation?", "The self-linking property of carbon by which it forms long straight or branched chains and rings."),
 S(11, "11.1", 146, "medium", "Why does carbon form covalent bonds and not ionic bonds?", "Carbon has four outer electrons and is at the centre of the periodic table, so it cannot easily lose or gain four electrons; it shares them, forming four covalent bonds."),
 S(11, "11.2", 147, "easy", "Define alkanes and write their general formula.", "Saturated hydrocarbons containing only C–C and C–H single bonds; general formula CₙH₂ₙ₊₂."),
 S(11, "11.2", 147, "easy", "Why are alkanes called saturated hydrocarbons?", "All four valencies of each carbon are fully satisfied by single bonds with hydrogen or carbon atoms."),
 S(11, "11.2", 147, "medium", "Write the molecular formulas of propane and butane.", "Propane: C₃H₈. Butane: C₄H₁₀."),
 S(11, "11.2", 148, "medium", "Write the steps for naming an alkane by the IUPAC system.", "Find the longest continuous chain and name it (but-, pent- + -ane); name each branch (e.g. methyl); number the chain from the end nearest the branch and write the number before the branch name, e.g. 2-methylbutane."),
 S(11, "11.2", 147, "medium", "Give two uses of methane.", "It is mainly used as a fuel; it is also used to make hydrogen, carbon black, carbon disulphide and chloroform."),
 S(11, "11.3", 150, "easy", "What is cracking?", "Breaking of large hydrocarbon molecules into smaller, more useful ones by heating at high temperature with a catalyst, e.g. naphtha at about 500 °C with zeolite."),
 S(11, "11.3", 150, "medium", "Why is cracking important?", "Large hydrocarbons are in less demand; cracking turns them into smaller hydrocarbons that are in more demand, so fuel supply increases and balances demand."),
 S(11, "11.3", 150, "medium", "How is ethane prepared from ethene?", "By hydrogenation: CH₂=CH₂ + H₂ → CH₃–CH₃ in the presence of nickel at about 200 °C."),
 S(11, "11.3", 150, "medium", "Why can methane not be prepared by hydrogenation?", "Hydrogenation adds hydrogen to an alkene or alkyne, which must have at least two carbon atoms; methane has only one carbon."),
]

LONG_A = [
 # (a) parts, 5 marks
 L(5, "5.3", 70, "medium", "What are exothermic and endothermic reactions? Explain with examples, showing the sign of ΔH.", "Every physical or chemical change evolves or absorbs heat (heat of reaction). Exothermic: heat is evolved, surroundings get warmer, enthalpy of the system decreases, ΔH negative; e.g. 2H₂ + O₂ → 2H₂O, ΔH = −571.6 kJ; burning of fuels. Endothermic: heat is absorbed, surroundings get cooler, enthalpy increases, ΔH positive; e.g. decomposition of water 2H₂O → 2H₂ + O₂, ΔH = +571.6 kJ; melting of ice. The same amount of energy is absorbed when an exothermic reaction is reversed."),
 L(5, "5.4", 75, "medium", "How does a reaction take place? Explain activation energy and the effect of a catalyst with an energy diagram.", "Reactant molecules collide; only excited molecules with enough energy form the high-energy transition state, which changes into products. The energy needed to reach the transition state is the activation energy. The energy difference between reactants and products is ΔH. A catalyst provides a path with lower activation energy, so the reaction is faster, without itself changing (Ni in hydrogenation, Pt/V₂O₅ in H₂SO₄ manufacture)."),
 L(6, "6.2", 85, "medium", "What is dynamic equilibrium? Explain with the example of the formation of ammonia.", "At first only the forward reaction N₂ + 3H₂ → 2NH₃ occurs. As ammonia builds up, it decomposes back. Finally the forward and backward rates become equal and the amounts of N₂, H₂ and NH₃ stay constant though both reactions continue. This needs a closed system; with a catalyst at about 400 °C it is reached in minutes."),
 L(6, "6.1", 83, "medium", "Explain reversible and irreversible changes with the help of hydrated copper sulphate and cobalt chloride.", "Heating blue hydrated CuSO₄·5H₂O drives off water of crystallization and leaves white anhydrous CuSO₄; adding water turns it blue again, so the change is reversible. Blue anhydrous CoCl₂ takes up moisture to form purple dihydrate and then pink hexahydrate; heating reverses it. An irreversible change, such as AgNO₃ + NaCl → AgCl + NaNO₃, goes to completion and cannot return."),
 L(10, "10.3", 134, "medium", "What is acid rain? Describe how it is formed and its effects on soil, aquatic life and buildings.", "Rain with pH about 4.2–4.4 (Robert Angus Smith first linked it with pollution, 1852). Burning fossil fuels releases SO₂ and oxides of nitrogen, which mix with moisture to form acid droplets; wind carries them far and they fall as rain, snow, hail or fog. Effects: soil becomes acidic and loses nutrients, lowering crop yield; lakes become acidic, harming fish and other aquatic life; forests are damaged; corrosive acid damages buildings, monuments, statues, bridges and railings."),
 L(7, "7.2", 95, "medium", "Explain the Arrhenius concept of acids and bases. Give its limitations.", "Acid gives H⁺ (H₃O⁺) in water (HCl, HNO₃); base gives OH⁻ in water (NaOH, KOH). Neutralization: H₃O⁺ + OH⁻ → 2H₂O + heat. Strong acids/bases ionize completely, weak ones partially. Limitations: it applies only in water, and cannot explain bases like NH₃ that have no OH⁻."),
 L(7, "7.3", 99, "medium", "Explain the Bronsted-Lowry concept of acids and bases with examples of conjugate pairs.", "Acid = proton donor; base = proton acceptor; water is not needed. HCl + H₂O → H₃O⁺ + Cl⁻ (HCl acid, H₂O base). NH₃ + H₂O ⇌ NH₄⁺ + OH⁻ (H₂O acid, NH₃ base), so water is amphoteric. Conjugate pairs differ by one proton: NH₄⁺/NH₃, H₂O/OH⁻. All Arrhenius acids and bases are Bronsted-Lowry, but not the reverse."),
 L(8, "8.2", 106, "medium", "Describe the salient features of the modern periodic table.", "Elements are arranged by increasing atomic number. Seven horizontal periods: each (except the first) starts with an alkali metal and ends with a noble gas, and represents filling of one shell. Eighteen vertical groups (families): elements in a group have the same outer configuration and similar properties (group 1 alkali metals ns¹, group 2 alkaline earth ns², 3–12 transition metals, 13 boron, 14 carbon, 15 nitrogen, 16 oxygen, 17 halogens, 18 noble gases). Elements are in s, p, d and f blocks."),
 L(8, "8.4", 111, "medium", "Define atomic radius and ionization energy. Explain their trends in periods and groups.", "Atomic radius: half the distance between nuclei of two identical bonded atoms (pm). Ionization energy: energy to remove the most loosely bound electron from an isolated gaseous atom (kJ mol⁻¹). Across a period, nuclear charge rises with electrons in the same shell, so radius decreases and ionization energy increases. Down a group, new shells are added, so radius increases and ionization energy decreases."),
 L(8, "8.4", 113, "medium", "Define electron affinity and electronegativity. How do they vary in the periodic table?", "Electron affinity: energy change when an electron is added to an isolated gaseous atom (F: 328 kJ mol⁻¹ released). Electronegativity: tendency of a bonded atom to attract the shared pair (F = 4.0, highest). Both increase across a period (atoms get smaller) and decrease down a group (atoms get larger)."),
 L(9, "9.1", 120, "medium", "Describe the properties of group 1 elements.", "Alkali metals have one outer electron (ns¹) and lose it easily, so they are very reactive (except hydrogen, a gas and non-metal). Down the group atomic size increases and reactivity increases: Li reacts steadily, Na vigorously, K violently with water to give soluble hydroxides and hydrogen; reactions with chlorine also become more vigorous. Density increases down the group; their oxides are basic."),
 L(9, "9.2", 121, "medium", "Describe the properties of group 17 elements (halogens).", "Seven outer electrons; they gain one electron to form anions; diatomic, very reactive non-metals. Atomic radius, melting and boiling points increase down the group. They form salts with metals. They are oxidising agents; oxidising power decreases down the group (Cl₂ > Br₂ > I₂), so a more reactive halogen displaces a less reactive one from its salt. With hydrogen they form hydrogen halides (strong acids in water; HF liquid, others gases); thermal stability decreases down the group."),
 L(10, "10.2", 132, "medium", "Name the major air pollutants. Describe their sources and harmful effects.", "CO₂, CO, NOₓ, SOₓ, hydrocarbons, particulates and ozone. Main source: combustion of fossil fuels; also industry, vehicles and crop burning. Effects: CO₂ increases global warming; CO is poisonous and stops blood carrying oxygen; NOₓ damages lungs, eyes and plants and causes acid rain; SOₓ causes acid rain and breathing problems; ozone causes chest pain and coughing; smog causes asthma and allergies."),
 L(11, "11.3", 150, "medium", "Describe two methods for the preparation of alkanes.", "1) Cracking: large hydrocarbons are heated at high temperature with a catalyst; naphtha at about 500 °C with zeolite gives smaller alkanes and alkenes (5 to 10 carbons), matching supply with demand. 2) Hydrogenation (reduction) of alkenes and alkynes: H₂ is added with Ni catalyst at about 200 °C: C₂H₄ + H₂ → C₂H₆; C₂H₂ + 2H₂ → C₂H₆. Methane cannot be made this way."),
 L(11, "11.2", 147, "medium", "What are alkanes? Explain their naming by the IUPAC system with examples.", "Saturated hydrocarbons, CₙH₂ₙ₊₂, with only single bonds; methane is the parent. IUPAC: find the longest continuous chain (root: meth-, eth-, prop-, but-, pent-) and add -ane; name branches (methyl); number from the end nearest the branch; e.g. CH₃CH(CH₃)CH₂CH₃ is 2-methylbutane; an unbranched chain is n-butane."),
]

LONG_B = [
 # (b) parts, 4 marks
 L(6, "6.2", 85, "medium", "State the conditions needed for dynamic equilibrium. Why is it called dynamic?", "It is reached only by a reversible reaction in a closed system, when the rate of the forward reaction equals the rate of the backward reaction. It is dynamic because both reactions keep going; only the amounts of reactants and products stay constant. Time to reach it depends on the reaction and conditions (ammonia at about 400 °C with a catalyst: minutes)."),
 L(8, "8.4", 111, "medium", "Explain the trend of atomic radius in a period and in a group.", "Across a period (Li to Ne) electrons enter the same shell while the nuclear charge increases, so they are pulled closer and the radius decreases. Down a group a new shell is added at each step, so the radius increases. Example: covalent radius of carbon is 77 pm (half of 154 pm)."),
 L(9, "9.2", 122, "medium", "How do halogens act as oxidising agents? Explain the displacement of one halogen by another.", "Halogens gain electrons easily, so they oxidise other substances; oxidising power decreases down the group (Cl₂ > Br₂ > I₂). A more reactive halogen displaces a less reactive halogen from its salt solution: Cl₂ + 2KBr → 2KCl + Br₂; Br₂ + 2NaI → 2NaBr + I₂."),
 L(11, "11.3", 150, "medium", "What is cracking? Why is it important?", "Cracking breaks large hydrocarbon molecules into smaller ones by heating at high temperature with a catalyst; naphtha at about 500 °C with zeolite gives hydrocarbons of 5 to 10 carbons. It is important because large hydrocarbons are in less demand while small ones (fuels) are in more demand, so cracking balances supply with demand and increases fuel supply."),
 L(5, "5.2", 69, "easy", "Define enthalpy. How is it different from heat?", "Enthalpy is the total heat content of a system (kJ mol⁻¹); only its change ΔH can be measured. Heat is energy flowing from a hot to a cold body due to a temperature difference; it is not part of the system. At constant pressure, ΔH equals the heat evolved or absorbed."),
 L(5, "5.5", 77, "medium", "Explain aerobic and anaerobic respiration.", "Aerobic: in the presence of oxygen; glucose → pyruvate → 6CO₂ + 6H₂O + energy; exothermic. Anaerobic: without oxygen in organisms like yeast and bacteria; glucose → ethanol + CO₂ + energy; also exothermic but gives less energy."),
 L(6, "6.1", 83, "medium", "Differentiate between reversible and irreversible reactions with examples.", "Irreversible: goes only forward and to completion, e.g. AgNO₃ + NaCl → AgCl + NaNO₃. Reversible: goes both ways and does not complete in a closed vessel, e.g. N₂ + 3H₂ ⇌ 2NH₃; CaCO₃ ⇌ CaO + CO₂ (completes in an open vessel as CO₂ escapes). Physical example: hydrated CuSO₄ ⇌ anhydrous CuSO₄ + water."),
 L(7, "7.1", 94, "easy", "Name four organic acids and their natural sources.", "Acetic acid – vinegar; citric acid – lemon, orange; lactic acid – sour milk, curd; formic acid – ant sting (also oxalic acid – tomato; tartaric acid – tamarind; ascorbic acid – amla, guava)."),
 L(7, "7.4", 100, "medium", "Describe the characteristic reactions of acids.", "1) With alkalis or metal oxides: salt + water (HCl + NaOH → NaCl + H₂O). 2) With reactive metals (Mg, Zn): salt + hydrogen (Zn + 2HCl → ZnCl₂ + H₂). 3) With carbonates and hydrogencarbonates: salt + water + CO₂ (Na₂CO₃ + 2HCl → 2NaCl + H₂O + CO₂)."),
 L(7, "7.2", 97, "medium", "Differentiate between strong and weak acids and bases with examples.", "Strong acids ionize completely in water (HCl, HNO₃, H₂SO₄ in two steps); weak acids ionize partially (acetic acid only about 0.132%). Strong bases ionize completely (NaOH, KOH); weak bases partially (NH₄OH, Al(OH)₃)."),
 L(8, "8.3", 109, "medium", "Explain why elements in the same group have similar chemical properties, with group 1 and group 17 as examples.", "Chemical properties depend on outer electrons, which are the same in a group. Group 1 (ns¹) all lose one electron to form +1 ions and basic oxides; tendency increases down the group. Group 17 (ns² np⁵) all gain one electron to form −1 ions and salts with metals; reactivity decreases down the group."),
 L(9, "9.3", 122, "medium", "Write the uses of transition metals as catalysts.", "Iron: Haber process for ammonia (urea fertilizer). V₂O₅ (earlier Pt): contact process for sulphuric acid. Pt, Pd, Rh: catalytic converters in car exhausts. Nickel: hydrogenation of oils to make margarine/banaspati ghee."),
 L(10, "10.1", 131, "easy", "Describe the composition of the atmosphere.", "Major constituents: nitrogen about 78%, oxygen about 21%. Minor: argon 0.934%, carbon dioxide 0.04%, other noble gases (about 1% in all), water vapour (variable with humidity). Composition varies slightly with place, season and time."),
 L(10, "10.3", 134, "medium", "What is acid rain? How is it formed and what are its effects?", "Rain with pH about 4.2–4.4. Burning fossil fuels releases SO₂ and oxides of nitrogen, which mix with moisture to form acid droplets carried by wind and falling as rain, snow, hail or fog. Effects: makes soil acidic and washes away nutrients, harms aquatic life and forests, lowers crop yield, corrodes buildings, statues and bridges."),
 L(10, "10.2", 133, "medium", "Explain the harmful effects of carbon monoxide and carbon dioxide.", "CO: extremely poisonous; stops red blood cells from carrying oxygen, causing suffocation and death. CO₂: higher levels increase global warming, melting ice caps, warming oceans, raising sea levels and causing extreme weather such as heat waves and heavy rain."),
 L(11, "11.1", 146, "easy", "What are saturated hydrocarbons? Explain catenation.", "Saturated hydrocarbons have only single bonds between atoms (e.g. methane, ethane). Catenation is the self-linking property of carbon: because of its small size it forms short, strong covalent bonds with itself, giving long straight or branched chains and rings."),
]
