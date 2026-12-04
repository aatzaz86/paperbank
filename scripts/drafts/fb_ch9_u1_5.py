"""Federal Board Chemistry 9 (NBF, NCP 2022-23): units 1-5.
Rows: MCQ/MCQ_S (sec, page, slo, q, [correct, wrong, wrong, wrong], why); SRQ/ERQ (sec, page, slo, q, ans)."""

C1 = dict(  # Nature of Science in Chemistry
MCQ=[
    ("1.1", 6, "A-01", "Chemistry is the study of matter, its properties, composition and its interactions with:", ["Other matter and energy", "Living things only", "Space and time only", "Numbers and shapes"], "Definition."),
    ("1.2", 6, "A-02", "The branch of chemistry that deals with carbon compounds (except carbonates, oxides and carbides) is:", ["Organic chemistry", "Inorganic chemistry", "Physical chemistry", "Analytical chemistry"], "Carbon compounds."),
    ("1.2", 6, "A-02", "The branch that deals with the methods and instruments for finding the composition of matter is:", ["Analytical chemistry", "Biochemistry", "Industrial chemistry", "Geochemistry"], "Analysis."),
    ("1.2", 6, "A-02", "Chemical changes taking place in living organisms are studied in:", ["Biochemistry", "Nuclear chemistry", "Polymer chemistry", "Astrochemistry"], "Life processes."),
    ("1.2", 7, "A-02", "The branch of chemistry that deals with changes in atomic nuclei is:", ["Nuclear chemistry", "Physical chemistry", "Inorganic chemistry", "Environmental chemistry"], "Nuclei."),
    ("1.2", 7, "A-02", "Large-scale production of chemical substances is the subject of:", ["Industrial chemistry", "Analytical chemistry", "Medicinal chemistry", "Geochemistry"], "Large scale."),
    ("1.2", 7, "A-02", "The study of chemical reactions in stars, planets and interstellar space is:", ["Astrochemistry", "Geochemistry", "Physical chemistry", "Environmental chemistry"], "Space."),
    ("1.2", 7, "A-02", "The study of the chemical composition of rocks, minerals and soils of the Earth's crust is:", ["Geochemistry", "Astrochemistry", "Biochemistry", "Polymer chemistry"], "Earth."),
    ("1.2", 6, "A-02", "The branch dealing with laws and theories that explain the structure and changes of matter is:", ["Physical chemistry", "Organic chemistry", "Industrial chemistry", "Medicinal chemistry"], "Laws and theories."),
    ("1.2", 7, "A-02", "Nylon, polyester and Teflon are studied in:", ["Polymer chemistry", "Nuclear chemistry", "Geochemistry", "Analytical chemistry"], "Polymers."),
]
,
MCQ_S=[
    ("1.2", 6, "A-02", "A team checks a river for toxic substances released by a factory and their effect on people. They are working in:", ["Environmental chemistry", "Astrochemistry", "Polymer chemistry", "Nuclear chemistry"], "Pollutants and their effects."),
    ("1.2", 7, "A-02", "A pharmaceutical lab designs a new drug that binds to a specific enzyme. This work belongs to:", ["Medicinal chemistry", "Geochemistry", "Physical chemistry", "Industrial chemistry"], "Drug design."),
    ("1.2", 7, "A-02", "Doctors use a radioactive isotope to destroy cancer cells. This application comes from:", ["Nuclear chemistry", "Organic chemistry", "Analytical chemistry", "Environmental chemistry"], "Radioisotopes."),
    ("1.4", 8, "A-02", "Forensic experts analyse an unknown white powder found at a crime scene to find what it contains. They use:", ["Analytical chemistry", "Polymer chemistry", "Astrochemistry", "Nuclear chemistry"], "Identification."),
    ("1.2", 6, "A-02", "A scientist studies how enzymes digest food in the human stomach. Her field is:", ["Biochemistry", "Geochemistry", "Inorganic chemistry", "Industrial chemistry"], "Living organisms."),
    ("1.4", 8, "A-02", "Lithium-ion batteries for mobile phones are developed mainly using knowledge of:", ["Inorganic chemistry", "Biochemistry", "Astrochemistry", "Polymer chemistry"], "Metal compounds."),
    ("1.2", 7, "A-02", "A factory makes thousands of tonnes of fertilizer every year. The planning of this production is part of:", ["Industrial chemistry", "Astrochemistry", "Biochemistry", "Nuclear chemistry"], "Large-scale."),
    ("1.3", 7, "A-03", "\"Why is carbon called the backbone of organic compounds?\" This essential question belongs to:", ["Organic chemistry", "Nuclear chemistry", "Geochemistry", "Analytical chemistry"], "Carbon compounds."),
]
,
SRQ=[
    ("1.1", 6, "A-01", "Define chemistry. How are the states of matter (solid, liquid, gas and plasma) involved in chemical interactions?", "Chemistry is the study of matter, its properties, composition and its interactions with other matter and energy. Reactions occur between substances in all states: solids react with solutions (Zn with CuSO₄), gases react (H₂ + Cl₂), and plasma in stars and neon signs involves ionised gas."),
    ("1.2", 6, "A-02", "Name any three branches of chemistry and state what each deals with.", "Organic: carbon compounds. Inorganic: elements and compounds other than organic ones. Physical: laws and theories of structure and changes of matter. (Also analytical, biochemistry, environmental, etc.)"),
    ("1.2", 7, "A-02", "Differentiate between biochemistry and medicinal chemistry with one example each.", "Biochemistry studies chemical changes in living organisms (digestion by enzymes). Medicinal chemistry studies drug–target interaction and develops new medicines (designing a pain-killer)."),
    ("1.3", 7, "A-03", "Write one essential question each for nuclear chemistry, environmental chemistry and polymer chemistry.", "Nuclear: how do nuclear reactions differ from chemical reactions? Environmental: how do human activities cause air pollution? Polymer: how does a polymer's structure affect its properties?"),
    ("1.4", 8, "A-02", "Give three daily-life applications of chemistry.", "Medicines made by organic chemists; Li-ion batteries (inorganic); water purification by sedimentation, filtration and disinfection (environmental); forensic analysis (analytical)."),
    ("1.2", 7, "A-02", "Differentiate between geochemistry and astrochemistry.", "Geochemistry: composition and changes of elements in the Earth's crust (rocks, minerals, soil, water). Astrochemistry: chemical processes in stars, planets, comets and interstellar space."),
]
,
ERQ=[
    ("1.2", 6, "A-02", "(a) Define chemistry. (b) Describe four branches of chemistry. (c) Explain how chemistry helps in medicine and in environmental protection.",
     "(a) Study of matter, its properties, composition and interactions with matter and energy. (b) Organic, inorganic, physical, analytical (or biochemistry, nuclear, etc.) with what each studies. (c) Medicinal/organic chemists make drugs; nuclear medicine uses isotopes; environmental chemists find pollutants and treat water by sedimentation, filtration and disinfection."),
    ("1.3", 7, "A-03", "(a) What is an essential question? (b) Write essential questions for physical, organic and inorganic chemistry. (c) How do such questions help a student?",
     "(a) A broad question that guides study of a branch. (b) Physical: how does atomic structure affect chemical behaviour? Organic: why is carbon the backbone of organic compounds? Inorganic: how do metals and non-metals react? (c) They focus learning, link topics and encourage inquiry."),
    ("1.4", 8, "A-02", "A research centre has a biochemistry lab, a medicinal chemistry lab and a nuclear medicine lab. (a) State the work done in each. (b) Why does a research centre need separate labs? (c) Name one other branch it could add and its use.",
     "(a) Biochemistry: enzymes and processes in the body; medicinal: designing new drugs; nuclear: radioisotopes for diagnosis and cancer therapy. (b) Each branch focuses on different problems and needs special methods and equipment. (c) Analytical chemistry to test purity of drugs (or any valid branch)."),
]
)

C2 = dict(  # Matter
MCQ=[
    ("2.1", 16, "B-01", "Anything that has mass and occupies space is called:", ["Matter", "Energy", "Force", "Power"], "Definition."),
    ("2.1", 16, "B-03", "The state of matter that is an ionised gas is:", ["Plasma", "Liquid crystal", "Solid", "Liquid"], "Fourth state."),
    ("2.1", 16, "B-03", "Some crystalline solids on heating turn into a cloudy state called:", ["Liquid crystal", "Plasma", "Colloid", "Vapour"], "Intermediate state."),
    ("2.1", 17, "B-02", "Which state of matter is the most compressible?", ["Gas", "Liquid", "Solid", "Liquid crystal"], "Large empty spaces."),
    ("2.1", 17, "B-02", "Which state has a definite volume but no definite shape?", ["Liquid", "Solid", "Gas", "Plasma"], "Takes container's shape."),
    ("2.3", 18, "B-04", "Diamond, graphite and fullerenes are:", ["Allotropes of carbon", "Isotopes of carbon", "Compounds of carbon", "Mixtures of carbon"], "Different structural forms of one element."),
    ("2.3", 18, "B-04", "Diamond is very hard because it has:", ["A strong three-dimensional network of covalent bonds", "Layers held by weak forces", "Free electrons", "Ionic bonds"], "Each C bonded to four others."),
    ("2.3", 18, "B-04", "Graphite conducts electricity because it has:", ["Delocalised electrons between layers", "A 3-D network", "Ions in it", "No bonds"], "One free electron per C."),
    ("2.2", 18, "B-05", "Which of the following is a compound?", ["Carbon dioxide", "Air", "Brass", "Iron"], "Fixed ratio, chemically combined."),
    ("2.2", 18, "B-05", "Which of the following is a mixture?", ["Air", "Water", "Sodium chloride", "Oxygen"], "Variable composition."),
    ("2.2", 18, "B-05", "The components of a compound are present in:", ["A fixed ratio by mass", "Any ratio", "Equal masses always", "A variable ratio"], "Law of definite proportions."),
    ("2.4", 19, "B-06", "Sugar dissolved in water forms a:", ["Solution", "Suspension", "Colloid", "Compound"], "Homogeneous mixture."),
    ("2.5", 24, "B-06", "Milk is an example of a:", ["Colloid", "True solution", "Suspension", "Element"], "Particles do not settle."),
    ("2.5", 24, "B-06", "Sand in water is an example of a:", ["Suspension", "Solution", "Colloid", "Compound"], "Particles settle."),
    ("2.5", 24, "B-06", "Scattering of a light beam by particles (Tyndall effect) is shown by:", ["Colloids", "True solutions", "Pure water", "Pure elements"], "Medium-sized particles."),
    ("2.4", 21, "B-07", "A solution that cannot dissolve more solute at a given temperature is:", ["Saturated", "Unsaturated", "Dilute", "Supersaturated"], "Definition."),
    ("2.4", 21, "B-07", "For most solids, solubility in water:", ["Increases with temperature", "Decreases with temperature", "Does not depend on temperature", "Becomes zero on heating"], "More dissolves when hot."),
    ("2.4", 19, "B-06", "In a solution of salt in water, water is the:", ["Solvent", "Solute", "Precipitate", "Suspension"], "Larger component that dissolves."),
]
,
MCQ_S=[
    ("2.1", 17, "B-02", "Ali melts wax in a test tube and then lets it cool; the liquid wax turns back into a solid. This process is:", ["Freezing", "Melting", "Condensation", "Evaporation"], "Liquid to solid."),
    ("2.1", 17, "B-02", "When liquid wax solidifies, the change is physical because:", ["It is reversible and no new substance forms", "A new substance forms", "Its chemical composition changes", "Heat is lost permanently"], "Only the state changes."),
    ("2.1", 17, "B-02", "During the solidification of wax, which property stays the same?", ["Chemical composition", "State", "Shape", "Arrangement of particles"], "Same substance."),
    ("2.1", 17, "B-02", "While liquid wax cools into a solid, its particles:", ["Come closer together without changing identity", "Break into new atoms", "Become a different substance", "Disappear"], "Physical change."),
    ("2.4", 21, "B-07", "Sara adds sugar to cold water until no more dissolves; on warming the glass, more sugar dissolves. This shows that:", ["Solubility of sugar increases with temperature", "Sugar is insoluble", "Warm water is a suspension", "The solution is a colloid"], "Temperature effect."),
    ("2.5", 24, "B-06", "A torch beam is visible when shone through milk but not through salt water. This is because milk is a:", ["Colloid", "True solution", "Compound", "Suspension that settles"], "Tyndall effect."),
    ("2.5", 24, "B-06", "Muddy water is left in a jar overnight and a layer of soil settles at the bottom. Muddy water is a:", ["Suspension", "Solution", "Colloid", "Element"], "Large particles settle."),
    ("2.3", 18, "B-04", "A cutting tool for glass and rocks has diamond tips. Diamond is chosen because:", ["It has a strong three-dimensional network structure", "It is a soft layered solid", "It conducts electricity", "It is a mixture"], "Hardness."),
    ("2.3", 18, "B-04", "The lead in pencils is graphite. It leaves a mark on paper because:", ["Its layers slide easily over each other", "It is very hard", "It has a 3-D network", "It is a metal"], "Weak forces between layers."),
]
,
SRQ=[
    ("2.2", 18, "B-05", "State the difference between a compound and a mixture. Briefly describe the composition of each.", "Compound: two or more elements chemically combined in a fixed ratio; new properties; separated only chemically (H₂O). Mixture: substances physically mixed in any ratio; keep their own properties; separated physically (air)."),
    ("2.5", 24, "B-06", "Differentiate between solution, colloid and suspension with one example each.", "Solution: particles < 1 nm, transparent, do not settle, no Tyndall effect (salt water). Colloid: 1–1000 nm, translucent, do not settle, Tyndall effect (milk). Suspension: > 1000 nm, opaque, settle on standing (sand in water)."),
    ("2.3", 18, "B-04", "What are allotropes? Explain why diamond is hard but graphite is soft and slippery.", "Different structural forms of the same element in the same state. Diamond: each C bonded to four others in a rigid 3-D network. Graphite: layers of hexagonal rings held by weak forces, so layers slide."),
    ("2.1", 16, "B-03", "Name the four states of matter and describe plasma and liquid crystals.", "Solid, liquid, gas, plasma. Plasma: ionised gas at very high temperature or in a strong electric field (stars, neon signs). Liquid crystal: cloudy state of some heated crystalline solids with properties of both liquids and solids (LCD screens)."),
    ("2.4", 21, "B-07", "Explain the effect of temperature on solubility. How can an unsaturated solution be made saturated?", "Solubility of most solids increases with temperature. Add more solute until no more dissolves, evaporate some solvent, or cool the solution."),
    ("2.1", 17, "B-02", "Compare solids, liquids and gases in terms of shape, volume and compressibility.", "Solid: fixed shape and volume, not compressible. Liquid: fixed volume, no fixed shape, slightly compressible. Gas: no fixed shape or volume, highly compressible."),
    ("2.2", 18, "B-05", "Classify as element, compound or mixture: brass, carbon dioxide, iron, air, sodium chloride, sugar solution.", "Elements: iron. Compounds: carbon dioxide, sodium chloride. Mixtures: brass, air, sugar solution."),
]
,
ERQ=[
    ("2.5", 24, "B-06", "(a) Define solution, colloid and suspension. (b) Compare them in particle size, appearance and settling. (c) How can you show that milk is a colloid?",
     "(a) Homogeneous mixture; mixture with intermediate-sized dispersed particles; heterogeneous mixture with large particles. (b) <1 nm, transparent, no settling; 1–1000 nm, translucent, no settling; >1000 nm, opaque, settles. (c) Shine a light beam through it: the path is visible (Tyndall effect) and the particles do not settle or pass out on filtering."),
    ("2.3", 18, "B-04", "(a) What are allotropes? (b) Describe the structures of diamond and graphite. (c) Relate their structures to one use of each.",
     "(a) Different forms of the same element. (b) Diamond: each C bonded tetrahedrally to four C in a 3-D network; graphite: each C bonded to three in flat hexagonal layers held by weak forces, with delocalised electrons. (c) Diamond: cutting tools (hard). Graphite: electrodes (conducts) or lubricant/pencils (layers slide)."),
    ("2.2", 18, "B-05", "(a) Differentiate between elements, compounds and mixtures. (b) Give two examples of each. (c) Why are the properties of water different from those of hydrogen and oxygen?",
     "(a) Element: one kind of atom; compound: elements combined in a fixed ratio; mixture: physical combination in any ratio. (b) Na, O₂; H₂O, NaCl; air, brass. (c) In water the elements are chemically combined; a new substance with new properties forms."),
    ("2.4", 21, "B-07", "(a) Define saturated and unsaturated solutions. (b) Explain how temperature affects solubility of a solid. (c) A student dissolves 36 g of salt in 100 g of water at 20 °C and no more dissolves. Is the solution saturated? What will happen on heating?",
     "(a) Saturated: holds the maximum solute at that temperature; unsaturated: can dissolve more. (b) Particles move faster and solvent separates solute particles more, so solubility of most solids rises. (c) Saturated; on heating it becomes unsaturated and can dissolve more salt."),
]
)

C3 = dict(  # Atomic Structure
MCQ=[
    ("3.2", 32, "B-13", "The relative charge on a proton is:", ["+1", "−1", "0", "+2"], "Positive."),
    ("3.2", 32, "B-13", "The particle with almost negligible mass (1/1836 of a proton) is the:", ["Electron", "Neutron", "Proton", "Nucleus"], "Very light."),
    ("3.2", 32, "B-11", "Protons and neutrons in a nucleus are held together by the:", ["Strong nuclear force", "Electrostatic force", "Gravitational force", "Magnetic force"], "Overcomes repulsion."),
    ("3.3", 33, "B-16", "The number of protons in the nucleus of an atom is its:", ["Atomic number", "Mass number", "Neutron number", "Valency"], "Proton number."),
    ("3.4", 34, "B-19", "The mass number of an atom equals the number of:", ["Protons + neutrons", "Protons + electrons", "Neutrons only", "Electrons only"], "Nucleons."),
    ("3.5", 35, "B-20", "Isotopes of an element have the same number of protons but different numbers of:", ["Neutrons", "Electrons", "Protons", "Shells"], "Definition."),
    ("3.5", 36, "B-21", "Isotopes of an element have:", ["Same chemical properties", "Different chemical properties", "Different atomic numbers", "Different electronic configurations"], "Same electrons."),
    ("3.7", 41, "B-09", "The shells around the nucleus are also called:", ["Energy levels", "Orbitals", "Nuclei", "Sub-shells"], "Fixed energies."),
    ("3.7", 41, "B-09", "The maximum number of electrons in the second shell (L) is:", ["8", "2", "18", "32"], "2n² = 8."),
    ("3.7", 41, "B-30", "The electronic configuration of sodium (Z = 11) is:", ["2, 8, 1", "2, 8, 2", "2, 9", "2, 1, 8"], "11 electrons."),
    ("3.5", 35, "B-22", "An atom ⁵⁸₂₆X has electrons, protons and neutrons respectively:", ["26, 26, 32", "26, 26, 58", "32, 26, 26", "26, 32, 26"], "58 − 26 = 32."),
    ("3.6", 39, "B-26", "A cation is formed when an atom:", ["Loses electrons", "Gains electrons", "Loses protons", "Gains neutrons"], "Positive ion."),
    ("3.6", 39, "B-27", "The number of electrons in Cl⁻ (Z = 17) is:", ["18", "17", "16", "35"], "Gains one."),
    ("3.4", 34, "B-23", "Relative atomic masses are compared with:", ["1/12 the mass of a carbon-12 atom", "The mass of a hydrogen molecule", "The mass of an oxygen atom", "1/16 the mass of carbon-12"], "Standard."),
    ("3.5", 37, "B-25", "The isotope used to find the age of fossils is:", ["Carbon-14", "Carbon-12", "Uranium-235", "Hydrogen-1"], "Carbon dating."),
    ("3.5", 37, "B-24", "Isotopes with unstable nuclei that emit radiation are called:", ["Radioisotopes", "Allotropes", "Isomers", "Ions"], "Radioactive."),
    ("3.1", 30, "B-08", "Rutherford's experiment showed that most of the atom is:", ["Empty space with a small dense nucleus", "A solid sphere", "Made only of electrons", "Without charge"], "Most α particles pass through."),
    ("3.2", 33, "B-15", "In an electric field, a beam of electrons bends towards the:", ["Positive plate", "Negative plate", "No plate", "Magnetic north"], "Opposite charges attract."),
    ("3.3", 33, "B-18", "Radioactive decay can change an atom into a different element because it changes the:", ["Proton number", "Number of electrons only", "Number of shells only", "Physical state"], "Identity depends on Z."),
]
,
MCQ_S=[
    ("3.5", 35, "B-22", "A scientist finds that an atom of element X has 17 protons, 18 neutrons and 17 electrons. Its mass number is:", ["35", "17", "18", "52"], "17 + 18."),
    ("3.7", 41, "B-30", "For the atom with 17 protons, 18 neutrons and 17 electrons, the electronic configuration is:", ["2, 8, 7", "2, 8, 8", "2, 7, 8", "2, 7"], "17 electrons."),
    ("3.5", 35, "B-20", "One atom has 17 protons and 18 neutrons; another has 17 protons and 20 neutrons. They are:", ["Isotopes of the same element", "Different elements", "Allotropes", "Ions"], "Same Z."),
    ("3.5", 38, "B-28", "An element has two isotopes: mass 24 (90%) and mass 25 (10%). Its relative atomic mass is:", ["24.1", "24.5", "24.9", "25.0"], "(24 × 90 + 25 × 10) ÷ 100."),
    ("3.5", 38, "B-28", "Chlorine is 75% ³⁵Cl and 25% ³⁷Cl. Its relative atomic mass is:", ["35.5", "36.0", "35.0", "37.0"], "(35 × 75 + 37 × 25) ÷ 100."),
    ("3.5", 37, "B-25", "A hospital injects a patient with a radioactive tracer to obtain an image of the thyroid gland. This is an example of using:", ["Isotopes in medical imaging", "Allotropes in medicine", "Ions in batteries", "Compounds in fertilizers"], "Medical isotopes."),
    ("3.6", 39, "B-26", "An atom with configuration 2, 8, 2 reacts and forms an ion. The ion formed is:", ["X²⁺", "X²⁻", "X⁺", "X⁶⁻"], "Loses two electrons."),
    ("3.5", 37, "B-25", "Archaeologists measure the carbon-14 left in an old wooden boat. They are trying to find its:", ["Age", "Density", "Colour", "Melting point"], "Carbon dating."),
]
,
SRQ=[
    ("3.5", 35, "B-22", "One atom has 17 protons and 18 neutrons; another has 17 protons and 20 neutrons. (a) Are they isotopes? (b) Will their chemical properties be the same? Justify.", "(a) Yes, same proton number (17) but different neutrons. (b) Same, because both have 17 electrons with configuration 2, 8, 7; chemical properties depend on electrons."),
    ("3.2", 32, "B-13", "State the relative charges and relative masses of proton, neutron and electron.", "Proton: +1, 1. Neutron: 0, 1. Electron: −1, 1/1836 (almost zero)."),
    ("3.5", 38, "B-28", "Calculate the relative atomic mass of chlorine: ³⁵Cl 75% and ³⁷Cl 25%.", "(35 × 75 + 37 × 25) ÷ 100 = (2625 + 925) ÷ 100 = 35.5."),
    ("3.7", 41, "B-09", "Write the electronic configurations of Mg (12), Al (13) and Ar (18). Why does a larger shell mean higher energy?", "Mg 2, 8, 2; Al 2, 8, 3; Ar 2, 8, 8. A larger shell is farther from the nucleus, so its electrons have higher energy and are held less tightly."),
    ("3.5", 37, "B-25", "Give two uses of isotopes with examples.", "Carbon-14 for dating fossils and old objects; radioactive iodine/technetium for medical imaging; cobalt-60 for cancer treatment."),
    ("3.6", 39, "B-26", "Describe the formation of Na⁺ and Cl⁻ ions from their atoms.", "Na (2, 8, 1) loses one electron → Na⁺ (2, 8). Cl (2, 8, 7) gains one electron → Cl⁻ (2, 8, 8)."),
    ("3.2", 33, "B-15", "How do protons, electrons and neutrons behave when passed between charged plates?", "Protons bend towards the negative plate, electrons (more strongly, being light) towards the positive plate, neutrons pass undeflected."),
    ("3.1", 30, "B-08", "State two observations of Rutherford's gold foil experiment and what each showed.", "Most α particles passed straight: atom is mostly empty. A few deflected or bounced back: a small, dense, positive nucleus."),
]
,
ERQ=[
    ("3.5", 35, "B-20", "(a) Define isotopes. (b) Find the protons, neutrons and electrons in ¹²₆C and ¹⁴₆C. (c) Explain why isotopes of an element have the same chemical properties but can differ in stability.",
     "(a) Atoms of one element with the same protons, different neutrons. (b) ¹²C: 6, 6, 6; ¹⁴C: 6, 8, 6. (c) Same electrons and configuration give the same chemistry; a different number of neutrons can make the nucleus unstable (¹⁴C is radioactive)."),
    ("3.5", 38, "B-29", "(a) Define relative atomic mass. (b) Magnesium has ²⁴Mg 79%, ²⁵Mg 10% and ²⁶Mg 11%. Calculate its relative atomic mass. (c) Why is relative atomic mass not a whole number?",
     "(a) Average mass of the atoms of an element compared with 1/12 of a ¹²C atom. (b) (24 × 79 + 25 × 10 + 26 × 11) ÷ 100 = (1896 + 250 + 286) ÷ 100 = 24.32. (c) It is a weighted average of isotopes."),
    ("3.7", 41, "B-30", "(a) Write the electronic configurations of O, Na and Cl. (b) Predict the ions they form. (c) How do the octet and duplet rules help predict chemical behaviour?",
     "(a) O 2, 6; Na 2, 8, 1; Cl 2, 8, 7. (b) O²⁻, Na⁺, Cl⁻. (c) Atoms lose, gain or share electrons to reach 8 (or 2 for H, Li) electrons like noble gases, which tells which ions or bonds form."),
    ("3.2", 32, "B-14", "(a) Describe the structure of an atom. (b) Compare proton, neutron and electron (charge, mass, location). (c) Why is an atom electrically neutral?",
     "(a) A small dense nucleus of protons and neutrons with electrons in shells around it. (b) Proton +1, mass 1, nucleus; neutron 0, mass 1, nucleus; electron −1, 1/1836, shells. (c) Number of protons equals number of electrons."),
]
)

C4 = dict(  # Periodic Table and Periodicity of Properties
MCQ=[
    ("4.1", 47, "C-01", "In the modern periodic table elements are arranged in order of increasing:", ["Atomic number", "Atomic mass", "Density", "Neutron number"], "Periodic law."),
    ("4.1", 47, "C-01", "The horizontal rows of the periodic table are called:", ["Periods", "Groups", "Blocks", "Families"], "Seven periods."),
    ("4.1", 47, "C-01", "The number of periods in the periodic table is:", ["7", "8", "18", "9"], "Seven."),
    ("4.1", 48, "C-02", "An element with configuration 2, 8, 3 is in period and group:", ["Period 3, group 13 (IIIA)", "Period 2, group 3", "Period 3, group 2", "Period 8, group 3"], "Three shells, three valence electrons."),
    ("4.2", 52, "C-03", "Elements of group 2 form ions with charge:", ["+2", "+1", "−2", "−6"], "Lose two electrons."),
    ("4.1", 49, "C-04", "Elements in the same group show similar chemical properties because they have the same number of:", ["Valence electrons", "Shells", "Neutrons", "Protons"], "Same outer configuration."),
    ("4.3", 55, "C-07", "Atomic size across a period from left to right:", ["Decreases", "Increases", "Remains the same", "First decreases then increases"], "Nuclear charge increases."),
    ("4.3", 56, "C-07", "Which of the following has the largest atomic size?", ["Bromine", "Chlorine", "Fluorine", "Oxygen"], "Most shells."),
    ("4.3", 58, "C-07", "Ionization energy down a group:", ["Decreases", "Increases", "Stays the same", "Becomes zero"], "Outer electrons farther away."),
    ("4.4", 61, "C-07", "Metallic character down a group:", ["Increases", "Decreases", "Remains constant", "Disappears"], "Easier to lose electrons."),
    ("4.4", 62, "C-10", "Down group 1, the reactivity of alkali metals:", ["Increases", "Decreases", "Stays the same", "First increases then decreases"], "Electron lost more easily."),
    ("4.4", 62, "C-10", "Down group 1, the melting point of alkali metals:", ["Decreases", "Increases", "Stays the same", "Doubles"], "Weaker metallic bonding."),
    ("4.7", 65, "C-13", "At room temperature bromine is a:", ["Red-brown liquid", "Pale yellow gas", "Grey-black solid", "Yellow-green gas"], "Only liquid halogen."),
    ("4.7", 65, "C-13", "Chlorine at room temperature is a:", ["Yellow-green gas", "Red-brown liquid", "Grey-black solid", "Colourless gas"], "Appearance."),
    ("4.7", 66, "C-15", "Down group 17, the reactivity of halogens:", ["Decreases", "Increases", "Stays the same", "First decreases then increases"], "Harder to gain electron."),
    ("4.7", 66, "C-14", "Chlorine water added to potassium bromide solution turns it orange because:", ["Chlorine displaces bromine", "Bromine displaces chlorine", "Potassium is formed", "No reaction occurs"], "More reactive halogen displaces."),
    ("4.7", 66, "C-16", "The most thermally stable hydrogen halide is:", ["HF", "HCl", "HBr", "HI"], "Strongest H–X bond."),
    ("4.5", 64, "C-17", "Which pair of properties is typical of transition elements?", ["High density and variable oxidation states", "Low density and low melting point", "Form only colourless compounds", "Soft and very reactive with water"], "Typical properties."),
    ("4.5", 64, "C-17", "Iron used in the Haber process acts as a:", ["Catalyst", "Reactant", "Product", "Inhibitor"], "Transition metal catalyst."),
    ("4.8", 67, "C-18", "Noble gases are unreactive because they:", ["Have complete outer shells", "Are metals", "Have no electrons", "Are very heavy"], "Stable configuration."),
    ("4.8", 67, "C-18", "Noble gases exist as:", ["Monatomic gases", "Diatomic gases", "Metallic solids", "Ionic solids"], "Single atoms."),
    ("4.9", 67, "C-20", "Non-metals are generally:", ["Poor conductors of heat and electricity", "Malleable and ductile", "Shiny and sonorous", "Good conductors of electricity"], "Except graphite."),
    ("4.3", 59, "C-07", "Electronegativity across a period from left to right:", ["Increases", "Decreases", "Stays the same", "Becomes zero"], "Greater nuclear pull."),
]
,
MCQ_S=[
    ("4.1", 48, "C-02", "Element X has 17 protons. In the periodic table it is in:", ["Group 17, period 3", "Group 1, period 3", "Group 7, period 2", "Group 17, period 2"], "2, 8, 7."),
    ("4.4", 62, "C-12", "A teacher drops small pieces of Li, Na and K in water. K reacts most violently because:", ["Its outer electron is farthest from the nucleus and is lost most easily", "It has the most protons", "It is the lightest", "It has a full outer shell"], "Reactivity increases down group 1."),
    ("4.4", 63, "C-11", "Rubidium is below potassium in group 1. It is expected to:", ["React with water more violently than potassium", "Not react with water", "Be a gas", "Form Rb²⁺ ions"], "Trend down the group."),
    ("4.7", 66, "C-15", "Astatine is below iodine in group 17. It is most likely a:", ["Dark solid, less reactive than iodine", "Pale yellow gas", "Very reactive gas", "Colourless liquid"], "Trend down the group."),
    ("4.7", 66, "C-14", "A student adds iodine solution to sodium chloride solution and sees no change. This is because:", ["Iodine is less reactive than chlorine", "Iodine is more reactive", "Sodium is unreactive", "Chlorine is a metal"], "Cannot displace."),
    ("4.5", 64, "C-17", "A car exhaust's catalytic converter contains platinum and rhodium. These metals are used because transition metals:", ["Act as catalysts", "Are very light", "Are unreactive gases", "Form only white compounds"], "Catalysis."),
    ("4.8", 67, "C-19", "Argon is filled in electric bulbs because it:", ["Is unreactive due to a full outer shell", "Conducts electricity", "Is coloured", "Is very reactive"], "Prevents filament oxidation."),
    ("4.9", 68, "C-20", "An unknown element is shiny, malleable and conducts electricity. It is most likely a:", ["Metal", "Non-metal", "Noble gas", "Halogen"], "Metal properties."),
]
,
SRQ=[
    ("4.7", 65, "C-15", "Write the names of the group VII elements. Describe the trend in physical state and density down the group.", "Fluorine, chlorine, bromine, iodine, astatine. State changes from gas (F₂, Cl₂) to liquid (Br₂) to solid (I₂); density increases down the group."),
    ("4.4", 61, "C-07", "Compare the reactivity of metals and non-metals down a group using electron behaviour.", "Metals react by losing electrons; down a group size increases, the outer electron is held less tightly, so reactivity increases. Non-metals react by gaining electrons; down a group the added electron is attracted less, so reactivity decreases."),
    ("4.2", 52, "C-03", "Explain the relationship between group number and the charge on ions, with examples.", "Groups 1, 2, 13 lose 1, 2, 3 electrons forming +1, +2, +3 ions (Na⁺, Mg²⁺, Al³⁺). Groups 15, 16, 17 gain 3, 2, 1 electrons forming −3, −2, −1 ions (N³⁻, O²⁻, Cl⁻)."),
    ("4.5", 64, "C-17", "State four properties of transition elements and give two industrial uses as catalysts.", "High density, high melting point, variable oxidation states, coloured compounds, catalysts. Iron in the Haber process; V₂O₅ in the Contact process; nickel in making margarine; Pt/Rh in catalytic converters."),
    ("4.7", 66, "C-14", "What happens when chlorine water is added to potassium iodide solution? Write the equation and explain.", "Solution turns brown as iodine is displaced: Cl₂ + 2KI → 2KCl + I₂. Chlorine is more reactive than iodine."),
    ("4.3", 55, "C-07", "How do atomic size and ionization energy change across a period and down a group? Give reasons.", "Across: size decreases, IE increases (more nuclear charge, same shells). Down: size increases, IE decreases (more shells, outer electrons farther and shielded)."),
    ("4.9", 67, "C-20", "Compare metals and non-metals in thermal and electrical conductivity, malleability and melting points.", "Metals: good conductors, malleable and ductile, mostly high melting points. Non-metals: poor conductors (except graphite), brittle solids, mostly low melting points."),
    ("4.8", 67, "C-19", "Why are noble gases unreactive and monatomic? Give one use each of helium and argon.", "Their outer shells are full (duplet for He, octet for others) so they do not lose, gain or share electrons. Helium: balloons; argon: filling bulbs."),
]
,
ERQ=[
    ("4.4", 62, "C-10", "(a) Describe trends down group 1 in melting point, density and reactivity. (b) Explain the reactivity trend. (c) Predict how caesium reacts with water and write the equation.",
     "(a) Melting point decreases, density increases (generally), reactivity increases. (b) Atoms get bigger, outer electron farther and more shielded, lost more easily. (c) Explosively, forming caesium hydroxide and hydrogen: 2Cs + 2H₂O → 2CsOH + H₂."),
    ("4.7", 65, "C-15", "(a) Describe the appearance of halogens at room temperature. (b) Explain displacement reactions of halogens with an example. (c) Arrange HF, HCl, HBr, HI in order of thermal stability and explain.",
     "(a) F₂ pale yellow gas, Cl₂ yellow-green gas, Br₂ red-brown liquid, I₂ grey-black solid. (b) A more reactive halogen displaces a less reactive one from its salt: Cl₂ + 2KBr → 2KCl + Br₂. (c) HF > HCl > HBr > HI; the H–X bond gets weaker as the halogen atom gets larger."),
    ("4.3", 55, "C-07", "(a) What is periodicity? (b) Describe the trends of atomic radius, ionization energy and electronegativity across period 3. (c) Why does metallic character decrease across a period?",
     "(a) The repetition of properties at regular intervals when elements are arranged by atomic number. (b) Radius decreases, ionization energy and electronegativity increase from Na to Cl. (c) Nuclear charge increases with the same number of shells, so electrons are held tighter and lost less easily."),
    ("4.1", 48, "C-08", "Element Y has atomic number 20. (a) Write its electronic configuration. (b) Find its group and period. (c) Predict whether it is a metal or non-metal, the ion it forms and the formula of its chloride.",
     "(a) 2, 8, 8, 2. (b) Group 2, period 4. (c) Metal; Y²⁺; YCl₂ (it is calcium)."),
]
)

C5 = dict(  # Chemical Bonding
MCQ=[
    ("5.1", 74, "B-30", "Atoms react with each other to attain:", ["A noble gas electronic configuration", "More protons", "More neutrons", "A larger nucleus"], "Stability."),
    ("5.3", 76, "B-33", "A bond formed by complete transfer of electrons is:", ["Ionic bond", "Covalent bond", "Metallic bond", "Coordinate bond"], "Ions formed."),
    ("5.3", 78, "B-33", "A covalent bond is formed by:", ["Sharing of electron pairs", "Transfer of electrons", "Free electrons", "Gain of protons"], "Shared electrons."),
    ("5.3", 82, "B-33", "In a coordinate covalent bond the shared pair of electrons is donated by:", ["One atom only", "Both atoms equally", "A metal ion", "No atom"], "Dative bond."),
    ("5.3", 80, "B-41", "The number of covalent bonds between the two nitrogen atoms in N₂ is:", ["3", "1", "2", "4"], "Triple bond."),
    ("5.3", 80, "B-41", "The oxygen molecule O₂ has a:", ["Double bond", "Single bond", "Triple bond", "Ionic bond"], "Two shared pairs."),
    ("5.3", 76, "B-34", "Which two elements form an ionic compound: W (2, 4), X (2, 8), Y (2, 8, 1), Z (2, 8, 7)?", ["Y and Z", "W and X", "X and Y", "Z and W"], "Metal and non-metal."),
    ("5.3", 78, "B-41", "Which of the following has a covalent bond?", ["HCl", "NaCl", "MgO", "KBr"], "Two non-metals."),
    ("5.6", 90, "B-33", "A metallic bond is the attraction between positive metal ions and:", ["A sea of delocalised electrons", "Negative ions", "Shared electron pairs", "Neutrons"], "Electron sea."),
    ("5.5", 87, "B-38", "Molten sodium chloride conducts electricity because:", ["Its ions are free to move", "It has free electrons", "Its bonds become covalent", "It becomes a metal"], "Mobile ions."),
    ("5.5", 87, "B-36", "Ionic compounds generally have:", ["High melting points", "Low melting points", "No melting points", "Very low boiling points"], "Strong electrostatic forces."),
    ("5.4", 85, "B-37", "Water has a high boiling point for its size because of:", ["Hydrogen bonding", "Ionic bonding", "Metallic bonding", "No forces"], "Strong intermolecular forces."),
    ("5.5", 88, "B-40", "Graphite is used as an electrode because it:", ["Conducts electricity", "Is very hard", "Is ionic", "Is a gas"], "Delocalised electrons."),
    ("5.6", 91, "B-36", "Metals are malleable because:", ["Layers of ions can slide without breaking the metallic bond", "They have ionic bonds", "They have no electrons", "They are brittle"], "Electron sea holds ions."),
    ("5.5", 87, "B-39", "Hydrogen chloride gas conducts electricity when dissolved in water because it:", ["Ionizes to form H⁺ and Cl⁻ ions", "Forms a metal", "Becomes ionic solid", "Forms free electrons"], "Ionization in water."),
]
,
MCQ_S=[
    ("5.5", 87, "B-36", "An unknown solid has a very high melting point, does not conduct as a solid but conducts when molten. It is most likely:", ["An ionic compound", "A metal", "A simple covalent compound", "A noble gas"], "Typical ionic properties."),
    ("5.6", 91, "B-40", "Copper is used for electrical wires because:", ["It has delocalised electrons and is ductile", "It is ionic", "It is brittle", "It is a covalent gas"], "Metallic bonding."),
    ("5.3", 76, "B-41", "Calcium (2, 8, 8, 2) reacts with chlorine (2, 8, 7). The compound formed is:", ["CaCl₂, ionic", "CaCl, covalent", "Ca₂Cl, ionic", "CaCl₂, covalent"], "Ca²⁺ and two Cl⁻."),
    ("5.5", 88, "B-40", "Diamond is used to cut glass while graphite is used as a lubricant. The difference is due to their:", ["Different structures", "Different elements", "Different charges", "Different isotopes"], "Allotropes with different bonding."),
    ("5.4", 85, "B-37", "Ice floats on water. This unusual property is due to:", ["Hydrogen bonding giving an open structure", "Ionic bonds in ice", "Metallic bonds", "Free electrons"], "Lower density."),
]
,
SRQ=[
    ("5.3", 76, "B-33", "Define ionic, covalent, coordinate covalent and metallic bonds.", "Ionic: electrostatic attraction between oppositely charged ions formed by electron transfer. Covalent: attraction between shared electron pairs and two nuclei. Coordinate: covalent bond where one atom donates both electrons. Metallic: attraction between metal cations and a sea of delocalised electrons."),
    ("5.3", 77, "B-41", "Draw dot-and-cross diagrams for NaCl and MgO.", "Na gives its 1 outer electron to Cl → [Na]⁺[Cl]⁻ with 8 electrons around Cl. Mg gives 2 electrons to O → [Mg]²⁺[O]²⁻."),
    ("5.3", 79, "B-41", "Draw dot-and-cross diagrams for H₂O and CO₂ and state the type of covalent bonds.", "H₂O: two single O–H bonds with two lone pairs on O. CO₂: O=C=O, two double bonds."),
    ("5.5", 87, "B-34", "Differentiate between ionic and covalent compounds (any three points).", "Ionic: high melting points, conduct when molten or in solution, usually soluble in water. Covalent (simple): low melting points, usually do not conduct, often soluble in organic solvents."),
    ("5.5", 87, "B-38", "Justify why metals conduct as solids but ionic compounds conduct only when molten or dissolved.", "Metals have delocalised electrons free to move in the solid. In ionic solids the ions are fixed in the lattice; they move only when molten or dissolved."),
    ("5.3", 82, "B-33", "Explain the formation of a coordinate covalent bond in the ammonium ion.", "N in NH₃ has a lone pair; it donates both electrons to H⁺, forming NH₄⁺ in which all four N–H bonds become identical."),
    ("5.4", 85, "B-37", "What are intermolecular forces? How do they affect melting and boiling points?", "Weak attractions between molecules (e.g. hydrogen bonding, dipole forces). The stronger these forces, the more energy needed to separate molecules, so higher melting and boiling points."),
]
,
ERQ=[
    ("5.5", 87, "B-36", "An unknown solid is hard and crystalline, has a very high melting point, does not conduct as a solid but conducts when melted. (a) Identify the type of bonding. (b) Describe how this bonding is formed. (c) Relate its structure to its high melting point and conductivity.",
     "(a) Ionic. (b) A metal atom transfers electrons to a non-metal atom; the oppositely charged ions attract strongly, forming a giant lattice. (c) Strong electrostatic forces throughout the lattice need much energy to break; ions are fixed in the solid but free to move when molten, so it conducts only then."),
    ("5.3", 78, "B-41", "(a) Draw dot-and-cross diagrams for H₂, O₂ and N₂. (b) Name the type of bond in each. (c) Why is N₂ very unreactive?",
     "(a) H–H with one shared pair; O=O with two shared pairs; N≡N with three shared pairs. (b) Single, double, triple covalent. (c) The triple bond is very strong and needs a lot of energy to break."),
    ("5.6", 90, "B-36", "(a) Describe metallic bonding. (b) Use it to explain electrical conductivity, malleability and high melting points of metals. (c) Why is aluminium used for overhead cables?",
     "(a) Positive metal ions in a sea of delocalised electrons. (b) Free electrons carry current; layers of ions slide but the electron sea keeps them bonded; strong attraction needs much energy to break. (c) Good conductor, light (low density) and resists corrosion."),
    ("5.5", 88, "B-40", "(a) Compare the structures of diamond and graphite. (b) Explain why graphite conducts electricity and diamond does not. (c) Suggest an industrial use of each based on structure.",
     "(a) Diamond: each C bonded to 4 others, 3-D network. Graphite: each C bonded to 3 in layers. (b) Graphite has one delocalised electron per carbon; diamond's electrons are all in bonds. (c) Diamond: drill and cutting tools; graphite: electrodes or lubricant."),
]
)
