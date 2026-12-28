# -*- coding: utf-8 -*-
"""KP (KPTBB) Physics Class 11 — English only. Written by PaperBank in our own words from the KPTBB Physics 11 textbook.
Format — MCQ: (sec, diff, q, [correct, w, w, w], why); SHORT: (sec, diff, q, ans); LONG: (sec, diff, part, q, ans).
All numerical answers recalculated with Python (g = 9.8 m s⁻²)."""

SECS = {
 "1.1": "Physical quantities and SI units", "1.2": "Errors and uncertainties", "1.3": "Significant figures",
 "1.4": "Dimensions of physical quantities",
 "2.1": "Basic concepts of vectors", "2.2": "Vector addition by rectangular components", "2.3": "Product of vectors",
 "2.4": "Torque", "2.5": "Equilibrium of forces",
 "3.1": "Displacement, velocity and acceleration", "3.2": "Newton's laws, momentum and impulse",
 "3.3": "Conservation of momentum and collisions", "3.4": "Force due to water flow and rocket propulsion",
 "3.5": "Projectile motion",
 "4.1": "Work", "4.2": "Power", "4.3": "Energy", "4.4": "Work–energy principle and conservation of energy",
 "5.1": "Angular motion", "5.2": "Centripetal force", "5.3": "Moment of inertia and angular momentum",
 "5.4": "Rotational kinetic energy", "5.5": "Artificial satellites and weightlessness",
 "6.1": "Viscous drag and Stokes' law", "6.2": "Fluid flow and equation of continuity",
 "6.3": "Bernoulli's equation and its applications",
 "7.1": "Simple harmonic motion", "7.2": "SHM and uniform circular motion", "7.3": "Simple pendulum",
 "7.4": "Energy conservation in SHM", "7.5": "Free and forced oscillations, resonance and damping",
 "8.1": "Progressive waves", "8.2": "Speed of sound in air", "8.3": "Superposition and beats",
 "8.4": "Stationary waves", "8.5": "Doppler effect",
 "9.1": "Wavefronts and Huygens' principle", "9.2": "Interference and Young's double-slit experiment",
 "9.3": "Interference in thin films and Newton's rings", "9.4": "Diffraction and diffraction grating",
 "9.5": "Polarization",
 "10.1": "Heat, work and internal energy", "10.2": "First law of thermodynamics and its applications",
 "10.3": "Molar specific heats of a gas", "10.4": "Heat engines, second law and Carnot engine", "10.5": "Entropy",
}

U = {}

# ───────────────────────── 1 Measurement ─────────────────────────
U[1] = dict(MCQ=[
 ("1.1", "easy", "Which of the following is a base quantity in the SI system?",
  ["Electric current", "Force", "Electric charge", "Pressure"],
  "Electric current, measured in ampere, is one of the seven SI base quantities."),
 ("1.1", "easy", "The SI unit of solid angle is the:",
  ["steradian", "radian", "degree", "square metre"],
  "Solid angle is measured in steradian (sr)."),
 ("1.3", "medium", "How many significant figures are there in 0.004060?",
  ["4", "3", "6", "7"],
  "Leading zeros are not significant; the digits 4, 0, 6 and the final 0 are."),
 ("1.2", "medium", "A length is recorded as 25.0 cm ± 0.5 cm. Its percentage uncertainty is:",
  ["2%", "0.5%", "5%", "0.2%"],
  "(0.5 / 25.0) × 100 = 2%."),
 ("1.4", "medium", "The dimensions of power are:",
  ["[ML²T⁻³]", "[ML²T⁻²]", "[MLT⁻²]", "[ML⁻¹T⁻²]"],
  "Power = work/time = [ML²T⁻²]/[T] = [ML²T⁻³]."),
 ("1.2", "hard", "The radius of a sphere is measured with an uncertainty of 1%. The percentage uncertainty in its volume is:",
  ["3%", "1%", "2%", "4%"],
  "V ∝ r³, so the percentage uncertainty in r is multiplied by 3."),
], SHORT=[
 ("1.2", "easy", "Distinguish between random error and systematic error.",
  "A random error makes repeated readings scatter on both sides of the true value; it arises from unpredictable changes "
  "(e.g. fluctuations in conditions or the observer's judgement) and is reduced by taking many readings and averaging. "
  "A systematic error shifts all readings in the same direction; it is caused by a faulty instrument, zero error or wrong "
  "method, and is removed by correcting the instrument or applying a correction, not by averaging."),
 ("1.3", "medium", "Multiply 2.3 by 4.567 and write the answer with the correct number of significant figures. State the rule you used.",
  "2.3 × 4.567 = 10.5041. In multiplication and division the answer must have as many significant figures as the "
  "quantity with the fewest significant figures. 2.3 has two significant figures, so the answer is rounded to 11 "
  "(i.e. 1.1 × 10¹)."),
 ("1.4", "medium", "Check the correctness of the equation v² = u² + 2aS using dimensions.",
  "[v²] = [LT⁻¹]² = [L²T⁻²]; [u²] = [L²T⁻²]; [2aS] = [LT⁻²][L] = [L²T⁻²] (the number 2 has no dimensions). "
  "Every term has the same dimensions [L²T⁻²], so the equation is dimensionally correct (homogeneous)."),
 ("1.2", "easy", "Differentiate between precision and accuracy of a measurement.",
  "Precision tells how small the absolute uncertainty is, i.e. how finely a quantity is measured; it depends on the least "
  "count of the instrument. Accuracy tells how close a measurement is to the true value and is judged by the fractional "
  "(or percentage) uncertainty. For example, 25.0 ± 0.1 cm is less precise than 1.25 ± 0.01 cm but more accurate, "
  "because its percentage uncertainty (0.4%) is smaller than 0.8%."),
], LONG=[
 ("1.4", "medium", "a", "State the principle of homogeneity of dimensions. Using dimensional analysis, derive a formula for the time period of a simple pendulum, assuming that it depends on the mass of the bob, the length of the pendulum and the acceleration due to gravity.",
  "Principle: a physical equation is correct only if the dimensions of every term on both sides are the same.\n"
  "Let T ∝ mᵃ lᵇ gᶜ, so T = k mᵃ lᵇ gᶜ, where k is a dimensionless constant.\n"
  "Dimensions: [T] = [M]ᵃ [L]ᵇ [LT⁻²]ᶜ = [Mᵃ L^(b+c) T^(−2c)].\n"
  "Comparing powers: M: a = 0; L: b + c = 0; T: −2c = 1 ⇒ c = −½, b = ½.\n"
  "So T = k l^½ g^(−½) = k√(l/g). Experiment gives k = 2π, so T = 2π√(l/g).\n"
  "Result: the period does not depend on the mass of the bob. Limitation: the method cannot give the value of k."),
 ("1.2", "hard", "b", "In an experiment to find g, the length of a simple pendulum is measured as 100.0 cm ± 0.1 cm and the time for 20 vibrations is 40.2 s ± 0.1 s. Calculate g and its uncertainty, using g = 4π²l/T².",
  "T = 40.2/20 = 2.01 s; uncertainty in T = 0.1/20 = 0.005 s.\n"
  "g = 4π² × 1.000 / (2.01)² = 9.77 m s⁻².\n"
  "% uncertainty in l = (0.1/100.0) × 100 = 0.1%; % uncertainty in T = (0.005/2.01) × 100 ≈ 0.25%.\n"
  "% uncertainty in g = 0.1% + 2 × 0.25% = 0.6%.\n"
  "Absolute uncertainty = 0.6% of 9.77 ≈ 0.06 m s⁻². Result: g = 9.77 ± 0.06 m s⁻²."),
])

# ───────────────────────── 2 Vectors and Equilibrium ─────────────────────────
U[2] = dict(MCQ=[
 ("2.1", "easy", "A vector of magnitude one that shows only direction is called a:",
  ["unit vector", "null vector", "position vector", "resultant vector"],
  "A unit vector has magnitude 1 and gives the direction of a vector."),
 ("2.2", "medium", "The x-component of a 20 N force acting at 30° to the x-axis is:",
  ["17.3 N", "10 N", "20 N", "11.5 N"],
  "Fx = F cos θ = 20 × cos 30° = 17.3 N."),
 ("2.3", "easy", "The scalar product of two perpendicular vectors is:",
  ["zero", "maximum", "equal to the product of their magnitudes", "negative"],
  "A · B = AB cos 90° = 0."),
 ("2.3", "medium", "The magnitude of A × B is equal to the:",
  ["area of the parallelogram formed by A and B", "area of the triangle formed by A and B",
   "projection of A on B", "sum of the magnitudes of A and B"],
  "|A × B| = AB sin θ, which is the area of the parallelogram with A and B as adjacent sides."),
 ("2.3", "medium", "The cross product î × ĵ is equal to:",
  ["k̂", "−k̂", "1", "zero"],
  "By the right-hand rule for unit vectors, î × ĵ = k̂."),
 ("2.4", "easy", "The SI unit of torque is:",
  ["N m", "N m⁻¹", "N s", "kg m s⁻¹"],
  "Torque = force × moment arm, so its unit is newton metre."),
 ("2.5", "medium", "A body is in complete equilibrium when:",
  ["ΣF = 0 and Στ = 0", "only ΣF = 0", "only Στ = 0", "its velocity increases uniformly"],
  "Both the first (no net force) and second (no net torque) conditions must hold."),
 ("2.2", "hard", "Two forces of 6 N and 8 N act on a body. Which of the following cannot be their resultant?",
  ["15 N", "2 N", "10 N", "14 N"],
  "The resultant of 6 N and 8 N lies between 2 N and 14 N."),
], SHORT=[
 ("2.1", "easy", "Can a component of a vector be greater than the vector itself? Explain.",
  "No. A rectangular component of a vector A is A cos θ or A sin θ. Since cos θ and sin θ are never greater than 1, "
  "a component can at most equal the magnitude of the vector (when θ = 0°), but can never be greater than it."),
 ("2.3", "medium", "Find the angle between the vectors A = 2î + 3ĵ and B = 3î − 2ĵ.",
  "A · B = (2)(3) + (3)(−2) = 6 − 6 = 0. Since A · B = AB cos θ and A, B are not zero, cos θ = 0, so θ = 90°. "
  "The two vectors are perpendicular."),
 ("2.4", "medium", "Define torque. On what factors does it depend? Why is the handle of a door fixed far from its hinges?",
  "Torque is the turning effect of a force, τ = r × F, with magnitude τ = rF sin θ. It depends on the magnitude of the "
  "force, the distance of its line of action from the axis (moment arm) and the angle between r and F. A handle far from "
  "the hinges gives a large moment arm, so a small force produces enough torque to open the door easily."),
 ("2.5", "medium", "State the second condition of equilibrium. Give an example of a body that satisfies the first condition of equilibrium but not the second.",
  "Second condition: the sum of all the torques acting on a body about any point must be zero (Στ = 0). Example: when two "
  "equal and opposite parallel forces (a couple) act on a steering wheel, the net force is zero (first condition met), "
  "but their torques add, so the wheel rotates and the second condition is not met."),
], LONG=[
 ("2.2", "medium", "a", "Explain how the resultant of a number of vectors is found by the method of rectangular components. Write expressions for the magnitude and direction of the resultant.",
  "1. Resolve each vector A₁, A₂, A₃, … into x- and y-components: Aₓ = A cos θ, A_y = A sin θ (θ measured from the +x-axis).\n"
  "2. Add the x-components: Rₓ = A₁ₓ + A₂ₓ + A₃ₓ + … ; add the y-components: R_y = A₁y + A₂y + A₃y + … .\n"
  "3. Magnitude of the resultant: R = √(Rₓ² + R_y²).\n"
  "4. Direction: φ = tan⁻¹|R_y / Rₓ|; the actual angle θ with the +x-axis depends on the quadrant: first quadrant θ = φ "
  "(Rₓ, R_y both +), second θ = 180° − φ (Rₓ −, R_y +), third θ = 180° + φ (both −), fourth θ = 360° − φ (Rₓ +, R_y −).\n"
  "5. In vector form R = Rₓ î + R_y ĵ."),
 ("2.5", "hard", "b", "A 10 kg block hangs at rest from two strings. One string makes an angle of 30° with the horizontal and the other makes 60° with the horizontal. Find the tension in each string. (g = 9.8 m s⁻²)",
  "Weight W = 10 × 9.8 = 98 N. Applying ΣFₓ = 0: T₁ cos 30° = T₂ cos 60° ⇒ T₂ = √3 T₁.\n"
  "ΣF_y = 0: T₁ sin 30° + T₂ sin 60° = 98 ⇒ 0.5T₁ + √3T₁(√3/2) = 98 ⇒ 2T₁ = 98.\n"
  "T₁ = 49 N (string at 30°), T₂ = √3 × 49 ≈ 84.9 N (string at 60°)."),
])

# ───────────────────────── 3 Forces and Motion ─────────────────────────
U[3] = dict(MCQ=[
 ("3.1", "easy", "The slope of a velocity–time graph gives:",
  ["acceleration", "displacement", "distance", "momentum"],
  "Slope = change in velocity / time = acceleration."),
 ("3.1", "medium", "A car starts from rest and accelerates uniformly at 2 m s⁻². The distance covered in 5 s is:",
  ["25 m", "10 m", "50 m", "20 m"],
  "S = ½at² = ½ × 2 × 5² = 25 m."),
 ("3.2", "easy", "Impulse is equal to the change in:",
  ["momentum", "kinetic energy", "velocity", "acceleration"],
  "Impulse F × t = mv_f − mv_i, the change in momentum."),
 ("3.3", "medium", "In a perfectly elastic collision:",
  ["both momentum and kinetic energy are conserved", "only momentum is conserved",
   "only kinetic energy is conserved", "neither momentum nor kinetic energy is conserved"],
  "An elastic collision conserves both linear momentum and kinetic energy."),
 ("3.3", "hard", "A ball moving with speed v collides elastically head-on with an identical ball at rest. After the collision the first ball:",
  ["comes to rest", "moves back with speed v", "moves forward with speed v/2", "moves forward with speed v"],
  "For equal masses in a 1-D elastic collision the velocities are exchanged."),
 ("3.5", "easy", "For a projectile, ignoring air resistance, the horizontal component of velocity:",
  ["remains constant", "increases uniformly", "decreases uniformly", "becomes zero at the highest point"],
  "No horizontal force acts, so the horizontal velocity does not change."),
 ("3.5", "easy", "The horizontal range of a projectile on level ground is maximum when the angle of projection is:",
  ["45°", "30°", "60°", "90°"],
  "R = v²sin 2θ/g is largest when sin 2θ = 1, i.e. θ = 45°."),
 ("3.4", "medium", "A rocket accelerates in space because:",
  ["the exhaust gases gain backward momentum and the rocket gains equal forward momentum",
   "the gases push against the air behind it", "its mass increases during flight", "gravity becomes zero in space"],
  "Conservation of momentum: the forward momentum of the rocket equals the backward momentum of the gases."),
], SHORT=[
 ("3.2", "medium", "Explain why a person jumping from a height onto sand is hurt less than one jumping onto a concrete floor.",
  "The change in momentum (impulse) is the same in both cases, since the person is brought to rest from the same speed. "
  "Impulse = F × t, so F = Δp/t. Sand gives way and increases the stopping time, so the force on the body is smaller; "
  "concrete stops the body in a very short time, giving a large force and more injury."),
 ("3.5", "medium", "A ball is thrown horizontally at 10 m s⁻¹ from the top of a building 20 m high. How far from the foot of the building does it land? (g = 9.8 m s⁻²)",
  "Vertical motion: h = ½gt² ⇒ t = √(2h/g) = √(2 × 20/9.8) = 2.02 s.\n"
  "Horizontal distance x = vₓt = 10 × 2.02 ≈ 20.2 m from the foot of the building."),
 ("3.5", "medium", "Show that a projectile has the same range for angles of projection θ and (90° − θ).",
  "R = v₀² sin 2θ / g. For angle (90° − θ): R′ = v₀² sin(180° − 2θ)/g. Since sin(180° − 2θ) = sin 2θ, R′ = R. "
  "So complementary angles such as 30° and 60° give the same range (though different heights and times of flight)."),
 ("3.3", "easy", "Differentiate between elastic and inelastic collisions, giving one example of each.",
  "In an elastic collision both momentum and kinetic energy are conserved, e.g. collisions between gas molecules or nearly "
  "between two steel balls. In an inelastic collision momentum is conserved but some kinetic energy changes into heat, "
  "sound or deformation, e.g. a ball of mud hitting a wall or two cars crashing and sticking together."),
], LONG=[
 ("3.5", "medium", "a", "What is projectile motion? A projectile is launched with velocity v₀ at an angle θ above the horizontal. Derive expressions for (i) its maximum height, (ii) its time of flight and (iii) its horizontal range.",
  "Projectile motion is the two-dimensional motion of a body thrown into the air, moving under gravity alone: uniform "
  "velocity horizontally and uniformly accelerated (−g) motion vertically.\n"
  "Components: vₓ = v₀ cos θ (constant); v_y initially = v₀ sin θ.\n"
  "(i) Maximum height: at the top v_y = 0. Using v_f² = v_i² + 2aS: 0 = v₀²sin²θ − 2gH ⇒ H = v₀² sin²θ / 2g.\n"
  "(ii) Time of flight: vertical displacement is zero on landing: 0 = v₀ sin θ t − ½gt² ⇒ T = 2v₀ sin θ / g "
  "(time to the top is v₀ sin θ / g).\n"
  "(iii) Range: R = vₓ × T = v₀ cos θ × 2v₀ sin θ / g = v₀² sin 2θ / g. R is maximum (v₀²/g) at θ = 45°."),
 ("3.3", "hard", "a", "Two smooth balls of masses m₁ and m₂ moving along a straight line with velocities u₁ and u₂ collide elastically. Derive expressions for their velocities after the collision. Discuss the case when m₁ = m₂.",
  "Momentum conservation: m₁u₁ + m₂u₂ = m₁v₁ + m₂v₂ ⇒ m₁(u₁ − v₁) = m₂(v₂ − u₂) … (1)\n"
  "KE conservation: ½m₁u₁² + ½m₂u₂² = ½m₁v₁² + ½m₂v₂² ⇒ m₁(u₁² − v₁²) = m₂(v₂² − u₂²) … (2)\n"
  "Dividing (2) by (1): u₁ + v₁ = v₂ + u₂ ⇒ u₁ − u₂ = v₂ − v₁ (relative speed of approach = relative speed of separation).\n"
  "So v₂ = u₁ − u₂ + v₁. Substituting in (1) and solving:\n"
  "v₁ = [(m₁ − m₂)/(m₁ + m₂)]u₁ + [2m₂/(m₁ + m₂)]u₂;  v₂ = [2m₁/(m₁ + m₂)]u₁ + [(m₂ − m₁)/(m₁ + m₂)]u₂.\n"
  "Case m₁ = m₂: v₁ = u₂ and v₂ = u₁, i.e. the balls exchange velocities. If the second ball was at rest, the first stops "
  "and the second moves on with velocity u₁."),
 ("3.4", "medium", "a", "Define linear momentum and state the law of conservation of momentum. Use the law to explain rocket propulsion, and write an expression for the thrust on a rocket.",
  "Linear momentum p = mv is the product of mass and velocity; it is a vector, unit kg m s⁻¹ (N s).\n"
  "Law: the total momentum of an isolated system (no external force) remains constant.\n"
  "Rocket: fuel burns in the combustion chamber and hot gases are thrown out of the nozzle at very high speed. Before "
  "firing the total momentum is zero; the gases carry momentum backwards, so the rocket gains an equal momentum forwards "
  "and accelerates. It does not need air to push against, so it works in space.\n"
  "If mass Δm of gas is ejected in time Δt with speed v relative to the rocket, the thrust is F = (Δm/Δt) v.\n"
  "Acceleration of the rocket a = F/M, which increases as fuel is used up and M decreases. Multi-stage rockets drop empty "
  "stages to reduce mass further."),
 ("3.5", "medium", "b", "A football is kicked with a speed of 30 m s⁻¹ at an angle of 30° above the horizontal. Find (i) the maximum height reached, (ii) the time of flight and (iii) the horizontal range. (g = 9.8 m s⁻²)",
  "v₀ sin θ = 30 × 0.5 = 15 m s⁻¹.\n"
  "(i) H = (v₀ sin θ)²/2g = 15²/(2 × 9.8) = 225/19.6 ≈ 11.5 m.\n"
  "(ii) T = 2v₀ sin θ / g = 2 × 15/9.8 ≈ 3.06 s.\n"
  "(iii) R = v₀² sin 2θ / g = 900 × sin 60°/9.8 = 900 × 0.866/9.8 ≈ 79.5 m."),
 ("3.3", "medium", "b", "A ball of mass 0.2 kg moving at 4 m s⁻¹ collides head-on elastically with a stationary ball of mass 0.3 kg. Find the velocities of both balls after the collision and show that kinetic energy is conserved.",
  "v₁ = [(m₁ − m₂)/(m₁ + m₂)]u₁ = (−0.1/0.5) × 4 = −0.8 m s⁻¹ (the 0.2 kg ball rebounds).\n"
  "v₂ = [2m₁/(m₁ + m₂)]u₁ = (0.4/0.5) × 4 = 3.2 m s⁻¹ (forward).\n"
  "Check momentum: before 0.2 × 4 = 0.8 kg m s⁻¹; after 0.2(−0.8) + 0.3(3.2) = −0.16 + 0.96 = 0.8 kg m s⁻¹.\n"
  "KE before = ½ × 0.2 × 4² = 1.6 J; KE after = ½(0.2)(0.8)² + ½(0.3)(3.2)² = 0.064 + 1.536 = 1.6 J. KE is conserved."),
 ("3.4", "easy", "b", "Water comes out of a hose pipe at the rate of 3 kg s⁻¹ with a speed of 20 m s⁻¹ and strikes a wall horizontally, coming to rest without bouncing back. Find the force exerted by the water on the wall.",
  "Change in momentum per second = (mass per second) × change in velocity.\n"
  "F = (m/t)(v_f − v_i) = 3 × (0 − 20) = −60 N; this is the force of the wall on the water.\n"
  "By Newton's third law the water exerts a force of 60 N on the wall, in the direction of flow."),
])

# ───────────────────────── 4 Work and Energy ─────────────────────────
U[4] = dict(MCQ=[
 ("4.1", "easy", "Work done by a force is zero when the angle between the force and the displacement is:",
  ["90°", "0°", "45°", "180°"],
  "W = Fd cos θ and cos 90° = 0."),
 ("4.4", "medium", "A body of mass 2 kg falls freely from a height of 10 m. Its kinetic energy just before striking the ground is (g = 9.8 m s⁻²):",
  ["196 J", "98 J", "20 J", "392 J"],
  "Loss of PE = mgh = 2 × 9.8 × 10 = 196 J, which becomes KE."),
 ("4.2", "easy", "One kilowatt-hour is equal to:",
  ["3.6 × 10⁶ J", "3.6 × 10³ J", "1000 J", "3600 J"],
  "1 kWh = 1000 W × 3600 s = 3.6 × 10⁶ J."),
 ("4.2", "medium", "Power can be written as the product of:",
  ["force and velocity", "force and displacement", "mass and velocity", "work and time"],
  "P = W/t = F·d/t = F·v."),
 ("4.3", "easy", "If the speed of a body is doubled, its kinetic energy becomes:",
  ["four times", "two times", "half", "eight times"],
  "KE = ½mv², so doubling v multiplies KE by 4."),
 ("4.3", "medium", "The escape velocity from the surface of the Earth is about:",
  ["11.2 km s⁻¹", "7.9 km s⁻¹", "3 × 10⁸ m s⁻¹", "1.6 km s⁻¹"],
  "v_esc = √(2gR) ≈ 11.2 km s⁻¹."),
 ("4.3", "hard", "The absolute gravitational potential energy of a mass m at a distance r from the centre of the Earth (mass M) is:",
  ["−GMm/r", "GMm/r", "−GMm/r²", "mgr"],
  "Taking PE as zero at infinity, U = −GMm/r."),
 ("4.1", "hard", "The work done by a conservative force on a body moved around a closed path is:",
  ["zero", "maximum", "always positive", "always negative"],
  "Work done by a conservative force is path-independent, so it is zero for a closed path."),
], SHORT=[
 ("4.1", "easy", "Define work. When is the work done by a force negative? Give an example.",
  "Work is the scalar product of force and displacement, W = F · d = Fd cos θ; its unit is the joule. Work is negative when "
  "the angle between force and displacement is greater than 90°, i.e. the force opposes the motion. Example: the work done "
  "by friction on a sliding block, or by gravity on a ball thrown upwards."),
 ("4.3", "hard", "What is escape velocity? Show that it equals √(2gR) and find its value for the Earth. (R = 6.4 × 10⁶ m)",
  "Escape velocity is the minimum initial speed a body needs to leave the Earth's gravitational field. The KE given must "
  "equal the work against gravity to infinity: ½mv² = GMm/R ⇒ v = √(2GM/R). Since GM = gR², v = √(2gR) = "
  "√(2 × 9.8 × 6.4 × 10⁶) ≈ 1.12 × 10⁴ m s⁻¹ = 11.2 km s⁻¹."),
 ("4.4", "medium", "State the work–energy principle. A car of mass 1000 kg slows down from 20 m s⁻¹ to 10 m s⁻¹. Find the work done by the brakes.",
  "Work–energy principle: the work done on a body equals the change in its kinetic energy, W = ½mv_f² − ½mv_i².\n"
  "W = ½ × 1000 × (10² − 20²) = 500 × (−300) = −1.5 × 10⁵ J. The brakes do 1.5 × 10⁵ J of negative work (energy removed)."),
 ("4.2", "medium", "A person of mass 60 kg runs up a flight of stairs 4.0 m high in 8.0 s. Calculate the power developed. (g = 9.8 m s⁻²)",
  "Work done against gravity W = mgh = 60 × 9.8 × 4.0 = 2352 J.\n"
  "Power P = W/t = 2352/8.0 = 294 W."),
], LONG=[
 ("4.3", "hard", "a", "What is meant by absolute potential energy? Derive the expression U = −GMm/r for the absolute gravitational potential energy of a body of mass m at a distance r from the centre of the Earth.",
  "Absolute PE of a body at a point is the work done by the gravitational force in moving it from that point to infinity "
  "(where PE is taken as zero).\n"
  "Gravity is not constant over large distances, so divide the path from r₁ = r to infinity into small steps Δr. For a step "
  "from r₁ to r₂ the average force is F = GMm/(r₁r₂) (using the geometric mean distance √(r₁r₂)).\n"
  "Work in that step: ΔW = −F(r₂ − r₁) = −GMm(r₂ − r₁)/(r₁r₂) = −GMm(1/r₁ − 1/r₂) (negative, as force and displacement are "
  "opposite).\n"
  "Adding all steps: W = −GMm[(1/r₁ − 1/r₂) + (1/r₂ − 1/r₃) + … + (1/r_(N−1) − 1/r_N)] = −GMm(1/r₁ − 1/r_N).\n"
  "As r_N → ∞, 1/r_N → 0, so W = −GMm/r. Hence U = −GMm/r.\n"
  "The negative sign shows the body is bound to the Earth; U increases (becomes less negative) as r increases. At the "
  "surface U = −GMm/R."),
 ("4.2", "medium", "b", "An electric motor pumps 1200 kg of water per minute into a tank 15 m above the ground. Calculate (i) the useful power output of the motor and (ii) the electrical power input if the efficiency of the motor is 70%. (g = 9.8 m s⁻²)",
  "(i) Work per minute = mgh = 1200 × 9.8 × 15 = 1.764 × 10⁵ J.\n"
  "Power output = 1.764 × 10⁵ / 60 = 2940 W ≈ 2.94 kW.\n"
  "(ii) Efficiency = output/input ⇒ input = 2940/0.70 = 4200 W = 4.2 kW."),
])

# ───────────────────────── 5 Rotational and Circular Motion ─────────────────────────
U[5] = dict(MCQ=[
 ("5.4", "medium", "The rotational kinetic energy of a body with moment of inertia I and angular speed ω is:",
  ["½Iω²", "½mω²", "Iω", "½Iω"],
  "Rotational KE = ½Iω², the rotational form of ½mv²."),
 ("5.1", "easy", "The relation between linear speed v and angular speed ω for a point at distance r from the axis is:",
  ["v = rω", "v = ω/r", "v = r²ω", "v = r/ω"],
  "Arc length S = rθ, so dividing by time gives v = rω."),
 ("5.2", "easy", "The centripetal acceleration of a body moving with speed v in a circle of radius r is:",
  ["v²/r", "v/r", "vr", "v²r"],
  "a_c = v²/r, directed towards the centre."),
 ("5.2", "hard", "If the speed of a body in a circular path is doubled and the radius is halved, the centripetal force becomes:",
  ["eight times", "four times", "two times", "unchanged"],
  "F = mv²/r: (2)²/(½) = 8 times."),
 ("5.3", "easy", "The rotational analogue of mass is:",
  ["moment of inertia", "torque", "angular momentum", "angular velocity"],
  "Moment of inertia measures resistance to change in rotational motion, as mass does for linear motion."),
 ("5.3", "hard", "A diver tucks in the arms and legs during a dive and starts spinning faster. This happens because:",
  ["the moment of inertia decreases while the angular momentum stays constant", "the angular momentum increases",
   "the torque due to gravity increases", "the rotational kinetic energy stays constant"],
  "With no external torque Iω is constant, so a smaller I gives a larger ω."),
 ("5.5", "easy", "The orbital period of a geostationary satellite is:",
  ["24 hours", "12 hours", "1 hour", "27.3 days"],
  "It turns with the Earth, completing one orbit per day."),
 ("5.5", "medium", "The apparent weight of a person in a freely falling lift is:",
  ["zero", "mg", "2mg", "mg/2"],
  "In free fall a = g, so the floor's reaction is m(g − a) = 0."),
], SHORT=[
 ("5.5", "medium", "Calculate the orbital speed of a satellite revolving close to the surface of the Earth. (R = 6.4 × 10⁶ m, g = 9.8 m s⁻²)",
  "Gravity provides the centripetal force: mv²/R = mg ⇒ v = √(gR).\n"
  "v = √(9.8 × 6.4 × 10⁶) ≈ 7.92 × 10³ m s⁻¹ ≈ 7.9 km s⁻¹."),
 ("5.5", "medium", "Explain why an astronaut inside an orbiting satellite feels weightless.",
  "The satellite and the astronaut are both falling freely towards the Earth with the same centripetal acceleration "
  "g′ = v²/r, which is provided by gravity. Since the astronaut and the floor accelerate equally, the floor exerts no "
  "reaction force on the astronaut. The apparent weight (the reaction) is zero, so the astronaut feels weightless, although "
  "gravity still acts."),
 ("5.3", "medium", "State the law of conservation of angular momentum and give two examples.",
  "If no external torque acts on a system, its total angular momentum L = Iω remains constant. Examples: (1) a skater "
  "spinning with arms stretched out spins faster when the arms are pulled in, because I decreases and ω increases; "
  "(2) a diver tucks the body to spin faster and stretches out before entering the water to slow the spin. "
  "The Earth's spin about its axis is also nearly constant for the same reason."),
 ("5.1", "easy", "A wheel rotates at 300 revolutions per minute. Find its angular speed in rad s⁻¹ and the linear speed of a point 0.2 m from the axis.",
  "ω = 300 × 2π / 60 = 10π ≈ 31.4 rad s⁻¹.\n"
  "v = rω = 0.2 × 31.4 ≈ 6.28 m s⁻¹."),
], LONG=[
 ("5.2", "medium", "a", "What is centripetal force? Show that the centripetal acceleration of a body moving with uniform speed v in a circle of radius r is v²/r, directed towards the centre.",
  "Centripetal force is the force needed to keep a body moving in a circle; it acts along the radius towards the centre, "
  "F_c = mv²/r.\n"
  "Derivation: let the body move from A to B in a small time Δt, turning through a small angle Δθ. Its velocity changes "
  "from v₁ to v₂, with |v₁| = |v₂| = v but different directions.\n"
  "The triangle of position vectors (OAB, sides r, r, Δs) and the triangle of velocities (sides v, v, Δv) are similar, "
  "since both have the same angle Δθ between equal sides. Hence Δv/v = Δs/r ⇒ Δv = vΔs/r.\n"
  "Dividing by Δt: a = Δv/Δt = (v/r)(Δs/Δt) = v × v/r = v²/r.\n"
  "As Δt → 0, Δv becomes perpendicular to v, i.e. along the radius towards the centre. Also a_c = rω² since v = rω.\n"
  "So F_c = ma_c = mv²/r = mrω²."),
 ("5.4", "hard", "a", "Define rotational kinetic energy. A disc and a hoop of the same mass and radius roll down an inclined plane of height h from rest without slipping. Derive expressions for their speeds at the bottom and state which reaches first.",
  "Rotational KE: the energy of a body due to its rotation, K_rot = ½Iω².\n"
  "Energy conservation for rolling: mgh = ½mv² + ½Iω², with ω = v/r.\n"
  "Disc: I = ½mr² ⇒ mgh = ½mv² + ¼mv² = ¾mv² ⇒ v = √(4gh/3).\n"
  "Hoop: I = mr² ⇒ mgh = ½mv² + ½mv² = mv² ⇒ v = √(gh).\n"
  "Since √(4/3) > 1, the disc has the greater speed at the bottom and reaches first: a larger fraction of the hoop's "
  "energy goes into rotation because its mass is all at the rim."),
 ("5.5", "hard", "a", "Derive an expression for the orbital speed of an artificial satellite revolving around the Earth at radius r. Explain what is meant by a geostationary satellite and derive the expression for the radius of its orbit.",
  "The gravitational force provides the centripetal force: GMm/r² = mv²/r ⇒ v = √(GM/r). Close to the Earth (r ≈ R), "
  "GM = gR², so v = √(gR) ≈ 7.9 km s⁻¹. The speed does not depend on the satellite's mass.\n"
  "Geostationary satellite: a satellite in an equatorial orbit that moves in the same direction as the Earth's rotation "
  "with a period of 24 h, so it appears fixed above one point on the equator; it is used for communication.\n"
  "Period T = 2πr/v ⇒ v = 2πr/T. Equating: (2πr/T)² = GM/r ⇒ r³ = GMT²/4π² ⇒ r = (GMT²/4π²)^(1/3).\n"
  "With T = 24 h = 86400 s and M = 6.0 × 10²⁴ kg, r ≈ 4.23 × 10⁷ m, i.e. about 36 000 km above the Earth's surface."),
 ("5.2", "medium", "b", "A car of mass 1000 kg moves at 20 m s⁻¹ round a level curve of radius 50 m. Find (i) the centripetal force needed and (ii) the minimum coefficient of friction between the tyres and the road to avoid skidding. (g = 9.8 m s⁻²)",
  "(i) F_c = mv²/r = 1000 × 20²/50 = 8000 N.\n"
  "(ii) Friction provides this force: μmg = mv²/r ⇒ μ = v²/(rg) = 400/(50 × 9.8) ≈ 0.82."),
 ("5.4", "medium", "b", "A solid disc rolls without slipping down an inclined plane starting from rest at a height of 2.0 m. Find its speed at the bottom. What would be the speed of a hoop rolling down the same incline? (g = 9.8 m s⁻²)",
  "Disc: v = √(4gh/3) = √(4 × 9.8 × 2.0/3) = √26.13 ≈ 5.11 m s⁻¹.\n"
  "Hoop: v = √(gh) = √(9.8 × 2.0) = √19.6 ≈ 4.43 m s⁻¹.\n"
  "The disc is faster at the bottom."),
 ("5.5", "hard", "b", "A space station is in the form of a large ring of radius 500 m. At what frequency (in rev per minute) must it rotate about its axis so that astronauts on its rim feel artificial gravity equal to g = 9.8 m s⁻²?",
  "Required: rω² = g ⇒ ω = √(g/r) = √(9.8/500) = 0.14 rad s⁻¹.\n"
  "f = ω/2π = 0.14/(2π) ≈ 0.0223 Hz.\n"
  "In rev per minute: 0.0223 × 60 ≈ 1.34 rpm (one turn in about 45 s)."),
])

# ───────────────────────── 6 Fluid Dynamics ─────────────────────────
U[6] = dict(MCQ=[
 ("6.1", "easy", "According to Stokes' law, the drag force on a small sphere of radius r moving with speed v through a fluid of viscosity η is:",
  ["F = 6πηrv", "F = 6πηr²v", "F = πηrv", "F = 6πηrv²"],
  "Stokes' law states F = 6πηrv."),
 ("6.1", "medium", "When a sphere falling through a viscous fluid reaches its terminal velocity, its acceleration is:",
  ["zero", "g", "increasing", "g/2"],
  "At terminal velocity the drag (with upthrust) balances the weight, so the net force is zero."),
 ("6.2", "easy", "The equation of continuity for fluid flow follows from the law of conservation of:",
  ["mass", "energy", "momentum", "charge"],
  "The mass entering a tube per second equals the mass leaving it."),
 ("6.2", "medium", "Water flows steadily through a pipe. Where the cross-sectional area becomes half, the speed of water:",
  ["doubles", "becomes half", "stays the same", "becomes four times"],
  "A₁v₁ = A₂v₂, so halving A doubles v."),
 ("6.3", "easy", "Bernoulli's equation is a statement of the law of conservation of:",
  ["energy", "mass", "momentum", "angular momentum"],
  "It relates pressure energy, kinetic energy and potential energy per unit volume."),
 ("6.3", "hard", "According to Torricelli's theorem, the speed of efflux of a liquid from a small hole at depth h below its free surface is:",
  ["√(2gh)", "2gh", "√(gh)", "gh/2"],
  "Applying Bernoulli's equation between the surface and the hole gives v = √(2gh)."),
], SHORT=[
 ("6.1", "medium", "What is terminal velocity? Why does a small raindrop fall more slowly than a large one?",
  "Terminal velocity is the constant maximum speed reached by a body falling through a fluid when the viscous drag becomes "
  "equal to its weight. For a sphere, mg = 6πηrv_t gives v_t = 2ρgr²/9η, so v_t ∝ r². A small drop has a much smaller "
  "radius, so its terminal velocity is much smaller and it falls more slowly."),
 ("6.2", "easy", "Differentiate between streamline (laminar) flow and turbulent flow.",
  "In streamline flow every particle passing a given point follows the same path with the same velocity; the layers of "
  "fluid slide smoothly over one another and streamlines never cross. In turbulent flow the motion is irregular, with "
  "eddies and whirlpools, and the velocity at a point keeps changing. Flow becomes turbulent at high speeds or around "
  "sharp obstacles."),
 ("6.3", "medium", "Use Bernoulli's principle to explain how the wings of an aeroplane produce lift.",
  "A wing (aerofoil) is curved more on top and tilted slightly, so air flows faster over the upper surface than under the "
  "lower surface. By Bernoulli's principle, where the speed is higher the pressure is lower. The pressure under the wing is "
  "therefore greater than above it, and this pressure difference across the wing area gives an upward force called lift."),
 ("6.3", "medium", "Water leaks out of a small hole 1.8 m below the water surface in a large open tank. Find the speed of the water coming out. (g = 9.8 m s⁻²)",
  "By Torricelli's theorem v = √(2gh) = √(2 × 9.8 × 1.8) = √35.28 ≈ 5.94 m s⁻¹."),
], LONG=[
 ("6.3", "hard", "a", "State Bernoulli's equation and derive it for the steady, non-viscous, incompressible flow of a fluid through a pipe of varying cross-section and height.",
  "Statement: P + ½ρv² + ρgh = constant along a streamline.\n"
  "Consider fluid flowing through a pipe from section 1 (area A₁, pressure P₁, speed v₁, height h₁) to section 2 "
  "(A₂, P₂, v₂, h₂). In time Δt, the fluid at 1 moves Δx₁ = v₁Δt and at 2 moves Δx₂ = v₂Δt; the same volume V = A₁Δx₁ = "
  "A₂Δx₂ (continuity) and mass m = ρV enter and leave.\n"
  "Net work done by pressure forces: W = P₁A₁Δx₁ − P₂A₂Δx₂ = (P₁ − P₂)V.\n"
  "This work changes the KE and PE of the mass m: ΔK = ½m(v₂² − v₁²), ΔU = mg(h₂ − h₁).\n"
  "(P₁ − P₂)V = ½ρV(v₂² − v₁²) + ρVg(h₂ − h₁).\n"
  "Dividing by V and rearranging: P₁ + ½ρv₁² + ρgh₁ = P₂ + ½ρv₂² + ρgh₂, i.e. P + ½ρv² + ρgh = constant."),
 ("6.3", "medium", "b", "Water flows through a horizontal pipe whose cross-sectional area decreases from 40 cm² to 10 cm². The speed of water in the wider part is 2.0 m s⁻¹. Find (i) the speed in the narrow part and (ii) the pressure difference between the two parts. (density of water = 1000 kg m⁻³)",
  "(i) Continuity: A₁v₁ = A₂v₂ ⇒ v₂ = 40 × 2.0/10 = 8.0 m s⁻¹.\n"
  "(ii) Horizontal pipe, Bernoulli: P₁ − P₂ = ½ρ(v₂² − v₁²) = ½ × 1000 × (64 − 4) = 3.0 × 10⁴ Pa.\n"
  "The pressure is 3.0 × 10⁴ Pa lower in the narrow part."),
])

# ───────────────────────── 7 Oscillations ─────────────────────────
U[7] = dict(MCQ=[
 ("7.1", "easy", "In simple harmonic motion the acceleration is directly proportional to the:",
  ["displacement and is directed towards the mean position", "velocity and is directed along the motion",
   "displacement and is directed away from the mean position", "time taken from the mean position"],
  "SHM is defined by a = −ω²x."),
 ("7.3", "easy", "The time period of a simple pendulum does not depend on the:",
  ["mass of the bob", "length of the pendulum", "acceleration due to gravity", "ratio of length to g"],
  "T = 2π√(l/g) contains no mass term."),
 ("7.4", "easy", "In SHM, the kinetic energy of the oscillating body is maximum at the:",
  ["mean position", "extreme positions", "half-amplitude points", "same value at all points"],
  "The speed is greatest at the mean position, where PE is zero."),
 ("7.5", "medium", "Resonance occurs when the:",
  ["driving frequency equals the natural frequency", "amplitude becomes zero",
   "damping is very large", "driving frequency is twice the natural frequency"],
  "Energy transfer is maximum when the forcing frequency matches the natural frequency."),
 ("7.1", "hard", "A mass–spring system has a period T. If the mass is made four times larger, the new period is:",
  ["2T", "4T", "T/2", "T"],
  "T = 2π√(m/k) ∝ √m, so 4 times the mass doubles the period."),
 ("7.2", "medium", "The projection of a particle in uniform circular motion on a diameter of the circle executes:",
  ["simple harmonic motion", "uniform linear motion", "circular motion", "projectile motion"],
  "The foot of the perpendicular moves as x = x₀ cos ωt, which is SHM."),
], SHORT=[
 ("7.5", "easy", "What is damping? Give one useful application of damping.",
  "Damping is the gradual decrease in the amplitude of an oscillating system because its energy is lost to friction or "
  "air resistance. Application: shock absorbers in cars damp the oscillations of the body after a bump, so the ride is "
  "smooth (damping is also used in the needles of meters)."),
 ("7.3", "medium", "What happens to the time period of a simple pendulum if its length is made four times? Explain.",
  "T = 2π√(l/g), so T ∝ √l. If l becomes 4l, the new period T′ = 2π√(4l/g) = 2 × 2π√(l/g) = 2T. The period is doubled."),
 ("7.5", "medium", "Explain resonance with two examples from daily life.",
  "Resonance is the large increase in amplitude when a system is driven at a frequency equal to its natural frequency. "
  "Examples: (1) tuning a radio — the circuit's natural frequency is adjusted to match the frequency of the wanted station, "
  "which then gives a strong signal; (2) in a microwave oven, the waves have a frequency close to the natural frequency of "
  "water molecules, which absorb energy strongly and heat the food. A child on a swing pushed at the right moments is "
  "another example."),
 ("7.1", "medium", "A body executes SHM with an amplitude of 0.04 m and a frequency of 5 Hz. Find its maximum speed and maximum acceleration.",
  "ω = 2πf = 2π × 5 = 31.4 rad s⁻¹.\n"
  "v_max = ωx₀ = 31.4 × 0.04 ≈ 1.26 m s⁻¹.\n"
  "a_max = ω²x₀ = (31.4)² × 0.04 ≈ 39.5 m s⁻²."),
], LONG=[
 ("7.1", "medium", "a", "Show that the motion of a mass attached to a horizontal spring on a frictionless surface is simple harmonic. Derive expressions for its angular frequency and time period.",
  "When the mass m is pulled a distance x from equilibrium, the spring exerts a restoring force F = −kx (Hooke's law), "
  "where k is the spring constant and the minus sign shows the force is towards the mean position.\n"
  "Newton's second law: ma = −kx ⇒ a = −(k/m)x.\n"
  "Since k/m is constant, a ∝ −x: the acceleration is proportional to displacement and directed towards the mean "
  "position, so the motion is SHM.\n"
  "Comparing with a = −ω²x: ω² = k/m ⇒ ω = √(k/m).\n"
  "Time period T = 2π/ω = 2π√(m/k); frequency f = (1/2π)√(k/m).\n"
  "The period depends only on m and k, not on the amplitude."),
 ("7.3", "medium", "a", "What is a simple pendulum? Show that its motion is simple harmonic for small amplitudes and derive the expression for its time period.",
  "A simple pendulum is a small heavy bob of mass m hung by a light, inextensible string of length l from a rigid support.\n"
  "When displaced through angle θ, the weight mg has components mg cos θ along the string (balanced by tension T) and "
  "mg sin θ along the arc towards the mean position (restoring force): F = −mg sin θ.\n"
  "For small θ (in radians), sin θ ≈ θ = x/l, where x is the arc displacement. So F = −mgx/l and a = −(g/l)x.\n"
  "Since g/l is constant, a ∝ −x, so the motion is SHM with ω² = g/l, ω = √(g/l).\n"
  "T = 2π/ω = 2π√(l/g).\n"
  "The period is independent of the mass and (for small angles) of the amplitude; it depends on l and g, so a pendulum "
  "can be used to find g."),
 ("7.4", "hard", "a", "Discuss energy conservation in simple harmonic motion for a mass–spring system. Derive expressions for the potential energy and kinetic energy at displacement x and show that the total energy remains constant.",
  "Potential energy: the work done to stretch the spring by x against the force kx is the area under the F–x graph: "
  "PE = ½kx².\n"
  "Kinetic energy: the speed at displacement x is v = ω√(x₀² − x²), with ω² = k/m. So "
  "KE = ½mv² = ½mω²(x₀² − x²) = ½k(x₀² − x²).\n"
  "Total energy E = PE + KE = ½kx² + ½k(x₀² − x²) = ½kx₀², which is constant (independent of x).\n"
  "At the mean position (x = 0): KE = ½kx₀² (maximum), PE = 0. At the extremes (x = ±x₀): PE = ½kx₀² (maximum), KE = 0.\n"
  "Energy continuously changes from KE to PE and back, but in the absence of friction the total stays ½kx₀²; the graphs "
  "of PE and KE against x are parabolas whose sum is a horizontal line."),
 ("7.1", "medium", "b", "A 0.5 kg mass attached to a spring of spring constant 200 N m⁻¹ oscillates with an amplitude of 0.10 m. Find (i) the time period, (ii) the maximum speed and (iii) the maximum acceleration.",
  "ω = √(k/m) = √(200/0.5) = 20 rad s⁻¹.\n"
  "(i) T = 2π/ω = 2π/20 ≈ 0.314 s.\n"
  "(ii) v_max = ωx₀ = 20 × 0.10 = 2.0 m s⁻¹.\n"
  "(iii) a_max = ω²x₀ = 400 × 0.10 = 40 m s⁻²."),
 ("7.3", "medium", "b", "A second's pendulum has a period of 2.0 s on the Earth. Find its length. What would be its period on the Moon, where g = 1.6 m s⁻²? (g on the Earth = 9.8 m s⁻²)",
  "On the Earth: l = gT²/4π² = 9.8 × 2.0²/(4π²) ≈ 0.993 m.\n"
  "On the Moon: T = 2π√(l/g) = 2π√(0.993/1.6) ≈ 4.95 s.\n"
  "The pendulum swings much more slowly on the Moon."),
 ("7.4", "hard", "b", "A 0.20 kg body attached to a spring of constant 80 N m⁻¹ oscillates with an amplitude of 0.05 m. Find (i) its total energy, (ii) its potential and kinetic energies when the displacement is 0.03 m, and (iii) its speed at that point.",
  "(i) E = ½kx₀² = ½ × 80 × (0.05)² = 0.10 J.\n"
  "(ii) PE = ½kx² = ½ × 80 × (0.03)² = 0.036 J; KE = E − PE = 0.10 − 0.036 = 0.064 J.\n"
  "(iii) ½mv² = 0.064 ⇒ v = √(2 × 0.064/0.20) = √0.64 = 0.80 m s⁻¹."),
])

# ───────────────────────── 8 Waves ─────────────────────────
U[8] = dict(MCQ=[
 ("8.1", "easy", "Sound waves travelling through air are:",
  ["longitudinal", "transverse", "electromagnetic", "always stationary"],
  "Air particles vibrate along the direction of travel, forming compressions and rarefactions."),
 ("8.2", "hard", "Laplace corrected Newton's formula for the speed of sound by assuming that sound travels through air:",
  ["adiabatically", "isothermally", "at constant pressure", "at constant volume"],
  "Compressions and rarefactions are too fast for heat exchange, so v = √(γP/ρ)."),
 ("8.3", "medium", "Two tuning forks of frequencies 256 Hz and 260 Hz are sounded together. The number of beats heard per second is:",
  ["4", "2", "258", "516"],
  "Beat frequency = 260 − 256 = 4 Hz."),
 ("8.4", "easy", "The distance between two consecutive nodes in a stationary wave is:",
  ["λ/2", "λ", "λ/4", "2λ"],
  "Nodes are separated by half a wavelength."),
 ("8.4", "hard", "A pipe closed at one end and open at the other can produce:",
  ["only odd harmonics", "only even harmonics", "all harmonics", "no harmonics"],
  "A closed pipe has fₙ = nv/4L with n = 1, 3, 5, …"),
 ("8.5", "easy", "When a source of sound moves towards a stationary listener, the listener hears a frequency that is:",
  ["higher than the source frequency", "lower than the source frequency", "equal to the source frequency", "zero"],
  "The waves are crowded together, so the wavelength reaching the listener is shorter (Doppler effect)."),
], SHORT=[
 ("8.2", "medium", "The speed of sound in air at 0 °C is 332 m s⁻¹. Find the speed of sound at 30 °C.",
  "The speed of sound increases by about 0.61 m s⁻¹ for each 1 °C rise in temperature: v_t = v₀ + 0.61t.\n"
  "v₃₀ = 332 + 0.61 × 30 = 332 + 18.3 = 350.3 m s⁻¹."),
 ("8.3", "easy", "What are beats? How can beats be used to find the unknown frequency of a tuning fork?",
  "Beats are the regular rise and fall in loudness heard when two sound waves of slightly different frequencies "
  "superpose; the number of beats per second equals the difference of the frequencies. The unknown fork is sounded with "
  "a fork of known frequency f and the beats counted, giving f ± n. A little wax is then put on the unknown fork (which "
  "lowers its frequency); if the beats increase its frequency is f − n, and if they decrease it is f + n."),
 ("8.4", "medium", "A string 1.0 m long is fixed at both ends. Waves travel along it at 200 m s⁻¹. Find the frequency of its fundamental mode and of its third harmonic.",
  "For a string fixed at both ends fₙ = nv/2L.\n"
  "Fundamental: f₁ = 200/(2 × 1.0) = 100 Hz. Third harmonic: f₃ = 3f₁ = 300 Hz."),
 ("8.5", "easy", "Give any two applications of the Doppler effect.",
  "(1) Radar speed guns: microwaves reflected from a moving car return with a shifted frequency, from which its speed is "
  "found. (2) In medicine, Doppler ultrasound measures the speed of blood flow in arteries and the heart. (Also: the red "
  "shift of light from distant galaxies shows that they are moving away from us; tracking satellites.)"),
 ("8.1", "easy", "Differentiate between transverse and longitudinal waves, giving one example of each.",
  "In a transverse wave the particles of the medium vibrate perpendicular to the direction in which the wave travels, "
  "forming crests and troughs, e.g. waves on a stretched string or light waves. In a longitudinal wave the particles "
  "vibrate parallel to the direction of travel, forming compressions and rarefactions, e.g. sound waves in air."),
], LONG=[
 ("8.4", "hard", "a", "Explain the formation of stationary waves in an air column. Derive expressions for the frequencies of the harmonics produced in (i) a pipe open at both ends and (ii) a pipe closed at one end.",
  "When a sound wave travels down a pipe it is reflected at the end; the incident and reflected waves of the same "
  "frequency and amplitude superpose to form a stationary wave. A closed end is always a node (air cannot move); an open "
  "end is always an antinode.\n"
  "(i) Open pipe (antinodes at both ends): the simplest mode has one node in the middle, so L = λ₁/2 ⇒ λ₁ = 2L, "
  "f₁ = v/2L. Next modes: L = λ₂, L = 3λ₃/2, … In general λₙ = 2L/n and fₙ = nv/2L = nf₁, n = 1, 2, 3, … — all harmonics "
  "are present.\n"
  "(ii) Closed pipe (node at the closed end, antinode at the open end): simplest mode L = λ₁/4 ⇒ f₁ = v/4L. Next modes: "
  "L = 3λ/4, 5λ/4, … So fₙ = nv/4L with n = 1, 3, 5, … — only odd harmonics are present.\n"
  "For the same length, the fundamental of a closed pipe is half that of an open pipe."),
 ("8.5", "medium", "b", "A train approaches a stationary listener at 30 m s⁻¹ while sounding a whistle of frequency 500 Hz. Find the frequency heard by the listener (i) as the train approaches and (ii) after it has passed and is moving away. (speed of sound = 340 m s⁻¹)",
  "(i) Source approaching: f′ = f × v/(v − u_s) = 500 × 340/(340 − 30) = 500 × 340/310 ≈ 548 Hz.\n"
  "(ii) Source receding: f″ = f × v/(v + u_s) = 500 × 340/370 ≈ 459 Hz.\n"
  "The pitch drops by about 89 Hz as the train passes."),
])

# ───────────────────────── 9 Physical Optics ─────────────────────────
U[9] = dict(MCQ=[
 ("9.1", "easy", "According to Huygens' principle, every point on a wavefront acts as a source of:",
  ["secondary wavelets", "primary rays", "longitudinal waves", "stationary waves"],
  "The new wavefront is the envelope of the secondary wavelets."),
 ("9.2", "medium", "In Young's double-slit experiment, the fringe spacing is given by:",
  ["λL/d", "λd/L", "dL/λ", "λ/(Ld)"],
  "Δy = λL/d, where L is the slit–screen distance and d the slit separation."),
 ("9.2", "easy", "Two sources of light are coherent if they have:",
  ["a constant phase difference", "different frequencies", "only equal intensities", "a randomly changing phase difference"],
  "Coherent sources keep a fixed phase relation, so a steady interference pattern is formed."),
 ("9.3", "hard", "The central spot of Newton's rings seen by reflected light is dark because:",
  ["of the phase change of π on reflection at the denser glass surface", "the air film is thickest there",
   "the lens absorbs light at the centre", "light is diffracted away from the centre"],
  "At the centre the film thickness is zero, and the extra half-wave shift on reflection gives destructive interference."),
 ("9.4", "medium", "For a diffraction grating with grating element d, the condition for the mth-order bright line is:",
  ["d sin θ = mλ", "d cos θ = mλ", "2d sin θ = mλ", "d sin θ = (m + ½)λ"],
  "Waves from adjacent slits reinforce when their path difference d sin θ is a whole number of wavelengths."),
 ("9.5", "easy", "The polarization of light shows that light waves are:",
  ["transverse", "longitudinal", "stationary", "mechanical"],
  "Only transverse waves can have their vibrations confined to one plane."),
], SHORT=[
 ("9.2", "medium", "In Young's double-slit experiment the slits are 0.5 mm apart and the screen is 1.0 m away. The fringe spacing is 1.18 mm. Find the wavelength of the light.",
  "Δy = λL/d ⇒ λ = Δy × d / L = (1.18 × 10⁻³)(0.5 × 10⁻³)/1.0 = 5.9 × 10⁻⁷ m = 590 nm (yellow light)."),
 ("9.3", "medium", "Why do thin films of oil on water show beautiful colours in sunlight?",
  "Light is reflected from both the upper (air–oil) and lower (oil–water) surfaces of the thin film. The two reflected "
  "rays interfere. The path difference depends on the film's thickness and the viewing angle, so at each point some "
  "wavelengths interfere constructively and others destructively. Since white light contains many wavelengths, different "
  "colours are reinforced at different places, producing coloured bands."),
 ("9.5", "easy", "What is plane-polarized light? Can sound waves be polarized? Explain.",
  "Plane-polarized light is light in which the electric field vibrates in one plane only, e.g. light passed through a "
  "Polaroid. Sound waves cannot be polarized because they are longitudinal: their vibrations are along the direction of "
  "travel, so there is no perpendicular direction of vibration that can be selected."),
 ("9.4", "medium", "Why is the diffraction of sound waves more easily observed than the diffraction of light waves?",
  "Diffraction is noticeable only when the size of the obstacle or opening is comparable to the wavelength. Sound waves "
  "have wavelengths from a few centimetres to several metres, similar to doors and walls, so sound bends round them "
  "easily. Light has a wavelength of only about 4–7 × 10⁻⁷ m, so it diffracts noticeably only at very narrow slits or "
  "tiny obstacles."),
], LONG=[
 ("9.2", "hard", "a", "Describe Young's double-slit experiment. Derive the conditions for bright and dark fringes and an expression for the fringe spacing.",
  "Monochromatic light from a single slit falls on two narrow parallel slits S₁ and S₂, a distance d apart, which act as "
  "coherent sources. Their waves overlap and form alternate bright and dark fringes on a screen at distance L.\n"
  "For a point P at distance y from the centre O, the path difference S₂P − S₁P = d sin θ, and for small θ, "
  "sin θ ≈ tan θ = y/L.\n"
  "Bright fringe (constructive): d sin θ = mλ ⇒ y_m = mλL/d, m = 0, 1, 2, …\n"
  "Dark fringe (destructive): d sin θ = (m + ½)λ ⇒ y_m = (m + ½)λL/d.\n"
  "Fringe spacing: Δy = y_(m+1) − y_m = λL/d. The fringes are equally spaced; the spacing increases with λ and L and "
  "decreases as d increases. Measuring Δy, L and d gives the wavelength λ = Δy d/L."),
 ("9.4", "medium", "b", "Light of wavelength 589 nm falls normally on a diffraction grating having 5000 lines per cm. Find (i) the angle of the first-order bright image and (ii) the highest order that can be seen.",
  "Grating element d = 1/5000 cm = 2.0 × 10⁻⁴ cm = 2.0 × 10⁻⁶ m.\n"
  "(i) sin θ₁ = λ/d = 589 × 10⁻⁹/2.0 × 10⁻⁶ = 0.2945 ⇒ θ₁ ≈ 17.1°.\n"
  "(ii) Maximum sin θ = 1 ⇒ m_max = d/λ = 2.0 × 10⁻⁶/589 × 10⁻⁹ ≈ 3.4, so the highest order seen is the 3rd."),
])

# ───────────────────────── 10 Thermodynamics ─────────────────────────
U[10] = dict(MCQ=[
 ("10.2", "easy", "The first law of thermodynamics is a statement of the law of conservation of:",
  ["energy", "mass", "momentum", "charge"],
  "Q = ΔU + W: heat supplied is shared between internal energy and work."),
 ("10.2", "medium", "In an isothermal process, the change in internal energy of an ideal gas is:",
  ["zero", "equal to the heat supplied", "equal to the work done on the gas", "maximum"],
  "The internal energy of an ideal gas depends only on temperature, which stays constant."),
 ("10.2", "easy", "In an adiabatic process:",
  ["no heat enters or leaves the system", "the temperature stays constant",
   "the pressure stays constant", "the volume stays constant"],
  "Adiabatic means Q = 0, so W = −ΔU."),
 ("10.3", "medium", "For one mole of an ideal gas, Cp − Cv is equal to:",
  ["R", "γ", "R/γ", "2R"],
  "The extra heat at constant pressure does work PΔV = RΔT per mole per kelvin."),
 ("10.4", "hard", "The efficiency of a Carnot engine working between 400 K and 300 K is:",
  ["25%", "75%", "33%", "100%"],
  "η = 1 − T₂/T₁ = 1 − 300/400 = 0.25."),
 ("10.5", "medium", "In every natural (irreversible) process, the total entropy of the system and its surroundings:",
  ["increases", "decreases", "remains constant", "becomes zero"],
  "This is the entropy form of the second law of thermodynamics."),
], SHORT=[
 ("10.1", "easy", "Is it possible to convert internal energy into mechanical energy? Explain with an example.",
  "Yes. In a heat engine such as a car engine, burning fuel raises the internal energy of the gases in the cylinder. The "
  "hot gases expand and push the piston, doing mechanical work, and their internal energy falls. Similarly, steam in a "
  "steam engine converts part of its internal energy into work."),
 ("10.4", "medium", "State the second law of thermodynamics in the Kelvin and Clausius forms.",
  "Kelvin statement: it is impossible to construct a heat engine, working in a cycle, that takes heat from a hot source "
  "and converts all of it into work without rejecting some heat to a colder sink. Clausius statement: heat cannot flow "
  "by itself from a colder body to a hotter body; work must be done (as in a refrigerator) to make it do so."),
 ("10.3", "medium", "Why is the molar specific heat of a gas at constant pressure greater than that at constant volume?",
  "At constant volume all the heat supplied increases the internal energy (temperature) of the gas. At constant pressure "
  "the gas expands as it is heated, so part of the heat is used to do work against the external pressure, and more heat is "
  "needed to produce the same rise in temperature. Hence Cp > Cv, and for one mole Cp − Cv = R."),
 ("10.5", "medium", "Calculate the change in entropy when 1.0 kg of ice at 0 °C melts into water at 0 °C. (latent heat of fusion = 3.36 × 10⁵ J kg⁻¹)",
  "Heat absorbed Q = mL = 1.0 × 3.36 × 10⁵ = 3.36 × 10⁵ J at T = 273 K.\n"
  "ΔS = Q/T = 3.36 × 10⁵/273 ≈ 1.23 × 10³ J K⁻¹ (an increase in entropy)."),
], LONG=[
 ("10.3", "medium", "a", "Define the molar specific heats Cv and Cp of a gas. Show that for an ideal gas Cp − Cv = R.",
  "Cv is the heat needed to raise the temperature of one mole of a gas by 1 K at constant volume; Cp is the heat needed "
  "for the same rise at constant pressure.\n"
  "Constant volume: no work is done (ΔV = 0), so by the first law Q_v = ΔU. For n moles heated by ΔT: Q_v = nCvΔT = ΔU.\n"
  "Constant pressure: Q_p = nCpΔT = ΔU + PΔV.\n"
  "The internal energy of an ideal gas depends only on temperature, so ΔU is the same for the same ΔT: ΔU = nCvΔT.\n"
  "So nCpΔT = nCvΔT + PΔV.\n"
  "From PV = nRT at constant pressure: PΔV = nRΔT.\n"
  "nCpΔT = nCvΔT + nRΔT ⇒ Cp − Cv = R (= 8.314 J mol⁻¹ K⁻¹)."),
 ("10.2", "medium", "a", "State the first law of thermodynamics and write its equation with the sign convention. Apply it to (i) an isothermal process and (ii) an adiabatic process, and sketch their P–V curves.",
  "First law: when heat Q is supplied to a system, part of it increases the internal energy (ΔU) and the rest is used to "
  "do external work W: Q = ΔU + W. Sign convention: Q positive when heat is added; W positive when work is done by the "
  "system (expansion).\n"
  "(i) Isothermal (constant temperature, e.g. slow change in a conducting cylinder): T constant ⇒ ΔU = 0 for an ideal "
  "gas, so Q = W. All heat supplied is used to do work. Boyle's law PV = constant holds; the P–V curve is a hyperbola "
  "(isotherm).\n"
  "(ii) Adiabatic (no heat exchange, e.g. rapid change in an insulated cylinder): Q = 0 ⇒ W = −ΔU. In expansion the gas "
  "does work at the cost of internal energy and cools; in compression it warms (e.g. a bicycle pump gets hot). "
  "PV^γ = constant; the P–V curve (adiabat) is steeper than the isotherm.\n"
  "Sketch: two falling curves on P–V axes, the adiabat falling more steeply than the isotherm through the same point."),
 ("10.4", "hard", "a", "What is a Carnot engine? Describe the four steps of the Carnot cycle with a P–V diagram, and write the expression for its efficiency.",
  "A Carnot engine is an ideal reversible heat engine working between a hot source at T₁ and a cold sink at T₂, using an "
  "ideal gas in a cylinder with a frictionless, perfectly insulating piston.\n"
  "1. Isothermal expansion (A → B) at T₁: the gas absorbs heat Q₁ from the source and does work.\n"
  "2. Adiabatic expansion (B → C): the cylinder is insulated; the gas does work and cools from T₁ to T₂.\n"
  "3. Isothermal compression (C → D) at T₂: work is done on the gas and it rejects heat Q₂ to the sink.\n"
  "4. Adiabatic compression (D → A): the gas is compressed and its temperature rises back to T₁.\n"
  "P–V diagram: a closed loop ABCDA of two isotherms and two adiabats; the enclosed area equals the net work W = Q₁ − Q₂.\n"
  "Efficiency η = W/Q₁ = 1 − Q₂/Q₁ = 1 − T₂/T₁.\n"
  "η depends only on the two temperatures, and is less than 100% since T₂ cannot be 0 K. No real engine working between "
  "the same temperatures can be more efficient (Carnot's theorem)."),
 ("10.3", "medium", "b", "For a certain gas Cv = 20.8 J mol⁻¹ K⁻¹. Find (i) Cp, (ii) the heat needed to raise the temperature of 2 moles of the gas by 50 K at constant pressure, and (iii) the work done by the gas during this heating. (R = 8.314 J mol⁻¹ K⁻¹)",
  "(i) Cp = Cv + R = 20.8 + 8.314 ≈ 29.1 J mol⁻¹ K⁻¹.\n"
  "(ii) Q_p = nCpΔT = 2 × 29.114 × 50 ≈ 2.91 × 10³ J.\n"
  "(iii) W = PΔV = nRΔT = 2 × 8.314 × 50 ≈ 831 J (check: ΔU = nCvΔT = 2080 J and 2080 + 831 ≈ 2911 J)."),
 ("10.2", "medium", "b", "A gas absorbs 2000 J of heat and expands at a constant pressure of 1.0 × 10⁵ Pa from a volume of 0.010 m³ to 0.015 m³. Find (i) the work done by the gas and (ii) the change in its internal energy.",
  "(i) W = PΔV = 1.0 × 10⁵ × (0.015 − 0.010) = 500 J.\n"
  "(ii) First law: ΔU = Q − W = 2000 − 500 = 1500 J (internal energy increases)."),
 ("10.4", "medium", "b", "A Carnot engine works between a source at 227 °C and a sink at 27 °C. It absorbs 5000 J of heat from the source in each cycle. Find (i) its efficiency, (ii) the work done per cycle and (iii) the heat rejected to the sink per cycle.",
  "T₁ = 227 + 273 = 500 K; T₂ = 27 + 273 = 300 K.\n"
  "(i) η = 1 − T₂/T₁ = 1 − 300/500 = 0.40 = 40%.\n"
  "(ii) W = ηQ₁ = 0.40 × 5000 = 2000 J.\n"
  "(iii) Q₂ = Q₁ − W = 5000 − 2000 = 3000 J."),
])
