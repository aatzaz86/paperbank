# -*- coding: utf-8 -*-
"""Class 12 Physics (Punjab) - the book's END-OF-CHAPTER EXERCISE, chapters 13-14. See physics12_exercise_helpers.py.
Exercise pages (printed): ch13 p. 12-14 (MCQ 13.1 p. 12; MCQ 13.2-13.8 and Short p. 13; CRQ, Comprehensive, Numerical p. 14);
ch14 p. 39-41 (MCQ p. 39; Short, CRQ, Comprehensive 14.1-14.5 p. 40; Comprehensive 14.6 and Numerical p. 41).
Left out: none.
Misprints fixed: MCQ 13.3 option letters printed (a) (b) (b) (c); MCQ 13.6 "hard sphere" -> "hard spheres"; Short 14.8 "shock observers" -> "shock absorbers"; Short 13.8 "a start" -> "a star";
Comprehensive 13.3 "distributions law" -> "distribution law"; CRQ 14.6 "the the Earth" -> "the Earth"; Numerical 14.4 the scan reads
"A 80 kg body" - the mass is 8.0 kg (only 8 kg gives the book's 1.3 s, 3.0 m s⁻², 1.4 m s⁻¹, 7.6 J).
Book answers: Numerical 14.6 the book's 0.2 m ignores the extra fall through the compression x; with mg(h + x) = ½kx² it is
0.23 m (both given). Numerical 13.6 the book prints "2.94 × 10^? N on mass m" (exponent unclear in the scan); (4/3)πGρr gives
2.93 × 10² N per kg, GM/r² with the given mass gives 2.7 × 10² N per kg (both given). All other book answers check.
Duplicates (X): MCQ 13.2, 13.5; Short 13.1-13.6; CRQ 13.1, 13.2, 13.4, 13.5; Comprehensive 13.1, 13.3, 13.5; Numerical 13.1-13.4;
Short 14.1, 14.3, 14.8; CRQ 14.1, 14.3; Comprehensive 14.1, 14.3.
ALP number vs topic: fits (removed topic 13.6 Stellar evolution): MCQ 13.7, 13.8; Short 13.8; Comprehensive 13.4, 13.6;
Numerical 13.6; ch14: Short 14.5 (sharpness of resonance, 14.11), Comprehensive 14.2 (SHM and circular motion, 14.4).
Possible number mismatch (ALP lists the number but the item is on a live topic): Short 13.7 (Boyle's law by kinetic theory),
CRQ 13.3 (temperature change of a gas), CRQ 13.4 (boiling water without heating), Numerical 13.5 (rms speed of electrons);
MCQ 14.8 (energy ∝ amplitude²), Short 14.7 (restoring force), CRQ 14.4 (length of tower by pendulum), CRQ 14.5 (period of a
loaded spring), Numerical 14.1 (SHM a and v), 14.3 (energy of compressed spring), 14.4 (SHM of a body on a spring).
Removed-topic items the ALP does not list: none."""
exec(open("scripts/drafts/physics12_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 13: Thermal Physics (exercise p. 12-14)
 M(13, 1, 12, "13.2", "Which condition is necessary for most gases to behave nearly ideally?",
   ["Low temperature and low pressure", "High temperature and low pressure", "Constant temperature and low pressure",
    "High temperature and constant pressure"], 1,
   "At high temperature and low pressure molecules are far apart and intermolecular forces are negligible."),
 X("MCQ", 13, 2, "13.4", "The rms speed of a gas is 300 m s⁻¹. If its absolute temperature is halved and molecular mass doubled, the rms speed becomes:"),
 M(13, 3, 13, "13.4", "The rms speed of the gas at 27 °C is v. If temperature of the gas is raised to 327 °C, the rms speed of the gas is:",
   ["v", "v/√2", "v√2", "3v"], 2, "v ∝ √T: T goes from 300 K to 600 K, so v becomes √2 v."),
 M(13, 4, 13, "13.4", "Ratio of the rms velocities of O₂ and H₂ at equal temperature will be:",
   ["1:1", "1:4", "2:1", "4:1"], 1, "v ∝ 1/√M: √(2/32) = 1/4."),
 X("MCQ", 13, 5, "13.3", "A gas of density 6 kg m⁻³ has pressure 3.2 × 10⁵ N m⁻². Its rms speed is:"),
 M(13, 6, 13, "13.2", "Which statement is not the statement of kinetic theory of gases?",
   ["Molecules interact during collisions", "Molecules are in continuous random motion", "Collisions are of short duration",
    "Molecules are tiny hard spheres undergoing inelastic collisions"], 3,
   "Kinetic theory assumes perfectly elastic collisions."),
 M(13, 7, 13, "13.6", "Which equation ensures that a star remains stable against gravitational collapse?",
   ["Mass continuity equation", "Energy gravitational equation", "Hydrostatic equilibrium equation", "Energy transport equation"], 2,
   "Hydrostatic equilibrium: the outward pressure gradient balances gravity at every radius."),
 M(13, 8, 13, "13.6", "What happens to a star when its gravitational force becomes greater than its internal pressure?",
   ["The star expands and becomes a red giant", "The star contracts and its core temperature increases",
    "The star remains stable with no changes", "Nuclear fusion stops immediately"], 1,
   "Gravity wins, so the star contracts; the compression heats the core."),
 X("Short", 13, 1, "13.4", "Do all gases have the same average translational kinetic energy at the same temperature? Justify your answer."),
 X("Short", 13, 2, "13.4", "A vessel contains a mixture of two different gases. Will the mean kinetic energy per molecule of both gases be equal? Explain."),
 X("Short", 13, 3, "13.3", "If the density of a gas is doubled keeping other factors unchanged, what is the effect on its pressure?"),
 X("Short", 13, 4, "13.3", "A gas enclosed in a container is heated. What is the effect on the pressure?"),
 X("Short", 13, 5, "13.4", "The number of molecules of a gas in a container is doubled. What is the effect on the rms speed?"),
 X("Short", 13, 6, "13.4", "Why is it not possible to increase the temperature of a gas while keeping its volume and pressure constant?"),
 S(13, 7, 13, "13.3", "On reducing the volume of a gas at constant temperature, the pressure of the gas increases. Explain briefly on the basis of kinetic theory of gases.",
   "At constant temperature the mean speed of the molecules stays the same, but in a smaller volume there are more molecules per unit volume "
   "and they have less distance to travel between walls. So they strike the walls more often, the rate of change of momentum per unit area "
   "increases and the pressure rises (P = ⅓(N/V)m<v²>, so P ∝ 1/V: Boyle's law)."),
 S(13, 8, 14, "13.6", "How does the balance between gravitational force and internal pressure determine whether a star expands or contracts during its evolution?",
   "Gravity pulls the star's matter inward while the gas and radiation pressure from the hot core pushes outward. If they balance "
   "(hydrostatic equilibrium) the star is stable; if gravity is stronger the star contracts and heats up; if the internal pressure is "
   "stronger the star expands (e.g. into a red giant)."),
 X("CRQ", 13, 1, "13.4", "What will be the kinetic energy of gas molecules near absolute zero? Explain."),
 X("CRQ", 13, 2, "13.4", "What is the average kinetic energy of oxygen and nitrogen molecules in a room at room temperature?"),
 C(13, 3, 14, "13.4", "Consider a gas enclosed in a sealed container. By what factor does the gas temperature change if: (a) the volume and pressure are both doubled? (b) the volume is halved and the pressure is tripled?",
   "For a fixed amount of gas PV = nRT, so T ∝ PV. (a) PV becomes 2 × 2 = 4 times, so the temperature becomes 4 times. "
   "(b) PV becomes ½ × 3 = 3/2 times, so the temperature becomes 1.5 times."),
 X("CRQ", 13, 4, "13.4", "Is it possible to boil water at room temperature without heating? Explain."),
 X("CRQ", 13, 5, "13.1", "Explain how a drop of ink in a beaker of water behaves."),
 X("Comprehensive", 13, 1, "13.3", "Derive the expression for the pressure exerted by a gas on the walls of its container, P = ⅓ρ<v²>."),
 D(13, 2, 14, "13.4", "Write the expression for rms speed, and most probable speed of a gas molecule.",
   "Root-mean-square speed: the square root of the mean of the squares of the molecular speeds, v_rms = √<v²> = √[(v₁² + v₂² + ... + v_N²)/N].\n"
   "From P = ⅓ρ<v²>: v_rms = √(3P/ρ).\n"
   "From ½m<v²> = (3/2)k_BT: v_rms = √(3k_BT/m) = √(3RT/M), where m is the mass of one molecule, M the molar mass and R = N_A k_B.\n"
   "Most probable speed: the speed possessed by the largest number of molecules (the peak of the Maxwell-Boltzmann speed distribution), "
   "v_p = √(2k_BT/m) = √(2RT/M).\n"
   "Mean (average) speed: v_avg = √(8k_BT/πm).\n"
   "Comparison: v_p : v_avg : v_rms = √2 : √(8/π) : √3 ≈ 1 : 1.13 : 1.22, so v_p < v_avg < v_rms. All three increase as √T and decrease as "
   "1/√M; e.g. at the same temperature hydrogen molecules move 4 times faster than oxygen molecules."),
 X("Comprehensive", 13, 3, "13.5", "Explain the Boltzmann distribution law on the basis of statistical physics."),
 D(13, 4, 14, "13.6", "Describe the pressure role on the neutron star.",
   "A neutron star is the collapsed core (about 10-20 km across, 1.4-3 solar masses) left after a supernova of a massive star. "
   "Its enormous gravity tries to crush it further; what holds it up is pressure.\n"
   "1. Thermal gas pressure is no longer enough: the core has used up its nuclear fuel.\n"
   "2. During the collapse electrons are forced into protons (p + e⁻ → n + ν), so the star is made mostly of neutrons packed to nuclear density "
   "(about 10¹⁷ kg m⁻³; a teaspoon has a mass of billions of kilograms).\n"
   "3. Neutrons obey the Pauli exclusion principle: no two can occupy the same quantum state. Squeezed together they fill higher and "
   "higher momentum states and exert neutron degeneracy pressure, which does not depend on temperature.\n"
   "4. Equilibrium: degeneracy pressure (helped by the strong nuclear repulsion at very short range) balances gravity, P_internal = P_gravity "
   "(P_g ≈ GM²/R⁴), so the star is stable.\n"
   "5. If the mass exceeds about 3 solar masses (the Tolman-Oppenheimer-Volkoff limit), even neutron degeneracy pressure cannot resist gravity "
   "and the star collapses into a black hole.\n"
   "The collapse also squeezes the magnetic field lines together, giving rapidly rotating neutron stars (pulsars) very strong fields."),
 X("Comprehensive", 13, 5, "13.4", "Show that the temperature of an ideal gas is a direct measure of the average translational kinetic energy of its molecules."),
 D(13, 6, 14, "13.6", "Explain stellar evolution in terms of the balance between gravitational pressure and internal pressure, and how stellar mass determines whether a star ends as white dwarf, neutron star or black hole.",
   "A star's life is a contest between gravity (pulling matter inward, P_g ≈ GM²/R⁴) and internal pressure (gas and radiation pressure "
   "pushing outward).\n"
   "1. Birth: a nebula of gas and dust contracts under gravity; contraction heats it into a protostar.\n"
   "2. Main sequence: when the core reaches about 10⁷ K, hydrogen fuses into helium. The energy released keeps the internal pressure equal to "
   "gravity (hydrostatic equilibrium), so the star is stable for most of its life.\n"
   "3. Red giant / supergiant: when core hydrogen runs out, the core contracts and heats, while the outer layers expand and cool. Heavier "
   "elements may fuse in the core.\n"
   "4. The end depends on the mass:\n"
   "(a) Low-mass stars (like the Sun, core below about 1.4 solar masses, the Chandrasekhar limit): the outer layers drift off as a planetary "
   "nebula; the core is held up by electron degeneracy pressure and becomes a white dwarf.\n"
   "(b) Massive stars (about 8-20 solar masses): the iron core collapses, giving a supernova; electrons and protons combine into neutrons and "
   "neutron degeneracy pressure supports the remnant, a neutron star (about 1.4-3 solar masses).\n"
   "(c) Very massive stars (remnant above about 3 solar masses): no pressure can stop the collapse; the core becomes a black hole, from which "
   "not even light escapes.\n"
   "So the star expands when internal pressure exceeds gravity and contracts when gravity exceeds internal pressure, and its mass decides "
   "which pressure (if any) finally stops the collapse."),
 X("Numerical", 13, 1, "13.3", "Calculate the rms velocity of hydrogen molecules at STP. Density of hydrogen at STP = 8.957 × 10⁻² kg m⁻³ (P = 1.013 × 10⁵ Pa)."),
 X("Numerical", 13, 2, "13.3", "Find the pressure of oxygen gas at 0 °C if its density is 1.44 kg m⁻³ and rms speed is 456.4 m s⁻¹."),
 X("Numerical", 13, 3, "13.4", "At what temperature will the rms speed of gas molecules be three times its value at STP?"),
 X("Numerical", 13, 4, "13.4", "A gas at 80 °C has pressure 5 × 10⁻¹⁰ N m⁻². Find the number of molecules per cubic metre. (k_B = 1.38 × 10⁻²³ J K⁻¹)"),
 N(13, 5, 14, "13.4", "The temperature and pressure in the Sun's atmosphere are 2.00 × 10⁶ K and 0.0300 Pa respectively. Calculate the rms speed of free electrons (mass of the electron = 9.11 × 10⁻³¹ kg). (k_B = 1.38 × 10⁻²³ J K⁻¹)",
   "v_rms = √(3k_BT/m) (the pressure is not needed)\n"
   "= √(3 × 1.38 × 10⁻²³ J K⁻¹ × 2.00 × 10⁶ K / 9.11 × 10⁻³¹ kg)\n"
   "= √(9.09 × 10¹³) m s⁻¹ = 9.5 × 10⁶ m s⁻¹."),
 N(13, 6, 14, "13.6", "A star has a mass enclosed within radius r equal to 2.0 × 10³⁰ kg, density 1500 kg m⁻³ and radius 7.0 × 10⁸ m. Calculate the gravitational force inside the star. (G = 6.67 × 10⁻¹¹ N m² kg⁻²)",
   "Gravitational force on a mass m at radius r inside the star: F = GM(r)m/r², with M(r) = (4/3)πr³ρ, so F = (4/3)πGρr·m.\n"
   "Using the density: F/m = (4/3) × 3.14 × 6.67 × 10⁻¹¹ × 1500 × 7.0 × 10⁸ = 2.93 × 10² N kg⁻¹, i.e. F ≈ 2.9 × 10² m N "
   "(book: 2.94 × 10² N on mass m).\n"
   "Using the given mass: F/m = GM/r² = 6.67 × 10⁻¹¹ × 2.0 × 10³⁰ / (7.0 × 10⁸)² = 2.7 × 10² N kg⁻¹ "
   "(the two data are only roughly consistent).", diff="hard"),

 # ---- Chapter 14: Simple Harmonic Motion (exercise p. 39-41)
 M(14, 1, 39, "14.3", "While determining time period of simple pendulum, we keep the amplitude:",
   ["large", "small", "maximum", "zero"], 1, "T = 2π√(l/g) holds only for small amplitude (sin θ ≈ θ)."),
 M(14, 2, 39, "14.2", "In simple harmonic motion, the acceleration of a body is zero, when:",
   ["velocity is zero", "displacement is zero", "both velocity and displacement are zero", "both velocity and displacement are maximum"], 1,
   "a = −ω²x, so a = 0 at x = 0 (the mean position)."),
 M(14, 3, 39, "14.3", "If a tunnel is bored through the centre of Earth and a stone is dropped into it, then:",
   ["stone will stop at the centre of Earth", "stone will move out from other side of the tunnel", "stone will perform S.H.M.",
    "none of these"], 2, "Inside the Earth g ∝ distance from the centre and is directed towards it, so the motion is SHM."),
 M(14, 4, 39, "14.2", "Which of the following variables has zero value at the extreme position in S.H.M?",
   ["Acceleration", "Speed", "Displacement", "Angular frequency"], 1, "At the extreme position the body momentarily stops."),
 M(14, 5, 39, "14.2", "Which of the following force is responsible for S.H.M?",
   ["Applied force", "Frictional force", "Restoring force", "Elastic force"], 2, "SHM needs a restoring force F = −kx."),
 M(14, 6, 39, "14.2", "The velocity of a particle moving with S.H.M at the mean position is:",
   ["zero", "minimum", "maximum", "none of these"], 2, "v = ω√(x₀² − x²) is maximum (ωx₀) at x = 0."),
 M(14, 7, 39, "14.3", "A child swinging on a swing in sitting position, stands up, then time period of the swing will:",
   ["increase", "decrease", "remain same", "become zero"], 1,
   "Standing raises the centre of mass, shortening the effective length, so T = 2π√(l/g) decreases."),
 M(14, 8, 39, "14.7", "The total energy of a particle executing S.H.M is proportional to:",
   ["frequency of oscillation", "velocity of motion", "amplitude of motion", "square of amplitude of motion"], 3, "E = ½kx₀² ∝ x₀²."),
 M(14, 9, 39, "14.3", "The period of simple pendulum increases how many times if its length is doubled?",
   ["√2 times", "2 times", "4 times", "8 times"], 0, "T ∝ √l, so doubling l multiplies T by √2."),
 X("Short", 14, 1, "14.2", "Define simple harmonic motion and write its equation."),
 S(14, 2, 40, "14.2", "State the basic conditions for frictionless system to execute simple harmonic motion.",
   "(i) A restoring force must act on the body when it is displaced from its mean (equilibrium) position. (ii) This force (and the "
   "acceleration) must be directly proportional to the displacement and always directed towards the mean position: F = −kx, a = −ω²x. "
   "(iii) The system must have inertia (mass) so that it overshoots the mean position."),
 X("Short", 14, 3, "14.8", "Distinguish between free and forced oscillations."),
 S(14, 4, 40, "14.3", "Why we cannot construct an ideal simple pendulum? Explain briefly.",
   "An ideal simple pendulum needs a point mass (the whole mass concentrated at a point) hung by a weightless, inextensible string from a "
   "frictionless support, swinging without air resistance. No real bob is a point, every string has mass and stretches, and friction and air "
   "resistance always act, so an ideal simple pendulum can only be approximated."),
 S(14, 5, 40, "14.11", "How does sharpness of resonance occur?",
   "Sharpness of resonance depends on damping. When damping is small, the amplitude rises steeply to a large value only very close to the "
   "natural frequency and falls off quickly on either side, giving a sharp resonance peak. With large damping the peak is low and broad, "
   "so the resonance is flat."),
 S(14, 6, 40, "14.3", "What would happen to the time period if the Earth suddenly stop rotating?",
   "The Earth's rotation reduces the effective g (except at the poles) because part of gravity provides the centripetal force. If the rotation "
   "stopped, g would increase slightly (most at the equator, unchanged at the poles), so the period T = 2π√(l/g) of a pendulum would decrease "
   "slightly."),
 S(14, 7, 40, "14.2", "What is restoring force? What provides restoring force for simple harmonic oscillator in the following cases? (i) Simple pendulum (ii) Spring",
   "Restoring force is the force that always pulls a displaced body back towards its mean position and is proportional to the displacement "
   "(F = −kx). (i) Simple pendulum: the component of the bob's weight along the arc, mg sin θ. (ii) Spring: the elastic force of the "
   "stretched or compressed spring, F = −kx (Hooke's law)."),
 X("Short", 14, 8, "14.9", "What role do shock absorbers play in vehicles on a bumpy road?"),
 X("CRQ", 14, 1, "14.10", "Why are soldiers asked to break step while crossing a bridge?"),
 C(14, 2, 40, "14.3", "A girl is swinging in the sitting position. Describe, how will the period of swing be changed if she stands up?",
   "The swing acts as a simple pendulum whose length is the distance from the support to the centre of mass. When the girl stands up, "
   "her centre of mass rises, so the effective length l decreases. Since T = 2π√(l/g), the period of the swing decreases."),
 X("CRQ", 14, 3, "14.3", "Will a pendulum that keeps correct time at Karachi be accurate at Murree or at the top of Mount Everest? Explain."),
 C(14, 4, 40, "14.3", "A wire hangs from a dark high tower so that its upper end is not visible. How can we determine the length of a tower?",
   "Tie a heavy bob to the lower end of the wire so that it forms a simple pendulum, set it swinging with a small amplitude and measure "
   "its time period T with a stop watch (time several oscillations). Then from T = 2π√(l/g), the length l = gT²/4π², which gives the height "
   "of the point of suspension, i.e. the height of the tower."),
 C(14, 5, 40, "14.3", "Will the period of a vibrating spring increase, decrease or remain constant by addition of more mass? Explain.",
   "The period of a mass-spring system is T = 2π√(m/k). Adding more mass increases m while k stays the same, so the period increases "
   "(T ∝ √m; e.g. four times the mass doubles the period)."),
 C(14, 6, 40, "14.3", "Can a simple pendulum vibrate at centre of the Earth? Explain.",
   "No. At the centre of the Earth g = 0, so the bob has no weight and there is no restoring force (mg sin θ = 0). From T = 2π√(l/g), "
   "T becomes infinite, i.e. the pendulum does not oscillate."),
 X("Comprehensive", 14, 1, "14.3", "Show that the motion of a mass attached to a horizontal spring is SHM and derive its time period."),
 D(14, 2, 40, "14.4", "Show that motion of the projection of a particle moving around a circle with constant speed is S.H.M and derive a relation for its instantaneous velocity.",
   "Let a particle P move anticlockwise round a circle of radius x₀ with constant angular speed ω, starting on the x-axis. After time t the "
   "radius OP makes angle θ = ωt with the x-axis. Let Q be the foot of the perpendicular from P on the diameter (the projection).\n"
   "Displacement: x = OQ = x₀ cos θ = x₀ cos ωt.\n"
   "Acceleration: P has centripetal acceleration a_c = ω²x₀ towards O. Its component along the diameter is the acceleration of Q: "
   "a = −ω²x₀ cos ωt = −ω²x.\n"
   "Since a ∝ −x (proportional to displacement and directed towards the mean position O), the projection Q executes SHM with amplitude x₀, "
   "angular frequency ω and period T = 2π/ω.\n"
   "Instantaneous velocity: P has speed v₀ = ωx₀ along the tangent. Its component parallel to the diameter is the velocity of Q: "
   "v = −v₀ sin θ = −ωx₀ sin ωt. Since sin θ = √(x₀² − x²)/x₀, the magnitude is v = ω√(x₀² − x²).\n"
   "At the mean position (x = 0) v = ωx₀ (maximum); at the extreme positions (x = ±x₀) v = 0."),
 X("Comprehensive", 14, 3, "14.3", "Show that the motion of a simple pendulum is SHM for small amplitude and derive its time period."),
 D(14, 4, 40, "14.7", "Derive expressions for K.E. and P.E. of the mass-spring system executing S.H.M. Also prove that its total energy remains same.",
   "Consider a mass m on a spring of constant k, oscillating with amplitude x₀ and angular frequency ω = √(k/m).\n"
   "P.E.: the work done to stretch the spring by x against the average force ½kx is P.E. = ½kx².\n"
   "K.E.: the velocity at displacement x is v = ω√(x₀² − x²), so K.E. = ½mv² = ½mω²(x₀² − x²) = ½k(x₀² − x²) (using mω² = k).\n"
   "Total energy: E = K.E. + P.E. = ½k(x₀² − x²) + ½kx² = ½kx₀².\n"
   "Since k and x₀ are constant, the total energy is the same at every point of the motion (for no friction).\n"
   "At the mean position (x = 0): P.E. = 0, K.E. = ½kx₀² (maximum). At the extreme positions (x = ±x₀): K.E. = 0, P.E. = ½kx₀² (maximum). "
   "In between, energy changes from one form to the other; K.E. = P.E. at x = x₀/√2. The total energy is proportional to the square of "
   "the amplitude."),
 D(14, 5, 40, "14.10", "Explain resonance. Give some of its advantages and disadvantages.",
   "Resonance: when a system is driven by a periodic force whose frequency equals its natural frequency, it absorbs energy most efficiently "
   "and oscillates with maximum amplitude. This is resonance. Example: a child on a swing pushed at the swing's natural frequency goes "
   "higher and higher; a pendulum of equal length set swinging by another on the same rod (Barton's pendulums).\n"
   "The amplitude at resonance is limited by damping: small damping gives a large, sharp resonance.\n"
   "Advantages (uses): tuning a radio or TV to a station (electrical resonance of an LC circuit); microwave ovens (water molecules absorb "
   "energy at their resonant frequency); musical instruments (air columns and strings resonate); magnetic resonance imaging (MRI); "
   "quartz crystal oscillators in clocks; swings.\n"
   "Disadvantages (dangers): bridges can collapse if wind or marching feet drive them at their natural frequency (Tacoma Narrows bridge, "
   "1940), so soldiers break step on bridges; machines and buildings can vibrate destructively (earthquakes); glass can shatter at a "
   "resonant sound; loose parts of vehicles rattle at certain speeds."),
 D(14, 6, 41, "14.5", "Discuss physical significance of phase in simple harmonic motion, and explain how does it relate to timing and synchronization of oscillation?",
   "In SHM x = x₀ sin(ωt + φ). The angle θ = ωt + φ is the phase; φ is the initial phase (phase constant) at t = 0.\n"
   "Significance: the phase gives, at any instant, the complete state of the oscillation: displacement x = x₀ sin θ, velocity "
   "v = ωx₀ cos θ and direction of motion. E.g. θ = 0: at the mean position moving outward; θ = π/2: at the positive extreme, at rest; "
   "θ = π: at the mean position moving the other way. One complete oscillation corresponds to a phase change of 2π.\n"
   "Timing: phase changes uniformly with time, θ = ωt + φ, so a phase of 2π corresponds to one period T; a phase difference Δφ corresponds "
   "to a time difference Δt = (Δφ/2π)T. Thus phase is a measure of where in its cycle an oscillator is, i.e. of timing.\n"
   "Synchronization: two oscillators of the same frequency are in phase (Δφ = 0, 2π, ...) when they reach the same position in the same "
   "direction at the same time; they are out of phase (Δφ = π) when they move opposite to each other. Keeping a constant phase difference "
   "keeps oscillators synchronized: e.g. pendulum clocks, the AC generators of a power grid, coherent light sources for interference, "
   "resonance (driving force in step with the motion) and the two pendulums in Barton's experiment."),
 N(14, 1, 41, "14.2", "A body is executing S.H.M of amplitude 0.05 m and frequency 10 Hz. Find the value of (a) acceleration (b) velocity.",
   "ω = 2πf = 2π × 10 = 62.8 rad s⁻¹.\n"
   "(a) Maximum acceleration a = ω²x₀ = (62.8)² × 0.05 = 197 m s⁻².\n"
   "(b) Maximum velocity v = ωx₀ = 62.8 × 0.05 = 3.14 m s⁻¹."),
 N(14, 2, 41, "14.3", "A mass of 0.5 kg is suspended from a spring. The spring is stretched 0.098 m. Find: (i) the period of oscillation of mass when it is given a small displacement. (ii) frequency of oscillation of spring. (g = 9.8 m s⁻²)",
   "k = mg/x = (0.5 × 9.8)/0.098 = 50 N m⁻¹.\n"
   "(i) T = 2π√(m/k) = 2π√(0.5/50) = 2π × 0.1 = 0.628 s.\n"
   "(ii) f = 1/T = 1/0.628 = 1.59 Hz."),
 N(14, 3, 41, "14.7", "A ball of mass 0.5 kg is attached to an elastic spring. The spring is compressed by 10 cm by a force of 45 N. Calculate the energy stored in the spring. What will be the maximum velocity of the ball if the compressing force is suddenly removed?",
   "k = F/x = 45/0.10 = 450 N m⁻¹.\n"
   "Energy stored E = ½kx² = ½ × 450 × (0.10)² = 2.25 J.\n"
   "All of it becomes K.E. at the mean position: ½mv² = 2.25 J, so v = √(2 × 2.25/0.5) = √9 = 3 m s⁻¹."),
 N(14, 4, 41, "14.7", "A 8.0 kg body executes S.H.M with amplitude 30 cm. The restoring force is 60 N, when the displacement is 30 cm. Find: (i) time period (ii) acceleration, speed, K.E. and P.E. when displacement is 12 cm.",
   "k = F/x = 60/0.30 = 200 N m⁻¹; ω = √(k/m) = √(200/8.0) = 5 rad s⁻¹.\n"
   "(i) T = 2π/ω = 2π/5 = 1.26 s ≈ 1.3 s.\n"
   "(ii) At x = 0.12 m: a = kx/m = 200 × 0.12/8.0 = 3.0 m s⁻²;\n"
   "v = ω√(x₀² − x²) = 5√(0.09 − 0.0144) = 1.37 m s⁻¹ ≈ 1.4 m s⁻¹;\n"
   "K.E. = ½mv² = ½ × 8.0 × 1.89 = 7.6 J;\n"
   "P.E. = ½kx² = ½ × 200 × (0.12)² = 1.44 J (total ½kx₀² = 9.0 J).", diff="hard"),
 N(14, 5, 41, "14.3", "What should be the length of a simple pendulum whose time period is one second? What is its frequency? (g = 9.8 m s⁻²)",
   "T = 2π√(l/g), so l = gT²/4π² = 9.8 × 1²/(4 × 3.14²) = 0.248 m ≈ 0.25 m.\n"
   "f = 1/T = 1/1 s = 1 Hz."),
 N(14, 6, 41, "14.7", "A block of mass 5 kg is dropped from a height of 0.8 m onto a spring of spring constant 1960 N m⁻¹. Find the displacement through which the spring will be compressed. (g = 9.8 m s⁻²)",
   "Loss of P.E. of the block = energy stored in the spring.\n"
   "Neglecting the small extra fall during compression (book's method): mgh = ½kx², 5 × 9.8 × 0.8 = ½ × 1960 × x², 39.2 = 980x², "
   "x = √0.04 = 0.2 m.\n"
   "Taking the extra fall x into account: mg(h + x) = ½kx², 980x² − 49x − 39.2 = 0, x = 0.23 m."),
]

globals().update(split(ITEMS))
