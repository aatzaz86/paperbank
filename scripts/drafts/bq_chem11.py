# -*- coding: utf-8 -*-
"""Balochistan (BTBB) Chemistry 11 (Grade XI / HSSC-I) — English only (Inter is English medium). Written by
PaperBank in our own words from the BTBB "A Textbook of Chemistry Grade 11" (National Curriculum 2006 edition,
currently prescribed for Class 11). 12 chapters (1-12). Numericals verified by scripts/check_bq_chem11.py.
Format — MCQ: (sec, diff, q, [correct, w, w, w], why); SHORT/LONG: (sec, diff, q, ans)."""

U = {}

U[1] = dict(MCQ=[
 ("1.1", "easy", "The number of particles in one mole of a substance is:", ["6.022 × 10²³", "3.011 × 10²³", "1.6 × 10⁻¹⁹", "9.8"], "Avogadro's number is 6.022 × 10²³."),
 ("1.4", "medium", "The reactant that is completely used up and limits the amount of product is called the:", ["limiting reactant", "excess reactant", "catalyst", "product"], "The limiting reactant is fully consumed and limits the product."),
 ("1.1", "medium", "The molar mass of water (H₂O) is approximately:", ["18 g/mol", "16 g/mol", "32 g/mol", "44 g/mol"], "H₂O = 2(1) + 16 = 18 g/mol."),
], SHORT=[
 ("1.1", "easy", "Define a mole.", "A mole is the amount of a substance that contains as many elementary particles (atoms, molecules or ions) as there are atoms in exactly 12 g of carbon-12, i.e. 6.022 × 10²³ particles (Avogadro's number)."),
 ("1.3", "medium", "What is meant by percentage composition of a compound?", "Percentage composition is the mass percentage of each element present in a compound; it is found by dividing the mass of each element in one mole of the compound by the molar mass and multiplying by 100."),
 ("1.4", "medium", "Differentiate between a limiting reactant and an excess reactant.", "The limiting reactant is the reactant that is completely consumed in a reaction and therefore decides (limits) the amount of product formed; the excess reactant is the one that is left over after the reaction is complete."),
], LONG=[
 ("1.2", "hard", "Calculate the number of moles in 36 g of water (H₂O), and the number of molecules it contains. (molar mass of water = 18 g/mol)", "Number of moles n = mass / molar mass = 36 g ÷ 18 g/mol = 2 moles. Number of molecules = number of moles × Avogadro's number = 2 × 6.022 × 10²³ = 1.2044 × 10²⁴ molecules. (The mole links the mass of a substance to the number of particles it contains.)"),
 ("1.5", "medium", "What is meant by percentage yield? Explain with its formula and why it is usually less than 100%.", "Percentage yield is a measure of the efficiency of a reaction. It is the ratio of the actual yield (the amount of product actually obtained) to the theoretical yield (the amount calculated from the balanced equation), expressed as a percentage: % yield = (actual yield ÷ theoretical yield) × 100. It is usually less than 100% because of side reactions, incomplete reactions, and losses during handling and purification of the product."),
])

U[2] = dict(MCQ=[
 ("2.4", "easy", "The model in which electrons revolve in fixed energy levels was proposed by:", ["Bohr", "Dalton", "Thomson", "Rutherford"], "Bohr's atomic model has fixed energy levels."),
 ("2.6", "medium", "The quantum number that describes the shape of an orbital is the:", ["azimuthal (l)", "principal (n)", "magnetic (m)", "spin (s)"], "The azimuthal quantum number l describes orbital shape."),
 ("2.2", "medium", "The nucleus of the atom was discovered by:", ["Rutherford", "Bohr", "Chadwick", "Dalton"], "Rutherford's gold-foil experiment discovered the nucleus."),
], SHORT=[
 ("2.3", "easy", "State Planck's quantum theory.", "Planck's quantum theory states that energy is not emitted or absorbed continuously but in small packets called quanta; the energy of each quantum is E = hf, where h is Planck's constant and f is the frequency of radiation."),
 ("2.6", "medium", "Name the four quantum numbers.", "The four quantum numbers are: the principal quantum number (n), the azimuthal (angular momentum) quantum number (l), the magnetic quantum number (m), and the spin quantum number (s)."),
 ("2.7", "medium", "What is meant by electronic configuration?", "Electronic configuration is the arrangement of electrons of an atom in its various shells, subshells and orbitals, written according to the order of increasing energy and following the Aufbau principle, Pauli's exclusion principle and Hund's rule."),
], LONG=[])

U[3] = dict(MCQ=[
 ("3.1", "easy", "The shape of a water (H₂O) molecule is:", ["bent (angular)", "linear", "trigonal planar", "tetrahedral"], "Due to two lone pairs on oxygen, water is bent."),
 ("3.3", "medium", "The overlapping of atomic orbitals to form bonds is explained by:", ["Valence Bond Theory", "Kinetic theory", "Collision theory", "Quantum theory"], "Valence Bond Theory explains bonding by orbital overlap."),
 ("3.1", "medium", "The shape of a methane (CH₄) molecule is:", ["tetrahedral", "linear", "bent", "square planar"], "CH₄ has four bond pairs and no lone pairs, so it is tetrahedral."),
], SHORT=[
 ("3.2", "easy", "What is resonance?", "Resonance is the representation of a molecule or ion by two or more valid Lewis structures (resonance structures) that differ only in the arrangement of electrons; the actual structure is a resonance hybrid of these and is more stable than any single structure."),
 ("3.4", "medium", "Define bond energy and bond length.", "Bond energy is the average energy required to break one mole of a particular bond in the gaseous state; bond length is the average distance between the nuclei of two bonded atoms. A stronger bond generally has a higher bond energy and a shorter bond length."),
], LONG=[])

U[4] = dict(MCQ=[
 ("4.2", "easy", "At constant temperature, the volume of a gas is inversely proportional to its pressure. This is:", ["Boyle's law", "Charles's law", "Avogadro's law", "Graham's law"], "Boyle's law: V ∝ 1/P at constant T."),
 ("4.3", "medium", "At constant pressure, the volume of a gas is directly proportional to its absolute temperature. This is:", ["Charles's law", "Boyle's law", "Dalton's law", "Graham's law"], "Charles's law: V ∝ T at constant P."),
 ("4.11", "medium", "The fourth state of matter, consisting of ionized gas, is:", ["plasma", "liquid", "solid", "vapour"], "Plasma is the fourth state of matter."),
], SHORT=[
 ("4.1", "easy", "State any two postulates of the kinetic molecular theory of gases.", "Gas molecules are very small and are in constant, random motion; the actual volume of the molecules is negligible compared with the volume of the container; the molecules exert no force of attraction on each other; and their collisions are perfectly elastic (any two)."),
 ("4.8", "medium", "State Dalton's law of partial pressures.", "Dalton's law states that the total pressure of a mixture of non-reacting gases is equal to the sum of the partial pressures of the individual gases: P(total) = P₁ + P₂ + P₃ + …"),
 ("4.6", "medium", "Why do real gases deviate from ideal behaviour?", "Real gases deviate from ideal behaviour at high pressure and low temperature because, under these conditions, the actual volume of the gas molecules and the forces of attraction between them (both ignored by the ideal gas assumptions) become significant."),
], LONG=[
 ("4.5", "hard", "A gas occupies 2.0 litres at a pressure of 3.0 atm. What will be its volume if the pressure is changed to 6.0 atm at constant temperature? State the law used.", "By Boyle's law, at constant temperature P₁V₁ = P₂V₂. Here P₁ = 3.0 atm, V₁ = 2.0 L, P₂ = 6.0 atm. So V₂ = P₁V₁ / P₂ = (3.0 × 2.0) / 6.0 = 6.0 / 6.0 = 1.0 litre. The volume decreases to 1.0 L, which agrees with Boyle's law: at constant temperature, increasing the pressure decreases the volume."),
 ("4.9", "medium", "State Graham's law of diffusion and explain its meaning.", "Graham's law of diffusion states that, at the same temperature and pressure, the rate of diffusion (or effusion) of a gas is inversely proportional to the square root of its molar mass (or density): rate ∝ 1/√M. This means that lighter gases diffuse faster than heavier gases; for example, hydrogen diffuses much faster than carbon dioxide because it has a smaller molar mass."),
])

U[5] = dict(MCQ=[
 ("5.2", "easy", "The force of attraction between a hydrogen atom and a highly electronegative atom (N, O, F) of another molecule is:", ["hydrogen bonding", "ionic bonding", "metallic bonding", "covalent bonding"], "Hydrogen bonding occurs between H and N, O or F."),
 ("5.3", "medium", "The resistance of a liquid to flow is called its:", ["viscosity", "surface tension", "vapour pressure", "density"], "Viscosity is a liquid's resistance to flow."),
 ("5.3", "medium", "The property due to which the surface of a liquid behaves like a stretched membrane is:", ["surface tension", "viscosity", "diffusion", "evaporation"], "Surface tension makes a liquid surface act like a membrane."),
], SHORT=[
 ("5.3", "easy", "Define evaporation.", "Evaporation is the process by which molecules at the surface of a liquid gain enough energy to escape into the gaseous (vapour) state at a temperature below the boiling point; it is a cooling process."),
 ("5.2", "medium", "What is hydrogen bonding? Give one example.", "Hydrogen bonding is a relatively strong intermolecular attraction between a hydrogen atom bonded to a highly electronegative atom (N, O or F) and the lone pair of another electronegative atom; for example, the hydrogen bonds between water molecules give water its high boiling point."),
], LONG=[])

U[6] = dict(MCQ=[
 ("6.2", "easy", "Solids in which particles are arranged in a regular, repeating three-dimensional pattern are:", ["crystalline solids", "amorphous solids", "liquids", "gases"], "Crystalline solids have an ordered pattern."),
 ("6.2", "medium", "Glass is an example of a(n):", ["amorphous solid", "crystalline solid", "ionic solid", "metallic solid"], "Glass has no long-range order, so it is amorphous."),
 ("6.4", "medium", "The smallest repeating unit of a crystal lattice is the:", ["unit cell", "molecule", "atom", "ion"], "The unit cell is the smallest repeating unit of a lattice."),
], SHORT=[
 ("6.2", "easy", "Differentiate between crystalline and amorphous solids.", "Crystalline solids have their particles arranged in a regular, repeating pattern, sharp melting points and definite geometric shapes (e.g. NaCl); amorphous solids have a random arrangement, no sharp melting point and no definite shape (e.g. glass)."),
 ("6.4", "medium", "What is a unit cell?", "A unit cell is the smallest repeating structural unit of a crystal lattice which, when repeated in three dimensions, builds up the whole crystal; it shows the arrangement of particles in the crystal."),
], LONG=[])

U[7] = dict(MCQ=[
 ("7.1", "easy", "A reaction in which the rate of the forward reaction equals the rate of the reverse reaction is at:", ["dynamic equilibrium", "completion", "rest", "zero rate"], "At dynamic equilibrium, forward and reverse rates are equal."),
 ("7.2", "medium", "The principle that a system at equilibrium shifts to oppose a disturbance is:", ["Le-Chatelier's principle", "Hess's law", "Boyle's law", "Dalton's law"], "Le-Chatelier's principle predicts the shift in equilibrium."),
 ("7.5", "medium", "The decrease in solubility of a salt caused by adding a common ion is the:", ["common ion effect", "buffer action", "hydrolysis", "diffusion"], "Adding a common ion lowers solubility: the common ion effect."),
], SHORT=[
 ("7.1", "easy", "What is meant by dynamic equilibrium?", "Dynamic equilibrium is the state of a reversible reaction in which the rate of the forward reaction equals the rate of the reverse reaction, so the concentrations of reactants and products remain constant although both reactions continue to occur."),
 ("7.2", "medium", "State Le-Chatelier's principle.", "Le-Chatelier's principle states that if a system at equilibrium is disturbed by a change in concentration, pressure or temperature, the equilibrium shifts in the direction that tends to oppose (reduce) the effect of that change."),
 ("7.4", "medium", "What is the solubility product (Ksp)?", "The solubility product (Ksp) is the equilibrium constant for the dissolving of a sparingly soluble ionic salt in water; it is the product of the molar concentrations of the ions (each raised to the power of its coefficient) in a saturated solution at a given temperature."),
], LONG=[
 ("7.2", "hard", "State Le-Chatelier's principle and explain how a change in pressure and temperature affects the equilibrium of a reaction.", "Le-Chatelier's principle states that when a system at equilibrium is disturbed, it shifts to oppose the change. Pressure: for a gaseous reaction, increasing the pressure shifts the equilibrium towards the side with fewer moles of gas (to reduce the pressure), while decreasing the pressure shifts it towards the side with more moles of gas. Temperature: increasing the temperature shifts the equilibrium in the endothermic direction (which absorbs the added heat), while decreasing the temperature favours the exothermic direction. These shifts are used, for example, in the industrial synthesis of ammonia."),
 ("7.3", "medium", "Describe the industrial application of Le-Chatelier's principle in the manufacture of ammonia (Haber process).", "In the Haber process ammonia is made from nitrogen and hydrogen: N₂ + 3H₂ ⇌ 2NH₃ (a reaction that is exothermic and proceeds with a decrease in the number of gas moles). Applying Le-Chatelier's principle, a high pressure favours the forward reaction because it has fewer gas moles, and a low temperature favours it because the reaction is exothermic. However, too low a temperature makes the reaction very slow, so a moderate temperature (about 400–450 °C) with an iron catalyst is used, along with high pressure, to obtain a good yield of ammonia at a reasonable rate."),
])

U[8] = dict(MCQ=[
 ("8.2", "easy", "According to Bronsted-Lowry, an acid is a substance that:", ["donates a proton", "accepts a proton", "donates an electron pair", "accepts an electron"], "A Bronsted-Lowry acid is a proton (H⁺) donor."),
 ("8.5", "medium", "According to Lewis, a base is a substance that:", ["donates an electron pair", "accepts an electron pair", "donates a proton", "accepts a proton"], "A Lewis base donates a lone pair of electrons."),
 ("8.6", "medium", "A solution that resists a change in pH on adding small amounts of acid or base is a:", ["buffer solution", "neutral solution", "saturated solution", "dilute solution"], "A buffer solution resists changes in pH."),
], SHORT=[
 ("8.2", "easy", "State the Bronsted-Lowry definitions of acids and bases.", "According to the Bronsted-Lowry concept, an acid is a substance that donates a proton (H⁺) and a base is a substance that accepts a proton. When an acid donates a proton it forms its conjugate base, and when a base accepts a proton it forms its conjugate acid."),
 ("8.6", "medium", "What is a buffer solution? Give one example.", "A buffer solution is a solution that resists a change in its pH when a small amount of acid or base is added to it; it usually consists of a weak acid and its salt (or a weak base and its salt), for example a mixture of acetic acid and sodium acetate."),
], LONG=[
 ("8.4", "hard", "Calculate the pH of a solution whose hydrogen ion concentration [H⁺] is 1 × 10⁻³ mol/dm³. Is the solution acidic or basic?", "The pH of a solution is given by pH = −log[H⁺]. Here [H⁺] = 1 × 10⁻³ mol/dm³, so pH = −log(1 × 10⁻³) = −(−3) = 3. Since the pH (3) is less than 7, the solution is acidic. (A pH of 7 is neutral, below 7 is acidic and above 7 is basic.)"),
])

U[9] = dict(MCQ=[
 ("9.1", "easy", "The branch of chemistry that deals with the rate of reactions is:", ["chemical kinetics", "thermochemistry", "electrochemistry", "stoichiometry"], "Chemical kinetics studies reaction rates."),
 ("9.4", "medium", "A substance that speeds up a reaction without being consumed is a:", ["catalyst", "reactant", "product", "solvent"], "A catalyst speeds up a reaction and is not used up."),
 ("9.3", "medium", "The minimum energy required for a reaction to occur is the:", ["activation energy", "kinetic energy", "bond energy", "internal energy"], "Activation energy is the minimum energy needed to react."),
], SHORT=[
 ("9.2", "easy", "State any two factors that affect the rate of a chemical reaction.", "The rate of a reaction is affected by the concentration (or pressure) of reactants, the temperature, the surface area of solid reactants, the presence of a catalyst, and the nature of the reactants (any two)."),
 ("9.4", "medium", "What is a catalyst and how does it work?", "A catalyst is a substance that increases the rate of a chemical reaction without being permanently used up; it works by providing an alternative reaction path with a lower activation energy, so that more molecules can react in a given time."),
], LONG=[])

U[10] = dict(MCQ=[
 ("10.2", "easy", "The number of moles of solute dissolved per dm³ of solution is called:", ["molarity", "molality", "mole fraction", "normality"], "Molarity = moles of solute per litre of solution."),
 ("10.4", "medium", "Properties that depend only on the number of solute particles and not on their nature are:", ["colligative properties", "physical properties", "chemical properties", "intensive properties"], "Colligative properties depend on the number of particles."),
 ("10.5", "medium", "A mixture in which particles are larger than in a true solution but do not settle is a:", ["colloid", "suspension", "true solution", "compound"], "A colloid has intermediate-sized particles that do not settle."),
], SHORT=[
 ("10.2", "easy", "Define molarity and molality.", "Molarity is the number of moles of solute dissolved in one cubic decimetre (litre) of solution; molality is the number of moles of solute dissolved in one kilogram of solvent."),
 ("10.4", "medium", "Name any two colligative properties of solutions.", "Colligative properties include lowering of the vapour pressure, elevation of the boiling point, depression of the freezing point, and osmotic pressure (any two); they depend on the number of solute particles, not their nature."),
], LONG=[])

U[11] = dict(MCQ=[
 ("11.4", "easy", "The law of conservation of energy is the basis of the:", ["first law of thermodynamics", "second law of thermodynamics", "Hess's law", "Le-Chatelier's principle"], "The first law of thermodynamics is the conservation of energy."),
 ("11.8", "medium", "The total enthalpy change of a reaction is independent of the route taken. This is:", ["Hess's law", "Boyle's law", "Dalton's law", "Graham's law"], "Hess's law of constant heat summation."),
 ("11.1", "medium", "A reaction that releases heat to the surroundings is:", ["exothermic", "endothermic", "neutral", "reversible"], "An exothermic reaction gives out heat."),
], SHORT=[
 ("11.1", "easy", "Differentiate between exothermic and endothermic reactions.", "An exothermic reaction releases heat to the surroundings and has a negative enthalpy change (ΔH is negative), e.g. combustion; an endothermic reaction absorbs heat from the surroundings and has a positive enthalpy change (ΔH is positive), e.g. photosynthesis."),
 ("11.8", "medium", "State Hess's law of constant heat summation.", "Hess's law states that the total enthalpy change of a chemical reaction is the same whether the reaction takes place in one step or in several steps, provided the initial and final conditions are the same; it is a consequence of the law of conservation of energy."),
], LONG=[
 ("11.8", "hard", "State Hess's law and explain its importance with an example of how it is used.", "Hess's law states that the total enthalpy change of a reaction depends only on the initial and final states, not on the path or number of steps taken. Its importance is that it allows us to calculate enthalpy changes that cannot be measured directly in the laboratory. For example, the enthalpy of formation of carbon monoxide (CO) is hard to measure directly, because carbon burning in limited oxygen also forms some CO₂. Using Hess's law, we combine the measurable enthalpies of combustion of carbon to CO₂ and of CO to CO₂, and subtract them to obtain the required enthalpy change. In this way enthalpy changes can be added or subtracted like algebraic quantities (a thermochemical cycle, e.g. the Born-Haber cycle, works on the same principle)."),
 ("11.4", "medium", "State the first law of thermodynamics and define internal energy.", "The first law of thermodynamics states that energy can neither be created nor destroyed but only changed from one form to another; for a system it is written ΔU = q + w, where ΔU is the change in internal energy, q is the heat added to the system and w is the work done on it. Internal energy (U) is the total energy stored in a system, i.e. the sum of all the kinetic and potential energies of its particles; only the change in internal energy (ΔU), not its absolute value, can be measured."),
])

U[12] = dict(MCQ=[
 ("12.1", "easy", "A reaction involving the loss and gain of electrons is called a:", ["redox reaction", "neutralization reaction", "precipitation reaction", "decomposition reaction"], "A redox reaction involves loss and gain of electrons."),
 ("12.1", "medium", "The process of loss of electrons is called:", ["oxidation", "reduction", "neutralization", "hydrolysis"], "Loss of electrons is oxidation."),
 ("12.6", "medium", "The gradual destruction of a metal by its reaction with the environment is called:", ["corrosion", "electrolysis", "galvanizing", "reduction"], "Corrosion is the environmental destruction of a metal."),
], SHORT=[
 ("12.1", "easy", "Define oxidation and reduction in terms of electrons.", "Oxidation is the loss of electrons by an atom, ion or molecule (its oxidation number increases); reduction is the gain of electrons (its oxidation number decreases). The two always occur together in a redox reaction."),
 ("12.6", "medium", "What is corrosion and how can it be prevented?", "Corrosion is the slow destruction of a metal by its chemical or electrochemical reaction with its surroundings, for example the rusting of iron. It can be prevented by painting, oiling or greasing the surface, by galvanizing (coating with zinc), or by connecting the metal to a more reactive metal (sacrificial protection)."),
], LONG=[
 ("12.4", "hard", "Calculate the standard cell potential (EMF) of a cell made from a zinc electrode (E° = −0.76 V) and a copper electrode (E° = +0.34 V). Which electrode is the anode?", "The standard cell potential is E°cell = E°cathode − E°anode. The electrode with the higher (more positive) standard reduction potential acts as the cathode, so copper (+0.34 V) is the cathode and zinc (−0.76 V) is the anode. Therefore E°cell = (+0.34) − (−0.76) = 0.34 + 0.76 = 1.10 V. The positive value shows that the cell reaction is spontaneous; the zinc electrode is the anode (where oxidation occurs)."),
 ("12.3", "medium", "What is an electrochemical (galvanic) cell? Describe its main parts.", "An electrochemical or galvanic cell is a device that converts chemical energy into electrical energy through a spontaneous redox reaction. Its main parts are: two electrodes (the anode, where oxidation takes place, and the cathode, where reduction takes place), each dipped in a solution of its own ions (the half-cells); a salt bridge that connects the two solutions and keeps them electrically neutral by allowing ions to move; and an external wire through which electrons flow from the anode to the cathode, producing an electric current."),
])
