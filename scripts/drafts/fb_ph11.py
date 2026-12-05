"""Federal Board Physics 11 (HSSC-I, NCP 2022-23), FBISE Assessment Framework content areas.
Units: 1 Measurements (A); 2 Vectors and Equilibrium, 3 Translatory Motion and Momentum, 4 Rotational and Circular Motion,
5 Deformation of Solids, 6 Work, Energy and Power, 7 Fluid Dynamics (B Mechanics); 8 Heat and Thermodynamics (C); 9 Waves (D);
10 Electrostatics, 11 Current Electricity, 12 Magnetism and Electromagnetic Induction (E); 13 Special Relativity,
14 Particle Physics (F). MCQ: (slo, diff, q, [correct, w, w, w], why); SRQ / ERQ: (slo, diff, q, ans). g = 9.8 m/s²."""

U = {}

U[1] = dict(MCQ=[
("A-03", "medium", "Which pair of quantities has the same dimensions?", ["Torque and work", "Stress and spring constant", "Angle and length", "Strain and pressure"], "Both [ML²T⁻²]."),
("A-02", "medium", "The SI unit of pressure in base units is:", ["kg m⁻¹ s⁻²", "kg m s⁻¹", "kg m⁻¹ s⁻¹", "kg m² s⁻²"], "N/m² = kg m⁻¹ s⁻²."),
("A-05", "medium", "The radius of a sphere is measured as (2.0 ± 0.1) cm. The percentage uncertainty in its volume is:", ["15%", "5%", "10%", "3%"], "3 × 5%."),
("A-04", "easy", "Precision of a measurement depends on the:", ["Least count of the instrument", "Size of the object", "Colour of the scale", "Number of observers"], "Smallest division."),
], SRQ=[
("A-03", "medium", "Is a dimensionally correct equation necessarily physically correct? Explain with an example.", "No. Dimensional analysis cannot check numerical constants or missing terms. E.g. s = ut + at² is dimensionally correct but the correct relation is s = ut + ½at²."),
("A-05", "medium", "The radius of a sphere measured with a screw gauge is 1.25 ± 0.01 cm. Find the percentage uncertainty in its volume. Why is a screw gauge better than a vernier caliper here?", "% uncertainty in r = 0.01/1.25 × 100 = 0.8%; in V (∝ r³) = 2.4%. The screw gauge has a smaller least count (0.001 cm), giving a more precise reading."),
("A-03", "medium", "Use dimensions to check the equation v = √(T/m), where T is tension and m is mass per unit length.", "[T/m] = [MLT⁻²]/[ML⁻¹] = [L²T⁻²]; square root gives [LT⁻¹], which is velocity, so the equation is dimensionally correct."),
("A-04", "easy", "Differentiate between precision and accuracy.", "Accuracy: how close a measurement is to the true value. Precision: how close repeated measurements are to each other, set by the instrument's least count."),
], ERQ=[])

U[2] = dict(MCQ=[
("B-01", "easy", "A force F = 5 N has an x-component of 3 N. Its y-component is:", ["4 N", "2 N", "8 N", "6 N"], "√(25 − 9)."),
("B-02", "medium", "The cross product of two parallel vectors is:", ["Zero", "Maximum", "Equal to their dot product", "A unit vector"], "sin 0° = 0."),
("B-02", "easy", "The scalar product of two perpendicular vectors is:", ["Zero", "Maximum", "One", "Negative"], "cos 90° = 0."),
], SRQ=[
("B-02", "medium", "Find î × î and î × ĵ. What do these show about the cross product of unit vectors?", "î × î = 0 (angle 0°, sin 0 = 0); î × ĵ = k̂ (angle 90°, magnitude 1, direction by right-hand rule). Parallel vectors give zero; perpendicular unit vectors give the third unit vector."),
("B-02", "easy", "State three characteristics of the scalar (dot) product.", "It is commutative (A·B = B·A); distributive over addition; A·B = AB cos θ, zero for perpendicular vectors and maximum for parallel vectors; result is a scalar."),
("B-01", "medium", "Find the resultant of A = 3î + 4ĵ and B = 2î − ĵ and its magnitude.", "R = 5î + 3ĵ; |R| = √34 ≈ 5.83 units."),
], ERQ=[])

U[3] = dict(MCQ=[
("B-05", "easy", "The constant acceleration of a projectile is due to:", ["Gravity", "Air resistance", "Horizontal velocity", "Range"], "g downward."),
("B-04", "medium", "A turtle moves 45 cm in 20 minutes. Its average velocity is:", ["135 cm/h", "2.25 cm/h", "90 cm/h", "15 cm/h"], "45/(1/3 h)."),
("B-06", "medium", "For maximum range, a projectile should be launched at:", ["45°", "30°", "60°", "90°"], "sin 2θ = 1."),
("B-12", "medium", "In an elastic collision, which is conserved?", ["Both momentum and kinetic energy", "Only momentum", "Only kinetic energy", "Neither"], "Definition."),
("B-13", "easy", "Rate of change of momentum equals:", ["Force", "Impulse", "Work", "Power"], "Newton's 2nd law."),
], SRQ=[
("B-06", "medium", "At what angle of projection is the maximum height equal to the range?", "H = u² sin²θ/2g, R = u² sin 2θ/g = 2u² sinθ cosθ/g. H = R ⇒ sinθ/2 = 2cosθ ⇒ tanθ = 4 ⇒ θ ≈ 76°."),
("B-05", "medium", "A ball is projected at 20 m/s at 30° to the horizontal. Find its time of flight, maximum height and range.", "T = 2u sinθ/g = 2.04 s; H = u² sin²θ/2g = 5.1 m; R = u² sin 2θ/g = 35.3 m."),
("B-13", "easy", "Define impulse and show that it equals the change in momentum.", "Impulse = force × time = FΔt. From F = Δp/Δt, FΔt = Δp, so impulse equals change in momentum (unit N s)."),
("B-12", "medium", "A 2 kg ball moving at 3 m/s collides elastically with a stationary 1 kg ball. Find their velocities after collision.", "v₁ = (m₁ − m₂)u/(m₁ + m₂) = 1 m/s; v₂ = 2m₁u/(m₁ + m₂) = 4 m/s (both forward)."),
], ERQ=[
("B-12", "hard", "Explain an elastic collision in one dimension. Prove that in such a collision the relative speed of approach equals the relative speed of separation.", "Momentum and KE conserved. m₁u₁ + m₂u₂ = m₁v₁ + m₂v₂ ⇒ m₁(u₁ − v₁) = m₂(v₂ − u₂). ½m₁u₁² + ½m₂u₂² = ½m₁v₁² + ½m₂v₂² ⇒ m₁(u₁² − v₁²) = m₂(v₂² − u₂²). Dividing: u₁ + v₁ = v₂ + u₂ ⇒ u₁ − u₂ = v₂ − v₁."),
("B-05", "medium", "Derive expressions for the time of flight, maximum height and range of a projectile. Show that range is maximum at 45°.", "Components: uₓ = u cosθ, u_y = u sinθ. T = 2u sinθ/g; H = u² sin²θ/2g; R = uₓT = u² sin 2θ/g; R is maximum when sin 2θ = 1, θ = 45°, R_max = u²/g."),
])

U[4] = dict(MCQ=[
("B-14", "medium", "Which force acts on a body but does no work on it?", ["Centripetal force", "Friction", "Gravity on a falling body", "Elastic force"], "Perpendicular to motion."),
("B-19", "medium", "The moment of inertia of a body does NOT depend on its:", ["Angular velocity", "Mass", "Axis of rotation", "Mass distribution"], "I = Σmr²."),
("B-08", "easy", "One radian is the angle subtended at the centre when the arc length equals the:", ["Radius", "Diameter", "Circumference", "Chord"], "Definition."),
("B-15", "medium", "A 0.5 kg stone whirled in a circle of radius 1 m at 4 m/s needs a centripetal force of:", ["8 N", "2 N", "4 N", "16 N"], "mv²/r."),
("B-20", "medium", "A skater pulls in her arms. Her angular velocity:", ["Increases", "Decreases", "Stays the same", "Becomes zero"], "L conserved."),
], SRQ=[
("B-19", "medium", "Two spheres of equal mass rotate about their diameters; sphere A has a larger radius. Which needs more torque for the same angular acceleration? Why?", "Sphere A: I = (2/5)mr² is larger for larger r, and τ = Iα, so more torque is needed for the same α."),
("B-08", "easy", "Define radian and angular acceleration with their units.", "Radian: angle at the centre subtended by an arc equal to the radius. Angular acceleration: rate of change of angular velocity, α = Δω/Δt, unit rad s⁻²."),
("B-16", "medium", "Find the rotational kinetic energy of a wheel with I = 2 kg m² rotating at 3 rad/s.", "K = ½Iω² = ½ × 2 × 9 = 9 J."),
("B-15", "medium", "Why do cyclists lean inward while turning? Explain using centripetal force.", "Leaning makes the normal reaction tilt so its horizontal component (with friction) provides the centripetal force mv²/r needed for circular motion."),
], ERQ=[
("B-20", "medium", "State the law of conservation of angular momentum. Show that for an isolated system ΔL/Δt = 0, and give two examples.", "If no external torque acts, total angular momentum stays constant. τ = ΔL/Δt; for an isolated system τ = 0 so ΔL/Δt = 0 and L = Iω = constant. Examples: a skater spins faster when arms are pulled in (I falls, ω rises); a diver tucks to spin faster; planets move faster near the Sun."),
("B-14", "medium", "Derive the expression for centripetal acceleration a = v²/r and find the tension in a string whirling a 0.2 kg mass at 5 m/s in a horizontal circle of radius 0.5 m.", "For small angle Δθ, Δv/v = Δs/r ⇒ Δv/Δt = (v/r)(Δs/Δt) = v²/r, directed toward the centre. T = mv²/r = 0.2 × 25/0.5 = 10 N."),
])

U[5] = dict(MCQ=[
("B-24", "medium", "A wire is stretched to double its length. Its strain is:", ["1", "0.5", "2", "Zero"], "ΔL/L = L/L."),
("B-22", "easy", "Glass is an example of a(n):", ["Amorphous solid", "Crystalline solid", "Polymeric metal", "Ductile metal"], "No regular arrangement."),
("B-26", "medium", "The point beyond which a material does not regain its original shape is the:", ["Elastic limit", "Breaking point", "Yield strength only", "Origin"], "Permanent deformation."),
], SRQ=[
("B-22", "easy", "Define crystalline and amorphous solids with one example each.", "Crystalline: atoms arranged in a regular repeating pattern, sharp melting point (NaCl, copper). Amorphous: no regular long-range order, softens over a range of temperatures (glass, plastic)."),
("B-26", "medium", "Draw the stress-strain curve for a ductile material and label its important points.", "Straight line to the proportional limit (Hooke's law), elastic limit, yield point, plastic region, ultimate tensile strength, breaking point."),
("B-24", "medium", "A copper wire and an aluminium wire of the same length carry the same load. What should the diameter ratio be for equal extension? (Y_Cu = 1.1 × 10¹¹ Pa, Y_Al = 7.0 × 10¹⁰ Pa)", "ΔL = FL/(AY): equal ΔL needs A_Cu Y_Cu = A_Al Y_Al ⇒ d_Cu/d_Al = √(Y_Al/Y_Cu) = √(0.636) ≈ 0.80."),
("B-25", "medium", "A 2 m wire of cross-section 1 mm² stretches 1 mm under 100 N. Find Young's modulus.", "Y = FL/(AΔL) = 100 × 2/(1 × 10⁻⁶ × 1 × 10⁻³) = 2 × 10¹¹ Pa."),
], ERQ=[])

U[6] = dict(MCQ=[
("B-30", "easy", "Work done by a conservative force around a closed path is:", ["Zero", "Maximum", "Negative always", "Infinite"], "Path-independent."),
("B-31", "medium", "Which is a non-conservative force?", ["Friction", "Gravity", "Elastic spring force", "Electrostatic force"], "Path-dependent."),
("B-32", "easy", "The SI unit of power is:", ["Watt", "Joule", "Newton", "Pascal"], "J/s."),
], SRQ=[
("B-31", "easy", "Differentiate between conservative and non-conservative forces with examples.", "Conservative: work independent of path, zero round a closed path, energy stored as PE (gravity, spring). Non-conservative: work depends on path, energy lost as heat (friction, air drag)."),
("B-29", "medium", "A 2 kg body falls from 20 m. Find its speed just before hitting the ground using energy conservation.", "mgh = ½mv² ⇒ v = √(2gh) = √392 ≈ 19.8 m/s."),
("B-32", "medium", "A motor lifts 500 kg through 10 m in 20 s. Find its power.", "P = mgh/t = 500 × 9.8 × 10/20 = 2450 W."),
], ERQ=[
("B-29", "hard", "A 3 kg water rocket is launched vertically and has total mechanical energy 2352 J (taking ground PE as zero). Find (a) its launch speed (b) the maximum height (c) its KE and PE after 2.5 s. Ignore air resistance.", "(a) ½mv² = 2352 ⇒ v = √1568 ≈ 39.6 m/s. (b) h = E/mg = 2352/29.4 = 80 m. (c) v = 39.6 − 9.8 × 2.5 ≈ 15.1 m/s; KE = ½ × 3 × 15.1² ≈ 342 J; PE = 2352 − 342 ≈ 2010 J."),
])

U[7] = dict(MCQ=[
("B-38", "medium", "The radii of the two ends of a pipe are in the ratio 2 : 3. The ratio of fluid speeds at these ends is:", ["9 : 4", "2 : 3", "3 : 2", "4 : 9"], "A₁v₁ = A₂v₂."),
("B-40", "easy", "According to Bernoulli's principle, where the speed of a fluid is high, its pressure is:", ["Low", "High", "Unchanged", "Zero"], "Energy conservation."),
("B-35", "easy", "Flow in which every particle follows the same path is called:", ["Streamline flow", "Turbulent flow", "Viscous flow", "Random flow"], "Laminar."),
("B-42", "medium", "Water flows out of a hole 5 m below the surface of a tank with speed (g = 9.8 m/s²):", ["9.9 m/s", "49 m/s", "5 m/s", "98 m/s"], "√(2gh)."),
], SRQ=[
("B-35", "easy", "Differentiate between steady (streamline) and turbulent flow.", "Steady: each particle passing a point has the same velocity, paths do not cross, low speeds. Turbulent: irregular, swirling motion with eddies, at high speeds."),
("B-40", "medium", "Water flows through a pipe from a wide section A to a narrow section B. Where is the pressure higher? Explain.", "At A. By continuity, speed is greater at narrow B; by Bernoulli's equation, higher speed means lower pressure, so pressure is higher at A."),
("B-35", "easy", "State three characteristics of an ideal fluid.", "Incompressible (constant density); non-viscous; steady (streamline) flow; irrotational."),
("B-37", "medium", "State Stokes' law. How does a falling drop reach terminal velocity?", "Drag F = 6πηrv. As speed increases, drag increases until it balances the weight (minus upthrust); acceleration becomes zero and the drop falls at constant terminal velocity."),
], ERQ=[])

U[8] = dict(MCQ=[
("C-08", "medium", "For a given expansion of a gas, maximum work is done in a(n):", ["Isobaric process", "Isochoric process", "Isothermal process", "Adiabatic process"], "Largest area under P-V curve."),
("C-10", "medium", "In an isothermal process, the internal energy of an ideal gas:", ["Remains constant", "Increases", "Decreases", "Becomes zero"], "T constant."),
("C-16", "medium", "The efficiency of a Carnot engine working between 500 K and 300 K is:", ["40%", "60%", "30%", "100%"], "1 − 300/500."),
("C-20", "easy", "Entropy is a measure of the:", ["Disorder of a system", "Temperature", "Pressure", "Volume"], "Randomness."),
], SRQ=[
("C-08", "medium", "State two limitations of the first law of thermodynamics.", "It does not tell the direction of heat flow; it does not tell whether a process is possible or how much heat can be converted into work (this is given by the second law)."),
("C-10", "easy", "In which thermodynamic process does the internal energy remain constant? Explain.", "Isothermal process: temperature is constant, and internal energy of an ideal gas depends only on temperature, so ΔU = 0 and Q = W."),
("C-08", "medium", "A gas absorbs 500 J of heat and does 200 J of work. Find the change in its internal energy.", "ΔU = Q − W = 500 − 200 = 300 J."),
("C-02", "medium", "Find the pressure of 2 mol of an ideal gas at 300 K in a volume of 0.05 m³ (R = 8.31 J mol⁻¹ K⁻¹).", "P = nRT/V = 2 × 8.31 × 300/0.05 ≈ 1.0 × 10⁵ Pa."),
], ERQ=[
("C-16", "hard", "Describe the four steps of the Carnot cycle with a P-V diagram and derive its efficiency η = 1 − T₂/T₁.", "1 isothermal expansion at T₁ absorbing Q₁; 2 adiabatic expansion cooling to T₂; 3 isothermal compression at T₂ rejecting Q₂; 4 adiabatic compression back to T₁. η = W/Q₁ = (Q₁ − Q₂)/Q₁ = 1 − Q₂/Q₁, and for Carnot Q₂/Q₁ = T₂/T₁, so η = 1 − T₂/T₁."),
("C-12", "medium", "State the second law of thermodynamics (Kelvin and Clausius statements) and explain the working of a refrigerator.", "Kelvin: no engine can convert all heat into work. Clausius: heat cannot flow from cold to hot by itself. Refrigerator: work done by the compressor moves heat from the cold inside to the warm outside via an evaporating and condensing refrigerant; COP = Q₂/W."),
])

U[9] = dict(MCQ=[
("D-11", "medium", "A stationary wave is formed by 500 Hz waves travelling at 340 m/s. The distance between adjacent antinodes is:", ["0.34 m", "0.68 m", "0.17 m", "1.47 m"], "λ/2."),
("D-14", "medium", "An approaching source sounds higher in pitch. This is the:", ["Doppler effect", "Beat effect", "Resonance", "Polarisation"], "Frequency shift."),
("D-08", "easy", "Two waves meeting in phase produce:", ["Constructive interference", "Destructive interference", "Beats", "Polarisation"], "Amplitudes add."),
("D-06", "medium", "Polarisation shows that light waves are:", ["Transverse", "Longitudinal", "Stationary", "Mechanical"], "Only transverse can polarise."),
], SRQ=[
("D-16", "medium", "Two tuning forks of 456 Hz and 452 Hz are sounded together. How many beats are heard in 10 s?", "Beat frequency = 456 − 452 = 4 Hz; in 10 s, 40 beats."),
("D-11", "medium", "Why is there no transfer of energy in a stationary wave?", "Two equal waves travel in opposite directions and carry equal energy each way; energy is trapped between nodes, which are always at rest, so there is no net energy flow."),
("D-08", "easy", "Define constructive and destructive interference.", "Constructive: waves meet in phase (path difference nλ), amplitudes add to a maximum. Destructive: waves meet out of phase (path difference (n + ½)λ), amplitudes cancel to a minimum."),
("D-14", "medium", "A 500 Hz source approaches a stationary listener at 20 m/s (speed of sound 340 m/s). Find the apparent frequency.", "f′ = f v/(v − vs) = 500 × 340/320 ≈ 531 Hz."),
], ERQ=[])

U[10] = dict(MCQ=[
("E-02", "easy", "The region around a charge in which a test charge experiences a force is the:", ["Electric field", "Electric potential", "Electric energy", "Electric current"], "Definition."),
("E-01", "medium", "Two 2 μC charges 0.3 m apart repel with a force of (k = 9 × 10⁹):", ["0.4 N", "0.04 N", "4 N", "1.2 N"], "kq²/r²."),
("E-05", "easy", "The unit V/m is equivalent to:", ["N/C", "J/C", "C/N", "N m"], "Field units."),
], SRQ=[
("E-11", "medium", "60 J of work is done to move a 5 C charge from point A to point B. Find the potential difference between A and B.", "V = W/q = 60/5 = 12 V."),
("E-02", "medium", "Find the electric field strength at 0.5 m from a 5 μC point charge.", "E = kq/r² = 9 × 10⁹ × 5 × 10⁻⁶/0.25 = 1.8 × 10⁵ N/C."),
("E-04", "easy", "Why are electric field lines never seen to cross each other?", "At a crossing point there would be two directions of force on a test charge, which is impossible; the field has a single direction at each point."),
], ERQ=[
("E-02", "hard", "Show that electric field intensity is equal to the negative of the potential gradient, E = −ΔV/Δr. Also prove that V/m is equivalent to N/C.", "Work to move test charge q₀ through Δr against field E: W = −q₀EΔr; ΔV = W/q₀ = −EΔr ⇒ E = −ΔV/Δr (field points from high to low potential). V/m = (J/C)/m = (N m/C)/m = N/C."),
])

U[11] = dict(MCQ=[
("E-23", "medium", "The emf of a cell is measured most accurately with a:", ["Potentiometer", "Voltmeter", "Ammeter", "Ohmmeter"], "Draws no current at balance."),
("E-13", "medium", "If the radius of a wire is doubled, its resistance becomes:", ["One-fourth", "Half", "Double", "Four times"], "R ∝ 1/r²."),
("E-20", "easy", "Kirchhoff's first rule is based on conservation of:", ["Charge", "Energy", "Momentum", "Mass"], "Junction rule."),
("E-18", "medium", "A 100 W, 220 V bulb has a resistance of:", ["484 Ω", "2.2 Ω", "22 Ω", "48.4 Ω"], "V²/P."),
], SRQ=[
("E-13", "easy", "How does the radius of a conductor affect its resistance? Explain.", "R = ρL/A = ρL/πr²; resistance is inversely proportional to the square of the radius, so a thicker wire has less resistance because more charge carriers can flow through a larger area."),
("E-14", "easy", "Why does the resistance of an LDR decrease as light intensity increases?", "Light gives energy to electrons in the semiconductor, freeing more charge carriers; more carriers mean higher conductivity and lower resistance."),
("E-23", "medium", "Explain how a potentiometer compares the emfs of two cells.", "Find balancing lengths l₁ and l₂ on the uniform wire for each cell (no current through galvanometer). Since potential drop ∝ length, E₁/E₂ = l₁/l₂."),
], ERQ=[
("E-20", "hard", "State Kirchhoff's rules. In a two-loop circuit, a 12 V cell in series with 2 Ω and a 6 V cell in series with 4 Ω are connected in parallel (positive terminals joined) across a 6 Ω resistor. Find the current through each resistor.", "Junction: ΣI in = ΣI out (charge). Loop: Σemf = ΣIR (energy). Let I₁ (2 Ω), I₂ (4 Ω), I₃ = I₁ + I₂ (6 Ω): 12 = 2I₁ + 6(I₁ + I₂); 6 = 4I₂ + 6(I₁ + I₂). Solving: I₁ ≈ 1.91 A, I₂ ≈ −0.55 A (flows into the 6 V cell, charging it), I₃ ≈ 1.36 A."),
("E-23", "medium", "Describe the Wheatstone bridge and derive its balance condition. How is it used to find an unknown resistance?", "Four resistors P, Q, R, X in a diamond with a galvanometer across the middle and a cell across the other diagonal. At balance no current flows in the galvanometer, so the potential at both middle points is equal: P/Q = R/X ⇒ X = QR/P. Adjust R until the galvanometer reads zero."),
])

U[12] = dict(MCQ=[
("E-33", "medium", "The frequency of a cyclotron does NOT depend on the particle's:", ["Speed", "Charge", "Mass", "Magnetic flux density"], "f = qB/2πm."),
("E-33", "easy", "Which moving particle is NOT deflected by a magnetic field?", ["Neutron", "Proton", "Electron", "Positron"], "No charge."),
("E-30", "medium", "A 0.4 m wire carrying 2 A at right angles to a 0.5 T field experiences a force of:", ["0.4 N", "0.2 N", "1.6 N", "4 N"], "BIL."),
("E-41", "medium", "A 100-turn coil has a flux change of 0.02 Wb in 0.1 s. The induced emf is:", ["20 V", "2 V", "0.2 V", "200 V"], "NΔΦ/Δt."),
], SRQ=[
("E-38", "medium", "Express magnetic flux as a dot product of B and area. When is it maximum and zero?", "Φ = B·A = BA cos θ, θ being the angle between B and the area vector (normal). Maximum (BA) when B is perpendicular to the surface (θ = 0); zero when B is parallel to the surface (θ = 90°)."),
("E-43", "medium", "On what principle does a seismometer work? Explain briefly.", "Electromagnetic induction: ground motion moves a coil relative to a magnet (or vice versa); the changing flux induces an emf proportional to the speed of vibration, which is recorded."),
("E-32", "medium", "How can a magnetic field separate the isotopes of hydrogen?", "Ions with the same charge and speed move in circles of radius r = mv/(qB); heavier isotopes (deuterium, tritium) have larger radii, so they land at different positions (mass spectrometer)."),
("E-41", "easy", "State Faraday's law and Lenz's law.", "Faraday: induced emf equals the rate of change of flux linkage, ε = −NΔΦ/Δt. Lenz: the induced current flows in a direction that opposes the change producing it."),
], ERQ=[])

U[13] = dict(MCQ=[
("F-04", "easy", "The special theory of relativity was formulated by:", ["Albert Einstein", "Isaac Newton", "Max Planck", "Ernest Rutherford"], "1905."),
("F-05", "medium", "A clock moving at 0.8c is observed to run:", ["Slower by a factor 5/3", "Faster", "At the same rate", "Backwards"], "Time dilation."),
("F-02", "easy", "A frame of reference that is not accelerating is called:", ["Inertial frame", "Non-inertial frame", "Rotating frame", "Absolute frame"], "Newton's laws hold."),
], SRQ=[
("F-05", "medium", "A rod is 10 m long at rest. Find its length when it moves at 0.6c along its length.", "L = L₀√(1 − v²/c²) = 10 × 0.8 = 8 m."),
("F-03", "easy", "State the two postulates of special relativity.", "The laws of physics are the same in all inertial frames; the speed of light in vacuum is the same for all observers, regardless of the motion of the source or observer."),
("F-05", "medium", "Find the mass of a particle moving at 0.6c if its rest mass is m₀.", "m = m₀/√(1 − 0.36) = m₀/0.8 = 1.25 m₀."),
], ERQ=[
("F-05", "medium", "Describe (a) mass variation (b) length contraction (c) time dilation in special relativity, giving formulas.", "(a) m = m₀/√(1 − v²/c²): mass increases with speed. (b) L = L₀√(1 − v²/c²): length along motion shortens. (c) t = t₀/√(1 − v²/c²): moving clocks run slow; e.g. at 0.8c, 6 s proper time is observed as 10 s."),
])

U[14] = dict(MCQ=[
("F-16", "medium", "The lepton number of a muon is:", ["+1", "−1", "+½", "0"], "Lepton."),
("F-12", "medium", "A proton is made of:", ["Two up quarks and one down quark", "One up and two down quarks", "Three up quarks", "An electron and a neutrino"], "uud."),
("F-17", "medium", "The force carrier of the strong nuclear force is the:", ["Gluon", "Photon", "W boson", "Graviton"], "Strong force."),
], SRQ=[
("F-17", "medium", "Give three differences between gluons and photons.", "Gluons carry the strong force, photons the electromagnetic force; gluons carry colour charge and interact with each other, photons are uncharged; gluons act only within hadrons (short range), photons have infinite range."),
("F-12", "easy", "What are quarks? Give the charges of up and down quarks.", "Fundamental particles that make up hadrons; up quark +⅔e, down quark −⅓e."),
("F-11", "easy", "Distinguish between hadrons and leptons.", "Hadrons are made of quarks and feel the strong force (protons, neutrons, mesons); leptons are fundamental and do not feel the strong force (electrons, muons, neutrinos)."),
], ERQ=[
("F-13", "medium", "Define a quark and explain the quark family (six flavours, charges, and how quarks combine into baryons and mesons).", "Quarks are fundamental particles with fractional charge that make up hadrons. Six flavours: up, charm, top (+⅔e) and down, strange, bottom (−⅓e), each with an antiquark. Baryons are three quarks (proton uud, neutron udd); mesons are a quark-antiquark pair (pion). Quarks are held by gluons and are never found alone."),
])

# 50% MCQ pattern (2026): extra straight and situation-based MCQs, extra ERQs
from fb_ph11_more import MORE, SCEN, ERQX
for _u in U:
    U[_u]["MCQ"] = U[_u]["MCQ"] + MORE.get(_u, [])
    U[_u]["MCQS"] = SCEN.get(_u, [])
    U[_u]["ERQ"] = U[_u]["ERQ"] + ERQX.get(_u, [])
