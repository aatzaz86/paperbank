# -*- coding: utf-8 -*-
"""Balochistan (BTBB) Physics 12 (Grade XII / HSSC-II) — English only (Inter is English medium). Written by
PaperBank in our own words from the BTBB "A Textbook of Physics Grade 12" (National Curriculum 2006 edition,
currently prescribed for Class 12). 10 chapters (11-20). Numericals verified by scripts/check_bq_phys12.py.
Format — MCQ: (sec, diff, q, [correct, w, w, w], why); SHORT/LONG: (sec, diff, q, ans)."""

U = {}

U[11] = dict(MCQ=[
 ("11.2", "easy", "The force between two point charges is described by:", ["Coulomb's law", "Ohm's law", "Faraday's law", "Lenz's law"], "Coulomb's law gives the electrostatic force between charges."),
 ("11.9", "medium", "The total electric flux through a closed surface depends only on the charge enclosed. This is:", ["Gauss's law", "Ampere's law", "Hooke's law", "Kirchhoff's law"], "Gauss's law relates flux to enclosed charge."),
 ("11.19", "medium", "The energy stored in a capacitor of capacitance C charged to potential V is:", ["½CV²", "CV", "CV²", "2CV²"], "Energy stored = ½CV²."),
], SHORT=[
 ("11.2", "easy", "State Coulomb's law.", "Coulomb's law states that the electrostatic force between two point charges is directly proportional to the product of the charges and inversely proportional to the square of the distance between them: F = k q₁q₂/r²."),
 ("11.15", "medium", "What is a capacitor and on what does its capacitance depend?", "A capacitor is a device that stores electric charge and energy; it consists of two conductors separated by an insulator. For a parallel-plate capacitor the capacitance depends on the plate area (A), the separation (d) and the dielectric between the plates (C = εA/d)."),
 ("11.14", "medium", "Define the electron volt.", "An electron volt (eV) is the energy gained by an electron when it moves through a potential difference of one volt; 1 eV = 1.6 × 10⁻¹⁹ joule."),
 ("11.9", "medium", "State Gauss's law.", "Gauss's law states that the total electric flux through any closed surface is equal to 1/ε₀ times the total charge enclosed by that surface: Φ = Q/ε₀."),
], LONG=[
 ("11.19", "hard", "A 2 µF capacitor is charged to a potential difference of 100 V. Find the energy stored, and explain the factors on which it depends.", "Energy stored E = ½CV² = ½ × (2 × 10⁻⁶ F) × (100 V)² = ½ × 2 × 10⁻⁶ × 10000 = 0.01 J (10 mJ). The stored energy depends on the capacitance C (larger capacitance stores more energy at the same voltage) and on the square of the potential difference V (doubling the voltage gives four times the energy)."),
 ("11.2", "medium", "State and explain Coulomb's law, giving its mathematical form.", "Coulomb's law states that the force of attraction or repulsion between two point charges is directly proportional to the product of the magnitudes of the charges and inversely proportional to the square of the distance between them. Mathematically F = k q₁q₂/r², where k = 1/(4πε₀) ≈ 9 × 10⁹ N·m²/C² in free space. The force acts along the line joining the two charges: like charges repel and unlike charges attract."),
])

U[12] = dict(MCQ=[
 ("12.3", "easy", "The relation V = IR is known as:", ["Ohm's law", "Coulomb's law", "Gauss's law", "Lenz's law"], "Ohm's law: V = IR."),
 ("12.8", "medium", "The algebraic sum of currents meeting at a junction is zero. This is Kirchhoff's:", ["Current law (first rule)", "Voltage law (second rule)", "Resistance law", "Flux law"], "Kirchhoff's first (junction) rule = current law."),
 ("12.10", "medium", "An instrument used to measure an unknown resistance accurately is the:", ["Wheatstone bridge", "Barometer", "Hygrometer", "Spectrometer"], "The Wheatstone bridge measures unknown resistance."),
], SHORT=[
 ("12.3", "easy", "State Ohm's law.", "Ohm's law states that, at constant temperature, the current (I) flowing through a conductor is directly proportional to the potential difference (V) across it: V = IR, where R is the resistance."),
 ("12.6", "medium", "Differentiate between e.m.f and potential difference.", "The electromotive force (e.m.f) is the total energy supplied by a source per unit charge, including energy lost inside the source; the potential difference is the energy per unit charge delivered to the external circuit. The e.m.f equals the terminal potential difference only when no current flows."),
 ("12.8", "medium", "State Kirchhoff's two rules.", "Kirchhoff's first rule (junction rule): the sum of currents entering a junction equals the sum leaving it (charge is conserved). Kirchhoff's second rule (loop rule): the sum of the e.m.fs around any closed loop equals the sum of the potential drops (energy is conserved)."),
], LONG=[
 ("12.3", "hard", "A potential difference of 12 V is applied across a 6 Ω resistor. Find the current and the power dissipated, and state Ohm's law.", "Ohm's law: V = IR. Current I = V/R = 12 / 6 = 2 A. Power dissipated P = VI = 12 × 2 = 24 W (equivalently P = I²R = 4 × 6 = 24 W). Ohm's law states that at constant temperature the current through a conductor is directly proportional to the potential difference across it."),
])

U[13] = dict(MCQ=[
 ("13.4", "easy", "The law that relates the magnetic field around a current to the current is:", ["Ampere's law", "Ohm's law", "Hooke's law", "Boyle's law"], "Ampere's law relates magnetic field to current."),
 ("13.2", "medium", "The force on a current-carrying conductor of length L in a field B carrying current I (perpendicular) is:", ["BIL", "B/IL", "IL/B", "B²IL"], "F = BIL for a perpendicular conductor."),
 ("13.9", "medium", "An instrument that can measure current, voltage and resistance is a(n):", ["Avometer (multimeter)", "Barometer", "Thermometer", "Ammeter only"], "The avometer/multimeter measures current, voltage and resistance."),
], SHORT=[
 ("13.3", "easy", "Define magnetic flux density.", "Magnetic flux density (B) is the magnetic flux passing per unit area held perpendicular to the field; its SI unit is the tesla (T), equal to one weber per square metre."),
 ("13.5", "medium", "Write the expression for the force on a moving charge in a magnetic field.", "The force on a charge q moving with velocity v in a magnetic field B is F = qvB sinθ, where θ is the angle between v and B; the force is maximum when the motion is perpendicular to the field and zero when it is parallel."),
 ("13.4", "medium", "State Ampere's law.", "Ampere's law states that the line integral of the magnetic field around any closed path is equal to μ₀ times the total current passing through the area bounded by that path; it is used to find the magnetic field due to current-carrying conductors."),
], LONG=[
 ("13.7", "medium", "Describe the torque on a current-carrying coil in a magnetic field and one of its applications.", "When a current-carrying coil of N turns and area A is placed in a uniform magnetic field B, it experiences a torque τ = NBIA sinθ, where I is the current and θ is the angle between the field and the normal to the coil. This turning effect tends to align the coil with the field. It is the working principle of the galvanometer and the electric motor, where the coil rotates due to this torque."),
 ("13.2", "medium", "Derive an expression for the force on a current-carrying conductor placed in a uniform magnetic field.", "Consider a conductor of length L carrying current I placed in a uniform magnetic field B. The current is the flow of charge, and each moving charge experiences a magnetic force. Adding the forces on all the charges in the conductor, the total force is F = BIL sinθ, where θ is the angle between the conductor and the field. The force is maximum (F = BIL) when the conductor is perpendicular to the field (θ = 90°) and zero when it is parallel (θ = 0°). Its direction is given by Fleming's left-hand rule."),
])

U[14] = dict(MCQ=[
 ("14.3", "easy", "The induced e.m.f is proportional to the rate of change of magnetic flux. This is:", ["Faraday's law", "Ohm's law", "Coulomb's law", "Gauss's law"], "Faraday's law of electromagnetic induction."),
 ("14.4", "medium", "The direction of an induced current opposes the change producing it. This is:", ["Lenz's law", "Ampere's law", "Hooke's law", "Boyle's law"], "Lenz's law gives the direction of induced current."),
 ("14.12", "medium", "A device that changes the voltage of an alternating supply is a:", ["Transformer", "Rectifier", "Capacitor", "Resistor"], "A transformer steps voltage up or down."),
], SHORT=[
 ("14.4", "easy", "State Lenz's law.", "Lenz's law states that the direction of an induced current is always such that it opposes the change in magnetic flux that produces it; it is a consequence of the conservation of energy."),
 ("14.6", "medium", "What is self-induction?", "Self-induction is the production of an induced e.m.f in a coil due to a change in the current (and hence the magnetic flux) in the coil itself; it opposes the change in current and is measured by the inductance L of the coil."),
 ("14.3", "medium", "State Faraday's law of electromagnetic induction.", "Faraday's law states that the magnitude of the induced e.m.f in a circuit is directly proportional to the rate of change of magnetic flux through it: e.m.f = −N (ΔΦ/Δt), where N is the number of turns; the negative sign (Lenz's law) shows the induced e.m.f opposes the change."),
], LONG=[
 ("14.12", "hard", "A transformer has 100 turns in its primary and 500 turns in its secondary. If 220 V is applied to the primary, find the secondary voltage and state whether it is a step-up or step-down transformer.", "For an ideal transformer Vs/Vp = Ns/Np. So Vs = Vp × (Ns/Np) = 220 × (500/100) = 220 × 5 = 1100 V. Since the secondary voltage (1100 V) is greater than the primary voltage (220 V), it is a step-up transformer. A transformer works on the principle of mutual induction and transfers energy between coils without any electrical connection."),
 ("14.3", "medium", "State and explain Faraday's and Lenz's laws of electromagnetic induction.", "Faraday's law states that whenever the magnetic flux linked with a circuit changes, an e.m.f is induced in it, and the induced e.m.f is directly proportional to the rate of change of magnetic flux: e.m.f = −N(ΔΦ/Δt). Lenz's law gives the direction of the induced current: it always flows in such a direction as to oppose the change in flux that produces it. The negative sign in Faraday's equation represents Lenz's law, and together they express the conservation of energy, since work must be done against the opposing effect to keep the flux changing."),
])

U[15] = dict(MCQ=[
 ("15.6", "easy", "The total opposition offered by an A.C. circuit (R, L and C) is called:", ["Impedance", "Capacitance", "Inductance", "Conductance"], "Impedance is the total opposition in an A.C. circuit."),
 ("15.11", "medium", "At resonance in an RLC series circuit, the impedance is:", ["Minimum (equal to R)", "Maximum", "Zero", "Infinite"], "At resonance XL = XC, so Z = R (minimum)."),
 ("15.15", "medium", "Electromagnetic waves travel in vacuum with a speed of about:", ["3 × 10⁸ m/s", "3 × 10⁵ m/s", "3 × 10⁶ m/s", "3 × 10¹⁰ m/s"], "The speed of light (EM waves) in vacuum is 3 × 10⁸ m/s."),
], SHORT=[
 ("15.6", "easy", "Define impedance.", "Impedance (Z) is the total opposition offered by a circuit containing resistance, inductance and capacitance to the flow of alternating current; its SI unit is the ohm (Ω)."),
 ("15.11", "medium", "What is resonance in an RLC series circuit?", "Resonance occurs in an RLC series circuit when the inductive reactance equals the capacitive reactance (XL = XC); at this frequency the impedance is minimum (equal to R), and the current is maximum."),
 ("15.15", "medium", "What are electromagnetic waves?", "Electromagnetic waves are waves produced by accelerating (oscillating) electric charges; they consist of oscillating electric and magnetic fields perpendicular to each other and to the direction of travel, and they travel through vacuum at the speed of light, 3 × 10⁸ m/s (e.g. light, radio waves, X-rays)."),
], LONG=[
 ("15.6", "hard", "An A.C. circuit has resistance R = 3 Ω, inductive reactance XL = 7 Ω and capacitive reactance XC = 3 Ω. Find the impedance of the circuit.", "The impedance of a series RLC circuit is Z = √(R² + (XL − XC)²). Here XL − XC = 7 − 3 = 4 Ω. So Z = √(3² + 4²) = √(9 + 16) = √25 = 5 Ω. The impedance is the total opposition to the alternating current and is measured in ohms."),
])

U[16] = dict(MCQ=[
 ("16.3", "easy", "Within the elastic limit, stress is directly proportional to strain. This is:", ["Hooke's law", "Ohm's law", "Boyle's law", "Lenz's law"], "Hooke's law relates stress and strain."),
 ("16.6", "medium", "A material that offers zero electrical resistance below a critical temperature is a:", ["Superconductor", "Semiconductor", "Insulator", "Dielectric"], "Superconductors have zero resistance below a critical temperature."),
 ("16.1", "medium", "Solids in which atoms are arranged in a regular, repeating pattern are:", ["Crystalline solids", "Amorphous solids", "Gases", "Liquids"], "Crystalline solids have an ordered arrangement of atoms."),
], SHORT=[
 ("16.3", "easy", "State Hooke's law.", "Hooke's law states that within the elastic limit the stress applied to a body is directly proportional to the strain produced: stress ∝ strain, and stress/strain = a constant (the modulus of elasticity)."),
 ("16.6", "medium", "What is a superconductor?", "A superconductor is a material that loses all electrical resistance when cooled below a certain critical temperature, allowing electric current to flow through it without any energy loss."),
], LONG=[])

U[17] = dict(MCQ=[
 ("17.2", "easy", "The boundary formed between a p-type and an n-type semiconductor is called a:", ["PN junction", "Transformer", "Resistor", "Capacitor"], "The p-n boundary is the PN junction."),
 ("17.4", "medium", "The process of converting alternating current into direct current is called:", ["Rectification", "Amplification", "Modulation", "Induction"], "Rectification converts A.C. to D.C."),
 ("17.5", "medium", "A three-terminal semiconductor device used for amplification and switching is a:", ["Transistor", "Diode", "Capacitor", "Resistor"], "A transistor is used as an amplifier and a switch."),
], SHORT=[
 ("17.1", "easy", "Differentiate between intrinsic and extrinsic semiconductors.", "An intrinsic semiconductor is a pure semiconductor (e.g. pure silicon) whose conductivity is due only to thermally generated electron-hole pairs; an extrinsic semiconductor is doped with a small amount of impurity to increase its conductivity, giving n-type or p-type material."),
 ("17.4", "medium", "What is rectification?", "Rectification is the process of converting alternating current (A.C.) into direct current (D.C.) using a diode (or diodes), because a diode allows current to flow in one direction only."),
 ("17.2", "medium", "What is a PN junction?", "A PN junction is formed when a p-type semiconductor is joined to an n-type semiconductor; at the boundary electrons and holes combine to form a depletion region that acts as a barrier, giving the junction its one-way (diode) behaviour."),
], LONG=[
 ("17.5", "medium", "Describe how a transistor can be used as a switch.", "A transistor has three terminals: emitter, base and collector. When used as a switch, it is operated in two states: in cut-off, no base current flows, so no collector current flows and the transistor is 'OFF' (open switch); in saturation, sufficient base current flows, so maximum collector current flows and the transistor is 'ON' (closed switch). A small base current therefore controls a much larger collector current, allowing the transistor to switch circuits on and off, as in digital electronics."),
 ("17.4", "medium", "Explain half-wave and full-wave rectification.", "Rectification converts A.C. into D.C. using diodes. In half-wave rectification a single diode conducts during only one half (the forward half) of each A.C. cycle, so the output is a pulsating D.C. that uses only half of the input. In full-wave rectification (using two diodes with a centre-tapped transformer, or four diodes in a bridge) both halves of each cycle are used: during each half-cycle the diodes direct the current through the load in the same direction, giving a smoother and more efficient D.C. output."),
])

U[18] = dict(MCQ=[
 ("18.7", "easy", "The emission of electrons from a metal surface when light falls on it is the:", ["Photoelectric effect", "Compton effect", "Pair production", "Photosynthesis"], "The photoelectric effect is electron emission caused by light."),
 ("18.6", "medium", "The energy of a photon of frequency f is given by:", ["E = hf", "E = h/f", "E = hf²", "E = f/h"], "A photon's energy is E = hf."),
 ("18.3", "medium", "The theory that deals with objects moving at speeds close to the speed of light is the:", ["Special theory of relativity", "Kinetic theory", "Atomic theory", "Cell theory"], "Einstein's special theory of relativity deals with very high speeds."),
], SHORT=[
 ("18.7", "easy", "What is the photoelectric effect?", "The photoelectric effect is the emission of electrons from the surface of a metal when light of a sufficiently high frequency falls on it; the emitted electrons are called photoelectrons."),
 ("18.12", "medium", "What is pair production?", "Pair production is the process in which a high-energy photon (gamma ray) is converted, near a heavy nucleus, into an electron and a positron (an electron-antielectron pair); it shows the conversion of energy into mass."),
], LONG=[
 ("18.7", "hard", "A photon of energy 5 eV falls on a metal whose work function is 2 eV. Find the maximum kinetic energy of the emitted photoelectron, and state Einstein's photoelectric equation.", "Einstein's photoelectric equation is KE(max) = hf − W, where hf is the photon energy and W is the work function. Here KE(max) = 5 eV − 2 eV = 3 eV. In joules this is 3 × 1.6 × 10⁻¹⁹ = 4.8 × 10⁻¹⁹ J. The equation shows that the maximum kinetic energy of a photoelectron depends on the frequency (energy) of the incident light and the work function of the metal, not on the intensity of the light."),
])

U[19] = dict(MCQ=[
 ("19.2", "easy", "The atomic model in which electrons revolve in fixed energy levels was given by:", ["Bohr", "Dalton", "Thomson", "Rutherford"], "Bohr's model has electrons in fixed energy levels."),
 ("19.4", "medium", "The minimum energy required to remove an electron completely from an atom is the:", ["Ionization energy", "Excitation energy", "Binding energy", "Kinetic energy"], "Ionization energy removes an electron from the atom."),
 ("19.6", "medium", "A device that produces an intense, coherent beam of light is a:", ["Laser", "Photocell", "Transformer", "Rectifier"], "A laser produces coherent light."),
], SHORT=[
 ("19.1", "easy", "What is an atomic (line) spectrum?", "An atomic spectrum is the set of specific wavelengths of light emitted or absorbed by the atoms of an element when their electrons jump between energy levels; because the levels are fixed, each element produces a characteristic line spectrum."),
 ("19.4", "medium", "Differentiate between excitation energy and ionization energy.", "Excitation energy is the energy needed to raise an electron from a lower energy level to a higher one within the atom; ionization energy is the energy needed to remove an electron completely from the atom."),
], LONG=[])

U[20] = dict(MCQ=[
 ("20.3", "easy", "The spontaneous emission of radiation from unstable nuclei is called:", ["Radioactivity", "Rectification", "Induction", "Ionization"], "Radioactivity is spontaneous nuclear emission."),
 ("20.4", "medium", "The time taken for half of the atoms in a radioactive sample to decay is the:", ["Half-life", "Mean life", "Time constant", "Period"], "Half-life is the time for half the sample to decay."),
 ("20.1", "medium", "The relation between mass and energy, E = mc², was given by:", ["Einstein", "Newton", "Bohr", "Faraday"], "Einstein's mass-energy relation E = mc²."),
], SHORT=[
 ("20.4", "easy", "Define half-life of a radioactive element.", "The half-life of a radioactive element is the time in which half of the atoms (nuclei) of a given sample decay; it is constant for a given element and is independent of the amount of the sample."),
 ("20.1", "medium", "State Einstein's mass-energy relation and its meaning.", "Einstein's mass-energy relation is E = mc², where E is energy, m is mass and c is the speed of light. It means that mass and energy are interconvertible; a small mass can be converted into a very large amount of energy, as happens in nuclear reactions."),
 ("20.3", "medium", "Name the three types of radioactive radiation and state their nature.", "The three types are: alpha (α) particles, which are helium nuclei (positively charged); beta (β) particles, which are fast-moving electrons (negatively charged); and gamma (γ) rays, which are high-energy electromagnetic radiation (no charge). They differ in charge, mass and penetrating power (α least penetrating, γ most)."),
], LONG=[
 ("20.4", "hard", "The half-life of a radioactive sample is 5 years. If the initial number of atoms is 8000, how many atoms remain after 15 years? Explain.", "The number of half-lives in 15 years = 15 ÷ 5 = 3. After each half-life the number of atoms is halved: after 5 years = 8000/2 = 4000; after 10 years = 4000/2 = 2000; after 15 years = 2000/2 = 1000 atoms. In general N = N₀ (½)ⁿ, where n is the number of half-lives, so N = 8000 × (½)³ = 8000/8 = 1000 atoms remain."),
 ("20.1", "medium", "Describe the composition of the atomic nucleus and explain the mass-energy relation E = mc².", "The nucleus of an atom is made up of protons (positively charged) and neutrons (neutral), together called nucleons; the number of protons is the atomic number Z and the total number of nucleons is the mass number A. Einstein's mass-energy relation E = mc² states that mass and energy are two forms of the same thing and can be converted into each other, where c = 3 × 10⁸ m/s. Because c² is very large, even a tiny loss of mass releases an enormous amount of energy; this 'mass defect' is the source of the energy released in nuclear fission and fusion reactions."),
])
