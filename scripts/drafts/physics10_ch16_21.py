# Class 10 Physics (Punjab, PECTAA 2026-27 English medium book; 2027 exam) - draft questions, chapters 16-21.
# Written in our own words from the textbook. Page = printed page number (PDF page - 3).
# ALP 2026-27 (Notification 1266) removals avoided: 16.4 combination of resistances, 16.7 colour codes, 16.8 common uses,
# 16.10 household circuits and safety; 17.4 electric motor, 17.5 uses of magnetic effects; 18.2 AC generator, 18.4 deflection of
# electron beams, 18.5 CRO waveforms, 18.6 scattering of light; 19.2 analog and digital electronics, 19.3 Boolean logic,
# 19.5 applications of logic gates; 20.1 atomic structure, 20.2 nucleus, 20.3 isotopes, 20.5 radioactive decay, 20.9 effects and
# uses of radiation; 21.1 Sun and planetary data.
# Long part (a) = 4 marks (descriptive), part (b) = 5 marks (numerical where the chapter has numericals).

def M(ch, sec, page, diff, q, o, a, why): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
def L(ch, sec, page, diff, q, ans, kind=None):
    d = dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
    if kind: d["kind"] = kind
    return d

MCQ = [
 # ---- Chapter 16: Electricity (16.4 combinations, 16.7 colour codes, 16.8 uses, 16.10 household circuits removed)
 M(16, "16.1", 124, "easy", "The direction of conventional current is:", ["from negative to positive terminal", "from positive to negative terminal", "both ways at once", "not fixed"], 1, "Conventional current."),
 M(16, "16.1", 124, "easy", "Current that flows in one direction only is:", ["alternating current", "direct current", "induced current", "none of these"], 1, "DC."),
 M(16, "16.1", 124, "easy", "The device used to measure electric current is the:", ["voltmeter", "ammeter", "ohmmeter", "wattmeter"], 1, "Ammeter, in series."),
 M(16, "16.2", 124, "easy", "The function of an e.m.f. source in a circuit is to:", ["reduce resistance", "provide energy to drive charges", "store energy", "convert electrical energy into mechanical"], 1, "Source of energy."),
 M(16, "16.3", 124, "easy", "The relation between voltage, current and resistance is:", ["V = IR", "V = I/R", "V = I²R", "V = R/I"], 0, "Ohm's law."),
 M(16, "16.1", 106, "easy", "One ampere equals:", ["1 J s⁻¹", "1 C s⁻¹", "1 V A⁻¹", "1 W s"], 1, "I = Q/t."),
 M(16, "16.1", 107, "medium", "The frequency of AC supplied in Pakistan is:", ["25 Hz", "50 Hz", "60 Hz", "100 Hz"], 1, "Changes direction every 1/50 s."),
 M(16, "16.1", 107, "medium", "An ammeter is always connected in a circuit:", ["in parallel", "in series", "across the battery", "to earth"], 1, "Same current passes through it."),
 M(16, "16.2", 108, "easy", "One volt is equal to:", ["1 J C⁻¹", "1 C J⁻¹", "1 A s", "1 W A"], 0, "Energy per unit charge."),
 M(16, "16.2", 111, "medium", "Four 1.5 V cells connected in series give a total e.m.f. of:", ["1.5 V", "3 V", "6 V", "0.375 V"], 2, "E = E₁ + E₂ + …"),
 M(16, "16.2", 112, "medium", "Four identical 1.5 V cells connected in parallel give a total e.m.f. of:", ["1.5 V", "6 V", "3 V", "0.375 V"], 0, "Parallel e.m.f. stays the same."),
 M(16, "16.5", 115, "easy", "The SI unit of resistivity is:", ["ohm", "ohm-metre", "ohm per metre", "siemens"], 1, "Ω m."),
 M(16, "16.5", 115, "medium", "The resistance of a wire is:", ["directly proportional to its area", "directly proportional to its length", "independent of length", "inversely proportional to length"], 1, "R = ρL/A."),
 M(16, "16.5", 115, "medium", "When the temperature of a filament lamp rises, its resistance:", ["decreases", "increases", "stays the same", "becomes zero"], 1, "Atoms vibrate more."),
 M(16, "16.6", 118, "medium", "The resistance of an NTC thermistor:", ["increases with temperature", "decreases as temperature increases", "does not depend on temperature", "depends on light"], 1, "Negative temperature coefficient."),
 M(16, "16.6", 118, "medium", "The resistance of an LDR decreases when:", ["temperature falls", "light intensity increases", "current is zero", "it is dark"], 1, "Light-dependent resistor."),
 M(16, "16.6", 119, "easy", "Street lights that switch on automatically when it gets dark use a/an:", ["thermistor", "LDR", "fuse", "diode"], 1, "Light sensing."),
 M(16, "16.9", 119, "easy", "The SI unit of electric power is:", ["joule", "watt", "kilowatt-hour", "volt"], 1, "1 W = 1 J s⁻¹."),
 M(16, "16.9", 120, "medium", "One kilowatt-hour is equal to:", ["3.6 × 10⁶ J", "3.6 × 10³ J", "1000 J", "3600 J"], 0, "1000 W × 3600 s."),
 M(16, "16.9", 119, "medium", "Electric power can be written as:", ["P = IV", "P = V/I", "P = I/V", "P = IR"], 0, "Also I²R and V²/R."),
 # ---- Chapter 17: Electromagnetism (17.4 motor, 17.5 uses of magnetic effects removed)
 M(17, "17.1", 136, "easy", "Which statement is true about magnetic poles?", ["unlike poles repel", "like poles attract", "poles do not affect each other", "a single magnetic pole does not exist"], 3, "Poles come in pairs."),
 M(17, "17.6", 136, "medium", "The two layers of the Earth's core that produce its magnetic field are the:", ["crust and mantle", "inner core and outer core", "lithosphere and asthenosphere", "troposphere and stratosphere"], 1, "Dynamo effect."),
 M(17, "17.1", 136, "easy", "A steady electric current in a conductor produces around it a/an:", ["electric field only", "light", "magnetic field", "sound wave"], 2, "Oersted."),
 M(17, "17.1", 136, "easy", "If the direction of current in a wire is reversed, its magnetic field:", ["stays the same", "also reverses", "becomes stronger", "disappears"], 1, "Depends on current direction."),
 M(17, "17.1", 127, "medium", "The magnetic field lines around a straight current-carrying wire are:", ["straight lines", "concentric circles", "parallel lines", "spirals"], 1, "Iron filings experiment."),
 M(17, "17.1", 128, "medium", "The direction of the magnetic field around a straight wire is found by the:", ["Fleming's left-hand rule", "right-hand grip rule", "Lenz's law", "Snell's law"], 1, "Thumb = current, fingers = field."),
 M(17, "17.1", 128, "easy", "A coil of wire in the shape of a cylinder that acts as a magnet when current flows is a:", ["transformer", "solenoid", "commutator", "galvanometer"], 1, "Solenoid (electromagnet)."),
 M(17, "17.1", 129, "medium", "Two parallel wires carrying currents in the same direction:", ["repel", "attract", "do not affect each other", "rotate"], 1, "Fields support each other between the wires."),
 M(17, "17.2", 130, "medium", "The force on a current-carrying wire in a magnetic field is given by:", ["F = ILB sin θ", "F = qE", "F = ma", "F = BA cos θ"], 0, "Book formula."),
 M(17, "17.2", 130, "medium", "The direction of force on a current-carrying conductor in a magnetic field is given by:", ["right-hand grip rule", "Fleming's left-hand rule", "Lenz's law", "Ohm's law"], 1, "Thumb = force."),
 M(17, "17.2", 131, "easy", "The SI unit of magnetic field (flux density) is the:", ["weber", "tesla", "henry", "gauss"], 1, "1 T = 1 N A⁻¹ m⁻¹."),
 M(17, "17.3", 131, "medium", "A current-carrying coil in a magnetic field rotates because of a:", ["single force", "couple (torque)", "friction", "gravity"], 1, "Equal and opposite forces."),
 M(17, "17.1", 129, "easy", "Magnetic field lines never:", ["form closed loops", "cross each other", "come out of north pole", "show direction"], 1, "Property of field lines."),

 # ---- Chapter 18: Electromagnetic Induction and EM Waves (18.2 AC generator, 18.4, 18.5 CRO, 18.6 scattering removed)
 M(18, "18.1", 150, "easy", "If the rate of change of magnetic field in a coil increases, the induced e.m.f.:", ["decreases", "remains the same", "increases", "becomes zero"], 2, "Faraday's law."),
 M(18, "18.7", 151, "easy", "Light can be considered as massless particles called:", ["electrons", "protons", "photons", "neutrons"], 2, "Photons."),
 M(18, "18.3", 151, "medium", "In a transformer, energy passes from the primary to the secondary coil through:", ["a direct connection", "a magnetic field in the iron core", "electrons flowing through the core", "heat conduction"], 1, "Mutual induction."),
 M(18, "18.1", 139, "easy", "Electromagnetic induction was discovered in 1831 by Michael Faraday and:", ["Joseph Henry", "Oersted", "Lenz", "Maxwell"], 0, "Faraday and Henry."),
 M(18, "18.1", 141, "easy", "The SI unit of magnetic flux is the:", ["tesla", "weber", "henry", "volt"], 1, "1 Wb = 1 T m²."),
 M(18, "18.1", 141, "medium", "Magnetic flux through a coil is maximum when the angle between B and the normal to the coil is:", ["0°", "45°", "90°", "180° only"], 0, "Φ = BA cos θ."),
 M(18, "18.1", 142, "medium", "Lenz's law is a consequence of the law of conservation of:", ["charge", "momentum", "energy", "mass"], 2, "Induced current opposes the change."),
 M(18, "18.3", 145, "medium", "A transformer in which the secondary has more turns than the primary is a:", ["step-down transformer", "step-up transformer", "generator", "motor"], 1, "Increases voltage."),
 M(18, "18.3", 145, "medium", "For a transformer, Vₛ/Vₚ equals:", ["Nₚ/Nₛ", "Nₛ/Nₚ", "Iₛ/Iₚ", "NₚNₛ"], 1, "Turns-ratio equation."),
 M(18, "18.3", 151, "medium", "A transformer works only on:", ["direct current", "alternating current", "both AC and DC", "static charge"], 1, "Needs a changing magnetic field."),
 M(18, "18.7", 150, "medium", "Ejection of electrons from a metal surface when light falls on it is called the:", ["photoelectric effect", "Lenz effect", "dynamo effect", "Compton effect"], 0, "Evidence of photons."),
 # ---- Chapter 19: Electronics (19.2 analog/digital, 19.3 Boolean logic, 19.5 applications of gates removed)
 M(19, "19.1", 164, "easy", "A diode allows current to flow in:", ["both directions", "neither direction", "one direction only", "random directions"], 2, "One-way device."),
 M(19, "19.1", 164, "easy", "The main function of a light-emitting diode is to:", ["block current both ways", "emit light when current passes in one direction", "amplify signals", "convert light into electricity"], 1, "LED."),
 M(19, "19.4", 164, "medium", "The output of a two-input NOR gate is 1 when:", ["A = 1, B = 0", "A = 0, B = 1", "both A and B are 0", "both A and B are 1"], 2, "NOR truth table."),
 M(19, "19.4", 164, "medium", "The output of a NAND gate is 0 when:", ["both inputs are 0", "both inputs are 1", "any input is 0", "any input is 1"], 1, "NAND truth table."),
 M(19, "19.1", 154, "easy", "The most common semiconductors are silicon and:", ["copper", "germanium", "aluminium", "carbon"], 1, "Si and Ge."),
 M(19, "19.1", 154, "medium", "Adding a small amount of impurity to a semiconductor is called:", ["doping", "biasing", "rectification", "ionization"], 0, "Doping."),
 M(19, "19.1", 154, "medium", "An N-type semiconductor is made by adding a/an ______ impurity such as phosphorus.", ["trivalent", "pentavalent", "divalent", "monovalent"], 1, "Five valence electrons."),
 M(19, "19.1", 154, "medium", "In a P-type semiconductor the majority charge carriers are:", ["electrons", "holes", "protons", "neutrons"], 1, "Trivalent impurity (boron)."),
 M(19, "19.1", 155, "medium", "The voltage needed to overcome the barrier of a silicon diode is about:", ["0.3 V", "0.7 V", "1.5 V", "5 V"], 1, "Germanium about 0.3 V."),
 M(19, "19.1", 155, "medium", "A diode is forward biased when its P-side is connected to the:", ["negative terminal", "positive terminal", "earth", "N-side"], 1, "Depletion region narrows."),
 M(19, "19.4", 161, "easy", "The logic gate that has only one input is the:", ["AND gate", "OR gate", "NOT gate", "NOR gate"], 2, "Inverter."),
 M(19, "19.4", 161, "easy", "The logic equation of an AND gate is:", ["X = A + B", "X = A·B", "X = Ā", "X = A − B"], 1, "AND."),
 M(19, "19.4", 161, "medium", "An OR gate gives output 0 only when:", ["both inputs are 1", "both inputs are 0", "one input is 1", "inputs are different"], 1, "OR truth table."),

 # ---- Chapter 20: Atomic and Nuclear Physics (20.1, 20.2, 20.3, 20.5 and 20.9 removed)
 M(20, "20.6", 183, "easy", "Nuclear fission involves:", ["joining of light nuclei", "splitting of a heavy nucleus", "emission of electrons only", "burning of coal"], 1, "Uranium-235 splits."),
 M(20, "20.7", 184, "easy", "Einstein's equation E = mc² explains:", ["the conversion of mass into energy", "the speed of sound", "the law of gravitation", "electric current"], 0, "Mass-energy relation."),
 M(20, "20.4", 171, "medium", "Alpha particles are:", ["high-energy electrons", "helium nuclei", "electromagnetic waves", "neutrons"], 1, "2 protons + 2 neutrons."),
 M(20, "20.4", 172, "medium", "The radiation with the highest penetrating power is:", ["alpha", "beta", "gamma", "all equal"], 2, "Stopped by thick lead or concrete."),
 M(20, "20.4", 172, "medium", "The radiation with the strongest ionizing power is:", ["alpha", "beta", "gamma", "X-rays"], 0, "Large size and charge."),
 M(20, "20.4", 172, "easy", "Alpha particles can be stopped by:", ["a sheet of paper", "a few mm of aluminium only", "thick lead only", "nothing"], 0, "Low penetration."),
 M(20, "20.4", 171, "easy", "Radioactivity was discovered in 1896 by:", ["Marie Curie", "Henri Becquerel", "Rutherford", "Einstein"], 1, "Becquerel."),
 M(20, "20.6", 176, "medium", "The Sun and stars produce energy by:", ["nuclear fission", "nuclear fusion", "chemical burning", "radioactive decay"], 1, "Hydrogen fuses into helium."),
 M(20, "20.6", 175, "medium", "Nuclear fission was discovered in 1939 by Otto Hahn and:", ["Fritz Strassmann", "Albert Einstein", "Enrico Fermi", "James Chadwick"], 0, "Hahn and Strassmann."),
 M(20, "20.8", 178, "easy", "The SI unit of activity of a radioactive substance is the:", ["curie", "becquerel", "gray", "sievert"], 1, "1 Bq = 1 decay per second."),
 M(20, "20.8", 179, "medium", "The half-life of carbon-14 is about:", ["8 days", "5730 years", "1.25 billion years", "138 days"], 1, "Used in carbon dating."),
 M(20, "20.8", 180, "medium", "After 3 half-lives, the fraction of a radioactive sample left is:", ["1/2", "1/4", "1/8", "1/16"], 2, "(1/2)³."),
 M(20, "20.7", 177, "medium", "1 atomic mass unit (u) is equal to 1/12 of the mass of a:", ["hydrogen atom", "carbon-12 atom", "proton", "helium atom"], 1, "Uniform mass scale."),

 # ---- Chapter 21: Space and Environment (21.1 Sun and planetary data removed)
 M(21, "21.2", 196, "easy", "Which gas contributes most to global warming?", ["oxygen", "carbon dioxide", "nitrogen", "argon"], 1, "CO₂."),
 M(21, "21.2", 196, "easy", "A major cause of rising sea levels is:", ["increased volcanic activity", "the Earth moving closer to the Sun", "melting glaciers and ice sheets", "less solar radiation"], 2, "Melting ice and expansion of water."),
 M(21, "21.3", 196, "easy", "A significant source of background radiation is:", ["oxygen in the air", "cosmic rays from space", "sound waves", "light from the Sun"], 1, "Cosmic rays."),
 M(21, "21.2", 190, "medium", "Global warming is the long-term increase in Earth's average surface temperature mainly due to:", ["burning fossil fuels and releasing greenhouse gases", "earthquakes", "the Moon's gravity", "ocean tides"], 0, "Fossil fuels, deforestation."),
 M(21, "21.2", 191, "medium", "The inner heat of the Earth that causes volcanoes, geysers and hot springs is called:", ["global warming", "geothermal activity", "background radiation", "greenhouse effect"], 1, "Geothermal."),
 M(21, "21.2", 191, "medium", "Warmer ocean water makes hurricanes:", ["weaker", "stronger and more destructive", "disappear", "move faster only"], 1, "More energy."),
 M(21, "21.3", 194, "medium", "The largest share of background radiation comes from:", ["food", "radon gas", "cosmic rays", "medical X-rays"], 1, "About 42% in the book's chart."),
 M(21, "21.3", 194, "medium", "Radon gas emits:", ["alpha particles", "beta particles", "gamma rays only", "X-rays"], 0, "Alpha emitter."),
 M(21, "21.3", 194, "easy", "Naturally radioactive isotopes found in food include potassium-40 and:", ["carbon-12", "carbon-14", "oxygen-16", "nitrogen-14"], 1, "Food and drink."),
]

SHORT = [
 # ---- Chapter 16
 S(16, "16.1", 106, "easy", "Define electric current and give its SI unit.", "The amount of charge passing through any cross-section of a conductor per unit time: I = Q/t. SI unit: ampere (1 A = 1 C s⁻¹)."),
 S(16, "16.1", 106, "medium", "Differentiate between conventional current and electronic current.", "Conventional current is taken as the flow of positive charges from the positive to the negative terminal; electronic current is the actual flow of electrons from negative to positive."),
 S(16, "16.1", 124, "easy", "What is the main difference between direct current and alternating current?", "DC flows in one direction only (e.g. from a battery); AC reverses its direction periodically (50 Hz in Pakistan)."),
 S(16, "16.1", 124, "medium", "How does an ammeter measure electric current?", "It is connected in series so the whole current passes through it; it shows the current on a scale (analog) or a display (digital) on a suitable range."),
 S(16, "16.1", 124, "medium", "Why should an ammeter have a very low resistance?", "It is connected in series, so a low resistance does not change the current it measures."),
 S(16, "16.2", 124, "easy", "Define electromotive force (e.m.f.).", "The energy supplied by a source to each unit positive charge flowing through the complete circuit: E = W/Q. Unit: volt."),
 S(16, "16.2", 110, "easy", "Define potential difference.", "The difference in electric potential between two points; the energy used per unit charge between them. Unit: volt (1 V = 1 J C⁻¹)."),
 S(16, "16.2", 110, "medium", "Why is a voltmeter connected in parallel and given a high resistance?", "It must measure the voltage across a component without drawing much current, so it is connected across the component and has a very high resistance."),
 S(16, "16.2", 111, "medium", "What is the total e.m.f. of cells in series and in parallel?", "In series the e.m.f.s add up; for identical cells in parallel the total e.m.f. equals that of one cell (but more current can be supplied)."),
 S(16, "16.3", 124, "easy", "State Ohm's law.", "The current through a conductor is directly proportional to the potential difference across its ends, provided its physical state (temperature, dimensions) stays the same: V = IR."),
 S(16, "16.5", 115, "easy", "Define resistance and resistivity.", "Resistance is the opposition to current (R = V/I, ohm). Resistivity is the resistance of a 1 m cube of the material: ρ = RA/L, unit Ω m."),
 S(16, "16.5", 124, "medium", "How does temperature affect the resistance of a conductor?", "In metals resistance rises with temperature because the atoms vibrate more and obstruct electrons; in semiconductors (thermistors) resistance falls as more charge carriers are freed."),
 S(16, "16.5", 115, "medium", "On what factors does the resistance of a wire depend?", "Its length (R ∝ L), area of cross-section (R ∝ 1/A), material (resistivity) and temperature."),
 S(16, "16.6", 116, "medium", "What is a potential divider?", "A circuit of two or more resistors in series across a source that divides the voltage; V₁/V₂ = R₁/R₂."),
 S(16, "16.6", 118, "medium", "What is an NTC thermistor? Give one use.", "A resistor whose resistance decreases as temperature increases; used as a temperature sensor and for over-current protection."),
 S(16, "16.6", 118, "medium", "What is an LDR? Give one use.", "A light-dependent resistor whose resistance decreases as light intensity increases; used in automatic street lights and camera brightness sensors."),
 S(16, "16.9", 119, "easy", "Define electric power. Write its formulas.", "The rate at which electrical energy is transferred: P = W/t = IV = I²R = V²/R. Unit: watt."),
 S(16, "16.9", 120, "easy", "State Joule's law.", "The heat produced in a resistance equals the square of the current × resistance × time: H = I²Rt."),
 S(16, "16.9", 120, "easy", "Define kilowatt-hour.", "The energy delivered by a power of one kilowatt in one hour: 1 kWh = 3.6 × 10⁶ J."),
 S(16, "16.9", 125, "medium", "If a copper wire is replaced by an aluminium wire of the same size, how will the current change?", "Aluminium has higher resistivity, so the resistance rises and the current (and power) in the same circuit decreases."),
 # ---- Chapter 17
 S(17, "17.1", 137, "easy", "What is the direction of the magnetic field around a straight current-carrying wire?", "It forms concentric circles around the wire; the direction is given by the right-hand grip rule (thumb along current, curled fingers give field direction)."),
 S(17, "17.1", 137, "easy", "What happens to the magnetic field if the current in a wire is increased?", "The magnetic field becomes stronger."),
 S(17, "17.1", 128, "medium", "State the right-hand grip rule for a solenoid.", "Grip the solenoid with the right hand so that the curled fingers point along the conventional current; the thumb points towards the north pole."),
 S(17, "17.1", 128, "easy", "What is an electromagnet?", "A temporary magnet made by passing current through a solenoid (usually with an iron core); its strength can be controlled by the current."),
 S(17, "17.1", 129, "medium", "Write any three properties of magnetic field lines.", "They start from the north pole and end at the south pole; they form closed loops; they never cross; closer lines mean a stronger field."),
 S(17, "17.1", 129, "medium", "What happens when two parallel wires carry current in the same and in opposite directions?", "Same direction: they attract each other. Opposite directions: they repel each other."),
 S(17, "17.1", 137, "medium", "How can you find the north and south poles of an unmarked magnetized steel bar?", "Suspend it freely: the end that points north is its north pole; or bring it near a known magnet—repulsion shows like poles."),
 S(17, "17.2", 137, "medium", "Which rule gives the direction of force on a current-carrying conductor in a magnetic field? Explain.", "Fleming's left-hand rule: stretch thumb, forefinger and middle finger at right angles; forefinger = field, middle finger = current, thumb = force."),
 S(17, "17.2", 130, "medium", "On what factors does the force on a current-carrying wire in a magnetic field depend?", "Current I, magnetic field B, length L of wire in the field and the angle θ between wire and field: F = ILB sin θ."),
 S(17, "17.2", 131, "easy", "Define one tesla.", "The magnetic field that exerts a force of 1 N on a 1 m long wire carrying 1 A at right angles to the field."),
 S(17, "17.3", 131, "medium", "Why does a current-carrying coil placed in a magnetic field rotate?", "Opposite sides of the coil carry current in opposite directions, so equal and opposite forces act on them, forming a couple (torque)."),
 S(17, "17.6", 137, "medium", "What is the source of the Earth's magnetic field?", "Movement of molten iron and nickel in the liquid outer core creates electric currents that produce the magnetic field (dynamo effect)."),
 S(17, "17.6", 135, "medium", "Why is the Earth's magnetic field important?", "It shields the Earth from solar wind and cosmic radiation, and helps humans and animals (birds, turtles) in navigation."),

 # ---- Chapter 18
 S(18, "18.1", 139, "easy", "What is electromagnetic induction?", "The production of an e.m.f. (and current) in a conductor due to a changing magnetic field."),
 S(18, "18.1", 140, "medium", "Write three ways to increase the induced current.", "Use a stronger magnet, move the magnet or coil faster, and use a coil with more turns."),
 S(18, "18.1", 141, "easy", "Define magnetic flux and give its unit.", "The number of magnetic field lines passing through an area: Φ = BA cos θ. Unit: weber (1 Wb = 1 T m²)."),
 S(18, "18.1", 141, "medium", "State Faraday's law of electromagnetic induction.", "The average induced e.m.f. in a coil of N turns equals the negative of the rate of change of magnetic flux: ε = −NΔΦ/Δt."),
 S(18, "18.1", 151, "easy", "What is the direction of induced current according to Lenz's law?", "The induced current always flows in a direction that opposes the change that produces it."),
 S(18, "18.1", 142, "medium", "What happens to the induced current if we stop moving a magnet near a coil?", "It becomes zero, because the magnetic flux through the coil no longer changes."),
 S(18, "18.1", 151, "medium", "Why does a faster-moving magnet induce a larger e.m.f.?", "The magnetic flux changes at a greater rate, and induced e.m.f. is proportional to the rate of change of flux."),
 S(18, "18.3", 151, "easy", "What is a transformer? On what principle does it work?", "A device that increases or decreases AC voltage; it works on mutual electromagnetic induction between two coils on an iron core."),
 S(18, "18.3", 151, "medium", "Why can a transformer not work on DC?", "DC gives a constant magnetic field, so there is no change of flux in the core and no e.m.f. is induced in the secondary."),
 S(18, "18.3", 151, "medium", "Why is an iron core used in transformers?", "Iron is easily magnetised and carries the magnetic field from the primary to the secondary coil efficiently."),
 S(18, "18.3", 146, "medium", "Why is electricity transmitted at high voltage?", "At high voltage the current is small, so the power lost as heat (I²R) in the cables is small."),
 S(18, "18.7", 150, "medium", "What are photons?", "Massless particles of light that carry energy and momentum."),
 S(18, "18.7", 151, "medium", "How do solar sails move spacecraft?", "Photons of sunlight carry momentum; when they reflect from the sail they exert a tiny pressure that slowly pushes the spacecraft without fuel."),
 # ---- Chapter 19
 S(19, "19.1", 154, "easy", "What are semiconductors? Give two examples.", "Materials whose conductivity lies between conductors and insulators and can be controlled; silicon and germanium."),
 S(19, "19.1", 154, "medium", "What is doping? Name its two types.", "Adding a small amount of impurity to a pure semiconductor to increase its conductivity; N-type (pentavalent impurity) and P-type (trivalent impurity)."),
 S(19, "19.1", 154, "medium", "Differentiate between N-type and P-type semiconductors.", "N-type: pentavalent impurity (phosphorus, arsenic), majority carriers are free electrons. P-type: trivalent impurity (boron, gallium), majority carriers are holes."),
 S(19, "19.1", 155, "medium", "What is a depletion region?", "The region at a PN junction where electrons and holes have recombined, so it has no free charge carriers and acts as a barrier."),
 S(19, "19.1", 164, "easy", "What is the function of a semiconductor diode?", "It allows current to flow in one direction only (forward bias) and blocks it in the other."),
 S(19, "19.1", 164, "medium", "What happens when a diode is forward biased?", "The P-side is joined to the positive terminal; the depletion region narrows and the barrier falls, so current flows."),
 S(19, "19.1", 156, "medium", "What happens when a diode is reverse biased?", "The depletion region widens and the barrier rises, so almost no current flows (only a tiny leakage current)."),
 S(19, "19.1", 164, "easy", "What is the function of an LED?", "A light-emitting diode gives out light when current passes through it in forward bias; used in displays, lamps and remote controls."),
 S(19, "19.1", 164, "medium", "Why does an LED emit light?", "In forward bias, electrons cross the junction and recombine with holes, releasing energy as photons of light."),
 S(19, "19.1", 157, "medium", "What decides the colour of light from an LED?", "The semiconductor material used in making it, which decides the wavelength of the emitted light."),
 S(19, "19.4", 161, "easy", "What is a logic gate?", "A basic component of digital circuits that performs a logical operation such as AND, OR or NOT on binary inputs."),
 S(19, "19.4", 161, "medium", "Why is the NOT gate called an inverter?", "It has one input and gives the opposite output: 1 becomes 0 and 0 becomes 1 (X = Ā)."),
 S(19, "19.4", 161, "medium", "Write the truth table of an AND gate.", "A B X: 0 0 0; 0 1 0; 1 0 0; 1 1 1 (X = A·B)."),
 S(19, "19.4", 162, "medium", "What is a NAND gate? Write its truth table.", "An AND gate followed by a NOT gate. A B X: 0 0 1; 0 1 1; 1 0 1; 1 1 0."),
 S(19, "19.4", 162, "medium", "What is a NOR gate?", "An OR gate followed by a NOT gate; output is 1 only when both inputs are 0 (X = NOT(A + B))."),

 # ---- Chapter 20
 S(20, "20.4", 171, "easy", "What is radioactivity?", "The process in which unstable nuclei give out radiation (alpha, beta or gamma) to become stable; it is spontaneous and random."),
 S(20, "20.4", 172, "medium", "Compare alpha, beta and gamma radiations in penetrating power.", "Alpha: lowest, stopped by paper. Beta: moderate, stopped by a few mm of aluminium. Gamma: highest, needs thick lead or concrete."),
 S(20, "20.4", 172, "medium", "What is ionization? Which radiation has the strongest ionizing power?", "Removal of electrons from atoms by radiation, turning them into ions. Alpha particles ionize most strongly."),
 S(20, "20.6", 175, "easy", "What is nuclear fission?", "Splitting of a heavy nucleus such as uranium-235 into two smaller nuclei when hit by a neutron, releasing energy and more neutrons."),
 S(20, "20.6", 184, "easy", "Define nuclear fusion with an example.", "Joining of light nuclei to form a heavier nucleus with release of energy, e.g. deuterium + tritium → helium + neutron + energy."),
 S(20, "20.6", 184, "easy", "What is the primary energy source of the Sun and stars?", "Nuclear fusion of hydrogen nuclei into helium in their cores."),
 S(20, "20.6", 176, "medium", "What is a chain reaction? How is it controlled in a reactor?", "Neutrons released in fission cause more fissions, which release more neutrons. In a reactor, extra neutrons are absorbed so energy is released safely."),
 S(20, "20.6", 185, "medium", "Differentiate between nuclear fission and nuclear fusion.", "Fission splits a heavy nucleus into lighter ones (power plants); fusion joins light nuclei into a heavier one (the Sun) and needs extremely high temperature."),
 S(20, "20.7", 184, "easy", "Name the equation proposed by Einstein that relates energy and mass.", "E = mc², where c is the speed of light (3 × 10⁸ m s⁻¹)."),
 S(20, "20.7", 177, "medium", "What is mass defect?", "The difference between the mass of the reactants and the mass of the products in a nuclear reaction; it is converted into energy (E = Δmc²)."),
 S(20, "20.8", 178, "easy", "Define half-life.", "The time in which half of the radioactive atoms in a sample decay."),
 S(20, "20.8", 178, "medium", "What is meant by the activity of a radioactive substance?", "The number of nuclei decaying per second; unit becquerel (1 Bq = 1 decay per second)."),
 S(20, "20.8", 184, "medium", "What is the principle of carbon dating? Write its uses.", "Living things take in C-14; after death it decays with a half-life of 5730 years, so the C-14 left gives the age. Used to date wood, bones and fossils up to 50 000 years old."),

 # ---- Chapter 21
 S(21, "21.2", 190, "easy", "What is global warming?", "A long-term increase in Earth's average surface temperature due to burning fossil fuels, release of greenhouse gases and cutting forests."),
 S(21, "21.2", 197, "medium", "How does global warming increase the intensity of hurricanes?", "Warmer oceans give more heat and moisture to storms, so hurricanes have stronger winds and heavier rain."),
 S(21, "21.2", 197, "medium", "What is the main cause of rising sea levels due to global warming?", "Melting of glaciers and ice sheets and expansion of sea water as it warms."),
 S(21, "21.2", 191, "medium", "What is geothermal activity? Why is geothermal energy renewable?", "The Earth's inner heat that causes volcanoes, geysers, hot springs and plate movement; it lasts as long as the Earth's internal heat remains."),
 S(21, "21.2", 192, "medium", "How does global warming cause droughts?", "Higher temperatures evaporate more water from land and dry out the soil, and changed rainfall gives longer dry periods."),
 S(21, "21.2", 191, "medium", "Why are cities more affected by heat waves?", "Buildings and roads absorb and keep heat, so cities stay much hotter than surrounding areas."),
 S(21, "21.3", 197, "easy", "What is background radiation? Name its natural sources.", "The low-level ionizing radiation always present around us; sources: cosmic rays, radon gas, rocks and buildings, food and drink."),
 S(21, "21.3", 197, "medium", "Name three safety measures for handling radioactive materials.", "Use protective clothing and shielding (lead), keep distance (tongs), limit time of exposure, and store materials safely."),
 S(21, "21.3", 195, "medium", "Write two harmful effects of radiation exposure.", "Radiation sickness (nausea, vomiting, organ damage), cancer, and DNA damage causing genetic mutations."),
]

LONG_A = [
 # ---- Chapter 16
 L(16, "16.1", 106, "easy", "What is electric current? Explain conventional and electronic current and the difference between DC and AC.", "I = Q/t, ampere; conventional + to −, electronic − to +; DC one direction (battery), AC reverses (50 Hz), easier to transmit."),
 L(16, "16.2", 109, "medium", "Explain e.m.f. and potential difference. How do they differ? How are they measured?", "e.m.f. = energy supplied per unit charge by source (W/Q); p.d. = energy used per unit charge between two points; both volts; voltmeter in parallel; series cells add, parallel identical cells same e.m.f."),
 L(16, "16.3", 112, "easy", "State Ohm's law. Describe an experiment to verify it and draw its I-V graph.", "V ∝ I at constant physical state; circuit with battery, rheostat, ammeter in series, voltmeter across resistor; increase V and note I; straight line through origin, slope gives 1/R."),
 L(16, "16.5", 115, "medium", "What is resistivity? How does temperature affect the resistance of conductors, semiconductors and insulators?", "R = ρL/A, Ω m, table values; metals: resistance increases (filament lamp); semiconductors: decreases (thermistor); graph."),
 L(16, "16.6", 118, "medium", "Describe the action and uses of NTC thermistors and LDRs as input sensors.", "NTC: resistance falls as temperature rises; temperature sensors, over-current protection. LDR: resistance falls with more light; street lights, camera exposure."),
 # ---- Chapter 17
 L(17, "17.1", 137, "medium", "Describe an experiment to show the magnetic field produced by a current-carrying conductor. How is its direction found?", "Wire through cardboard, iron filings/compasses form concentric circles; reverse current reverses compass; right-hand grip rule; field stronger near wire and with more current."),
 L(17, "17.1", 128, "medium", "Explain the magnetic field of a solenoid. How is its polarity found? Write properties of magnetic field lines.", "Loops combine to give a strong uniform field like a bar magnet (electromagnet); right-hand rule: fingers along current, thumb = N; properties of field lines."),
 L(17, "17.2", 130, "medium", "Explain the force on a current-carrying conductor in a magnetic field. State Fleming's left-hand rule.", "Wire in magnet's field, its own field interacts, force ⟂ to both; F = ILB sin θ; increases with I, B, L; Fleming's left-hand rule; tesla."),
 L(17, "17.6", 137, "medium", "Discuss the Earth's magnetic field and the role of its molten core.", "Like a bar magnet, shifts and can flip; molten iron/nickel outer core moves, currents, dynamo effect, magnetosphere shields from solar wind; navigation."),
 # ---- Chapter 18
 L(18, "18.1", 139, "medium", "What is electromagnetic induction? Describe experiments to show it and state the factors affecting induced e.m.f.", "Magnet moved into/out of coil with galvanometer; wire moved across field; relative motion changes flux; induced current increases with stronger field, faster motion, more turns."),
 L(18, "18.1", 151, "medium", "State Lenz's law. How does it support the law of conservation of energy? Give an example.", "Induced current opposes its cause; magnet pushed in → coil repels it, pulled out → attracts; work done against opposition becomes electrical energy; otherwise energy would increase without limit."),
 L(18, "18.3", 151, "medium", "Explain the structure and working of a transformer. Compare step-up and step-down transformers.", "Primary and secondary coils on iron core; AC in primary → changing flux → induced voltage in secondary; Vₛ/Vₚ = Nₛ/Nₚ; step-up Nₛ > Nₚ (transmission), step-down Nₛ < Nₚ (homes)."),
 L(18, "18.7", 150, "medium", "Explain the particle nature of light. How do photons explain the photoelectric effect and solar sails?", "Photons: massless, carry energy and momentum; photoelectric effect: light ejects electrons from metal; radiation pressure moves solar sails; dual nature."),

 # ---- Chapter 19
 L(19, "19.1", 165, "medium", "Explain how the depletion region of a diode changes in forward and reverse bias, and its effect on current.", "PN junction, depletion region; forward bias: P to +, region narrows, current flows (0.7 V Si); reverse bias: widens, only leakage current; I-V graph."),
 L(19, "19.1", 165, "medium", "Describe how an LED produces light. How does the material affect its colour? Write its uses.", "Forward bias, electrons recombine with holes, photons released; material decides wavelength/colour; efficient, durable; radios, clocks, displays, remote controls."),
 L(19, "19.4", 165, "medium", "What are logic gates? Describe the working of NAND and OR gates with truth tables and symbols.", "Basic digital decision units; OR: X = A + B, output 0 only when both 0; NAND: AND + NOT, output 0 only when both 1; symbols with bubble."),
 L(19, "19.1", 154, "medium", "What are semiconductors? Explain N-type and P-type semiconductors and the formation of a PN junction.", "Si, Ge; doping; pentavalent → free electrons (N); trivalent → holes (P); joined → recombination → depletion region barrier."),

 # ---- Chapter 20
 L(20, "20.4", 185, "medium", "Describe the properties of alpha, beta and gamma radiations.", "Alpha: He nucleus, +2e, heavy, low penetration (paper), high ionization. Beta: electrons/positrons, ±1e, moderate. Gamma: EM waves, no mass or charge, very high penetration (lead), low ionization."),
 L(20, "20.6", 185, "medium", "What is the difference between nuclear fission and nuclear fusion? Explain with equations and examples.", "Fission: U-235 + n → Ba + Kr + 3n + energy (~200 MeV), chain reaction, reactors and bombs. Fusion: ²H + ³H → ⁴He + n + energy, needs very high temperature, Sun."),
 L(20, "20.7", 185, "medium", "Explain Einstein's equation E = mc² and its significance in nuclear reactions.", "Mass and energy interconvert; mass defect Δm becomes energy; tiny mass → huge energy; 1 u = 931.5 MeV; fission and fusion; pair production."),
 L(20, "20.8", 185, "medium", "What is half-life? Explain how carbon dating uses carbon-14 to estimate the age of an object.", "Time for half of the nuclei to decay; N = N₀(1/2)ⁿ; C-14 forms in atmosphere, taken in by living things, decays after death with T½ = 5730 years; compare remaining C-14."),

 # ---- Chapter 21
 L(21, "21.2", 190, "medium", "What is global warming? Describe its effects on weather.", "Causes: fossil fuels, CO₂, methane, deforestation. Effects: stronger hurricanes, rising sea levels, heat waves, floods, wildfires, droughts, winter storms."),
 L(21, "21.3", 197, "medium", "What are the major sources of background radiation? How do human activities add to it?", "Radon (largest), rocks and buildings, food and drink (K-40, C-14), cosmic rays; medical X-rays and CT scans, nuclear power plants, past nuclear tests."),
 L(21, "21.3", 197, "medium", "Explain how radiation exposure can be harmful and describe safety measures to reduce its risks.", "Radiation sickness, cancer, DNA damage, contamination of air, water, food, accidents; safety: shielding, distance, limited time, protective clothing, safe storage."),
]

LONG_B = [
 # ---- Chapter 16
 L(16, "16.1", 106, "easy", "A charge of 30 C passes through a bulb in 1 minute. Find the current. If the potential difference is 12 V, find the resistance of the bulb.", "I = Q/t = 30/60 = 0.5 A; R = V/I = 12/0.5 = 24 Ω."),
 L(16, "16.2", 111, "easy", "A battery does 120 J of work to move a charge of 20 C through a circuit. Find the potential difference.", "V = W/Q = 120/20 = 6 V."),
 L(16, "16.5", 116, "medium", "An aluminium wire is 15 m long with area 3 × 10⁻⁶ m² and resistivity 2.82 × 10⁻⁸ Ω m. Find its resistance.", "R = ρL/A = 2.82 × 10⁻⁸ × 15 / 3 × 10⁻⁶ = 0.141 Ω."),
 L(16, "16.5", 115, "medium", "A copper wire is 10 m long and has an area of cross-section 0.5 mm². Find its resistance. (ρ = 1.69 × 10⁻⁸ Ω m)", "A = 0.5 × 10⁻⁶ m²; R = 1.69 × 10⁻⁸ × 10 / 0.5 × 10⁻⁶ = 0.338 Ω."),
 L(16, "16.6", 117, "medium", "Resistors of 4 Ω and 8 Ω are connected in series across 12 V as a potential divider. Find the voltage across each resistor.", "I = 12/12 = 1 A; V₁ = 4 V, V₂ = 8 V (V₁/V₂ = R₁/R₂)."),
 L(16, "16.9", 120, "medium", "A current of 2 A flows through a 3 Ω resistor for 1 minute. Find the heat produced and the power.", "H = I²Rt = 4 × 3 × 60 = 720 J; P = I²R = 12 W."),
 L(16, "16.9", 120, "medium", "A 1.5 kW heater is used for 4 hours a day for 30 days. Find the energy used and the cost at Rs. 50 per kWh.", "E = 1.5 × 4 × 30 = 180 kWh; cost = 180 × 50 = Rs. 9000."),
 L(16, "16.9", 119, "easy", "A bulb draws 0.5 A from a 220 V supply. Find its power and the energy used in 10 minutes.", "P = IV = 110 W; E = Pt = 110 × 600 = 66 000 J."),
 # ---- Chapter 17
 L(17, "17.2", 130, "easy", "A wire 0.2 m long carries a current of 5 A at right angles to a magnetic field of 0.4 T. Find the force on it.", "F = ILB sin 90° = 5 × 0.2 × 0.4 × 1 = 0.4 N."),
 L(17, "17.2", 130, "medium", "A 0.5 m wire carrying 4 A makes an angle of 30° with a 0.2 T magnetic field. Find the force on the wire.", "F = ILB sin θ = 4 × 0.5 × 0.2 × 0.5 = 0.2 N."),
 L(17, "17.2", 131, "medium", "A force of 0.3 N acts on a 0.25 m wire carrying 3 A at right angles to a magnetic field. Find the magnetic field strength.", "B = F/(IL) = 0.3/(3 × 0.25) = 0.4 T."),

 # ---- Chapter 18
 L(18, "18.1", 152, "medium", "A coil of 50 turns has its magnetic flux changed from 0.3 Wb to 0.8 Wb in 0.4 s. Find the average induced e.m.f.", "ε = −NΔΦ/Δt = −50 × 0.5 / 0.4 = −62.5 V (magnitude 62.5 V)."),
 L(18, "18.1", 142, "medium", "A coil of 25 turns has an induced e.m.f. of 2.5 V for 0.20 s. Find the change in magnetic flux.", "ΔΦ = εΔt/N = 2.5 × 0.2 / 25 = 0.02 Wb."),
 L(18, "18.3", 152, "easy", "A transformer has 500 primary turns and 100 secondary turns. If the primary voltage is 220 V, find the secondary voltage. Is it step-up or step-down?", "Vₛ = Vₚ Nₛ/Nₚ = 220 × 100/500 = 44 V; step-down."),
 L(18, "18.3", 152, "easy", "A step-up transformer has a turns ratio of 2 : 100. If 25 V AC is applied to the primary, find the secondary voltage.", "Vₛ = 25 × 100/2 = 1250 V."),
 L(18, "18.3", 146, "medium", "Electricity is transmitted at 20 000 V with a current of 5 A through cables of resistance 10 Ω. Find the power loss in the cables.", "P = I²R = 25 × 10 = 250 W."),
 L(18, "18.1", 141, "easy", "A coil of area 0.04 m² is placed at right angles to a magnetic field of 0.5 T. Find the magnetic flux through it.", "Φ = BA cos 0° = 0.5 × 0.04 = 0.02 Wb."),
 # ---- Chapter 19 (no numericals in this chapter)
 L(19, "19.4", 161, "medium", "Describe AND, OR and NOT gates with their symbols, logic equations and truth tables.", "AND: X = A·B, 1 only if both 1; OR: X = A + B, 0 only if both 0; NOT: X = Ā, inverts; switch circuits: series switches model AND, parallel switches model OR.", kind="descriptive"),
 L(19, "19.4", 162, "medium", "What are NAND and NOR gates? Draw their symbols and truth tables.", "NAND = AND + NOT: outputs 1,1,1,0. NOR = OR + NOT: outputs 1,0,0,0.", kind="descriptive"),
 L(19, "19.1", 156, "medium", "Draw and explain the I-V characteristic of a semiconductor diode and of an LED.", "Forward: little current until threshold (0.7 V Si), then sharp rise; reverse: almost zero (leakage); LED same with light only in forward bias; uses: rectifiers, switches.", kind="descriptive"),

 # ---- Chapter 20
 L(20, "20.8", 181, "medium", "A 50 mg sample of a radioactive isotope has a half-life of 10.6 hours. How much of it is left after 53 hours?", "n = 53/10.6 = 5 half-lives; N = 50 × (1/2)⁵ = 1.5625 mg ≈ 1.56 mg."),
 L(20, "20.8", 185, "medium", "A fossil has 25% of the carbon-14 of a living organism. Find its age. (Half-life of C-14 = 5730 years)", "25% = (1/2)², so 2 half-lives; age = 2 × 5730 = 11 460 years."),
 L(20, "20.8", 185, "hard", "In 420 days, one-eighth of a sample of polonium remains undecayed. Find the half-life of polonium.", "1/8 = (1/2)³, so 3 half-lives in 420 days; T½ = 140 days."),
 L(20, "20.7", 185, "medium", "In a nuclear reaction 4 μg of mass is converted into energy. Find the energy released.", "E = mc² = 4 × 10⁻⁹ × (3 × 10⁸)² = 3.6 × 10⁸ J."),
 L(20, "20.8", 179, "medium", "Iodine-131 has a half-life of 8 days. How much of an 80 g sample will remain after 24 days?", "n = 24/8 = 3; N = 80 × (1/2)³ = 10 g."),
 L(20, "20.7", 177, "medium", "Find the energy released when 1 g of matter is completely converted into energy.", "E = mc² = 1 × 10⁻³ × 9 × 10¹⁶ = 9 × 10¹³ J."),

 # ---- Chapter 21 (no numericals in this chapter)
 L(21, "21.2", 191, "medium", "Explain how global warming causes stronger hurricanes, flooding and heat waves.", "Warm oceans fuel hurricanes; ice melts and water expands → sea level rises → storm surges and floods; warmer air holds more moisture → heavy rain; trapped heat → heat waves, cities hotter.", kind="descriptive"),
 L(21, "21.2", 191, "medium", "What is geothermal activity? Describe its effects and why geothermal energy is renewable.", "Inner heat of Earth; volcanoes, geysers, hot springs, tectonic plate movement; renewable as long as internal heat remains.", kind="descriptive"),
 L(21, "21.3", 193, "medium", "What is radiation exposure? Describe the natural sources of radiation.", "Contact with radiation from natural (Sun, ground) or man-made sources (X-rays, power plants); radon gas, rocks and buildings, food and drink, cosmic rays.", kind="descriptive"),
]
