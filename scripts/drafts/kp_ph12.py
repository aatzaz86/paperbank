# -*- coding: utf-8 -*-
"""KP (KPTBB) Physics Class 12 — English only. Written by PaperBank in our own words from the KPTBB Physics 12.
Format — MCQ: (sec, diff, q, [correct, w, w, w], why); SHORT: (sec, diff, q, ans); LONG: (sec, diff, part, q, ans).
Constants used: ε₀ = 8.85 × 10⁻¹² F m⁻¹, k = 9 × 10⁹ N m² C⁻², e = 1.6 × 10⁻¹⁹ C, mₑ = 9.11 × 10⁻³¹ kg,
h = 6.63 × 10⁻³⁴ J s, c = 3.0 × 10⁸ m s⁻¹, μ₀ = 4π × 10⁻⁷ T m A⁻¹, 1 u = 931.5 MeV. Every numerical checked with Python."""

SECS = {
 "11.1": "Coulomb's Law", "11.2": "Electric Field and Field Lines", "11.3": "Electric Flux and Gauss's Law",
 "11.4": "Electric Potential", "11.5": "Capacitors, Dielectrics and Energy Stored",
 "12.1": "Electric Current and Ohm's Law", "12.2": "Resistivity and its Temperature Dependence",
 "12.3": "Electrical Power", "12.4": "EMF and Terminal Potential Difference",
 "12.5": "Kirchhoff's Rules, Wheatstone Bridge and Potentiometer",
 "13.1": "Magnetic Field and Magnetic Flux", "13.2": "Force on a Current-Carrying Conductor",
 "13.3": "Ampere's Law and the Solenoid", "13.4": "Force on a Moving Charge and e/m",
 "13.5": "Torque on a Coil, Galvanometer, Ammeter and Voltmeter",
 "14.1": "Faraday's Law and Lenz's Law", "14.2": "Motional EMF", "14.3": "Self and Mutual Induction",
 "14.4": "AC Generator and DC Motor", "14.5": "Transformer",
 "15.1": "Alternating Current and RMS Values", "15.2": "AC through Resistor, Inductor and Capacitor",
 "15.3": "Impedance: RL, RC and RLC Circuits", "15.4": "Power in AC Circuits", "15.5": "Resonance",
 "16.1": "Classification of Solids", "16.2": "Stress, Strain and Elastic Moduli",
 "16.3": "Stress-Strain Curve and Strain Energy", "16.4": "Energy Bands: Conductors, Insulators and Semiconductors",
 "16.5": "Superconductors and Magnetic Properties",
 "17.1": "Semiconductors and the p-n Junction", "17.2": "Rectification", "17.3": "Special Diodes",
 "17.4": "Transistor and Amplifier", "17.5": "Operational Amplifier and Logic Gates",
 "18.1": "Special Theory of Relativity", "18.2": "Black-body Radiation", "18.3": "Photoelectric Effect",
 "18.4": "Compton Effect and Pair Production", "18.5": "Wave Nature of Particles and Uncertainty Principle",
 "19.1": "Atomic Spectra", "19.2": "Bohr's Model of the Hydrogen Atom", "19.3": "X-rays", "19.4": "Lasers",
 "20.1": "Nucleus, Mass Defect and Binding Energy", "20.2": "Radioactivity and Half-life",
 "20.3": "Nuclear Reactions, Fission and Fusion", "20.4": "Radiation Detectors and Biological Effects",
 "20.5": "Building Blocks of Matter",
}

U = {}

# ---------------------------------------------------------------- 11 Electrostatics
U[11] = dict(MCQ=[
 ("11.1", "easy", "If the distance between two point charges is doubled, the electrostatic force between them becomes:",
  ["One-fourth", "Half", "Double", "Four times"], "F ∝ 1/r², so doubling r makes F one-fourth."),
 ("11.1", "medium", "The relative permittivity εr of a medium is defined as the ratio of:",
  ["Force between charges in vacuum to the force in the medium", "Force in the medium to the force in vacuum",
   "Charge in vacuum to charge in the medium", "Field in the medium to the field in vacuum"],
  "εr = F_vac / F_med, since the medium reduces the force by the factor εr."),
 ("11.2", "easy", "The SI unit of electric field intensity is:",
  ["N C⁻¹", "N C", "C N⁻¹", "J C"], "E = F/q, so its unit is newton per coulomb (also V m⁻¹)."),
 ("11.3", "medium", "According to Gauss's law, the total electric flux through a closed surface enclosing charge Q is:",
  ["Q/ε₀", "ε₀Q", "Q/4πε₀", "Zero"], "Gauss's law states Φ = Q/ε₀ for the enclosed charge."),
 ("11.4", "medium", "The work done in moving a charge of 2 μC between two points with a potential difference of 50 V is:",
  ["1.0 × 10⁻⁴ J", "2.5 × 10⁻⁵ J", "1.0 × 10⁻² J", "25 J"], "W = qV = 2 × 10⁻⁶ × 50 = 1.0 × 10⁻⁴ J."),
 ("11.4", "easy", "One electron-volt is equal to:",
  ["1.6 × 10⁻¹⁹ J", "1.6 × 10⁻¹⁹ C", "9.1 × 10⁻³¹ J", "1.0 J"], "1 eV = charge of an electron × 1 V = 1.6 × 10⁻¹⁹ J."),
 ("11.5", "medium", "When a dielectric of relative permittivity εr fills the space between the plates of a capacitor, its capacitance:",
  ["Increases εr times", "Decreases εr times", "Remains the same", "Becomes zero"], "C = εr ε₀A/d, so it grows by the factor εr."),
 ("11.5", "hard", "A charged capacitor is disconnected from the battery and its plate separation is doubled. The energy stored in it:",
  ["Doubles", "Becomes half", "Stays the same", "Becomes four times"],
  "Q is fixed and C halves, so U = Q²/2C doubles."),
], SHORT=[
 ("11.1", "medium", "Two point charges of +2 μC and +3 μC are placed 30 cm apart in air. Find the force between them.",
  "F = kq₁q₂/r² = (9 × 10⁹)(2 × 10⁻⁶)(3 × 10⁻⁶)/(0.30)² = 0.054/0.09 = 0.60 N. The force is repulsive because both charges are positive."),
 ("11.2", "easy", "Write any three properties of electric field lines.",
  "Field lines start on positive charges and end on negative charges. The tangent to a line at any point gives the direction of the field there, so two lines never cross. Lines are closer together where the field is stronger and are evenly spaced in a uniform field."),
 ("11.3", "medium", "Define electric flux. When is the flux through a surface maximum and when is it zero?",
  "Electric flux is the number of field lines passing through a surface: Φ = E·A = EA cosθ, where θ is the angle between E and the vector area (normal). It is maximum (EA) when the surface is perpendicular to the field (θ = 0°) and zero when the surface is parallel to the field (θ = 90°)."),
 ("11.5", "medium", "A 1000 μF capacitor is charged to 50 V. How much energy is stored in it?",
  "U = ½CV² = ½ × 1000 × 10⁻⁶ × (50)² = ½ × 10⁻³ × 2500 = 1.25 J."),
], LONG=[
 ("11.5", "medium", "a", "Define capacitance and its SI unit. Derive an expression for the capacitance of a parallel plate capacitor with vacuum between its plates, and show how it changes when a dielectric of relative permittivity εr fills the gap.",
  "Capacitance C = Q/V, the charge stored per unit potential difference; unit farad (1 F = 1 C V⁻¹).\n"
  "Plates of area A, separation d, charges +Q and −Q. Surface charge density σ = Q/A. Using Gauss's law the field between the plates is uniform: E = σ/ε₀ = Q/(ε₀A).\n"
  "For a uniform field V = Ed = Qd/(ε₀A).\n"
  "So C_vac = Q/V = ε₀A/d.\n"
  "With a dielectric the field is reduced to E/εr, so V becomes V/εr and C_med = εr ε₀A/d = εr C_vac. Hence capacitance increases εr times; it depends only on A, d and the medium."),
 ("11.5", "medium", "a", "Show that the energy stored in a capacitor is ½CV². Hence show that the energy density of the electric field between its plates is ½ε₀E².",
  "While charging, the p.d. rises from 0 to V as charge goes from 0 to Q. Average p.d. = V/2, so work done = Q × V/2. Using Q = CV: U = ½QV = ½CV² = Q²/2C (this can also be seen as the area under the V–Q graph).\n"
  "For a parallel plate capacitor C = ε₀A/d and V = Ed:\n"
  "U = ½(ε₀A/d)(Ed)² = ½ε₀E²(Ad).\n"
  "Ad is the volume between the plates, so energy density u = U/(Ad) = ½ε₀E² (εr ε₀E²/2 with a dielectric). The energy is stored in the electric field."),
 ("11.5", "hard", "a", "Describe the charging and discharging of a capacitor through a resistor. Sketch the graphs of charge against time and define the time constant of an RC circuit.",
  "Charging: when a capacitor C is connected to a battery of emf V through a resistor R, the current is large at first (V/R) and falls as charge builds up. q = Q₀(1 − e^(−t/RC)) where Q₀ = CV; the q–t graph rises steeply and then levels off towards Q₀.\n"
  "Discharging: when the charged capacitor is connected across R alone, q = Q₀e^(−t/RC); the graph falls from Q₀ exponentially towards zero, and the current also decays.\n"
  "Time constant τ = RC (unit second, since Ω × F = s). In one time constant the capacitor charges to 63% of Q₀, or discharges to 37% of Q₀.\n"
  "A large RC means slow charging and discharging; this is used in timing circuits, flashing lights and smoothing."),
 ("11.5", "medium", "b", "A parallel plate capacitor has plates of area 0.04 m² separated by 2.0 mm of air. It is connected to a 100 V supply. Find (i) its capacitance, (ii) the charge on each plate, and (iii) the energy stored.",
  "(i) C = ε₀A/d = (8.85 × 10⁻¹² × 0.04)/(2.0 × 10⁻³) = 1.77 × 10⁻¹⁰ F (177 pF).\n"
  "(ii) Q = CV = 1.77 × 10⁻¹⁰ × 100 = 1.77 × 10⁻⁸ C.\n"
  "(iii) U = ½CV² = ½ × 1.77 × 10⁻¹⁰ × 100² = 8.85 × 10⁻⁷ J."),
 ("11.5", "medium", "b", "Three capacitors of 2 μF, 3 μF and 6 μF are connected in series across a 12 V battery. Find the equivalent capacitance, the charge on each capacitor, the p.d. across each, and the total energy stored.",
  "1/C = 1/2 + 1/3 + 1/6 = 1, so C_eq = 1 μF.\n"
  "In series each capacitor has the same charge: Q = C_eq V = 1 × 10⁻⁶ × 12 = 12 μC.\n"
  "V₁ = 12/2 = 6 V, V₂ = 12/3 = 4 V, V₃ = 12/6 = 2 V (total 12 V).\n"
  "Energy U = ½C_eq V² = ½ × 1 × 10⁻⁶ × 144 = 72 μJ (7.2 × 10⁻⁵ J)."),
 ("11.5", "hard", "b", "A 50 μF capacitor is charged from a 12 V battery through a 200 kΩ resistor. Calculate (i) the time constant, (ii) the final charge, (iii) the charge after one time constant, and (iv) the charge after 20 s.",
  "(i) τ = RC = 200 × 10³ × 50 × 10⁻⁶ = 10 s.\n"
  "(ii) Q₀ = CV = 50 × 10⁻⁶ × 12 = 6.0 × 10⁻⁴ C (600 μC).\n"
  "(iii) q = Q₀(1 − e⁻¹) = 600 × 0.632 ≈ 379 μC.\n"
  "(iv) t = 20 s = 2τ: q = 600(1 − e⁻²) = 600 × 0.865 ≈ 519 μC."),
])

# ---------------------------------------------------------------- 12 Current Electricity
U[12] = dict(MCQ=[
 ("12.1", "easy", "The conventional current flows in a circuit:",
  ["From the positive to the negative terminal outside the source", "From the negative to the positive terminal outside the source",
   "In the direction of electron flow", "Only inside the source"], "Conventional current is the flow of positive charge, from + to − in the external circuit."),
 ("12.2", "easy", "The SI unit of resistivity is:",
  ["Ω m", "Ω m⁻¹", "Ω", "Ω⁻¹ m⁻¹"], "ρ = RA/L gives Ω × m² / m = Ω m."),
 ("12.2", "medium", "The resistance of a metallic conductor increases with temperature because:",
  ["Its atoms vibrate more and collide more with free electrons", "The number of free electrons decreases",
   "Its length decreases", "Its charge carriers stop moving"], "Larger lattice vibrations increase collisions and reduce drift."),
 ("12.3", "medium", "A heater of 1000 W runs for 2 hours each day. The energy it uses in 30 days is:",
  ["60 kWh", "30 kWh", "2 kWh", "600 kWh"], "E = 1 kW × 2 h × 30 = 60 kWh."),
 ("12.4", "medium", "When a cell supplies current, its terminal potential difference is:",
  ["Less than its emf", "Greater than its emf", "Equal to its emf", "Zero"], "V = E − Ir; some p.d. is lost across the internal resistance."),
 ("12.5", "hard", "Kirchhoff's second (voltage) rule is a consequence of the conservation of:",
  ["Energy", "Charge", "Momentum", "Mass"], "The sum of emfs equals the sum of IR drops round a loop because energy is conserved."),
], SHORT=[
 ("12.2", "medium", "A copper wire is 10 m long and 0.5 mm in diameter. Find its resistance. (Resistivity of copper = 1.7 × 10⁻⁸ Ω m)",
  "A = πr² = π(0.25 × 10⁻³)² = 1.96 × 10⁻⁷ m². R = ρL/A = (1.7 × 10⁻⁸ × 10)/(1.96 × 10⁻⁷) ≈ 0.87 Ω."),
 ("12.2", "medium", "A wire has a resistance of 20 Ω at 0 °C. If its temperature coefficient of resistance is 0.004 K⁻¹, find its resistance at 100 °C.",
  "R_t = R₀(1 + αΔT) = 20(1 + 0.004 × 100) = 20 × 1.4 = 28 Ω."),
 ("12.4", "easy", "Distinguish between emf and terminal potential difference of a cell.",
  "The emf is the energy supplied by the cell per unit charge in driving it round the complete circuit; it equals the p.d. across the terminals when no current is drawn. The terminal p.d. is the energy per unit charge delivered to the external circuit; when a current I flows it is V = E − Ir, smaller than the emf by the drop across the internal resistance r."),
 ("12.5", "medium", "State the principle of a Wheatstone bridge. Write its balance condition.",
  "A Wheatstone bridge has four resistances P, Q, R and S connected in a loop with a battery across one diagonal and a galvanometer across the other. The bridge is balanced when no current flows through the galvanometer, i.e. the two ends of the galvanometer are at the same potential. Then P/Q = R/S, which lets an unknown resistance be found from the other three."),
], LONG=[
 ("12.5", "medium", "a", "State Kirchhoff's first and second rules and explain the physical principle on which each is based. Describe how a potentiometer can be used to compare the emfs of two cells.",
  "First rule (junction rule): the sum of currents entering a junction equals the sum leaving it (ΣI = 0). It follows from conservation of charge — charge does not pile up at a junction.\n"
  "Second rule (loop rule): round any closed loop the algebraic sum of emfs equals the algebraic sum of the potential drops IR (ΣE = ΣIR). It follows from conservation of energy.\n"
  "Potentiometer: a uniform wire AB carries a steady current from a driver cell, so the p.d. per unit length is constant. A cell of emf E₁ is connected (with a galvanometer and jockey) so that its positive end meets A; the jockey is slid until the galvanometer shows no deflection at balancing length l₁. Then E₁ ∝ l₁. Repeating with cell E₂ gives l₂. Hence E₁/E₂ = l₁/l₂. At balance no current is drawn from the cell, so the true emf is measured."),
 ("12.4", "medium", "b", "A battery of emf 12 V and internal resistance 0.5 Ω is connected to a 5.5 Ω resistor. Find (i) the current, (ii) the terminal potential difference, (iii) the power wasted inside the battery, and (iv) the power delivered to the resistor.",
  "(i) I = E/(R + r) = 12/(5.5 + 0.5) = 2.0 A.\n"
  "(ii) V = IR = 2.0 × 5.5 = 11 V (or E − Ir = 12 − 1 = 11 V).\n"
  "(iii) P_lost = I²r = 4 × 0.5 = 2.0 W.\n"
  "(iv) P_out = I²R = 4 × 5.5 = 22 W (total 24 W = EI)."),
])

# ---------------------------------------------------------------- 13 Electromagnetism
U[13] = dict(MCQ=[
 ("13.1", "easy", "The SI unit of magnetic flux is:",
  ["Weber", "Tesla", "Henry", "Gauss"], "Magnetic flux Φ = B·A is measured in webers (T m²)."),
 ("13.1", "medium", "One tesla is equal to:",
  ["1 N A⁻¹ m⁻¹", "1 N A m", "1 Wb m", "1 N C⁻¹"], "From F = ILB, B = F/(IL), so 1 T = 1 N A⁻¹ m⁻¹ (= 1 Wb m⁻²)."),
 ("13.2", "medium", "The force on a current-carrying conductor in a magnetic field is maximum when the angle between the conductor and the field is:",
  ["90°", "0°", "45°", "180°"], "F = ILB sinθ is largest when sinθ = 1."),
 ("13.3", "medium", "The magnetic field inside a long solenoid is:",
  ["Uniform and along its axis", "Zero", "Circular around the axis", "Strongest at its ends"], "B = μ₀nI is uniform and directed along the axis inside a long solenoid."),
 ("13.4", "hard", "A charged particle enters a uniform magnetic field at right angles to it. Its path is:",
  ["A circle", "A straight line", "A parabola", "A helix"], "The magnetic force is always perpendicular to the velocity, giving circular motion."),
 ("13.5", "easy", "A galvanometer is converted into an ammeter by connecting:",
  ["A low resistance in parallel", "A high resistance in series", "A low resistance in series", "A high resistance in parallel"],
  "A small shunt in parallel carries most of the current."),
], SHORT=[
 ("13.3", "medium", "A solenoid 50 cm long has 2000 turns and carries a current of 3 A. Find the magnetic field inside it.",
  "n = N/L = 2000/0.5 = 4000 turns m⁻¹. B = μ₀nI = 4π × 10⁻⁷ × 4000 × 3 ≈ 1.5 × 10⁻² T."),
 ("13.4", "medium", "Why does a magnetic force do no work on a moving charge?",
  "The magnetic force F = q(v × B) is always perpendicular to the velocity of the charge. Work is F·d, and since the displacement is along v, the angle between force and displacement is 90° and W = 0. So the force changes only the direction of motion, not the speed or kinetic energy."),
 ("13.5", "medium", "A galvanometer of resistance 50 Ω gives full-scale deflection with 10 mA. How can it be converted into a voltmeter of range 0–10 V?",
  "A high resistance R must be connected in series. Total resistance needed = V/Ig = 10/0.01 = 1000 Ω, so R = 1000 − 50 = 950 Ω in series with the galvanometer."),
 ("13.5", "hard", "A rectangular coil of 100 turns, 5 cm × 4 cm, carries 2 A in a uniform field of 0.2 T with its plane parallel to the field. Find the torque on it.",
  "τ = BINA cosα, where α is the angle between the plane of the coil and B. A = 0.05 × 0.04 = 2 × 10⁻³ m², α = 0. τ = 0.2 × 2 × 100 × 2 × 10⁻³ × 1 = 0.08 N m (maximum torque)."),
], LONG=[
 ("13.2", "medium", "a", "Define magnetic flux and magnetic flux density. Show that the force on a straight conductor of length L carrying current I in a uniform magnetic field B is F = ILB sinθ. Use this to define the tesla.",
  "Magnetic flux Φ is the number of field lines through a surface: Φ = B·A = BA cosθ; unit weber. Flux density B is the flux per unit area normal to the field, B = Φ/A; unit tesla (Wb m⁻²).\n"
  "Consider a conductor of length L and cross-section A, with n free charges per unit volume each of charge q drifting at velocity v. Force on one charge = qvB sinθ. Number of charges = nAL. Total force F = nAL qvB sinθ.\n"
  "Since current I = nAqv, F = ILB sinθ, or in vector form F = I(L × B). Direction by Fleming's left-hand rule (or right-hand rule).\n"
  "F is maximum (ILB) when the conductor is at 90° to B and zero when parallel.\n"
  "Tesla: B = F/(IL) when θ = 90°. 1 T is the flux density in which a conductor 1 m long carrying 1 A at right angles to the field experiences a force of 1 N."),
 ("13.3", "medium", "a", "State Ampere's circuital law. Apply it to find the magnetic field inside a long current-carrying solenoid.",
  "Ampere's law: the sum of B·ΔL around any closed path equals μ₀ times the total current enclosed: ΣB·ΔL = μ₀I.\n"
  "Take a long solenoid with n turns per unit length carrying current I. Choose a rectangular path abcd with side ab = L inside, parallel to the axis, and cd outside.\n"
  "Along ab: B is uniform and parallel, contribution BL. Along bc and da: B is perpendicular to the path inside and zero outside, contribution 0. Along cd (outside, far away): B ≈ 0.\n"
  "So ΣB·ΔL = BL. Current enclosed = nLI.\n"
  "BL = μ₀nLI ⇒ B = μ₀nI. The field is uniform, along the axis, and independent of the solenoid's radius."),
 ("13.5", "hard", "a", "Derive an expression for the torque on a rectangular current-carrying coil placed in a uniform magnetic field. Explain how this torque is used in a moving coil galvanometer.",
  "Coil of N turns, sides L (perpendicular to B) and a (the other side), carrying current I in field B, with its plane at angle α to B.\n"
  "Forces on the two sides of length L: F = ILB each, equal and opposite, forming a couple. The forces on the other two sides cancel and lie along the same line.\n"
  "Perpendicular distance between the couple forces = a cosα. Torque for one turn = ILB × a cosα = IAB cosα (A = La). For N turns τ = BINA cosα; maximum when the plane is parallel to B.\n"
  "Galvanometer: the coil hangs between concave pole pieces with a soft-iron core, making the field radial so α = 0 always and τ = BINA. A suspension/spring gives a restoring couple cθ. At equilibrium BINA = cθ ⇒ I = (c/BNA)θ, so deflection θ ∝ I and the scale is linear. Sensitivity is raised by a large N, A, B and a small c."),
 ("13.2", "easy", "b", "A straight wire 20 cm long carries a current of 8 A in a uniform magnetic field of 0.5 T. Find the force on it when it makes an angle of 60° with the field. What is the maximum force it can experience?",
  "F = ILB sinθ = 8 × 0.20 × 0.5 × sin 60° = 0.8 × 0.866 ≈ 0.69 N.\n"
  "Maximum force when θ = 90°: F_max = ILB = 8 × 0.20 × 0.5 = 0.80 N."),
 ("13.1", "medium", "b", "A rectangular loop 10 cm × 20 cm is placed in a uniform magnetic field of 0.6 T. Find the magnetic flux through it when (i) its plane is perpendicular to the field, (ii) the normal to its plane makes 60° with the field, and (iii) its plane is parallel to the field.",
  "A = 0.10 × 0.20 = 0.02 m². Φ = BA cosθ, θ = angle between B and the normal.\n"
  "(i) θ = 0°: Φ = 0.6 × 0.02 = 1.2 × 10⁻² Wb.\n"
  "(ii) θ = 60°: Φ = 0.012 × 0.5 = 6.0 × 10⁻³ Wb.\n"
  "(iii) θ = 90°: Φ = 0."),
 ("13.4", "hard", "b", "An electron is accelerated from rest through a potential difference of 1000 V and then enters a uniform magnetic field of 2.0 mT at right angles. Find its speed and the radius of its circular path. (e = 1.6 × 10⁻¹⁹ C, mₑ = 9.11 × 10⁻³¹ kg)",
  "½mv² = eV ⇒ v = √(2eV/m) = √(2 × 1.6 × 10⁻¹⁹ × 1000 / 9.11 × 10⁻³¹) ≈ 1.87 × 10⁷ m s⁻¹.\n"
  "evB = mv²/r ⇒ r = mv/(eB) = (9.11 × 10⁻³¹ × 1.87 × 10⁷)/(1.6 × 10⁻¹⁹ × 2.0 × 10⁻³) ≈ 5.3 × 10⁻² m (5.3 cm)."),
])

# ---------------------------------------------------------------- 14 Electromagnetic Induction
U[14] = dict(MCQ=[
 ("14.1", "easy", "Lenz's law is a consequence of the law of conservation of:",
  ["Energy", "Charge", "Momentum", "Mass"], "The induced current opposes the change, so work must be done to produce it."),
 ("14.1", "medium", "The emf induced in a coil depends on:",
  ["The rate of change of magnetic flux linked with it", "The amount of flux linked with it",
   "The resistance of the coil", "The material of the magnet"], "Faraday's law: ε = −N ΔΦ/Δt."),
 ("14.3", "easy", "The SI unit of self-inductance is:",
  ["Henry", "Weber", "Tesla", "Ohm"], "L = ε/(ΔI/Δt) is measured in henry (V s A⁻¹)."),
 ("14.3", "hard", "The energy stored in an inductor of inductance L carrying current I is:",
  ["½LI²", "LI²", "½LI", "L²I/2"], "Energy stored in the magnetic field of an inductor is ½LI²."),
 ("14.4", "medium", "In an AC generator the emf is maximum when the plane of the coil is:",
  ["Parallel to the magnetic field", "Perpendicular to the magnetic field", "At 45° to the field", "At rest"],
  "The sides then cut the field lines fastest; the flux is zero but changing fastest."),
 ("14.5", "medium", "The core of a transformer is laminated to reduce:",
  ["Eddy current losses", "Hysteresis losses", "Copper losses", "Flux leakage"], "Thin insulated sheets break up the paths of eddy currents."),
], SHORT=[
 ("14.1", "medium", "The flux through each turn of a 200-turn coil changes from 0.5 Wb to 0.1 Wb in 0.2 s. Find the average induced emf.",
  "ε = N ΔΦ/Δt = 200 × (0.5 − 0.1)/0.2 = 200 × 2 = 400 V (in magnitude)."),
 ("14.2", "medium", "A rod 0.5 m long moves at 4 m s⁻¹ perpendicular to a magnetic field of 0.3 T. Find the motional emf. If the rod is part of a circuit of resistance 2 Ω, what current flows?",
  "ε = vBL = 4 × 0.3 × 0.5 = 0.6 V. I = ε/R = 0.6/2 = 0.3 A."),
 ("14.3", "medium", "Define mutual induction and the mutual inductance of a pair of coils.",
  "Mutual induction is the production of an emf in one coil due to a changing current in a nearby coil. The emf in the secondary is εs = −M ΔIp/Δt, where M is the mutual inductance. One henry of mutual inductance gives 1 V in the secondary when the current in the primary changes at 1 A s⁻¹."),
 ("14.3", "easy", "The current in a coil of self-inductance 0.4 H falls from 5 A to zero in 0.1 s. Find the self-induced emf.",
  "ε = L ΔI/Δt = 0.4 × (5 − 0)/0.1 = 20 V (in magnitude); it acts so as to oppose the fall in current."),
 ("14.4", "hard", "What is back emf in a DC motor? Why is a starting resistance used with large motors?",
  "When the armature of a motor turns in the magnetic field, an emf is induced in it which opposes the applied voltage (Lenz's law); this is the back emf, ε = NABω sinθ, and it grows with speed. The current is I = (V − ε)/R. At start ε = 0, so the current would be very large and could burn the coil; a starting resistance limits it until the motor speeds up and back emf builds."),
], LONG=[
 ("14.4", "medium", "a", "Describe the construction and working of an AC generator. Derive an expression for the emf induced in its coil.",
  "Construction: a rectangular coil (armature) of N turns and area A rotates with angular speed ω between the poles of a strong magnet giving field B. Its ends connect to two slip rings that press against carbon brushes leading to the external circuit.\n"
  "Working: as the coil rotates, the flux through it keeps changing, so an emf is induced (Faraday's law), and its direction reverses every half turn — giving alternating current.\n"
  "Derivation: let θ = ωt be the angle between the normal to the coil and B. Each side of length L moves with speed v = ω(a/2) and the component of velocity perpendicular to B is v sinθ. Emf in one side = BLv sinθ; two sides and N turns: ε = 2NBL(ωa/2) sinωt = NABω sinωt.\n"
  "Peak emf ε₀ = NABω (when the plane of the coil is parallel to B); ε = ε₀ sinωt is sinusoidal with frequency f = ω/2π."),
 ("14.5", "medium", "b", "An ideal step-down transformer works on 220 V mains and has 1100 turns on its primary. It must give 11 V. Find the number of turns on the secondary. If the secondary supplies 4 A, find the current in the primary.",
  "Vs/Vp = Ns/Np ⇒ Ns = Np × Vs/Vp = 1100 × 11/220 = 55 turns.\n"
  "Ideal transformer: VpIp = VsIs ⇒ Ip = VsIs/Vp = 11 × 4/220 = 0.20 A."),
])

# ---------------------------------------------------------------- 15 Alternating Current
U[15] = dict(MCQ=[
 ("15.1", "easy", "The peak value of the 220 V (rms) AC mains is about:",
  ["311 V", "156 V", "220 V", "440 V"], "V₀ = √2 × Vrms = 1.414 × 220 ≈ 311 V."),
 ("15.2", "medium", "In a purely inductive AC circuit the current:",
  ["Lags the voltage by 90°", "Leads the voltage by 90°", "Is in phase with the voltage", "Lags the voltage by 180°"],
  "The inductor's back emf delays the current by a quarter cycle."),
 ("15.2", "medium", "The reactance of a capacitor:",
  ["Decreases as frequency increases", "Increases as frequency increases", "Does not depend on frequency", "Is zero for DC"],
  "X_C = 1/(2πfC), so it falls as f rises (and is infinite for DC)."),
 ("15.3", "medium", "The impedance of a series RL circuit is:",
  ["√(R² + X_L²)", "R + X_L", "R − X_L", "R × X_L"], "R and X_L are 90° out of phase, so they add as vectors."),
 ("15.4", "hard", "The average power consumed in a pure capacitor connected to an AC supply is:",
  ["Zero", "VrmsIrms", "½V₀I₀", "V₀I₀"], "With a 90° phase difference, cosφ = 0, so P = VI cosφ = 0."),
 ("15.5", "medium", "At resonance in a series RLC circuit:",
  ["X_L = X_C and the impedance is minimum", "X_L = X_C and the impedance is maximum", "R = 0", "The current is minimum"],
  "The reactances cancel, so Z = R (minimum) and the current is maximum."),
], SHORT=[
 ("15.1", "easy", "Define the rms value of an alternating current. How is it related to the peak value?",
  "The rms (root-mean-square) value of an alternating current is that steady (DC) current which produces the same heating effect in a resistor as the AC. It is the square root of the mean of the squares of the instantaneous values. For a sinusoidal current Irms = I₀/√2 ≈ 0.707 I₀."),
 ("15.2", "medium", "Find the reactance of a 10 μF capacitor at 50 Hz.",
  "X_C = 1/(2πfC) = 1/(2π × 50 × 10 × 10⁻⁶) ≈ 318 Ω."),
 ("15.4", "medium", "An AC circuit draws 5 A from a 220 V supply at a power factor of 0.8. Find the power consumed.",
  "P = VrmsIrms cosφ = 220 × 5 × 0.8 = 880 W."),
 ("15.5", "hard", "What is a choke? Why is it preferred over a resistor for controlling AC?",
  "A choke is a coil with large inductance and very small resistance, used to limit alternating current. It opposes the current through its reactance X_L = ωL, but the current lags the voltage by nearly 90°, so the average power used (VI cosφ) is almost zero. A resistor would reduce the current equally well but waste energy as heat (I²R)."),
], LONG=[
 ("15.2", "medium", "a", "Explain the behaviour of a pure capacitor connected to an AC source. Show that the current leads the voltage by 90° and derive the expression for capacitive reactance.",
  "Applied voltage V = V₀ sinωt. Charge on the capacitor q = CV = CV₀ sinωt.\n"
  "Current I = Δq/Δt = ωCV₀ cosωt = I₀ sin(ωt + 90°), where I₀ = ωCV₀.\n"
  "Thus the current reaches its peak a quarter cycle before the voltage: it leads the voltage by 90° (π/2). Phasor: I drawn 90° ahead of V.\n"
  "Reactance X_C = V₀/I₀ = 1/(ωC) = 1/(2πfC), unit ohm.\n"
  "X_C is large at low frequency (infinite for DC — a capacitor blocks DC) and small at high frequency. Since φ = 90°, average power P = VI cosφ = 0; energy is stored and returned each cycle."),
 ("15.3", "medium", "a", "A resistor R and an inductor L are connected in series to an AC source. Draw the phasor diagram and derive expressions for the impedance of the circuit and the phase angle between the current and the applied voltage.",
  "The same current I flows through both. V_R = IR is in phase with I; V_L = IX_L leads I by 90°, where X_L = ωL.\n"
  "Phasor diagram: take I along the x-axis; V_R along I, V_L upward at 90°. The applied voltage V is the vector sum (diagonal).\n"
  "V = √(V_R² + V_L²) = I√(R² + X_L²).\n"
  "Impedance Z = V/I = √(R² + ω²L²) (ohm).\n"
  "Phase angle: tanφ = V_L/V_R = ωL/R, so φ = tan⁻¹(ωL/R); the voltage leads the current by φ (current lags).\n"
  "Power factor cosφ = R/Z; average power P = VI cosφ = I²R."),
 ("15.5", "hard", "a", "What is resonance in a series RLC circuit? Derive the expression for the resonance frequency and state the properties of a series resonance circuit.",
  "In a series RLC circuit Z = √(R² + (X_L − X_C)²). X_L = ωL rises and X_C = 1/ωC falls with frequency. At one frequency they are equal; this is resonance.\n"
  "X_L = X_C ⇒ 2πf₀L = 1/(2πf₀C) ⇒ f₀ = 1/(2π√(LC)).\n"
  "Properties: (1) impedance is minimum and equal to R; (2) current is maximum, I₀ = V/R; (3) current is in phase with the applied voltage, power factor = 1; (4) V_L and V_C are equal and opposite and each can be much larger than the applied voltage; (5) below f₀ the circuit is capacitive, above f₀ inductive.\n"
  "Use: tuning circuits of radio receivers select the station whose frequency equals f₀."),
 ("15.2", "easy", "b", "An inductor of 0.2 H with negligible resistance is connected to a 220 V, 50 Hz supply. Find its reactance and the rms current through it. What is the average power consumed?",
  "X_L = 2πfL = 2π × 50 × 0.2 ≈ 62.8 Ω.\n"
  "I = V/X_L = 220/62.8 ≈ 3.5 A.\n"
  "Current lags voltage by 90°, so P = VI cos 90° = 0."),
 ("15.3", "hard", "b", "A 40 Ω resistor and a 50 μF capacitor are connected in series to a 220 V, 50 Hz supply. Find (i) the capacitive reactance, (ii) the impedance, (iii) the current, and (iv) the phase angle between current and voltage.",
  "(i) X_C = 1/(2πfC) = 1/(2π × 50 × 50 × 10⁻⁶) ≈ 63.7 Ω.\n"
  "(ii) Z = √(R² + X_C²) = √(40² + 63.7²) ≈ 75.2 Ω.\n"
  "(iii) I = V/Z = 220/75.2 ≈ 2.93 A.\n"
  "(iv) tanφ = X_C/R = 63.7/40 = 1.59 ⇒ φ ≈ 57.9°; the current leads the voltage."),
 ("15.5", "medium", "b", "A series circuit has R = 10 Ω, L = 0.1 H and C = 10 μF, connected to a 20 V (rms) variable-frequency source. Find the resonance frequency, the current at resonance, and the p.d. across the inductor at resonance.",
  "f₀ = 1/(2π√(LC)) = 1/(2π√(0.1 × 10 × 10⁻⁶)) = 1/(2π × 10⁻³) ≈ 159 Hz.\n"
  "At resonance Z = R, so I = V/R = 20/10 = 2.0 A.\n"
  "X_L = 2πf₀L = 1/√(LC) × L = 1000 × 0.1 = 100 Ω; V_L = IX_L = 2 × 100 = 200 V (ten times the supply voltage; V_C is also 200 V and opposite)."),
])

# ---------------------------------------------------------------- 16 Physics of Solids
U[16] = dict(MCQ=[
 ("16.1", "easy", "Which of the following is an amorphous solid?",
  ["Glass", "Copper", "Sodium chloride", "Diamond"], "Glass has no regular long-range arrangement of atoms."),
 ("16.1", "medium", "Polymers such as rubber and plastics are made of:",
  ["Long chain molecules", "Single free atoms", "Regular cubic crystals", "Ions only"], "Polymers are long chains of repeated units (monomers)."),
 ("16.2", "easy", "The SI unit of stress is the same as that of:",
  ["Pressure", "Force", "Strain", "Energy"], "Stress = force/area, measured in N m⁻² (Pa), like pressure."),
 ("16.2", "medium", "Strain has:",
  ["No unit", "The unit N m⁻²", "The unit m", "The unit N"], "Strain is a ratio of two like quantities (e.g. ΔL/L)."),
 ("16.3", "medium", "The maximum stress a material can bear before it breaks is called its:",
  ["Ultimate tensile strength", "Elastic limit", "Yield point", "Young's modulus"], "UTS is the highest point on the stress-strain curve."),
 ("16.3", "hard", "The strain energy stored in a stretched wire is equal to:",
  ["½ × force × extension", "Force × extension", "Force/extension", "½ × stress/strain"], "It is the area under the force-extension graph, ½Fe, within the elastic limit."),
 ("16.4", "medium", "In an insulator, the energy gap between the valence and conduction bands is:",
  ["Very large", "Very small", "Zero", "Negative"], "A wide forbidden gap (several eV) stops electrons reaching the conduction band."),
 ("16.5", "hard", "A material whose resistance becomes zero below a critical temperature is called a:",
  ["Superconductor", "Semiconductor", "Ferromagnet", "Dielectric"], "Below its critical temperature Tc a superconductor has zero resistance."),
], SHORT=[
 ("16.2", "medium", "A wire 2.0 m long and 1.0 mm² in cross-section stretches by 0.5 mm under a load of 100 N. Find the Young's modulus of its material.",
  "Stress = F/A = 100/(1.0 × 10⁻⁶) = 1.0 × 10⁸ N m⁻². Strain = ΔL/L = 0.5 × 10⁻³/2.0 = 2.5 × 10⁻⁴. Y = stress/strain = 1.0 × 10⁸/2.5 × 10⁻⁴ = 4.0 × 10¹¹ N m⁻²."),
 ("16.3", "easy", "Distinguish between ductile and brittle materials, with one example of each.",
  "A ductile material undergoes large plastic deformation before breaking and can be drawn into wires, e.g. copper. A brittle material breaks soon after its elastic limit with little or no plastic deformation, e.g. glass or cast iron."),
 ("16.4", "medium", "On the basis of energy band theory, explain why a metal is a good conductor of electricity.",
  "In a metal the valence band and conduction band overlap (or the conduction band is partly filled), so there is no forbidden gap. Many electrons are therefore free in the conduction band even at room temperature, and a small applied field makes them drift and carry current."),
 ("16.5", "hard", "Distinguish between soft and hard ferromagnetic materials on the basis of the hysteresis loop. Give one use of each.",
  "A soft magnetic material (e.g. soft iron) has a narrow hysteresis loop: low retentivity and coercivity, so little energy is lost per cycle; it is used for transformer cores and electromagnets. A hard material (e.g. steel) has a broad loop with high retentivity and coercivity; it keeps its magnetism and is used for permanent magnets."),
], LONG=[
 ("16.3", "medium", "a", "Draw a typical stress-strain curve for a ductile metal such as copper. Explain the terms proportional limit, elastic limit, yield point, plastic deformation and ultimate tensile strength.",
  "Curve: a straight line from the origin, then a slight bend, a flat or wavy region, a rising part to a maximum and then a fall until fracture.\n"
  "Proportional limit: the end of the straight line; up to here stress ∝ strain (Hooke's law) and Young's modulus = slope.\n"
  "Elastic limit: the greatest stress from which the wire fully returns to its original length when the load is removed.\n"
  "Yield point: beyond the elastic limit, the point where the material begins to stretch a lot with little or no extra stress.\n"
  "Plastic deformation: beyond the yield point the wire is permanently stretched and does not return to its original length.\n"
  "Ultimate tensile strength: the maximum stress on the curve; beyond it the wire thins (necks) and breaks at the breaking point. Ductile materials show a long plastic region; brittle materials break near the elastic limit."),
 ("16.3", "hard", "b", "A steel wire 2.0 m long and 1.0 mm in diameter supports a load of 50 N. Find (i) the stress, (ii) the extension, and (iii) the strain energy stored. (Young's modulus of steel = 2.0 × 10¹¹ N m⁻²)",
  "A = π(0.5 × 10⁻³)² = 7.85 × 10⁻⁷ m².\n"
  "(i) Stress = F/A = 50/7.85 × 10⁻⁷ ≈ 6.37 × 10⁷ N m⁻².\n"
  "(ii) ΔL = FL/(AY) = (50 × 2.0)/(7.85 × 10⁻⁷ × 2.0 × 10¹¹) ≈ 6.4 × 10⁻⁴ m (0.64 mm).\n"
  "(iii) U = ½FΔL = ½ × 50 × 6.37 × 10⁻⁴ ≈ 1.6 × 10⁻² J."),
])

# ---------------------------------------------------------------- 17 Electronics
U[17] = dict(MCQ=[
 ("17.1", "easy", "An n-type semiconductor is made by doping pure silicon with:",
  ["A pentavalent impurity", "A trivalent impurity", "A divalent impurity", "A noble gas"], "Pentavalent atoms (e.g. phosphorus) donate free electrons."),
 ("17.1", "medium", "In a forward-biased p-n junction the depletion region:",
  ["Becomes narrower", "Becomes wider", "Stays the same", "Disappears permanently"], "Forward bias pushes carriers towards the junction, narrowing the barrier."),
 ("17.2", "medium", "In a full-wave bridge rectifier the number of diodes used is:",
  ["Four", "One", "Two", "Three"], "A bridge rectifier uses four diodes, two conducting in each half cycle."),
 ("17.3", "easy", "A light emitting diode (LED) works in:",
  ["Forward bias", "Reverse bias", "Zero bias only", "Breakdown region only"], "Electrons and holes recombine at the junction in forward bias and emit light."),
 ("17.4", "hard", "For a transistor, the current gain β is related to α by:",
  ["β = α/(1 − α)", "β = (1 − α)/α", "β = α(1 − α)", "β = 1/α"], "Since IE = IC + IB, β = IC/IB = α/(1 − α)."),
 ("17.5", "medium", "The output of a NOR gate is 1 only when:",
  ["All inputs are 0", "All inputs are 1", "Any one input is 1", "The inputs are different"], "NOR is an inverted OR: output is high only when no input is high."),
], SHORT=[
 ("17.1", "easy", "What is meant by the depletion region of a p-n junction? How is the potential barrier formed?",
  "When a p-n junction forms, free electrons from the n-side diffuse into the p-side and holes diffuse the other way, recombining near the junction. This leaves a thin region with no free charge carriers, containing only fixed positive ions on the n-side and fixed negative ions on the p-side — the depletion region. The electric field of these ions sets up a potential barrier (about 0.7 V for silicon) that stops further diffusion."),
 ("17.4", "medium", "In a transistor the collector current is 4.9 mA and the base current is 0.1 mA. Find β, the emitter current and α.",
  "β = IC/IB = 4.9/0.1 = 49. IE = IC + IB = 4.9 + 0.1 = 5.0 mA. α = IC/IE = 4.9/5.0 = 0.98."),
 ("17.5", "medium", "An inverting op-amp amplifier has an input resistance of 10 kΩ and a feedback resistance of 100 kΩ. Find its gain and the output for an input of 0.2 V.",
  "Gain G = −Rf/Ri = −100/10 = −10. Output Vo = G × Vi = −10 × 0.2 = −2.0 V; the minus sign shows the output is inverted (180° out of phase)."),
 ("17.5", "hard", "Write the truth table of a NAND gate and explain why it is called a universal gate.",
  "NAND output = NOT(A·B). Truth table (A, B → Y): 0,0 → 1; 0,1 → 1; 1,0 → 1; 1,1 → 0. It is called universal because NOT, AND and OR gates (and hence any logic circuit) can be built using NAND gates alone; e.g. joining both inputs gives a NOT gate."),
], LONG=[
 ("17.2", "medium", "a", "What is rectification? With a circuit diagram, explain how a full-wave bridge rectifier converts AC into DC. Sketch the input and output waveforms.",
  "Rectification is the conversion of alternating current into direct (one-directional) current, using diodes that conduct in one direction only.\n"
  "Circuit: four diodes D₁–D₄ in a bridge; the AC input goes across one diagonal and the load resistor R across the other.\n"
  "Positive half cycle: D₁ and D₃ are forward biased and conduct; current flows through R from top to bottom; D₂ and D₄ are reverse biased.\n"
  "Negative half cycle: D₂ and D₄ conduct and D₁, D₃ are off; current again flows through R in the same direction.\n"
  "Waveforms: the input is a sine wave; the output is a series of positive half-sine pulses for both halves (pulsating DC) with twice the input frequency. A capacitor across R smooths the output. Advantage: full use of both half cycles and no centre-tapped transformer needed."),
 ("17.4", "hard", "b", "A transistor with β = 120 is used in a common-emitter amplifier with VCC = 9 V and a collector resistor RC = 2 kΩ. The base current is 25 μA. Find (i) the collector current, (ii) the emitter current, (iii) the collector-emitter voltage VCE, and (iv) α.",
  "(i) IC = βIB = 120 × 25 μA = 3.0 mA.\n"
  "(ii) IE = IC + IB = 3.0 + 0.025 = 3.025 mA.\n"
  "(iii) VCE = VCC − ICRC = 9 − (3.0 × 10⁻³ × 2000) = 9 − 6 = 3.0 V.\n"
  "(iv) α = β/(β + 1) = 120/121 ≈ 0.992."),
])

# ---------------------------------------------------------------- 18 Dawn of Modern Physics
U[18] = dict(MCQ=[
 ("18.1", "medium", "According to special relativity, the speed of light in vacuum is:",
  ["The same for all inertial observers", "Greater for an observer moving towards the source",
   "Smaller for an observer moving away from the source", "Different in different inertial frames"], "This is the second postulate of special relativity."),
 ("18.1", "hard", "A clock moving at 0.8c relative to an observer appears to the observer to run:",
  ["Slower by a factor of 1.67", "Faster by a factor of 1.67", "At the same rate", "Slower by a factor of 2.5"],
  "γ = 1/√(1 − 0.64) = 1.67, so moving clocks run slow (time dilation)."),
 ("18.2", "medium", "According to Wien's displacement law, as the temperature of a black body increases, the wavelength of maximum emission:",
  ["Decreases", "Increases", "Remains constant", "Becomes infinite"], "λ_max T = constant, so λ_max shifts to shorter wavelengths."),
 ("18.3", "easy", "In the photoelectric effect, the maximum kinetic energy of photoelectrons depends on the:",
  ["Frequency of the incident light", "Intensity of the incident light", "Time of exposure", "Area of the metal plate"],
  "K.E.max = hf − φ, independent of intensity."),
 ("18.3", "medium", "The minimum frequency of light needed to eject electrons from a metal surface is called the:",
  ["Threshold frequency", "Work function", "Stopping frequency", "Cut-off potential"], "Below the threshold frequency f₀ no photoelectrons are emitted."),
 ("18.4", "medium", "Pair production can take place only if the photon energy is at least:",
  ["1.02 MeV", "0.51 MeV", "13.6 eV", "931 MeV"], "It must supply the rest energy of an electron and a positron, 2 × 0.51 MeV."),
], SHORT=[
 ("18.1", "medium", "A rod measured as 100 m long at rest moves along its length at 0.8c. What length does a stationary observer measure?",
  "L = L₀√(1 − v²/c²) = 100 × √(1 − 0.64) = 100 × 0.6 = 60 m (length contraction)."),
 ("18.3", "easy", "Define work function and stopping potential.",
  "Work function φ is the minimum energy needed to remove an electron from the surface of a metal; φ = hf₀. Stopping potential V₀ is the reverse (retarding) potential that just stops the most energetic photoelectrons, so that the current falls to zero; eV₀ = K.E.max."),
 ("18.4", "medium", "What is annihilation of matter? Write the equation for it.",
  "Annihilation is the process in which a particle and its antiparticle (e.g. an electron and a positron) meet and are destroyed, their mass changing completely into energy in the form of gamma-ray photons. e⁻ + e⁺ → 2γ. At least two photons are produced so that momentum is conserved; each carries at least 0.51 MeV."),
 ("18.5", "medium", "Find the de Broglie wavelength of an electron accelerated through a potential difference of 100 V.",
  "Momentum p = √(2meV) = √(2 × 9.11 × 10⁻³¹ × 1.6 × 10⁻¹⁹ × 100) ≈ 5.40 × 10⁻²⁴ kg m s⁻¹. λ = h/p = 6.63 × 10⁻³⁴/5.40 × 10⁻²⁴ ≈ 1.23 × 10⁻¹⁰ m (0.123 nm), comparable to atomic spacing, so electrons are diffracted by crystals."),
], LONG=[
 ("18.3", "easy", "a", "What is the photoelectric effect? Describe an experiment to demonstrate it and state its main experimental results. Why could the wave theory of light not explain these results?",
  "Photoelectric effect: the emission of electrons from a metal surface when light of suitable frequency falls on it.\n"
  "Experiment: an evacuated glass tube contains a metal plate (cathode) and a collector (anode) connected to a battery, galvanometer and voltmeter. When light falls on the cathode, the galvanometer shows a current. Reversing the potential and increasing it until the current stops gives the stopping potential V₀.\n"
  "Results: (1) no emission below a threshold frequency f₀, however intense the light; (2) photocurrent ∝ intensity; (3) K.E.max (= eV₀) increases with frequency, not intensity; (4) emission is instantaneous.\n"
  "Wave theory failure: waves carry energy proportional to intensity, so bright light of any frequency should eject electrons, K.E. should rise with intensity, and dim light should need time to build up energy. None of these happen. Einstein's photon theory (E = hf) explains the results."),
 ("18.3", "medium", "a", "Using the photon concept, derive Einstein's photoelectric equation. Explain how it accounts for the threshold frequency and the stopping potential, and how Planck's constant can be found from a graph.",
  "Light consists of photons, each of energy E = hf. One photon gives all its energy to one electron.\n"
  "Part of the energy (work function φ) is used to free the electron; the rest is its maximum kinetic energy: hf = φ + ½mv²max — Einstein's equation.\n"
  "Threshold: emission needs hf ≥ φ, so f₀ = φ/h; below f₀ no electron escapes, whatever the intensity (more intense light gives more photons, not bigger ones).\n"
  "Stopping potential: eV₀ = ½mv²max = hf − φ ⇒ V₀ = (h/e)f − φ/e.\n"
  "Graph of V₀ against f is a straight line: slope = h/e (so h = e × slope), intercept on the f-axis = f₀ and intercept on the V-axis = −φ/e."),
 ("18.4", "hard", "a", "What is the Compton effect? Using the conservation of energy and momentum, state the result for the Compton shift and explain how the effect supports the particle nature of light.",
  "Compton effect: when X-rays of wavelength λ are scattered by free (loosely bound) electrons, the scattered X-rays have a longer wavelength λ′ and the electron recoils.\n"
  "Treating the X-ray as a photon of energy hf = hc/λ and momentum h/λ colliding elastically with an electron at rest, conservation of energy (hc/λ = hc/λ′ + K.E. of electron) and of momentum along and perpendicular to the incident direction give:\n"
  "Δλ = λ′ − λ = (h/m₀c)(1 − cosθ), θ = scattering angle.\n"
  "h/m₀c = 2.43 × 10⁻¹² m is the Compton wavelength. Δλ is zero at θ = 0, maximum (2h/m₀c) at θ = 180°, and independent of the incident wavelength and the target material.\n"
  "Since the result follows only by treating light as particles with energy and momentum in a billiard-ball-type collision, the Compton effect confirms the particle (photon) nature of light."),
 ("18.3", "medium", "b", "Light of wavelength 400 nm falls on a sodium surface whose work function is 2.3 eV. Find (i) the energy of each photon in eV, (ii) the maximum kinetic energy of the photoelectrons, (iii) the stopping potential, and (iv) the threshold frequency.",
  "(i) E = hc/λ = (6.63 × 10⁻³⁴ × 3.0 × 10⁸)/(400 × 10⁻⁹) = 4.97 × 10⁻¹⁹ J = 3.11 eV.\n"
  "(ii) K.E.max = E − φ = 3.11 − 2.30 = 0.81 eV (1.29 × 10⁻¹⁹ J).\n"
  "(iii) V₀ = K.E.max/e = 0.81 V.\n"
  "(iv) f₀ = φ/h = (2.3 × 1.6 × 10⁻¹⁹)/(6.63 × 10⁻³⁴) ≈ 5.55 × 10¹⁴ Hz."),
 ("18.3", "hard", "b", "The threshold wavelength for a metal is 500 nm. Ultraviolet light of wavelength 300 nm falls on it. Find (i) the work function in eV, (ii) the maximum kinetic energy of the emitted electrons, and (iii) their maximum speed.",
  "(i) φ = hc/λ₀ = (6.63 × 10⁻³⁴ × 3.0 × 10⁸)/(500 × 10⁻⁹) = 3.98 × 10⁻¹⁹ J = 2.49 eV.\n"
  "(ii) Photon energy = hc/λ = 6.63 × 10⁻¹⁹ J. K.E.max = 6.63 × 10⁻¹⁹ − 3.98 × 10⁻¹⁹ = 2.65 × 10⁻¹⁹ J ≈ 1.66 eV.\n"
  "(iii) v = √(2K/m) = √(2 × 2.65 × 10⁻¹⁹/9.11 × 10⁻³¹) ≈ 7.6 × 10⁵ m s⁻¹."),
 ("18.4", "medium", "b", "X-rays of wavelength 0.0200 nm are scattered by free electrons through an angle of 60°. Find the Compton shift and the wavelength of the scattered X-rays. What is the largest possible shift?",
  "h/m₀c = 6.63 × 10⁻³⁴/(9.11 × 10⁻³¹ × 3.0 × 10⁸) = 2.43 × 10⁻¹² m.\n"
  "Δλ = (h/m₀c)(1 − cos60°) = 2.43 × 10⁻¹² × 0.5 ≈ 1.21 × 10⁻¹² m.\n"
  "λ′ = 0.0200 × 10⁻⁹ + 0.00121 × 10⁻⁹ ≈ 2.12 × 10⁻¹¹ m (0.0212 nm).\n"
  "Largest shift at θ = 180°: Δλ = 2h/m₀c ≈ 4.85 × 10⁻¹² m."),
])

# ---------------------------------------------------------------- 19 Atomic Spectra
U[19] = dict(MCQ=[
 ("19.1", "easy", "The spectral lines of hydrogen that lie in the visible region belong to the:",
  ["Balmer series", "Lyman series", "Paschen series", "Pfund series"], "Balmer lines end on n = 2 and fall in the visible region."),
 ("19.1", "medium", "The Lyman series of hydrogen lies in the:",
  ["Ultraviolet region", "Visible region", "Infrared region", "Microwave region"], "Transitions to n = 1 give high-energy UV photons."),
 ("19.2", "medium", "According to Bohr's model, the radius of the nth orbit of hydrogen is proportional to:",
  ["n²", "n", "1/n", "1/n²"], "rₙ = n²r₁, with r₁ = 0.053 nm."),
 ("19.2", "hard", "The energy needed to ionise a hydrogen atom from its first excited state (n = 2) is:",
  ["3.4 eV", "13.6 eV", "10.2 eV", "1.51 eV"], "E₂ = −13.6/4 = −3.4 eV, so 3.4 eV is needed to reach E = 0."),
 ("19.3", "medium", "The characteristic X-ray spectrum is produced by:",
  ["Transitions of electrons between inner shells of target atoms", "Slowing down of fast electrons only",
   "Transitions between outer shells only", "Nuclear decay of the target"], "A vacancy in an inner shell is filled, emitting a definite X-ray photon."),
 ("19.4", "easy", "The word LASER stands for light amplification by:",
  ["Stimulated emission of radiation", "Spontaneous emission of radiation", "Stimulated absorption of radiation", "Scattering of emitted rays"],
  "Lasers work by stimulated emission."),
], SHORT=[
 ("19.2", "medium", "Find the radius of the third Bohr orbit and the energy of the electron in it for a hydrogen atom. (r₁ = 0.053 nm, E₁ = −13.6 eV)",
  "r₃ = n²r₁ = 9 × 0.053 = 0.477 nm. E₃ = E₁/n² = −13.6/9 ≈ −1.51 eV."),
 ("19.1", "medium", "Find the shortest wavelength in the Lyman series of hydrogen. (R_H = 1.097 × 10⁷ m⁻¹)",
  "Shortest wavelength (series limit) is for n = ∞ → 1: 1/λ = R_H(1/1² − 0) = 1.097 × 10⁷ m⁻¹, so λ = 1/1.097 × 10⁷ ≈ 9.12 × 10⁻⁸ m (91.2 nm, ultraviolet)."),
 ("19.3", "hard", "X-rays are produced in a tube operated at 30 kV. Find the shortest wavelength of the X-rays.",
  "The most energetic photon gets all the electron's energy: eV = hc/λ_min. λ_min = hc/(eV) = (6.63 × 10⁻³⁴ × 3.0 × 10⁸)/(1.6 × 10⁻¹⁹ × 30 × 10³) ≈ 4.1 × 10⁻¹¹ m (0.041 nm)."),
 ("19.4", "easy", "What is population inversion? Why is it necessary for laser action?",
  "Population inversion is the condition in which more atoms are in a higher (metastable) energy state than in the lower state. Normally most atoms are in the ground state, so photons are absorbed more than they stimulate emission. With population inversion, stimulated emission exceeds absorption, so light is amplified into an intense coherent beam."),
], LONG=[
 ("19.2", "medium", "a", "State Bohr's postulates for the hydrogen atom. Using them, derive an expression for the radius of the nth orbit.",
  "Postulates: (1) the electron revolves round the nucleus in certain fixed circular orbits without radiating energy; (2) in an allowed orbit the angular momentum is quantised: mvr = nh/2π; (3) when the electron jumps from a higher orbit Eₙ to a lower orbit Eₚ it emits one photon with hf = Eₙ − Eₚ.\n"
  "Derivation: the Coulomb force provides the centripetal force: mv²/r = e²/(4πε₀r²) ⇒ mv² = e²/(4πε₀r) … (i).\n"
  "From (2): v = nh/(2πmr). Substituting in (i): m n²h²/(4π²m²r²) = e²/(4πε₀r).\n"
  "rₙ = n²h²ε₀/(πme²).\n"
  "For n = 1, r₁ = 0.053 nm (Bohr radius), and rₙ = n²r₁, so orbits are 0.053, 0.212, 0.477 nm, …"),
 ("19.1", "medium", "b", "Calculate the wavelength of the photon emitted when the electron in a hydrogen atom falls from n = 3 to n = 2. Name the series and the region of the spectrum, and find the photon energy in eV. (R_H = 1.097 × 10⁷ m⁻¹)",
  "1/λ = R_H(1/2² − 1/3²) = 1.097 × 10⁷ × (5/36) = 1.524 × 10⁶ m⁻¹.\n"
  "λ ≈ 6.56 × 10⁻⁷ m = 656 nm — the first (Hα, red) line of the Balmer series, visible region.\n"
  "E = hc/λ = (6.63 × 10⁻³⁴ × 3.0 × 10⁸)/(6.56 × 10⁻⁷) ≈ 3.03 × 10⁻¹⁹ J ≈ 1.89 eV."),
])

# ---------------------------------------------------------------- 20 Nuclear Physics
U[20] = dict(MCQ=[
 ("20.1", "easy", "Isotopes of an element have the same number of:",
  ["Protons", "Neutrons", "Nucleons", "Mass number"], "Isotopes differ only in neutron number."),
 ("20.1", "medium", "The energy equivalent of 1 atomic mass unit (1 u) is about:",
  ["931 MeV", "0.51 MeV", "13.6 eV", "1.02 MeV"], "E = mc² for 1.66 × 10⁻²⁷ kg gives about 931.5 MeV."),
 ("20.2", "medium", "When a nucleus emits a beta particle, its atomic number:",
  ["Increases by 1", "Decreases by 1", "Decreases by 2", "Stays the same"], "A neutron changes into a proton, so Z rises by 1 while A is unchanged."),
 ("20.2", "hard", "A radioactive sample has a half-life of 2 hours. The fraction of it left after 6 hours is:",
  ["1/8", "1/3", "1/6", "1/4"], "6 h is three half-lives: (½)³ = 1/8."),
 ("20.3", "medium", "Energy is released in the fission of uranium-235 because the products have:",
  ["Greater binding energy per nucleon", "Smaller binding energy per nucleon", "More total mass", "More protons"],
  "Middle-mass nuclei are more tightly bound, so mass is lost as energy."),
 ("20.4", "easy", "Which radiation has the greatest penetrating power?",
  ["Gamma rays", "Alpha particles", "Beta particles", "Protons"], "Gamma rays are uncharged, high-energy photons and ionise least."),
], SHORT=[
 ("20.1", "medium", "Define mass defect and binding energy of a nucleus. How are they related?",
  "Mass defect Δm is the difference between the total mass of the separate nucleons (protons and neutrons) and the actual mass of the nucleus. Binding energy is the energy needed to split a nucleus into its separate nucleons (or released when they combine). They are related by Einstein's equation: B.E. = Δm c² (or Δm in u × 931.5 MeV)."),
 ("20.2", "medium", "The half-life of a radioactive isotope is 10 minutes. Find its decay constant.",
  "λ = 0.693/T½ = 0.693/(10 × 60 s) = 1.16 × 10⁻³ s⁻¹."),
 ("20.3", "medium", "What is a chain reaction? State the condition needed to sustain it.",
  "In the fission of U-235, each nucleus that absorbs a slow neutron splits and releases two or three new neutrons, which can cause further fissions; this self-sustaining series of fissions is a chain reaction. It continues only if at least one neutron from each fission causes another fission, which needs the mass of fissile material to be at least the critical mass (and the neutrons to be slowed down by a moderator in a reactor)."),
 ("20.3", "hard", "Why is a very high temperature needed for nuclear fusion?",
  "In fusion, light nuclei such as hydrogen isotopes join to form a heavier nucleus. Both nuclei are positively charged and repel strongly; to overcome this Coulomb barrier and come within the short range of the nuclear force, they must have very large kinetic energies. Such energies are reached only at temperatures of the order of 10⁷ K, as in the Sun; hence fusion is called a thermonuclear reaction."),
 ("20.4", "easy", "Write any two biological effects of nuclear radiation and two safety measures.",
  "Effects: radiation ionises cells and can damage or kill them, causing burns, hair loss, radiation sickness and cancer (somatic effects); it can damage DNA in reproductive cells, causing genetic defects in offspring. Safety: keep a safe distance and limit exposure time; use lead or concrete shielding and handle sources with tongs; wear a film badge to monitor dose."),
], LONG=[
 ("20.2", "medium", "a", "State the law of radioactive decay. Define decay constant and half-life, and derive the relation T½ = 0.693/λ.",
  "Law: the rate of decay of a radioactive sample is directly proportional to the number of undecayed nuclei present: ΔN/Δt = −λN.\n"
  "Decay constant λ: the fraction of nuclei decaying per unit time (λ = −(ΔN/Δt)/N), unit s⁻¹.\n"
  "Solving the decay law gives N = N₀e^(−λt), where N₀ is the number at t = 0.\n"
  "Half-life T½: the time in which half of the nuclei present decay.\n"
  "Put N = N₀/2 at t = T½: N₀/2 = N₀e^(−λT½) ⇒ e^(λT½) = 2 ⇒ λT½ = ln 2 = 0.693.\n"
  "So T½ = 0.693/λ. After n half-lives N = N₀(½)ⁿ; half-life is constant for a given isotope and is unaffected by temperature or pressure."),
 ("20.1", "hard", "b", "Calculate the mass defect, the binding energy and the binding energy per nucleon of a helium-4 nucleus. (mass of proton = 1.007276 u, mass of neutron = 1.008665 u, mass of ⁴₂He nucleus = 4.001506 u, 1 u = 931.5 MeV)",
  "Mass of 2 protons + 2 neutrons = 2(1.007276) + 2(1.008665) = 4.031882 u.\n"
  "Δm = 4.031882 − 4.001506 = 0.030376 u.\n"
  "B.E. = 0.030376 × 931.5 ≈ 28.3 MeV.\n"
  "B.E. per nucleon = 28.3/4 ≈ 7.07 MeV."),
])
