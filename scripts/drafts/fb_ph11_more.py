"""Extra MCQs and ERQs for Federal Board Physics 11 under the 50% MCQ pattern (2026). Imported by fb_ph11.py.
MORE: straight MCQs; SCEN: situation-based MCQs; ERQX: extra extended questions. g = 9.8 m/s²."""

MORE, SCEN, ERQX = {}, {}, {}

MORE[1] = [
("A-03", "easy", "The dimensions of force are:", ["[MLT⁻²]", "[MLT⁻¹]", "[ML²T⁻²]", "[MT⁻²]"], "ma."),
("A-03", "easy", "The dimensions of velocity are:", ["[LT⁻¹]", "[LT⁻²]", "[ML⁻¹]", "[L²T]"], "Length/time."),
("A-04", "medium", "The number of significant figures in 0.00340 is:", ["3", "5", "2", "6"], "Leading zeros don't count."),
("A-02", "easy", "The number of SI base quantities is:", ["7", "5", "6", "9"], "Seven base units."),
("A-02", "easy", "The prefix 'mega' stands for:", ["10⁶", "10³", "10⁹", "10⁻⁶"], "M."),
("A-05", "medium", "Random errors can be reduced by:", ["Taking the mean of repeated readings", "Using a zero-error instrument", "Changing units", "Rounding off"], "Averaging."),
("A-05", "medium", "A zero error in a screw gauge causes a:", ["Systematic error", "Random error", "Personal error only", "No error"], "Same each reading."),
("A-02", "easy", "The light-year is a unit of:", ["Distance", "Time", "Speed", "Luminosity"], "Distance light travels in a year."),
]
MORE[2] = [
("B-01", "medium", "For a body to be in translational equilibrium:", ["The vector sum of forces must be zero", "The sum of torques must be zero only", "It must be at rest only", "It must move in a circle"], "First condition."),
]
MORE[5] = [
("B-24", "easy", "The SI unit of Young's modulus is:", ["N m⁻² (Pa)", "N m", "N", "No unit"], "Stress/strain."),
("B-26", "medium", "Hooke's law states that within the proportional limit:", ["Stress is proportional to strain", "Stress is inversely proportional to strain", "Strain is constant", "Stress is zero"], "Linear region."),
]
MORE[6] = [
("B-29", "medium", "If the speed of a body is doubled, its kinetic energy becomes:", ["Four times", "Two times", "Half", "Unchanged"], "KE ∝ v²."),
("B-30", "easy", "Work done by a force is zero when the angle between force and displacement is:", ["90°", "0°", "45°", "180°"], "cos 90° = 0."),
("B-32", "medium", "One kilowatt-hour equals:", ["3.6 × 10⁶ J", "3.6 × 10³ J", "1000 J", "3600 J"], "1000 W × 3600 s."),
]
MORE[8] = [
("C-02", "easy", "Boyle's law holds when the gas's:", ["Temperature is constant", "Pressure is constant", "Volume is constant", "Mass changes"], "PV = constant."),
("C-01", "easy", "Absolute zero on the Celsius scale is about:", ["−273 °C", "0 °C", "−100 °C", "273 °C"], "0 K."),
("C-10", "easy", "In an adiabatic process:", ["No heat enters or leaves the system", "Temperature is constant", "Volume is constant", "Pressure is constant"], "Q = 0."),
("C-08", "medium", "In an isochoric process, the work done by the gas is:", ["Zero", "Maximum", "Equal to heat absorbed", "Negative always"], "No volume change."),
("C-12", "medium", "No heat engine can be 100% efficient. This is a statement of the:", ["Second law of thermodynamics", "First law of thermodynamics", "Zeroth law", "Boyle's law"], "Kelvin statement."),
]
MORE[10] = [
("E-02", "easy", "Electric potential is a:", ["Scalar quantity", "Vector quantity", "Unit of charge", "Type of field line"], "Energy per charge."),
("E-07", "medium", "The electric field inside a hollow charged conductor (a Faraday cage) is:", ["Zero", "Maximum", "Equal to outside", "Infinite"], "Charges reside on surface."),
]
MORE[11] = [
("E-12", "easy", "The SI unit of resistivity is:", ["Ω m", "Ω", "Ω/m", "S"], "ρ = RA/L."),
]
MORE[12] = [
("E-30", "easy", "The SI unit of magnetic flux density is the:", ["Tesla", "Weber", "Henry", "Gauss only"], "N A⁻¹ m⁻¹."),
]
MORE[13] = [
("F-03", "medium", "According to special relativity, the speed of light in vacuum is:", ["The same for all inertial observers", "Different for moving observers", "Infinite", "Zero for a moving source"], "Second postulate."),
("F-08", "medium", "The relation E = mc² shows that:", ["Mass and energy are equivalent", "Mass is always conserved separately", "Energy has no mass", "Light has rest mass"], "Equivalence."),
("F-08", "medium", "GPS satellites need relativistic corrections because:", ["Their clocks run at a slightly different rate from clocks on Earth", "They move faster than light", "They have no mass", "They use sound waves"], "Time dilation."),
]
MORE[14] = [
("F-12", "medium", "A neutron is made of:", ["One up and two down quarks", "Two up and one down quark", "Three down quarks", "An electron and a proton only"], "udd."),
("F-11", "easy", "The electron belongs to the family of:", ["Leptons", "Baryons", "Mesons", "Quarks"], "Fundamental lepton."),
("F-15", "easy", "The antiparticle of the electron is the:", ["Positron", "Proton", "Neutron", "Neutrino"], "Same mass, opposite charge."),
("F-11", "medium", "A meson consists of:", ["A quark and an antiquark", "Three quarks", "Two leptons", "A proton and a neutron"], "Quark-antiquark pair."),
("F-14", "medium", "The baryon number of a proton is:", ["+1", "0", "−1", "+⅓"], "Three quarks × ⅓."),
]

SCEN[3] = [
("B-05", "medium", "A ball is kicked at 20 m/s at 30° above the horizontal. Its horizontal velocity component is about:", ["17.3 m/s", "10 m/s", "20 m/s", "34.6 m/s"], "20 cos 30°."),
("B-05", "medium", "The same ball (20 m/s at 30°) reaches its highest point. Its vertical velocity there is:", ["Zero", "10 m/s", "17.3 m/s", "9.8 m/s"], "Momentarily zero."),
("B-05", "medium", "For a ball kicked at 20 m/s at 30°, the time to reach maximum height is about (g = 9.8 m/s²):", ["1.02 s", "2.04 s", "0.5 s", "3.5 s"], "u sin θ/g."),
("B-06", "medium", "A plane flying horizontally at 100 m/s at a height of 490 m drops a food packet. It reaches the ground after:", ["10 s", "4.9 s", "100 s", "20 s"], "√(2h/g)."),
("B-06", "medium", "The packet dropped from the plane (100 m/s, 490 m high) lands at a horizontal distance of:", ["1000 m", "490 m", "100 m", "4900 m"], "100 × 10."),
]
SCEN[4] = [
("B-08", "medium", "A Ferris wheel of radius 10 m makes one turn every 40 s. Its angular speed is about:", ["0.157 rad/s", "0.25 rad/s", "6.28 rad/s", "40 rad/s"], "2π/40."),
("B-15", "medium", "A rider on the Ferris wheel (r = 10 m, one turn in 40 s) moves with a linear speed of about:", ["1.57 m/s", "0.157 m/s", "15.7 m/s", "4 m/s"], "rω."),
("B-15", "medium", "The rider's centripetal acceleration on this Ferris wheel (v ≈ 1.57 m/s, r = 10 m) is about:", ["0.25 m/s²", "2.5 m/s²", "9.8 m/s²", "0.025 m/s²"], "v²/r."),
("B-08", "medium", "In 10 s, the Ferris wheel (one turn in 40 s) turns through an angle of:", ["π/2 rad", "π rad", "2π rad", "π/4 rad"], "Quarter turn."),
("B-14", "medium", "The centripetal force on the Ferris wheel rider is directed:", ["Towards the centre of the wheel", "Away from the centre", "Along the tangent", "Vertically upward always"], "Centre-seeking."),
]
SCEN[7] = [
("B-38", "medium", "Water flows at 2 m/s in a pipe of cross-section 4 cm², which narrows to 1 cm². The speed in the narrow part is:", ["8 m/s", "0.5 m/s", "2 m/s", "4 m/s"], "A₁v₁ = A₂v₂."),
("B-40", "medium", "In the narrow part of this pipe, the water pressure compared with the wide part is:", ["Lower", "Higher", "The same", "Zero"], "Bernoulli."),
("B-38", "medium", "The volume flow rate in the pipe (4 cm² at 2 m/s) is:", ["8 × 10⁻⁴ m³/s", "8 m³/s", "2 × 10⁻⁴ m³/s", "8 × 10⁻² m³/s"], "Av."),
("B-40", "medium", "Air flows faster over the curved top of an aeroplane wing than below it. This produces:", ["Lift, because pressure above is lower", "Drag only", "Lift, because pressure above is higher", "No force"], "Bernoulli."),
("B-40", "medium", "A spray gun sucks paint up a tube when air is blown fast across its top. This works because:", ["Fast-moving air has low pressure", "Fast-moving air has high pressure", "Paint is lighter than air", "Gravity pulls the paint up"], "Bernoulli."),
]
SCEN[9] = [
("D-14", "medium", "An ambulance siren of 700 Hz approaches a pedestrian at 30 m/s (sound speed 340 m/s). The pitch he hears is about:", ["768 Hz", "700 Hz", "643 Hz", "730 Hz"], "f v/(v − vs)."),
("D-14", "medium", "After the ambulance passes and moves away at 30 m/s, the pedestrian hears about:", ["643 Hz", "768 Hz", "700 Hz", "670 Hz"], "f v/(v + vs)."),
("D-14", "easy", "As the ambulance passes the pedestrian, the pitch he hears:", ["Drops suddenly", "Rises suddenly", "Stays the same", "Becomes zero"], "Approach then recede."),
("D-14", "medium", "Traffic police measure car speeds with a radar gun. This uses the:", ["Doppler effect", "Photoelectric effect", "Beats only", "Polarisation"], "Frequency shift."),
("D-14", "medium", "If the ambulance were at rest and the pedestrian ran towards it, the pitch he hears would be:", ["Higher than 700 Hz", "Lower than 700 Hz", "Exactly 700 Hz", "Zero"], "Observer approaching."),
]
SCEN[11] = [
("E-17", "medium", "Resistors of 2 Ω, 3 Ω and 6 Ω are connected in series. The total resistance is:", ["11 Ω", "1 Ω", "6 Ω", "36 Ω"], "Sum."),
("E-17", "medium", "The same three resistors (2 Ω, 3 Ω, 6 Ω) in parallel have an equivalent resistance of:", ["1 Ω", "11 Ω", "2 Ω", "0.5 Ω"], "1/2 + 1/3 + 1/6 = 1."),
("E-17", "medium", "The 3 Ω and 6 Ω resistors are in parallel, and this pair is in series with the 2 Ω resistor across a 12 V battery. The current from the battery is:", ["3 A", "1.09 A", "6 A", "12 A"], "2 + 2 = 4 Ω."),
("E-17", "easy", "In a parallel combination, each resistor has the same:", ["Potential difference", "Current", "Resistance", "Power"], "Same terminals."),
("E-17", "medium", "When the three resistors are in series across 12 V, the current is about:", ["1.09 A", "12 A", "3 A", "0.5 A"], "12/11."),
]
SCEN[14] = [
("F-17", "medium", "In particle physics, forces act through exchange particles. The electromagnetic force is carried by:", ["Photons", "Gluons", "W and Z bosons", "Neutrinos"], "EM boson."),
("F-17", "medium", "The force that holds quarks together inside protons is carried by:", ["Gluons", "Photons", "W bosons", "Electrons"], "Strong force."),
("F-17", "medium", "Beta decay of a neutron into a proton is caused by the:", ["Weak nuclear force", "Strong nuclear force", "Electromagnetic force", "Gravitational force"], "Weak interaction."),
("F-17", "medium", "Of the four fundamental forces, the weakest is:", ["Gravity", "Weak nuclear force", "Electromagnetic force", "Strong force"], "Very weak."),
("F-17", "medium", "The weak nuclear force is carried by:", ["W and Z bosons", "Photons", "Gluons", "Gravitons only"], "Massive bosons."),
]

ERQX[9] = [
("D-12", "hard", "Show that the frequencies of stationary waves on a stretched string fixed at both ends are quantized, fₙ = nv/2L. A 1 m string has wave speed 200 m/s; find its first three harmonics.", "Nodes at both ends, so the length holds whole loops: L = nλₙ/2 ⇒ λₙ = 2L/n and fₙ = v/λₙ = nv/2L (n = 1, 2, 3, ...), only these frequencies are allowed. f₁ = 200/2 = 100 Hz, f₂ = 200 Hz, f₃ = 300 Hz."),
]
ERQX[12] = [
("E-35", "hard", "Use Ampere's law to derive B = μ₀nI for a long solenoid. How does an iron core change the field? Find B for 1000 turns per metre carrying 2 A, with and without an iron core of relative permeability 1000.", "Rectangular Amperian loop with one side inside: B·L = μ₀(nL)I ⇒ B = μ₀nI (field outside ≈ 0). Iron core: B = μᵣμ₀nI, much stronger because domains align. B = 4π × 10⁻⁷ × 1000 × 2 ≈ 2.51 × 10⁻³ T; with core ≈ 2.51 T."),
]
