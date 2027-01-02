# -*- coding: utf-8 -*-
"""Class 12 Physics (Punjab) - the book's END-OF-CHAPTER EXERCISE, chapters 15-16. See physics12_exercise_helpers.py.
Exercise pages: ch15 printed pp. 54-56 (PDF 57-59), ch16 printed pp. 79-81 (PDF 82-84). Chapter 15 has no Comprehensive
Questions section, and its Numerical Problems carry no printed answers (all worked out here). The chapter 16 MCQs are printed
as 1-10 without the "16." prefix; they are taken as MCQ 16.1-16.10.
Left out: MCQ 16.4 (potential energy of 8 µC and -8 µC, 2 m apart): the correct value -8 × 10⁻¹²/(πε₀) J is not among the
options as printed (8 × 10⁻⁶/πε₀, +16 × 10⁻⁶/πε₀, -8 × 10⁻⁶/πε₀, -16 × 10⁶/πε₀ J, exponents garbled, stray text in the stem);
the ALP lists MCQ 16.4 anyway.
Misprints fixed: MCQ 15.5 option "Interference is this film" -> "Interference in thin film"; CRQ 15.2 the book puts red at
400 nm and blue at 650 nm (swapped) -> red 650 nm, blue 400 nm; Numerical 15.6 "11.3o" -> 11.3°; MCQ 16.5 "None of the above
statements is true" -> "None of these statements is true" (options are shuffled); "What s" -> "What is"; small grammar fixes.
MCQ 15.4 ("not a necessary condition for interference"): taken as (c) same amplitude, the book's intended answer; (d) "moving
in same direction" is arguably not necessary either (standing waves), so the owner may prefer to drop it.
Book answers wrong (both items are duplicates, X): Numerical 16.1 the book prints 1.2 × 10⁻³ J, correct qEd = 1.2 × 10⁻⁵ J;
Numerical 16.7 the book prints 3.0 × 10¹⁵ electrons, correct CV/e = 4.5 × 10¹⁵.
ALP number vs topic (ALP 1258 lists): ch15 MCQ 15.2 and 15.3 are on Young's double slit (15.5, live) -> possible number
mismatch; MCQ 15.7, 15.8 (grating) fit; Short 15.6-15.8 (grating) and 15.9 (Newton's rings) fit; CRQ 15.4 (why diffraction
of light is hard to see, put under 15.8 where diffraction is defined) fits; Numerical 15.5 is a double-slit problem (15.5,
live) -> possible mismatch; Numerical 15.6, 15.7 (grating) fit. ch16 MCQ 16.4 (PE of two charges, 16.3 live) -> mismatch
(left out anyway); MCQ 16.8 (energy 1/2 CV², 16.7 live) -> possible mismatch; MCQ 16.10 and Short 16.7 (time constant, 16.9)
fit; Short 16.6, CRQ 16.5, Comprehensive 16.3, Numerical 16.6 (combination of capacitors, 16.6) fit; CRQ 16.4 (charging
current, 16.8 live) -> possible mismatch; Comprehensive 16.5 (charging/discharging 16.8 live, its time-constant part is 16.9)
-> partly fits; Numerical 16.8 (PE of two charges, 16.3 live) -> possible mismatch; Numerical 16.9 (exponential discharge,
16.9) fits.
On a removed topic but not listed by the ALP: MCQ 15.6 (diffraction of water waves through a gap; put under 15.8, the only
section that defines diffraction - borderline, could equally be called general wave theory).
Duplicates of existing bank questions (X): MCQ 15.1, 15.5, 16.3, 16.6, 16.7; Short 15.4, 15.5, 16.1-16.5; CRQ 15.5, 16.1,
16.2, 16.3, 16.4, 16.6, 16.7; Comprehensive 16.1, 16.2, 16.4, 16.6; Numerical 15.3, 16.1, 16.2, 16.3, 16.4, 16.5, 16.7."""
exec(open("scripts/drafts/physics12_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 15: Physical Optics (exercise p. 54-56)
 X("MCQ", 15, 1, "15.3", "Light from two lamps on a screen gives no interference pattern because the lamps are:"),
 M(15, 2, 54, "15.5", "Monochromatic light illuminates two narrow parallel slits. The interference pattern which results is observed on a screen some distance beyond the slits. Which change increases the separation between the dark lines of the interference pattern?",
   ["Decreasing the distance between the screen and the slits", "Increasing the distance between the slits",
    "Monochromatic light of higher frequency", "Using monochromatic light of longer wavelength"], 3,
   "Fringe spacing Δy = λL/d increases with λ."),
 M(15, 3, 54, "15.5", "Using monochromatic light, interference fringes are produced on a screen placed a distance L from a pair of slits of separation d. The separation of the fringes is y. Both d and L are now doubled. What is the new fringe separation?",
   ["y/2", "y", "2y", "4y"], 1, "y = λL/d; doubling both L and d leaves y unchanged."),
 M(15, 4, 54, "15.3", "Which of the following is not a necessary condition for two waves to produce interference?",
   ["Waves must be of same type", "Waves must be coherent", "Waves must have same amplitude", "Waves must be moving in same direction"], 2,
   "Interference needs coherent waves of the same type; equal amplitudes only make the minima completely dark."),
 X("MCQ", 15, 5, "15.6", "The colours on a soap bubble are due to:"),
 M(15, 6, 55, "15.8", "Continuous water waves are diffracted through a gap in a barrier in a ripple tank. Which change will cause the diffraction of the waves to increase?",
   ["Increasing the frequency of the waves", "Increasing the width of the gap", "Reducing the wavelength of the waves", "Reducing the width of the gap"], 3,
   "Diffraction is greater when the gap is narrower, comparable to the wavelength."),
 M(15, 7, 55, "15.8", "Which property of a light wave can be determined using a diffraction grating?",
   ["Amplitude", "Intensity", "Speed", "Wavelength"], 3, "d sin θ = nλ gives λ from the measured angle."),
 M(15, 8, 55, "15.8", "The central maximum in a diffraction grating is called:",
   ["zero order", "first order", "second order", "higher order"], 0, "The central maximum is n = 0, the zero-order image."),
 S(15, 1, 55, "15.2", "Can Huygens' principle be applied to sound and water waves? Explain briefly.",
   "Yes. Huygens' principle holds for all waves: every point of a wavefront of sound or water waves acts as a source of secondary wavelets, and the envelope of these wavelets gives the new wavefront (this explains their reflection, refraction and diffraction)."),
 S(15, 2, 55, "15.3", "Why is no interference pattern produced by the two headlights of a car? Explain briefly.",
   "The two headlights are independent sources. Their light is not coherent (the phase difference changes randomly and rapidly) and is not monochromatic, so no steady interference pattern can form; we only see uniform illumination."),
 S(15, 3, 55, "15.6", "Why is an interference pattern observed on soap bubbles but not on window glass or windscreens of cars?",
   "A soap film is very thin (comparable to the wavelength of light), so light reflected from its two surfaces has a small path difference and interferes, giving colours. Window glass is thousands of wavelengths thick; the path difference is large and varies, so the light from the two surfaces is not coherent and no pattern is seen."),
 X("Short", 15, 4, "15.5", "In Young's double slit experiment, what happens to the fringe spacing if the apparatus is placed in water? Why?"),
 X("Short", 15, 5, "15.5", "Compare the double slit arrangements for light and for sound."),
 S(15, 6, 55, "15.8", "For a diffraction grating, what are the advantages of using (a) many slits, (b) narrow slits and (c) closely spaced slits? Explain.",
   "(a) Many slits make the maxima very sharp and bright, so their angles (and λ) can be measured precisely. (b) Narrow slits spread (diffract) the light widely, so many orders are formed and are bright. (c) Closely spaced slits (small d) give large angles, since sin θ = nλ/d, so the orders are well separated."),
 S(15, 7, 55, "15.8", "How can the number of orders in a given diffraction grating be increased?",
   "Since sin θ = nλ/d ≤ 1, the highest order is n_max = d/λ. For a given grating (fixed d) the number of orders is increased by using light of shorter wavelength."),
 S(15, 8, 55, "15.8", "Explain how the pattern would change if red light is replaced with blue light in a given diffraction grating.",
   "Blue light has a shorter wavelength, so by d sin θ = nλ each order appears at a smaller angle: the lines come closer to the central maximum and more orders can be seen."),
 S(15, 9, 55, "15.7", "Why is the central spot in Newton's rings dark?",
   "At the point of contact the air film has zero thickness, so the path difference is zero; but the ray reflected from the lower glass surface (denser medium) suffers a phase change of π (λ/2). The two reflected rays are therefore out of phase and interfere destructively, giving a dark centre."),
 C(15, 1, 55, "15.1", "Light is sometimes described as rays and sometimes as waves. Construct diagrams to explain the differences in both.",
   "Ray picture: light is drawn as straight arrows showing the direction of travel; it explains rectilinear propagation, shadows, reflection and refraction (geometrical optics). Wave picture: light is drawn as wavefronts (surfaces of equal phase) with rays perpendicular to them - plane wavefronts for parallel rays, spherical wavefronts around a point source; it explains interference, diffraction and polarization. So a ray is only the direction of propagation of a wavefront."),
 C(15, 2, 56, "15.3", "Suppose white light falls on a double slit arrangement such that one slit is covered with a red filter (650 nm) and the other with a blue filter (400 nm). Explain what would be observed on the screen.",
   "No interference fringes are seen. Red light comes from one slit and blue light from the other; waves of different wavelengths (frequencies) are not coherent, so no stable pattern forms. The screen shows the overlapping diffraction patches of red and blue light (a uniform magenta region where they overlap)."),
 C(15, 3, 56, "15.5", "What will be the effect on the width and brightness of the fringes in a double slit interference experiment if we decrease the width of one slit to half, keeping all other things the same?",
   "Fringe width Δy = λL/d does not depend on slit width, so it stays the same. Less light passes the narrower slit, so the amplitudes become unequal: bright fringes become less bright and dark fringes are no longer completely dark, i.e. the contrast of the pattern decreases."),
 C(15, 4, 56, "15.8", "Why can we readily observe diffraction effects for sound waves and water waves, but not for light? Is this because light travels so much faster than these other waves? Explain.",
   "No, speed has nothing to do with it. Diffraction is noticeable only when the size of the gap or obstacle is comparable to the wavelength. Sound and water waves have wavelengths of centimetres to metres, like doors and gaps around us, so they bend easily; light has a wavelength of about 5 × 10⁻⁷ m, far smaller than everyday openings, so its diffraction is seen only with very narrow slits or fine gratings."),
 X("CRQ", 15, 5, "15.9", "What is the significance of the path difference in deriving Bragg's equation?"),
 N(15, 1, 56, "15.5", "Coherent light of wavelength 500 nm is incident on two very narrow and closely spaced slits. The interference pattern is observed on a very tall screen that is 2.00 m from the slits. Near the centre of the screen the separation between two adjacent interference maxima is 3.53 cm. What is the distance on the screen between the m = 49 and m = 50 maxima?",
   "Near the centre Δy = λL/d, so d = λL/Δy = (500 × 10⁻⁹ × 2.00)/0.0353 = 2.83 × 10⁻⁵ m. Far from the centre the small-angle formula fails: sin θₘ = mλ/d and yₘ = L tan θₘ. m = 49: sin θ = 49 × 500 × 10⁻⁹/2.83 × 10⁻⁵ = 0.865, θ = 59.9°, y = 2.00 × tan 59.9° = 3.445 m. m = 50: sin θ = 0.883, θ = 61.9°, y = 3.753 m. Distance = 3.753 - 3.445 ≈ 0.31 m (30.7 cm)."),
 N(15, 2, 56, "15.5", "Young's experiment is performed with light from excited helium atoms (λ = 502 nm). Fringes are measured carefully on a screen 1.20 m away from the double slit, and the centre of the 20th fringe (not counting the central bright fringe) is found to be 10.6 mm from the centre of the central bright fringe. What is the separation of the two slits?",
   "Bright fringe: yₘ = mλL/d, so d = mλL/yₘ = (20 × 502 × 10⁻⁹ × 1.20)/(10.6 × 10⁻³) = 1.14 × 10⁻³ m = 1.14 mm."),
 X("Numerical", 15, 3, "15.5", "Coherent light of wavelength 450 nm falls on a pair of slits. On a screen 1.80 m away the distance between dark fringes is 3.90 mm. Find the slit separation."),
 N(15, 4, 56, "15.5", "Two slits spaced 0.450 mm apart are placed 75.0 cm from a screen. What is the distance between the second and third dark lines of the interference pattern on the screen when the slits are illuminated with coherent light of wavelength 500 nm?",
   "Adjacent dark lines are one fringe spacing apart: Δy = λL/d = (500 × 10⁻⁹ × 0.750)/(0.450 × 10⁻³) = 8.33 × 10⁻⁴ m = 0.833 mm."),
 N(15, 5, 56, "15.5", "Two very narrow slits are spaced 1.80 mm apart and are placed 35.0 cm from a screen. What is the distance between the first and second dark lines of the interference pattern when the slits are illuminated with coherent light of wavelength 550 nm?",
   "Δy = λL/d = (550 × 10⁻⁹ × 0.350)/(1.80 × 10⁻³) = 1.07 × 10⁻⁴ m = 0.107 mm."),
 N(15, 6, 56, "15.8", "Monochromatic light is at normal incidence on a plane transmission grating. The first-order maximum in the interference pattern is at an angle of 11.3°. What is the angular position of the fourth-order maximum?",
   "d sin θₙ = nλ, so sin θ₄ = 4 sin θ₁ = 4 × sin 11.3° = 4 × 0.196 = 0.784; θ₄ = sin⁻¹ 0.784 = 51.6°."),
 N(15, 7, 56, "15.8", "If a diffraction grating produces a third-order bright spot for red light of wavelength 700 nm at 65° from the central maximum, at what angle will the second-order bright spot be for violet light of wavelength 400 nm?",
   "Grating spacing: d = nλ/sin θ = (3 × 700 × 10⁻⁹)/sin 65° = 2.32 × 10⁻⁶ m. Violet, n = 2: sin θ = (2 × 400 × 10⁻⁹)/(2.32 × 10⁻⁶) = 0.345; θ = 20.2°."),

 # ---- Chapter 16: Electrostatics / Static Electricity (exercise p. 79-81)
 M(16, 1, 79, "16.1", "What is the work done on an electron by a potential difference of 100 volts?",
   ["1.6 × 10⁻¹⁹ eV", "1.6 × 10⁻¹⁷ eV", "6.25 × 10⁻¹⁷ eV", "100 eV"], 3, "W = qV = e × 100 V = 100 eV."),
 M(16, 2, 79, "16.4", "A parallel plate capacitor of capacitance 50 µF is connected to a battery of 12 volts. The charge stored on each plate is:",
   ["60 µC", "4.2 µC", "6 × 10⁻⁴ C", "4 × 10⁴ C"], 2, "Q = CV = 50 × 10⁻⁶ × 12 = 6 × 10⁻⁴ C."),
 X("MCQ", 16, 3, "16.5", "If a dielectric is inserted between the plates of a charged isolated capacitor, the potential difference:"),
 # MCQ 16.4 left out: no option equals the correct -8 × 10⁻¹²/(πε₀) J (garbled exponents); ALP-listed anyway.
 M(16, 5, 79, "16.1", "The electric potential at a point A is 50 V and at B is 80 V. If the electric field between the charges is uniform, what can be said about the motion of a positive charge from A to B?",
   ["No work is done", "Work is done by the electric field", "Work is done against the electric field", "None of these statements is true"], 2,
   "A positive charge is moved to a higher potential, so work q(V_B - V_A) = q × 30 V is done against the field."),
 X("MCQ", 16, 6, "16.8", "The rate of charging or discharging a capacitor through a resistor depends on the product of resistance and:"),
 X("MCQ", 16, 7, "16.7", "In a charged capacitor, the energy resides in:"),
 M(16, 8, 79, "16.7", "A capacitor of capacitance 1 µF is subjected to a 4000 volts potential difference. The energy stored in it is:",
   ["8 J", "16 J", "32 J", "64 J"], 0, "E = ½CV² = ½ × 10⁻⁶ × (4000)² = 8 J."),
 M(16, 9, 80, "16.3", "The electric potential energy of a point charge q at some point in an electric field is equal to:",
   ["q/(4πε₀r)", "q/(4πε₀r²)", "qV", "V²"], 2, "Potential energy U = qV, where V is the potential at that point."),
 M(16, 10, 80, "16.9", "The time constant of a capacitor discharging through a resistor is the time in seconds in which the initial charge Q₀ drops to:",
   ["0.25 Q₀", "0.37 Q₀", "0.50 Q₀", "0.69 Q₀"], 1, "At t = RC, Q = Q₀e⁻¹ = 0.37 Q₀."),
 X("Short", 16, 1, "16.2", "If the absolute potential at a point is zero, what can you say about the electric intensity at that point?"),
 X("Short", 16, 2, "16.1", "Is electron-volt a unit of potential difference or of energy? Explain."),
 X("Short", 16, 3, "16.4", "Define capacitance and give its unit."),
 X("Short", 16, 4, "16.5", "Define dielectric constant and give its mathematical form."),
 X("Short", 16, 5, "16.4", "How does the capacitance of a capacitor change if the separation between its plates is increased?"),
 S(16, 6, 80, "16.6", "When will the energy stored in three capacitors be greater: (i) when they are connected in series, (ii) when they are connected in parallel?",
   "For the same applied voltage V, E = ½C_eq V². In parallel C_eq = C₁ + C₂ + C₃ is largest, while in series C_eq is smaller than the smallest capacitance. So more energy is stored when they are connected in parallel."),
 S(16, 7, 80, "16.9", "What is time constant? Give its definition.",
   "The time constant of an RC circuit is τ = RC (unit: second). It is the time in which a discharging capacitor loses charge to 1/e ≈ 37% of its initial value (or a charging capacitor reaches 63% of its final charge)."),
 X("CRQ", 16, 1, "16.3", "How is electric potential different from electric potential energy? Give an example."),
 X("CRQ", 16, 2, "16.2", "How does electric potential help us understand the motion of charges in an electric field?"),
 X("CRQ", 16, 3, "16.2", "The electric field is the negative gradient of potential. What does the negative sign indicate?"),
 X("CRQ", 16, 4, "16.8", "When a capacitor is charging, no charge crosses the gap between the plates, yet current is said to flow. Explain."),
 C(16, 5, 80, "16.6", "Two capacitors can be connected in parallel or in series. Explain how the total energy stored differs in the two configurations.",
   "With the same source voltage V, the stored energy is E = ½C_eq V². In parallel C_eq = C₁ + C₂, the largest value, so the energy is maximum (each capacitor gets the full V). In series 1/C_eq = 1/C₁ + 1/C₂, so C_eq is less than either capacitance and the energy is smaller. E.g. two 2 µF capacitors on 10 V: parallel 4 µF gives 200 µJ, series 1 µF gives 50 µJ."),
 X("CRQ", 16, 6, "16.7", "A capacitor stores energy. Is this energy on the plates, in the dielectric or in the field? Explain."),
 X("CRQ", 16, 7, "16.5", "Why does the capacitance increase when a dielectric is inserted between the plates?"),
 X("Comprehensive", 16, 1, "16.2", "Derive an expression for the absolute electric potential at a point due to a point charge q."),
 X("Comprehensive", 16, 2, "16.4", "What is a capacitor? Derive the capacitance of a parallel plate capacitor and explain the role of a dielectric."),
 D(16, 3, 81, "16.6", "Derive formulae for parallel and series combinations of capacitors.",
   "Parallel combination: capacitors C₁, C₂, C₃ are connected between the same two points, so each has the same p.d. V, but the charges differ: Q₁ = C₁V, Q₂ = C₂V, Q₃ = C₃V. Total charge Q = Q₁ + Q₂ + Q₃ = (C₁ + C₂ + C₃)V. For the equivalent capacitor Q = C_eq V, so C_eq = C₁ + C₂ + C₃ (C_eq is larger than the largest capacitance).\n"
   "Series combination: the capacitors are connected end to end. The battery gives +Q to the first plate and -Q to the last; by induction every capacitor carries the same charge Q. The p.d.s add: V = V₁ + V₂ + V₃ = Q/C₁ + Q/C₂ + Q/C₃. For the equivalent capacitor V = Q/C_eq, so 1/C_eq = 1/C₁ + 1/C₂ + 1/C₃ (C_eq is smaller than the smallest capacitance).\n"
   "For n equal capacitors C: parallel C_eq = nC, series C_eq = C/n."),
 X("Comprehensive", 16, 4, "16.7", "Determine the electric potential energy stored in a capacitor from the area under the potential–charge graph."),
 D(16, 5, 81, "16.8", "Explain the charging and discharging of a capacitor by drawing circuit diagrams and graphs between charge versus time. What is the time constant for a capacitor discharging through a resistor?",
   "Charging: a capacitor C, resistor R, battery of emf V₀ and switch are in series. When the switch is closed, current I₀ = V₀/R flows at first; as charge builds up the capacitor p.d. opposes the battery, so the current falls. The charge grows exponentially: q = Q₀(1 - e^(-t/RC)), with Q₀ = CV₀. The q-t graph rises steeply from zero and levels off at Q₀ (reaches 0.63 Q₀ at t = RC).\n"
   "Discharging: the charged capacitor is connected across R alone. It drives a current I = V/R which falls as the charge leaks away: q = Q₀e^(-t/RC), I = I₀e^(-t/RC). The q-t graph falls exponentially from Q₀ towards zero (0.37 Q₀ at t = RC, half charge at t½ = 0.69 RC).\n"
   "Time constant: τ = RC (ohm × farad = second) is the time in which the charge of a discharging capacitor falls to 1/e ≈ 37% of its initial value. A large RC means slow charging/discharging; a small RC means fast."),
 X("Comprehensive", 16, 6, "16.10", "Describe some uses of capacitors in household appliances."),
 X("Numerical", 16, 1, "16.3", "A particle with charge 0.1 μC starts from rest in a uniform field of 60 N C⁻¹. Find its K.E. after it has moved 2 m."),
 X("Numerical", 16, 2, "16.1", "Through what potential difference must an electron fall to acquire a speed of 2 × 10⁶ m s⁻¹?"),
 X("Numerical", 16, 3, "16.1", "V_A − V_B = 84 V and V_C − V_B = 24 V. Find the work done in moving a 40 μC charge from C to A."),
 X("Numerical", 16, 4, "16.5", "A parallel plate capacitor has capacitance 6 μF with a dielectric. The plate area is 1.2 m² and the separation 9 × 10⁻⁶ m. Find the dielectric constant."),
 X("Numerical", 16, 5, "16.7", "A 15 μF capacitor is charged to 300 V. Find the energy stored in it."),
 N(16, 6, 81, "16.6", "Two capacitors of 2.0 µF and 8.0 µF capacitances are connected in series and a potential difference of 300 volts is applied. Find the charge and potential difference for each capacitor.",
   "Series: 1/C = 1/2.0 + 1/8.0 = 5/8, C = 1.6 µF. Charge (same on both): Q = CV = 1.6 × 10⁻⁶ × 300 = 4.8 × 10⁻⁴ C. V₁ = Q/C₁ = 4.8 × 10⁻⁴/2.0 × 10⁻⁶ = 240 V; V₂ = Q/C₂ = 4.8 × 10⁻⁴/8.0 × 10⁻⁶ = 60 V (check: 240 + 60 = 300 V)."),
 X("Numerical", 16, 7, "16.4", "A 3 μF capacitor is charged to 240 V. How many electrons have been transferred from one plate to the other?"),
 N(16, 8, 81, "16.3", "Two positive point charges are held at two points 1.2 m apart. They are then moved towards each other so that their electric potential energy becomes double its previous value. How far apart are they at their new positions?",
   "U = kq₁q₂/r, so U ∝ 1/r. U₂ = 2U₁ gives r₂ = r₁/2 = 1.2/2 = 0.6 m."),
 N(16, 9, 81, "16.9", "A 100 µF capacitor is initially charged to 8 V. It is allowed to discharge through a 500 Ω resistor. Find the voltage across the capacitor after 0.5 s.",
   "RC = 500 × 100 × 10⁻⁶ = 0.05 s. V = V₀e^(-t/RC) = 8 × e^(-0.5/0.05) = 8 × e⁻¹⁰ = 8 × 4.54 × 10⁻⁵ = 3.6 × 10⁻⁴ V."),
]

globals().update(split(ITEMS))
