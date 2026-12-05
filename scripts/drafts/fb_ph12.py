"""Federal Board Physics 12 (HSSC-II, NCP 2022-23), FBISE Assessment Framework content areas.
Units: 1 Gravitational field and potential (B), 2 Kinetic model of gases (C), 3 Oscillations: SHM, damping, resonance (D),
4 Diffraction and interference (D), 5 Electrostatics and capacitors (E), 6 Alternating current, rectification, inductance (E),
7 Quantum physics (F), 8 Nuclear physics (F), 9 Cosmology (F), 10 Earth's climate (F), 11 Medical imaging (F).
MCQ: (slo, diff, q, [correct, w, w, w], why); SRQ / ERQ: (slo, diff, q, ans).
Constants: G = 6.67e-11, M_E = 6.0e24 kg, R_E = 6.4e6 m, h = 6.63e-34 J s, c = 3.0e8 m/s, e = 1.6e-19 C, m_e = 9.11e-31 kg."""

U = {}

U[1] = dict(MCQ=[
("B-03", "easy", "If the distance between two masses is halved, the gravitational force becomes:", ["Four times", "Twice", "Half", "One-fourth"], "F ∝ 1/r²."),
("B-06", "easy", "As altitude above the Earth increases, the value of g:", ["Decreases", "Increases", "Remains constant", "Becomes zero immediately"], "g = GM/r²."),
("B-01", "easy", "The SI unit of gravitational field strength is:", ["N kg⁻¹", "N m", "J kg", "kg m⁻²"], "Force per unit mass."),
("B-08", "medium", "Gravitational potential at a distance r from a point mass M is:", ["−GM/r", "GM/r²", "−GMm/r²", "GMr"], "Definition."),
("B-05", "medium", "The time period of a geostationary satellite is:", ["24 hours", "12 hours", "1 hour", "365 days"], "Same as Earth's rotation."),
("B-04", "medium", "For a satellite in circular orbit of radius r, the orbital speed is:", ["√(GM/r)", "GM/r²", "√(2GM/r)", "GMr"], "Gravity provides centripetal force."),
("B-09", "medium", "The gravitational potential energy of two masses M and m separated by r is:", ["−GMm/r", "GMm/r²", "+GMm/r", "−GM/r²"], "Negative, zero at infinity."),
("B-02", "easy", "Gravitational field lines around a uniform sphere are:", ["Radial and pointing towards the centre", "Circular around it", "Parallel to the surface", "Pointing outwards"], "Attractive field."),
("B-07", "medium", "g is nearly constant near the Earth's surface because:", ["Heights involved are tiny compared with the Earth's radius", "Earth's mass changes", "G changes with height", "Air pressure is constant"], "h ≪ R."),
], SRQ=[
("B-04", "medium", "Find the orbital speed of a satellite at an altitude equal to the Earth's radius (R = 6.4 × 10⁶ m, M = 6.0 × 10²⁴ kg).", "r = 2R = 1.28 × 10⁷ m; v = √(GM/r) = √(6.67 × 10⁻¹¹ × 6.0 × 10²⁴ / 1.28 × 10⁷) ≈ 5.6 × 10³ m/s."),
("B-01", "easy", "Define gravitational field strength. Write its formula and unit.", "Gravitational force per unit mass at a point: g = F/m = GM/r²; unit N kg⁻¹ (= m s⁻²)."),
("B-07", "medium", "Why is g nearly constant near the Earth's surface?", "g = GM/(R + h)²; for heights h of a few km, h ≪ R (6400 km), so (R + h)² ≈ R² and g hardly changes."),
("B-05", "medium", "What is a geostationary satellite? State two of its conditions.", "A satellite that stays above the same point on the equator: period 24 h, orbit in the equatorial plane, moves west to east (radius about 4.2 × 10⁷ m)."),
("B-06", "medium", "Calculate g on the surface of the Earth (M = 6.0 × 10²⁴ kg, R = 6.4 × 10⁶ m).", "g = GM/R² = 6.67 × 10⁻¹¹ × 6.0 × 10²⁴ / (6.4 × 10⁶)² ≈ 9.8 N kg⁻¹."),
("B-09", "medium", "Why is gravitational potential energy negative? Find the PE of a 1000 kg satellite at r = 7.0 × 10⁶ m.", "Zero is taken at infinity and gravity is attractive, so work is needed to move a mass to infinity. U = −GMm/r = −6.67 × 10⁻¹¹ × 6.0 × 10²⁴ × 1000 / 7.0 × 10⁶ ≈ −5.7 × 10¹⁰ J."),
], ERQ=[
("B-08", "hard", "Define gravitational potential and derive the expression φ = −GM/r for a point mass M.", "Work done per unit mass in bringing a small test mass from infinity to the point. W = ∫∞→r F dr with F = GMm/r² directed inward; work done by external agent = −GMm/r; φ = W/m = −GM/r (negative, zero at infinity)."),
("B-04", "medium", "(a) Derive v = √(GM/r) for a satellite in circular orbit. (b) Find the radius of a geostationary orbit (T = 86400 s).", "(a) GMm/r² = mv²/r ⇒ v = √(GM/r). (b) T = 2πr/v ⇒ r³ = GMT²/4π² = 6.67e-11 × 6.0e24 × 86400² / 39.5 ≈ 7.6 × 10²² ⇒ r ≈ 4.2 × 10⁷ m."),
])

U[2] = dict(MCQ=[
("C-01", "easy", "Real gases deviate from ideal behaviour mainly because their molecules have:", ["Intermolecular forces of attraction", "No mass", "No volume ever", "Zero speed"], "Ideal gas has none."),
("C-02", "medium", "According to kinetic theory, pV equals:", ["⅓Nm⟨c²⟩", "½Nm⟨c²⟩", "Nm⟨c²⟩", "3Nm⟨c²⟩"], "Derivation."),
("C-04", "medium", "The average translational kinetic energy of a gas molecule is:", ["(3/2)kT", "(1/2)kT", "3kT", "kT²"], "Temperature measure."),
("C-03", "medium", "If the absolute temperature of a gas is doubled, the rms speed becomes:", ["√2 times", "2 times", "4 times", "Half"], "c_rms ∝ √T."),
("C-01", "easy", "Gas pressure is caused by:", ["Collisions of molecules with the container walls", "Weight of molecules only", "Attraction between molecules", "Heat radiation"], "Momentum change."),
], SRQ=[
("C-01", "easy", "Explain how the movement of gas molecules produces pressure.", "Molecules move randomly and collide elastically with the walls; each collision changes momentum, so the walls receive a force; force per unit area from many collisions is pressure."),
("C-04", "medium", "Relate the pressure of a gas to the average translational kinetic energy of its molecules.", "pV = ⅓Nm⟨c²⟩ = ⅔N(½m⟨c²⟩) so p = (2/3)(N/V)⟨KE⟩; pressure is proportional to the average KE per unit volume."),
("C-03", "medium", "Calculate the rms speed of oxygen molecules at 300 K (m = 5.3 × 10⁻²⁶ kg, k = 1.38 × 10⁻²³ J K⁻¹).", "c_rms = √(3kT/m) = √(3 × 1.38e-23 × 300 / 5.3e-26) ≈ 484 m/s."),
("C-04", "medium", "Show that the average translational KE of a molecule is (3/2)kT.", "pV = ⅓Nm⟨c²⟩ and pV = NkT ⇒ ⅓m⟨c²⟩ = kT ⇒ ½m⟨c²⟩ = (3/2)kT."),
("C-02", "medium", "State four assumptions of the kinetic theory of gases.", "Large number of tiny molecules in random motion; negligible volume of molecules; elastic collisions; no forces except during collisions; collision time negligible."),
], ERQ=[])

U[3] = dict(MCQ=[
("D-02", "easy", "The total distance travelled by an oscillating body in one period is (A = amplitude):", ["4A", "2A", "A", "A/2"], "There and back twice."),
("D-04", "easy", "In SHM, acceleration is:", ["Proportional to displacement and directed towards the mean position", "Constant", "Maximum at mean position", "Zero at extreme position"], "a = −ω²x."),
("D-08", "medium", "In SHM, kinetic energy is maximum at:", ["The mean position", "The extreme positions", "Half amplitude", "Every point equally"], "Speed maximum."),
("D-12", "medium", "Car suspension systems use:", ["Critical damping", "No damping", "Light damping", "Resonance"], "Returns fastest without oscillation."),
("D-13", "easy", "When the driving frequency equals the natural frequency, the amplitude becomes maximum. This is:", ["Resonance", "Damping", "Interference", "Diffraction"], "Definition."),
("D-03", "medium", "The relation between time period T and angular frequency ω is:", ["T = 2π/ω", "T = ω/2π", "T = 2πω", "T = 1/ω"], "ω = 2πf."),
("D-09", "medium", "The total energy of a body in SHM is:", ["½mω²x₀²", "mω²x₀", "½mω x₀", "mωx₀²"], "Constant."),
("D-10", "easy", "The gradual decrease of amplitude due to friction is called:", ["Damping", "Resonance", "Beats", "Diffraction"], "Energy loss."),
], SRQ=[
("D-06", "hard", "An 800 g mass on a spring oscillates with amplitude 30 cm; the restoring force is 60 N at 0.30 m. Find (a) the angular frequency (b) the speed and acceleration at x = 12 cm.", "k = 60/0.30 = 200 N/m; ω = √(k/m) = √(200/0.8) ≈ 15.8 rad/s. v = ω√(x₀² − x²) = 15.8 × √(0.09 − 0.0144) ≈ 4.35 m/s; a = −ω²x = −250 × 0.12 = −30 m/s²."),
("D-19", "easy", "Give three everyday examples of resonance.", "Tuning a radio; pushing a swing at the right time; shattering a glass by a singer's note; microwave oven heating water; musical instruments."),
("D-14", "easy", "Give practical examples of free and forced oscillations.", "Free: a plucked guitar string, a simple pendulum set swinging. Forced: a loudspeaker cone driven by current, a bridge vibrating with marching soldiers."),
("D-12", "medium", "Explain light, critical and heavy damping with graphs.", "Light: amplitude decreases gradually over many oscillations; critical: returns to equilibrium in the shortest time without oscillating; heavy: returns slowly without oscillating."),
("D-05", "medium", "Show that the motion of a mass on a spring is SHM.", "Restoring force F = −kx ⇒ a = −(k/m)x = −ω²x; acceleration ∝ displacement and directed to mean position, so SHM with ω = √(k/m)."),
("D-18", "medium", "Why is critical damping used in car suspension systems?", "So the car returns to its normal level quickly after a bump without bouncing repeatedly, giving a comfortable and safe ride."),
], ERQ=[
("D-08", "medium", "Analyse the interchange of kinetic and potential energy during SHM and show that the total energy is constant. Sketch the energy graphs.", "KE = ½mω²(x₀² − x²), PE = ½mω²x²; total = ½mω²x₀² constant. At mean position KE max, PE zero; at extremes PE max, KE zero; graphs: parabolas vs x."),
("D-13", "medium", "(a) What is resonance? (b) Explain factors affecting the sharpness of resonance. (c) Give one useful and one harmful example.", "(a) Large amplitude when driving frequency = natural frequency. (b) Less damping gives a sharper, taller peak; more damping a broader, lower peak. (c) Useful: radio tuning, MRI; harmful: bridge collapse, machine vibrations."),
])

U[4] = dict(MCQ=[
("D-20", "easy", "Diffraction is most prominent when the size of the obstacle is:", ["Comparable to the wavelength", "Much larger than the wavelength", "Zero", "Unrelated to the wavelength"], "Condition."),
("D-21", "easy", "Two sources are coherent if they have:", ["A constant phase difference", "Different frequencies", "Different speeds", "No amplitude"], "Definition."),
("D-22", "medium", "In Young's double-slit experiment, the fringe spacing is:", ["λL/d", "dL/λ", "λd/L", "L/λd"], "Δy = λL/d."),
("D-23", "medium", "For a diffraction grating, the condition for bright fringes is:", ["d sinθ = nλ", "d cosθ = nλ", "d = nλ sinθ", "sinθ = nd/λ"], "Grating equation."),
("D-21", "medium", "Constructive interference occurs when the path difference is:", ["nλ", "(n + ½)λ", "λ/4", "Any value"], "In phase."),
], SRQ=[
("D-21", "easy", "State three conditions for observing interference fringes.", "Sources must be coherent; of the same (or nearly same) amplitude and wavelength; slits narrow and close together; screen at a suitable distance."),
("D-22", "medium", "In a double-slit experiment λ = 500 nm, L = 1 m and fringe spacing = 2 mm. Find the slit separation.", "d = λL/Δy = 500 × 10⁻⁹ × 1 / 2 × 10⁻³ = 2.5 × 10⁻⁴ m = 0.25 mm."),
("D-23", "easy", "What is a diffraction grating? How is it used to measure wavelength?", "A plate with many equally spaced parallel slits; measure the angle θ of the nth order maximum and use λ = d sinθ / n."),
("D-23", "medium", "A grating has 5000 lines per cm. Light of 600 nm falls normally. Find the angle of the first-order maximum.", "d = 1/5000 cm = 2 × 10⁻⁶ m; sinθ = λ/d = 0.3; θ ≈ 17.5°."),
("D-20", "medium", "Why can we hear sound around corners but not see light around them?", "Sound wavelengths (about 1 m) are comparable to doors and walls so diffraction is large; light wavelengths (≈ 500 nm) are tiny compared with obstacles."),
], ERQ=[
("D-21", "medium", "(a) Define interference. (b) Discuss the conditions for observing interference. (c) Write the path difference for constructive and destructive interference.", "(a) Superposition of two coherent waves producing regions of maximum and minimum intensity. (b) Coherent sources, same wavelength and nearly equal amplitudes, narrow close slits. (c) Constructive: Δ = nλ; destructive: Δ = (n + ½)λ."),
("D-22", "hard", "Describe Young's double-slit experiment and derive Δy = λL/d.", "Monochromatic light through two narrow slits gives bright and dark fringes; path difference = d sinθ ≈ d y/L; bright when = nλ ⇒ y_n = nλL/d; spacing Δy = λL/d."),
])

U[5] = dict(MCQ=[
("E-01", "easy", "1 volt is equal to:", ["1 joule per coulomb", "1 coulomb per joule", "1 newton per coulomb", "1 watt per ampere squared"], "V = W/q."),
("E-07", "easy", "A capacitor is used mainly to:", ["Store electrical energy", "Increase resistance", "Measure current", "Generate magnetic fields"], "Stores charge."),
("E-05", "medium", "Two 4 μF capacitors in series have an equivalent capacitance of:", ["2 μF", "8 μF", "4 μF", "16 μF"], "1/C = 1/4 + 1/4."),
("E-06", "medium", "The energy stored in a capacitor is:", ["½CV²", "CV²", "½QV²", "Q²C"], "Formula."),
("E-09", "medium", "The time constant of an RC circuit is:", ["RC", "R/C", "C/R", "1/RC"], "τ = RC."),
("E-02", "medium", "Electric field is related to potential by:", ["E = −dV/dr", "E = dV·dr", "E = V·r", "E = V/r²"], "Potential gradient."),
], SRQ=[
("E-10", "easy", "Give three uses of capacitors in household appliances.", "Starting fan and AC motors; smoothing in power supplies and chargers; camera flash; tuning circuits in radios."),
("E-05", "medium", "Five capacitors each of capacitance C are connected in parallel across 100 V. Find the equivalent capacitance and the total charge if C = 2 μF.", "C_eq = 5C = 10 μF; Q = C_eq V = 10 × 10⁻⁶ × 100 = 1.0 × 10⁻³ C."),
("E-06", "medium", "A 50 μF capacitor is charged to 200 V. Find the charge and the energy stored.", "Q = CV = 1.0 × 10⁻² C; E = ½CV² = ½ × 50 × 10⁻⁶ × 4 × 10⁴ = 1.0 J."),
("E-01", "medium", "Find the electric potential at 0.30 m from a 3.0 μC point charge.", "V = kQ/r = 9 × 10⁹ × 3 × 10⁻⁶ / 0.30 = 9.0 × 10⁴ V."),
("E-09", "medium", "Define the time constant of an RC circuit. Find it for R = 10 kΩ and C = 100 μF.", "Time for the charge (or voltage) to fall to 1/e (37%) of initial value on discharge (or rise to 63% when charging); τ = RC = 1.0 s."),
], ERQ=[
("E-08", "medium", "Explain the charging of a capacitor through a resistor with graphs, and discuss the time constant.", "On closing the switch current is maximum (V/R) and decreases exponentially; charge and voltage rise as Q = Q₀(1 − e^(−t/RC)); time constant τ = RC is the time to reach 63% of final charge; larger RC charges more slowly."),
("E-05", "medium", "(a) Derive the equivalent capacitance of capacitors in series and parallel. (b) Find the equivalent of 2 μF and 3 μF in series, then in parallel with 4 μF.", "(a) Series: same Q, V = ΣQ/C ⇒ 1/C = Σ1/Cᵢ; parallel: same V, Q = ΣCᵢV ⇒ C = ΣCᵢ. (b) Series 1.2 μF; plus 4 μF in parallel = 5.2 μF."),
])

U[6] = dict(MCQ=[
("E-20", "easy", "In a full-wave bridge rectifier, the number of diodes conducting in each half cycle is:", ["2", "1", "3", "4"], "Two at a time."),
("E-14", "easy", "Sinusoidal AC is used because:", ["It is a natural standard produced by rotating generators", "It cannot be transformed", "It is DC", "It has no frequency"], "Generators."),
("E-16", "medium", "The rms value of a sinusoidal current of peak I₀ is:", ["I₀/√2", "I₀√2", "I₀/2", "2I₀"], "Effective value."),
("E-22", "easy", "The SI unit of inductance is:", ["Henry", "Farad", "Ohm", "Tesla"], "Definition."),
("E-25", "medium", "The reactance of a capacitor:", ["Decreases as frequency increases", "Increases as frequency increases", "Does not depend on frequency", "Is zero for DC"], "X_C = 1/ωC."),
("E-23", "medium", "In a purely inductive AC circuit, the current:", ["Lags the voltage by 90°", "Leads the voltage by 90°", "Is in phase", "Is zero"], "Phase."),
("E-21", "medium", "A capacitor connected across the output of a rectifier is used to:", ["Smooth the output", "Increase ripple", "Convert DC to AC", "Store magnetic energy"], "Smoothing."),
], SRQ=[
("E-22", "easy", "Define mutual inductance and give its unit.", "The property of a coil by which a changing current in it induces an emf in a nearby coil: ε₂ = −M dI₁/dt; unit henry (H)."),
("E-25", "medium", "Find the capacitive reactance of a 0.5 μF capacitor for v = 16 sin(2 × 10³ t) V.", "ω = 2000 rad/s; X_C = 1/(ωC) = 1/(2000 × 0.5 × 10⁻⁶) = 1000 Ω."),
("E-21", "medium", "Explain the role of a capacitor in smoothing the output of a full-wave rectifier.", "It charges when the output voltage rises and discharges through the load when it falls, filling the gaps and reducing ripple; larger RC gives smoother DC."),
("E-16", "medium", "Distinguish between rms and peak values of a sinusoidal AC. Find the peak of 220 V rms mains.", "Peak: maximum value; rms: value of DC giving the same heating, V_rms = V₀/√2. V₀ = 220 × √2 ≈ 311 V."),
("E-24", "medium", "How does an inductor act as a choke? Why is it better than a resistor for limiting AC?", "Its reactance X_L = ωL opposes AC; it limits current without wasting much power as heat (ideal inductor dissipates no energy)."),
("E-26", "medium", "R = 30 Ω and X_L = 40 Ω are in series. Find the impedance.", "Z = √(R² + X_L²) = √(900 + 1600) = 50 Ω."),
], ERQ=[
("E-20", "medium", "Define rectification. Explain the working of a full-wave bridge rectifier with a circuit diagram and output waveform.", "Conversion of AC to DC. Four diodes in a bridge; in one half-cycle D1 and D3 conduct, in the other D2 and D4, current through the load is always in the same direction; output is full-wave pulsating DC."),
("E-25", "medium", "(a) Derive the reactances of a capacitor and an inductor. (b) Explain how impedance is the vector sum of resistance and reactance.", "(a) X_C = 1/ωC (current leads by 90°), X_L = ωL (current lags by 90°). (b) Voltages across R and reactance are 90° out of phase, so Z = √(R² + (X_L − X_C)²)."),
])

U[7] = dict(MCQ=[
("F-06", "easy", "A photoelectric cell converts:", ["Light energy into electrical energy", "Electrical energy into light", "Heat into light", "Sound into electricity"], "Photoelectric effect."),
("F-20", "medium", "If the uncertainty in position is zero, the uncertainty in momentum is:", ["Infinite", "Zero", "h", "h/2π"], "Δx Δp ≥ h/4π."),
("F-03", "medium", "A photon has:", ["Zero rest mass but finite momentum", "Finite rest mass", "No energy", "No momentum"], "p = h/λ."),
("F-02", "hard", "The energy of a gamma photon of wavelength 1 Å is about:", ["12.4 × 10³ eV", "1.24 eV", "124 eV", "1.24 × 10⁶ eV"], "E = 1240 eV nm / 0.1 nm."),
("F-08", "medium", "In the photoelectric effect, increasing light intensity increases:", ["The number of emitted electrons (current)", "The maximum KE of electrons", "The threshold frequency", "The work function"], "More photons."),
("F-12", "medium", "The de Broglie wavelength of a particle is:", ["h/p", "p/h", "hp", "h/E"], "Matter waves."),
("F-16", "medium", "Pair production requires a photon energy of at least:", ["1.02 MeV", "0.51 eV", "13.6 eV", "1 keV"], "2m_ec²."),
("F-18", "medium", "Electron microscopes have higher resolution than optical microscopes because electrons have:", ["Much shorter wavelengths", "No charge", "Larger mass than atoms", "Longer wavelengths"], "λ = h/p."),
], SRQ=[
("F-16", "medium", "State the conditions for pair production.", "Photon energy at least 2m_ec² = 1.02 MeV; must occur near a heavy nucleus to conserve momentum; charge, energy and momentum are conserved."),
("F-18", "medium", "How do electron microscopes achieve high resolution?", "Accelerated electrons have very small de Broglie wavelength (λ = h/p), far smaller than light, so finer details can be resolved; magnetic lenses focus the beam."),
("F-09", "medium", "Light of frequency 1.0 × 10¹⁵ Hz falls on a metal of work function 2.0 eV. Find the maximum KE of emitted electrons.", "hf = 6.63e-34 × 1e15 / 1.6e-19 ≈ 4.14 eV; KE_max = 4.14 − 2.0 ≈ 2.14 eV."),
("F-12", "medium", "Find the de Broglie wavelength of an electron moving at 1.0 × 10⁶ m/s.", "λ = h/mv = 6.63e-34 / (9.11e-31 × 1e6) ≈ 7.3 × 10⁻¹⁰ m."),
("F-08", "medium", "Why does light intensity affect photoelectric current but not the maximum KE of electrons?", "Intensity sets the number of photons per second, hence the number of electrons; each electron absorbs one photon so its maximum KE depends only on frequency: KE = hf − φ."),
("F-14", "medium", "Explain why atoms emit line spectra.", "Electrons occupy discrete energy levels; on falling from a higher to a lower level they emit a photon of energy hf = ΔE, so only certain frequencies appear."),
], ERQ=[
("F-07", "medium", "Define the photoelectric effect and explain it in detail using Einstein's equation, threshold frequency and the effect of intensity.", "Emission of electrons when light of suitable frequency falls on a metal. hf = φ + ½mv²max; no emission below threshold f₀ = φ/h however intense; emission instantaneous; intensity increases current only; supports photon theory."),
("F-17", "medium", "Explain the Compton effect and pair production. What do they show about the nature of light?", "X-ray photon scatters off electron with longer wavelength (Δλ = h/mc (1 − cosθ)); photon above 1.02 MeV creates e⁻–e⁺ pair near nucleus; both show particle (photon) nature with momentum."),
])

U[8] = dict(MCQ=[
("F-26", "easy", "Splitting a heavy nucleus into two lighter nuclei is called:", ["Fission", "Fusion", "Radioactivity", "Annihilation"], "Definition."),
("F-34", "medium", "Half-life is related to the decay constant by:", ["T½ = 0.693/λ", "T½ = λ/0.693", "T½ = 0.693λ", "T½ = 1/λ²"], "ln 2."),
("F-23", "medium", "The difference between the mass of the separate nucleons and the nucleus is the:", ["Mass defect", "Binding energy per nucleon", "Atomic mass unit", "Half-life"], "Δm."),
("F-29", "medium", "Control rods in a nuclear reactor are made of:", ["Cadmium or boron", "Graphite", "Uranium-235", "Water"], "Absorb neutrons."),
("F-25", "medium", "The most stable nucleus (highest binding energy per nucleon) is near:", ["Iron-56", "Hydrogen-1", "Uranium-238", "Helium-3"], "Peak of curve."),
("F-32", "easy", "Radioactive decay is:", ["Random and spontaneous", "Controlled by temperature", "Faster under pressure", "Predictable for each nucleus"], "Statistical."),
], SRQ=[
("F-25", "medium", "Sketch the graph of binding energy per nucleon against nucleon number and explain its importance.", "Rises steeply for light nuclei, peaks near Fe-56 (~8.8 MeV), slowly falls for heavy nuclei; fusion of light and fission of heavy nuclei both release energy."),
("F-29", "easy", "State the function of control rods in a nuclear reactor.", "They absorb neutrons to control the rate of the chain reaction, keeping it steady or shutting down the reactor."),
("F-35", "medium", "A sample has a half-life of 5 days. What fraction remains after 20 days?", "20/5 = 4 half-lives; fraction = (½)⁴ = 1/16."),
("F-22", "medium", "Find the energy released when 1.0 g of mass is converted completely into energy.", "E = mc² = 1.0 × 10⁻³ × (3 × 10⁸)² = 9.0 × 10¹³ J."),
("F-30", "medium", "Name the main components of a water-moderated reactor and give the function of the moderator.", "Fuel rods, moderator (water), control rods, coolant, heat exchanger, shielding; moderator slows fast neutrons so they can cause fission."),
], ERQ=[
("F-34", "medium", "Explain half-life with examples. Show that T½ = 0.693/λ and draw the decay curve.", "Time for half the nuclei to decay; N = N₀e^(−λt); at T½, N₀/2 = N₀e^(−λT½) ⇒ T½ = ln2/λ; examples: C-14 (5730 y), I-131 (8 d); exponential decay curve."),
("F-27", "medium", "Explain nuclear fission and chain reaction. How is the chain reaction controlled in a reactor?", "U-235 absorbs a slow neutron, splits into two nuclei plus 2-3 neutrons and ~200 MeV; neutrons cause further fission (chain reaction); controlled by control rods, moderator, and critical mass."),
])

U[9] = dict(MCQ=[
("F-43", "easy", "The SI unit of luminosity is:", ["Watt", "Lux", "Candela", "Joule"], "Power output."),
("F-44", "easy", "The law relating the apparent brightness of a star to its distance is the:", ["Inverse square law", "Wien's law", "Hubble's law", "Stefan's law"], "F = L/4πd²."),
("F-46", "medium", "According to Wien's law, a hotter star has its peak emission at a:", ["Shorter wavelength", "Longer wavelength", "Same wavelength", "Zero wavelength"], "λ_max T = constant."),
("F-49", "medium", "The redshift of distant galaxies shows that the universe is:", ["Expanding", "Contracting", "Static", "Rotating only"], "Hubble."),
("F-47", "medium", "Stefan-Boltzmann law states that the power radiated by a star is proportional to:", ["T⁴", "T²", "T", "1/T"], "L = 4πR²σT⁴."),
], SRQ=[
("F-47", "medium", "State the Stefan-Boltzmann law and use it to estimate how luminosity changes if a star's surface temperature doubles at the same radius.", "L = 4πR²σT⁴; doubling T increases L by 2⁴ = 16 times."),
("F-43", "easy", "Define luminosity and radiant flux of a star.", "Luminosity: total power emitted (W). Radiant flux intensity: power received per unit area at distance d: F = L/4πd²."),
("F-46", "medium", "The Sun's spectrum peaks at 500 nm. Estimate its surface temperature (Wien's constant 2.9 × 10⁻³ m K).", "T = 2.9 × 10⁻³ / 5.0 × 10⁻⁷ ≈ 5800 K."),
("F-50", "medium", "State Hubble's law and what it tells us about the universe.", "Recession speed of a galaxy is proportional to its distance: v = H₀d; the universe is expanding (supports Big Bang)."),
], ERQ=[
("F-43", "medium", "Define and explain (a) luminosity of a star (b) annihilation reactions.", "(a) Total power radiated by a star; L = 4πR²σT⁴; observed flux F = L/4πd². (b) A particle and its antiparticle meet and convert their total mass into energy, e.g. e⁻ + e⁺ → 2γ, each photon 0.511 MeV (used in PET)."),
("F-48", "hard", "Explain how the radius of a star can be estimated using Wien's law and the Stefan-Boltzmann law, with a numerical example.", "Find T from λ_max (Wien), L from flux and distance, then R = √(L/4πσT⁴). Example: L = 3.8 × 10²⁶ W, T = 5800 K gives R ≈ 6.9 × 10⁸ m."),
])

U[10] = dict(MCQ=[
("F-52", "easy", "The frozen part of the Earth's climate system (ice sheets, glaciers, sea ice) is the:", ["Cryosphere", "Lithosphere", "Biosphere", "Hydrosphere"], "Ice."),
("F-54", "medium", "The slow response of the climate system to changes because oceans store heat is called:", ["Climate inertia", "Albedo", "Resonance", "Convection"], "Lag."),
("F-56", "medium", "The balance between incoming solar energy and outgoing radiation from Earth is the:", ["Earth's energy budget", "Greenhouse gas", "Ozone layer", "Jet stream"], "Energy balance."),
("F-58", "medium", "Ocean water becomes denser when it is:", ["Colder and saltier", "Warmer and fresher", "Warmer and saltier", "Shallower"], "Density."),
], SRQ=[
("F-52", "easy", "Define cryosphere and lithosphere as components of the climate system.", "Cryosphere: frozen water on Earth (ice sheets, glaciers, snow, sea ice). Lithosphere: the solid outer rocky layer, crust and upper mantle, including land surfaces."),
("F-54", "medium", "What is climate inertia? Give one example.", "The delayed response of the climate system to changes in forcing, mainly because oceans and ice store heat; e.g. sea level keeps rising for decades even if emissions stop."),
("F-56", "medium", "Explain how the transfer of the Sun's energy determines the global climate.", "Uneven heating of equator and poles drives winds and ocean currents; the balance of absorbed and emitted radiation sets global temperature; greenhouse gases trap outgoing infrared."),
("F-55", "medium", "Differentiate between internal variability and external forcing of climate.", "Internal variability: natural changes within the system (El Niño, ocean cycles). External forcing: outside drivers (solar output, volcanic eruptions, greenhouse gas emissions)."),
], ERQ=[])

U[11] = dict(MCQ=[
("F-63", "easy", "A main drawback of X-ray medical imaging is:", ["Exposure to ionising radiation", "Low cost", "Very fast results", "No images of bones"], "Health risk."),
("F-61", "easy", "Ultrasound transducers work on the:", ["Piezoelectric effect", "Photoelectric effect", "Compton effect", "Hall effect"], "Crystal vibrates."),
("F-62", "medium", "The minimum wavelength of X-rays from a tube depends on the:", ["Accelerating voltage", "Filament colour", "Tube length", "Room temperature"], "λ_min = hc/eV."),
], SRQ=[
("F-61", "medium", "Explain a medical application of the piezoelectric effect.", "Ultrasound scanning: an alternating voltage makes a crystal vibrate to send ultrasound into the body; echoes from tissue boundaries make the crystal produce voltages that form an image."),
("F-62", "medium", "Electrons in an X-ray tube are accelerated through 1.0 × 10⁵ V. Find the minimum wavelength of X-rays produced.", "λ_min = hc/eV = 6.63e-34 × 3e8 / (1.6e-19 × 1e5) ≈ 1.24 × 10⁻¹¹ m."),
("F-63", "easy", "State the main purpose of X-rays in medicine and how contrast is improved.", "To image bones and internal organs; contrast is improved using contrast media (barium, iodine) that absorb X-rays strongly."),
("F-64", "medium", "How does CT scanning differ from an ordinary X-ray image?", "CT takes many X-ray images from different angles and a computer builds cross-sectional (3-D) images, showing soft tissues better."),
], ERQ=[])
