# -*- coding: utf-8 -*-
"""Balochistan (BTBB) Physics 11 (Grade XI / HSSC-I) — English only (Inter is English medium). Written by
PaperBank in our own words from the BTBB "A Textbook of Physics Grade 11" (Based on National Curriculum 2022-23),
11 units. Numericals verified by scripts/check_bq_phys11.py (g = 9.8 m/s²).
Format — MCQ: (sec, diff, q, [correct, w, w, w], why); SHORT/LONG: (sec, diff, q, ans)."""

U = {}

U[1] = dict(MCQ=[
 ("1.1", "easy", "The number of base units in the International System (SI) is:", ["7", "5", "3", "9"], "SI has seven base units."),
 ("1.2", "medium", "The SI unit of force, the newton, in base units is:", ["kg·m·s⁻²", "kg·m·s⁻¹", "kg·m²·s⁻²", "kg·s⁻²"], "F = ma, so N = kg·m·s⁻²."),
 ("1.3", "medium", "The number of significant figures in 0.00450 is:", ["3", "5", "2", "6"], "Leading zeros are not significant; 4, 5 and the trailing 0 are."),
], SHORT=[
 ("1.1", "easy", "Differentiate between base and derived units with one example of each.", "Base units are the seven fundamental SI units that are independent, e.g. metre (length); derived units are formed from base units, e.g. newton (force) = kg·m·s⁻²."),
 ("1.3", "medium", "What are significant figures? State how many are in 6.040.", "Significant figures are the digits in a measurement that are known reliably plus one estimated digit; 6.040 has four significant figures."),
 ("1.2", "medium", "What is dimensional analysis and state one of its uses.", "Dimensional analysis expresses physical quantities in terms of base dimensions (M, L, T); it is used to check the correctness (homogeneity) of equations and to derive relationships between quantities."),
], LONG=[
 ("1.2", "hard", "Check the homogeneity of the equation v = u + at using dimensions (v, u = velocity, a = acceleration, t = time).", "[v] = LT⁻¹. [u] = LT⁻¹. [at] = (LT⁻²)(T) = LT⁻¹. Since every term has the dimension LT⁻¹, the equation is dimensionally homogeneous (correct)."),
])

U[2] = dict(MCQ=[
 ("2.1", "easy", "A physical quantity having both magnitude and direction is a:", ["Vector", "Scalar", "Unit", "Dimension"], "Vectors have magnitude and direction."),
 ("2.2", "medium", "The magnitude of the resultant of two perpendicular vectors 3 N and 4 N is:", ["5 N", "7 N", "1 N", "12 N"], "R = √(3²+4²) = √25 = 5 N."),
 ("2.3", "medium", "The dot product of two perpendicular vectors is:", ["Zero", "Maximum", "One", "Negative"], "A·B = AB cos90° = 0."),
], SHORT=[
 ("2.1", "easy", "Differentiate between scalar and vector quantities with one example each.", "A scalar has only magnitude, e.g. mass or time; a vector has both magnitude and direction, e.g. force or velocity."),
 ("2.3", "medium", "Define the dot (scalar) product and cross (vector) product of two vectors.", "The dot product A·B = AB cosθ gives a scalar; the cross product A×B = AB sinθ (n̂) gives a vector perpendicular to both A and B."),
 ("2.2", "medium", "Find the resultant of two perpendicular forces of 6 N and 8 N.", "R = √(6² + 8²) = √(36 + 64) = √100 = 10 N."),
], LONG=[])

U[3] = dict(MCQ=[
 ("3.1", "easy", "The product of mass and velocity is called:", ["Momentum", "Force", "Energy", "Power"], "p = mv is momentum."),
 ("3.2", "medium", "A body of mass 2 kg moving at 5 m/s has kinetic energy of:", ["25 J", "10 J", "50 J", "5 J"], "KE = ½mv² = ½(2)(25) = 25 J."),
 ("3.3", "medium", "The SI unit of power is the:", ["Watt", "Joule", "Newton", "Pascal"], "Power is measured in watts (J/s)."),
], SHORT=[
 ("3.1", "easy", "State the law of conservation of linear momentum.", "In the absence of an external force, the total linear momentum of an isolated system remains constant; momentum before = momentum after."),
 ("3.2", "medium", "Define work and state its SI unit.", "Work is done when a force moves its point of application in the direction of the force: W = F·d·cosθ; its SI unit is the joule (J)."),
 ("3.2", "medium", "A 3 kg body moves at 4 m/s. Calculate its kinetic energy.", "KE = ½mv² = ½(3)(4²) = ½(3)(16) = 24 J."),
], LONG=[
 ("3.2", "hard", "A force of 20 N moves a body 5 m in the direction of the force. Find the work done and the power if it takes 4 s.", "Work W = F·d = 20 × 5 = 100 J. Power P = W/t = 100/4 = 25 W."),
])

U[4] = dict(MCQ=[
 ("4.1", "easy", "The rate of change of angular displacement is called:", ["Angular velocity", "Torque", "Angular momentum", "Moment of inertia"], "Angular velocity ω = Δθ/Δt."),
 ("4.2", "medium", "The turning effect of a force about an axis is called:", ["Torque", "Momentum", "Work", "Power"], "Torque τ = r × F."),
 ("4.3", "medium", "One complete revolution equals an angle of:", ["2π radians", "π radians", "π/2 radians", "4π radians"], "A full circle is 2π radians."),
], SHORT=[
 ("4.1", "easy", "Define angular velocity and give its SI unit.", "Angular velocity is the rate of change of angular displacement, ω = Δθ/Δt; its SI unit is radian per second (rad/s)."),
 ("4.2", "medium", "Define torque and write its formula.", "Torque is the turning effect of a force about an axis; τ = r F sinθ, where r is the distance from the axis and θ the angle between r and F."),
 ("4.3", "medium", "What is the relation between linear velocity v and angular velocity ω?", "v = rω, where r is the radius of the circular path."),
], LONG=[
 ("4.2", "medium", "Define moment of inertia and centripetal force, and give the formula for centripetal force.", "Moment of inertia is the rotational analogue of mass — the resistance of a body to change in its rotational motion, depending on mass and its distribution about the axis. Centripetal force is the force directed towards the centre that keeps a body moving in a circle; F = mv²/r = mrω²."),
])

U[5] = dict(MCQ=[
 ("5.1", "easy", "The force per unit area applied to a solid is called:", ["Stress", "Strain", "Modulus", "Pressure gradient"], "Stress = force/area."),
 ("5.2", "medium", "The ratio of stress to strain within the elastic limit is the:", ["Young's modulus", "Density", "Pressure", "Weight"], "Young's modulus = stress/strain."),
 ("5.1", "medium", "Strain has:", ["No unit", "Unit of pascal", "Unit of newton", "Unit of metre"], "Strain is a ratio of lengths, so it is dimensionless."),
], SHORT=[
 ("5.1", "easy", "Define stress and strain.", "Stress is the restoring force per unit area produced in a body (F/A); strain is the fractional change in dimension (change in length ÷ original length). Strain has no unit."),
 ("5.2", "medium", "State Hooke's law.", "Within the elastic limit, the stress produced in a body is directly proportional to the strain: stress ∝ strain, so stress/strain = a constant (the modulus of elasticity)."),
], LONG=[])

U[6] = dict(MCQ=[
 ("6.1", "easy", "The upward force exerted by a fluid on a body immersed in it is called:", ["Upthrust (buoyant force)", "Weight", "Friction", "Tension"], "The buoyant force (upthrust) acts upward."),
 ("6.2", "medium", "According to Bernoulli's principle, where the speed of a fluid is high, its pressure is:", ["Low", "High", "Zero", "Unchanged"], "Faster flow means lower pressure."),
 ("6.1", "medium", "The resistance to the flow of a fluid is called its:", ["Viscosity", "Density", "Pressure", "Elasticity"], "Viscosity is fluid friction."),
], SHORT=[
 ("6.2", "easy", "State Bernoulli's principle.", "Bernoulli's principle states that for a streamline flow of an ideal fluid, where the speed of the fluid is high the pressure is low, and where the speed is low the pressure is high (the total energy per unit volume stays constant)."),
 ("6.1", "medium", "What is terminal velocity?", "Terminal velocity is the constant maximum velocity reached by a body falling through a fluid when the net force on it becomes zero (weight is balanced by upthrust and drag)."),
], LONG=[
 ("6.1", "medium", "State Archimedes' principle and explain the condition for a body to float.", "Archimedes' principle states that a body wholly or partly immersed in a fluid experiences an upward buoyant force equal to the weight of the fluid it displaces. A body floats when the buoyant force (upthrust) equals its weight, which happens when the body's average density is less than or equal to that of the fluid."),
])

U[7] = dict(MCQ=[
 ("7.1", "easy", "The internal energy of an ideal gas depends only on its:", ["Temperature", "Volume", "Pressure", "Shape"], "For an ideal gas, internal energy depends on temperature."),
 ("7.2", "medium", "The first law of thermodynamics is a statement of the conservation of:", ["Energy", "Momentum", "Charge", "Mass"], "ΔU = Q − W is energy conservation."),
 ("7.3", "medium", "Absolute zero on the Kelvin scale is:", ["0 K", "273 K", "−273 K", "100 K"], "Absolute zero is 0 K (−273 °C)."),
], SHORT=[
 ("7.2", "easy", "State the first law of thermodynamics.", "The first law states that heat supplied to a system (Q) equals the increase in its internal energy (ΔU) plus the work done by the system (W): Q = ΔU + W. It is the law of conservation of energy for heat."),
 ("7.3", "medium", "Convert 27 °C into the Kelvin scale.", "K = °C + 273 = 27 + 273 = 300 K."),
 ("7.1", "medium", "What is meant by an ideal gas?", "An ideal gas is a hypothetical gas whose molecules have no intermolecular forces and negligible volume, and which obeys the gas laws (PV = nRT) exactly at all temperatures and pressures."),
], LONG=[
 ("7.3", "medium", "State the second law of thermodynamics and define the efficiency of a heat engine.", "The second law states that heat cannot flow spontaneously from a colder body to a hotter body, and no heat engine can convert all the heat it absorbs completely into work. The efficiency of a heat engine is the ratio of useful work output to heat input: η = W/Qᵢₙ = (Qᵢₙ − Qₒᵤₜ)/Qᵢₙ."),
])

U[8] = dict(MCQ=[
 ("8.1", "easy", "A wave in which particles vibrate parallel to the direction of propagation is a:", ["Longitudinal wave", "Transverse wave", "Electromagnetic wave", "Standing wave"], "Sound is a longitudinal wave."),
 ("8.2", "medium", "The relation between wave speed v, frequency f and wavelength λ is:", ["v = fλ", "v = f/λ", "v = λ/f", "v = f + λ"], "Wave speed = frequency × wavelength."),
 ("8.2", "medium", "A wave of frequency 50 Hz and wavelength 4 m has a speed of:", ["200 m/s", "54 m/s", "12.5 m/s", "46 m/s"], "v = fλ = 50 × 4 = 200 m/s."),
], SHORT=[
 ("8.1", "easy", "Differentiate between transverse and longitudinal waves with one example each.", "In a transverse wave the particles vibrate at right angles to the direction of travel, e.g. light or water waves; in a longitudinal wave they vibrate along the direction of travel, e.g. sound waves."),
 ("8.2", "medium", "A sound wave has a frequency of 340 Hz and a wavelength of 1 m. Find its speed.", "v = fλ = 340 × 1 = 340 m/s."),
 ("8.2", "medium", "Define resonance.", "Resonance occurs when a body is made to vibrate by a periodic force whose frequency equals the body's natural frequency, producing vibrations of large amplitude."),
], LONG=[
 ("8.2", "hard", "A wave travels at 320 m/s with a frequency of 256 Hz. Find its wavelength and its time period.", "Wavelength λ = v/f = 320/256 = 1.25 m. Time period T = 1/f = 1/256 ≈ 0.0039 s."),
])

U[9] = dict(MCQ=[
 ("9.1", "easy", "The SI unit of electric charge is the:", ["Coulomb", "Ampere", "Volt", "Ohm"], "Charge is measured in coulombs."),
 ("9.2", "medium", "According to Ohm's law, V = IR, the resistance when V = 12 V and I = 3 A is:", ["4 Ω", "36 Ω", "15 Ω", "0.25 Ω"], "R = V/I = 12/3 = 4 Ω."),
 ("9.1", "medium", "Coulomb's law states that the force between two charges is inversely proportional to the:", ["Square of the distance", "Distance", "Charge", "Mass"], "F ∝ 1/r²."),
], SHORT=[
 ("9.1", "easy", "State Coulomb's law.", "Coulomb's law states that the electrostatic force between two point charges is directly proportional to the product of the charges and inversely proportional to the square of the distance between them: F = k q₁q₂/r²."),
 ("9.2", "medium", "State Ohm's law and write its formula.", "Ohm's law states that, at constant temperature, the current through a conductor is directly proportional to the potential difference across it: V = IR, where R is the resistance."),
 ("9.2", "medium", "A current of 2 A flows through a 6 Ω resistor. Find the potential difference across it.", "V = IR = 2 × 6 = 12 V."),
], LONG=[
 ("9.2", "hard", "Three resistors of 2 Ω, 3 Ω and 5 Ω are connected in series across a 20 V battery. Find the total resistance and the current.", "In series, total resistance R = 2 + 3 + 5 = 10 Ω. Current I = V/R = 20/10 = 2 A."),
])

U[10] = dict(MCQ=[
 ("10.1", "easy", "A current-carrying conductor produces around it a:", ["Magnetic field", "Electric charge", "Sound wave", "Gravitational field"], "Moving charge (current) creates a magnetic field."),
 ("10.2", "medium", "The production of an EMF due to a changing magnetic flux is called:", ["Electromagnetic induction", "Electrolysis", "Resonance", "Refraction"], "A changing flux induces an EMF (Faraday's law)."),
 ("10.2", "medium", "A device that converts mechanical energy into electrical energy is a:", ["Generator", "Motor", "Transformer", "Battery"], "A generator converts mechanical to electrical energy."),
], SHORT=[
 ("10.2", "easy", "State Faraday's law of electromagnetic induction.", "Faraday's law states that the induced EMF in a circuit is directly proportional to the rate of change of magnetic flux through it."),
 ("10.2", "medium", "Differentiate between an electric motor and a generator.", "A motor converts electrical energy into mechanical energy (it uses a current to produce motion); a generator converts mechanical energy into electrical energy (it uses motion to produce a current)."),
], LONG=[])

U[11] = dict(MCQ=[
 ("11.1", "easy", "The idea that light consists of small packets of energy called photons is part of:", ["Quantum theory", "Wave theory only", "Newton's laws", "Ohm's law"], "Photons come from quantum theory."),
 ("11.2", "medium", "The emission of electrons from a metal surface when light falls on it is called the:", ["Photoelectric effect", "Compton effect", "Doppler effect", "Photosynthesis"], "Light ejecting electrons is the photoelectric effect."),
 ("11.1", "medium", "According to Einstein, the energy of a photon is given by:", ["E = hf", "E = mc", "E = ½mv²", "E = IR"], "Photon energy E = hf (h = Planck's constant)."),
], SHORT=[
 ("11.2", "easy", "What is the photoelectric effect?", "The photoelectric effect is the emission of electrons from the surface of a metal when light of a suitable (high enough) frequency falls on it."),
 ("11.1", "medium", "State Einstein's photon energy equation and name the terms.", "E = hf, where E is the energy of a photon, h is Planck's constant and f is the frequency of the radiation."),
], LONG=[])
