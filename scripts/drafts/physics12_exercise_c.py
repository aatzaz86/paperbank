# -*- coding: utf-8 -*-
"""Class 12 Physics (Punjab) - the book's END-OF-CHAPTER EXERCISE, chapters 17-18. See physics12_exercise_helpers.py.
Pages: in this part of the PDF, printed page = PDF page - 4 (headers read: PDF 115 = p. 111, PDF 133 = p. 129).
Ch 17 exercise p. 111-113 (MCQ p. 111; Short, CRQ, Comprehensive, Numerical 17.1 p. 112; Numerical 17.2-17.6 p. 113).
Ch 18 exercise p. 129-132 (MCQ 18.1-18.8 p. 129; MCQ 18.9-18.11, Short, CRQ 18.1 p. 130; CRQ 18.2-18.10, Comprehensive,
Numerical 18.1-18.2 p. 131; Numerical 18.3-18.10 p. 132).
Left out (misprint / impossible as printed): MCQ 17.3 (RC = 10 kΩ × 0.05 µF = 0.5 ms; no option gives it: 0.0578, 0.009,
0.549, 5.49 ms); MCQ 17.6 (says the circuit is "at resonance" while X_L = 120 Ω ≠ X_C = 150 Ω; the key 1.1 kV only comes
from taking Z = R with X_L unchanged).
Wording fixed: Short 18.10 "shift ... witch" -> "Compton shift ... which"; Short 17.1 "What impacts" -> "What impact";
MCQ 17.10, MCQ 18.6, Short 18.8, CRQ 17.4, CRQ 18.3, 18.5, 18.8 grammar; CRQ 17.4 keeps the book's "off resonance" (the answer
explains the voltages near resonance); Comprehensive 17.5 "Define full-wave rectification?" punctuation; Comprehensive 18.4 "transmission of electron microscope" -> "transmission electron microscope"; Numerical 17.1
"AC circuit configure by" -> "An AC circuit consisting of"; Numerical 18.3 the stray "(124 nm)" after the question is dropped
(it belongs to an old 10 eV version; 10 × 10⁻¹⁹ J gives 199 nm, the book's own Ans 1.99 × 10⁻⁷ m).
Book answers: Numerical 17.3 book 3000 V, correct 300 V (ΔI = 1 A in T/4 = 5 ms; duplicate of the bank item, so only noted);
Numerical 17.2 book 296.94 A, correct 296.98 A (bank dup); Numerical 17.4 book 27.63 A, correct 27.65 A (bank dup);
Numerical 18.6 book 5.22 × 10⁻¹¹ m, exact 5.24 × 10⁻¹¹ m; Numerical 18.8 book 6.29 × 10³ m s⁻¹, exact 6.27 × 10³ m s⁻¹.
ALP 1258 vs content (this print has 17.12 RLC series and 17.13 RLC parallel; ALP lists by its earlier print):
 Ch 17 - MCQ 17.1 rectifier (17.14 removed) fits; MCQ 17.3 RC time constant (removed) fits (item left out anyway); MCQ 17.7
 energy density in an inductor (17.16 live) MISMATCH; MCQ 17.8 unit of RC time constant (removed) fits. Short 17.4 RC timing
 (removed) fits; Short 17.6 rms values with phasor diagrams (17.1 live) MISMATCH. CRQ 17.6 mutual inductance with four coils
 (17.17 live) MISMATCH. Comprehensive 17.3 RLC parallel circuit (17.13 live) MISMATCH; Comprehensive 17.4 impedance of RC and RL
 series (removed) fits. Here Comprehensive 17.4 + 17.5 (RC/RL impedance, full-wave rectification) are the two removed-topic
 questions, so the ALP's "17.3, 17.4" look shifted by one (the old print probably had no RLC-parallel question).
 Numerical 17.1 RC series circuit (removed) fits; Numerical 17.6 choke with a lamp (17.7 choke live, but solved with the
 RL-series impedance of removed 17.11) partial fit.
 Removed topic but not listed by ALP: Short 17.1 (resistance vs capacitance -> RC time constant, 17.10), Comprehensive 17.5
 (full-wave rectification, 17.14).
 Ch 18 - MCQ 18.2 electron diffraction (18.4 live) MISMATCH; MCQ 18.4 most energetic photons (18.1 live) MISMATCH; MCQ 18.6
 electron microscope (18.6 removed) fits; MCQ 18.8 Balmer series (18.7 removed) fits; MCQ 18.9 line spectrum (removed) fits.
 Short 18.8 wave/particle behaviour of light (18.5 removed) fits; Short 18.9 hydrogen series (18.7) fits; Short 18.10 Compton
 shift (18.3 live) MISMATCH. CRQ 18.1 continuous vs line spectra fits; CRQ 18.3 X-rays vs light from atomic transitions (18.7)
 fits; CRQ 18.5 many lines of hydrogen fits; CRQ 18.9 line spectrum -> energy levels fits; CRQ 18.10 momentum of a massless
 photon (18.3 live) MISMATCH. Comprehensive 18.3 emission/absorption spectra fits; 18.4 electron microscope fits. Numerical
 18.2 energy-level separation -> photon frequency (18.7) fits; Numerical 18.7 uncertainty principle (18.8 live) MISMATCH;
 Numerical 18.8 photon emitted by a nickel nucleus, recoil (18.3 live) MISMATCH.
 Removed topic but not listed by ALP: CRQ 18.2 (photoelectric effect + diffraction = dual nature, 18.5), CRQ 18.4 (energy
 conservation when an atom emits a photon, 18.7).
Duplicates of bank items (X): MCQ 17.4, 17.7, 17.9; Short 17.2, 17.3, 17.5, 17.7; CRQ 17.1, 17.2, 17.3, 17.5, 17.6, 17.7;
Comprehensive 17.1, 17.2, 17.6; Numerical 17.2, 17.3, 17.4, 17.5; MCQ 18.1, 18.2, 18.4, 18.7, 18.11; Short 18.1-18.7;
CRQ 18.2, 18.10; Comprehensive 18.1, 18.5; Numerical 18.1."""
exec(open("scripts/drafts/physics12_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 17: Alternating Current (exercise p. 111-113)
 M(17, 1, 111, "17.14", "Name of the device that is used as a part of the charging circuit for mobile phones is:",
   ["full-wave bridge rectifier", "half-wave rectifier", "AC generator", "battery"], 0,
   "A charger converts AC mains into DC with a full-wave bridge rectifier."),
 M(17, 2, 111, "17.8", "A 10 µF capacitor is plugged into a 110 V_rms, 60 Hz voltage source, with an ammeter in series. The value of I_rms that passes through the capacitor is:",
   ["0.0415 A", "0.415 A", "415 A", "0.0415 mA"], 1,
   "I = V ωC = 110 × 2π × 60 × 10 × 10⁻⁶ = 0.415 A."),
 # MCQ 17.3 left out: RC = 10 kΩ × 0.05 µF = 0.5 ms, which is none of the options.
 X("MCQ", 17, 4, "17.4", "In a purely inductive or purely capacitive circuit, the average power consumed is:"),
 M(17, 5, 111, "17.5", "Through which of the AC-circuit elements are both emf and current in phase?",
   ["resistance", "inductor", "capacitor", "LED"], 0,
   "In a pure resistance V and I reach their maxima together (phase difference 0)."),
 # MCQ 17.6 left out: "at resonance" with X_L = 120 Ω and X_C = 150 Ω is impossible as printed.
 X("MCQ", 17, 7, "17.16", "If the magnetic field in an inductor is doubled, the magnetic energy density becomes:"),
 M(17, 8, 111, "17.10", "RC-time constant is measured in:",
   ["ohm", "henry", "volts", "second"], 3,
   "τ = RC: ohm × farad = (V/A)(C/V) = C/A = second."),
 X("MCQ", 17, 9, "17.12", "If the capacitance in an RLC series circuit is made four times, the resonance frequency becomes:"),
 M(17, 10, 111, "17.17", "The magnitude of mutual inductance M between two coils, when a current changing at 20 A s⁻¹ in one coil induces an emf of 50 mV in the other, is:",
   ["5 mH", "2.5 mH", "0.0025 µH", "25 mH"], 1,
   "M = ε/(ΔI/Δt) = 0.050 V / 20 A s⁻¹ = 2.5 × 10⁻³ H = 2.5 mH."),

 S(17, 1, 112, "17.10", "What impact does resistance have on capacitance?",
   "Resistance does not change the capacitance, which depends only on plate area, separation and dielectric (C = ε₀εᵣA/d). In an RC circuit the resistance controls how fast the capacitor charges or discharges: the time constant τ = RC, so a larger R makes charging and discharging slower."),
 X("Short", 17, 2, "17.1", "What happens when an AC line touches a DC line?"),
 X("Short", 17, 3, "17.1", "What is the difference between peak-to-peak value and amplitude of a sine wave?"),
 S(17, 4, 112, "17.10", "Why are RC circuits used in timing circuits?",
   "A capacitor charges or discharges through a resistor at a definite rate fixed by the time constant τ = RC (it reaches 63% of its final charge in one τ). Choosing R and C gives a fixed, adjustable time delay, so RC circuits are used for timers, flashers, wipers and oscillators."),
 X("Short", 17, 5, "17.7", "Why are choke coils preferred over resistors for limiting current in AC circuits?"),
 S(17, 6, 112, "17.1", "Define rms values of voltage and current with their phasor diagrams.",
   "The rms value of an alternating current (voltage) is the steady direct current (voltage) that produces the same heat in a resistor in the same time: I_rms = I₀/√2 = 0.707 I₀ and V_rms = V₀/√2. On a phasor diagram V and I are rotating vectors of lengths V₀ and I₀ turning at angular speed ω; their projections give the instantaneous values, and for a resistor the two phasors lie along the same line (in phase)."),
 X("Short", 17, 7, "17.12", "Give four applications of resonance in LRC circuits."),

 X("CRQ", 17, 1, "17.1", "What is meant by the rating of electrical appliances?"),
 X("CRQ", 17, 2, "17.16", "The energy stored in an inductor is analogous to the kinetic energy of a moving mass. Justify."),
 X("CRQ", 17, 3, "17.4", "What are the safety measures when working with AC or DC?"),
 C(17, 4, 112, "17.12", "When the frequency is at \"off resonance\" in an LCR-series circuit, the voltages across the inductor and capacitor can be significantly larger than the source voltage. Justify.",
   "V_L = IX_L and V_C = IX_C are 180° out of phase, so they partly cancel: the source voltage is V = √(V_R² + (V_L − V_C)²). Only the difference V_L − V_C must be less than V, so each of V_L and V_C alone can be much larger than V when X_L and X_C are large compared with R and the current is large, i.e. at and near resonance (at exact resonance V_L = V_C = QV)."),
 X("CRQ", 17, 5, "17.16", "How does self-induction show itself when a current is switched on or off?"),
 X("CRQ", 17, 6, "17.17", "Is it possible to have mutual inductance using a combination of four coils? Justify."),
 X("CRQ", 17, 7, "17.1", "Currents of the order of 0.1 A through the human body are fatal. Is death caused by heating or something else?"),

 X("Comprehensive", 17, 1, "17.8", "Explain the behaviour of a capacitor in an AC circuit. Derive the expression for capacitive reactance and show why current leads voltage by 90°."),
 X("Comprehensive", 17, 2, "17.6", "Explain the behaviour of an inductor in an AC circuit. Derive the inductive reactance and show why current lags the voltage by 90°."),
 D(17, 3, 112, "17.13", "Define RLC-parallel circuit. Also write its key properties.",
   "An RLC-parallel circuit has a resistor R, an inductor L and a capacitor C connected in parallel across the same AC source V = V₀ sin ωt. Key properties: (1) the voltage across each branch is the same; (2) branch currents are I_R = V/R (in phase with V), I_L = V/X_L (lags V by 90°), I_C = V/X_C (leads V by 90°); (3) the total current is the phasor sum I = √(I_R² + (I_C − I_L)²) and the impedance Z = V/I, with 1/Z = √(1/R² + (1/X_C − 1/X_L)²); (4) the phase angle is tan φ = (I_C − I_L)/I_R = R(1/X_C − 1/X_L); (5) at resonance X_L = X_C, f₀ = 1/(2π√(LC)), I_L and I_C cancel, the impedance is maximum (Z = R) and the line current is minimum and in phase with V; so a parallel LC circuit is used as a rejector (tank) circuit in tuning and filter circuits."),
 D(17, 4, 112, "17.10", "Find expression for impedance in case of RC and RL-series circuits.",
   "Series circuit: the same current I flows through each element, so take I as the reference phasor. RC series: V_R = IR in phase with I, V_C = IX_C lagging I by 90°, X_C = 1/(ωC). V² = V_R² + V_C² = I²(R² + X_C²), so Z = V/I = √(R² + (1/ωC)²); the current leads V by φ = tan⁻¹(X_C/R) = tan⁻¹(1/ωCR). RL series: V_R = IR in phase with I, V_L = IX_L leading I by 90°, X_L = ωL. V² = V_R² + V_L² = I²(R² + X_L²), so Z = √(R² + ω²L²); the current lags V by φ = tan⁻¹(ωL/R). In both, Z is in ohms and P = VI cos φ = I²R (only R consumes power)."),
 D(17, 5, 112, "17.14", "Define full-wave rectification. Draw circuit, input and output signal phasor diagrams to explain how full-wave rectification is achieved by use of full-wave bridge rectifier.",
   "Full-wave rectification converts both halves of an AC cycle into current in one direction through the load. Bridge rectifier: four diodes D₁–D₄ form a bridge; AC (from a transformer secondary) is applied to one diagonal and the load R_L to the other. Positive half cycle: D₁ and D₃ are forward biased (D₂, D₄ reverse), current flows through R_L from top to bottom. Negative half cycle: D₂ and D₄ conduct (D₁, D₃ off), and current again flows through R_L from top to bottom. Input: a sine wave; output: a series of positive half-sine pulses with no gaps (pulsating DC of frequency 2f). A capacitor across R_L smooths the output into nearly steady DC. Advantages: no centre-tapped transformer needed, higher efficiency than half-wave rectification."),
 X("Comprehensive", 17, 6, "17.12", "Explain the RLC series circuit. Find its impedance and the condition for resonance."),

 N(17, 1, 112, "17.10", "An AC circuit consisting of a resistance of 20 Ω and a capacitor of capacitance 40 µF is connected to an AC supply of 110 V having frequency 50 Hz. Calculate: (a) the capacitive reactance (b) the current in the circuit (c) the phase between the voltage and current in a capacitive circuit.",
   "(a) X_C = 1/(2πfC) = 1/(2π × 50 × 40 × 10⁻⁶) = 79.58 Ω. (b) Z = √(R² + X_C²) = √(20² + 79.58²) = 82.05 Ω; I = V/Z = 110/82.05 = 1.34 A. (c) In a capacitive circuit the current leads the voltage (by 90° or π/2 rad for a pure capacitor)."),
 X("Numerical", 17, 2, "17.1", "An alternating current is I = 420 sin(100πt). Find the rms current and the frequency."),
 X("Numerical", 17, 3, "17.17", "A 50 Hz AC of peak value 1 A flows in the primary of a transformer. If the mutual inductance is 1.5 H, find the mean induced voltage in the secondary."),
 X("Numerical", 17, 4, "17.8", "A 220 V, 2 kHz AC source is connected across a 10 μF capacitor. Find the reactance and the current."),
 X("Numerical", 17, 5, "17.16", "In a coil of inductance 150 mH, the current changes steadily from 50 mA to 30 mA in 164 ms. Find the magnitude and direction of the induced emf."),
 N(17, 6, 113, "17.7", "A choke coil is needed to operate a lamp at 160 V_rms and 50 Hz. The lamp has a resistance of 5 Ω when running at 10 A_rms. Calculate the inductance of the choke coil.",
   "Z = V/I = 160/10 = 16 Ω. With the (resistance-free) choke in series with the lamp: Z² = R² + X_L², so X_L = √(16² − 5²) = √231 = 15.2 Ω. L = X_L/(2πf) = 15.2/(2π × 50) = 0.0484 H = 48.4 mH."),

 # ---- Chapter 18: Quantum Physics (exercise p. 129-132)
 X("MCQ", 18, 1, "18.2", "When UV light falls on a zinc surface, the particles emitted are:"),
 X("MCQ", 18, 2, "18.4", "The wave nature of electrons is supported by:"),
 M(18, 3, 129, "18.1", "The dimensions of Planck's constant are the same as that of:",
   ["momentum", "torque", "gravitational constant", "angular momentum"], 3,
   "h = E/f has unit J s = kg m² s⁻¹ [ML²T⁻¹], the same as angular momentum (mvr)."),
 X("MCQ", 18, 4, "18.1", "Which has the most energetic photons?"),
 M(18, 5, 129, "18.4", "de Broglie waves are associated with:",
   ["moving charged particles only", "moving neutral particles only", "all moving particles", "all particles whether in motion or at rest"], 2,
   "λ = h/mv: every moving particle, charged or neutral, has a wave; for v = 0 there is no wave."),
 M(18, 6, 129, "18.6", "An electron microscope employs the principle that:",
   ["electrons have a wave nature", "electrons can be focused by an electric field", "electrons can be focused by a magnetic field", "all of the above"], 3,
   "It uses the short de Broglie wavelength of electrons, focused by electric and magnetic lenses."),
 X("MCQ", 18, 7, "18.4", "An electron, proton, neutron and alpha particle have the same speed. Which has the shortest de Broglie wavelength?"),
 M(18, 8, 129, "18.7", "The Balmer series is obtained when all the transitions of electrons terminate at:",
   ["n = 1", "n = 2", "n = 3", "n = 4"], 1,
   "Balmer series: transitions from n = 3, 4, 5, ... down to n = 2 (visible lines)."),
 M(18, 9, 130, "18.7", "The spectrum in which different colours are not diffused into each other and are separated by dark spaces is usually known as:",
   ["line spectrum", "continuous spectrum", "band spectrum", "absorption spectrum"], 0,
   "Sharp separate bright lines with dark gaps form a line spectrum."),
 M(18, 10, 130, "18.8", "Using the uncertainty principle, it can be proved that:",
   ["light has particle nature", "light has wave nature", "electron lies out of the nucleus",
    "there is always uncertainty in measuring accurately energy and momentum for atomic particles"], 2,
   "Δx ≈ 10⁻¹⁴ m gives Δp so large that an electron would need v > c, so electrons cannot exist inside the nucleus."),
 X("MCQ", 18, 11, "18.8", "To observe the position of an electron more accurately, we must use light of:"),

 X("Short", 18, 1, "18.1", "State Planck's quantum relation and explain how photon energy depends on frequency."),
 X("Short", 18, 2, "18.2", "How does the photoelectric current vary with the intensity of incident light?"),
 X("Short", 18, 3, "18.1", "Which has more energy, a photon of UV radiation or a photon of yellow light?"),
 X("Short", 18, 4, "18.2", "Is the work function of a metal related to the threshold frequency? State briefly."),
 X("Short", 18, 5, "18.4", "Why can we observe wave-like properties of electrons but not of a flying tennis ball?"),
 X("Short", 18, 6, "18.2", "Radiation of a certain frequency ejects electrons from one metal but not from another. Why?"),
 X("Short", 18, 7, "18.2", "Will high-frequency light eject more electrons than low-frequency light? Explain."),
 S(18, 8, 130, "18.5", "When does light behave as a wave and when does it behave as consisting of particles?",
   "Light behaves as a wave while it travels and spreads, as in interference, diffraction and polarization. It behaves as particles (photons of energy hf) when it interacts with matter and exchanges energy, as in the photoelectric effect, Compton effect and pair production. It never shows both natures in the same experiment."),
 S(18, 9, 130, "18.7", "Name two possible spectral line series in the spectrum of atomic hydrogen. In which region of the electromagnetic spectrum does each lie?",
   "Lyman series (transitions to n = 1) lies in the ultraviolet region; Balmer series (transitions to n = 2) lies in the visible region. (Also Paschen, n = 3, Brackett, n = 4, and Pfund, n = 5, in the infrared.)"),
 S(18, 10, 130, "18.3", "What is meant by Compton shift, and on which factors does it depend?",
   "Compton shift is the increase in wavelength of X-rays scattered by free electrons: Δλ = λ′ − λ = (h/m₀c)(1 − cos θ). It depends only on the scattering angle θ (zero at 0°, maximum 2h/m₀c = 4.85 pm at 180°) and on the rest mass of the scattering particle; it does not depend on the incident wavelength or the target material."),

 C(18, 1, 130, "18.7", "Why do solids give rise to a continuous spectrum while hot vapours emit a line spectrum?",
   "In a solid the atoms are packed closely and interact strongly, so their energy levels spread into wide, overlapping bands; transitions between them can have any energy, giving all wavelengths (a continuous spectrum). In a hot vapour the atoms are far apart and almost free, so each keeps its own sharp discrete energy levels; transitions give only definite photon energies hf = E₂ − E₁, i.e. a line spectrum characteristic of the element."),
 X("CRQ", 18, 2, "18.5", "Light can eject electrons from a metal and can also be diffracted. Comment."),
 C(18, 3, 131, "18.7", "Why do X-rays have different properties from light even though both originate from the transition of electrons between different energy levels in excited atoms? Describe briefly.",
   "Light is emitted when outer (valence) electrons jump between closely spaced outer levels, a few eV apart, so the photons have low energy and long wavelength (~400–700 nm). X-rays are emitted when an inner-shell vacancy (K or L shell) of a heavy atom is filled by an electron from a higher shell; these levels differ by thousands of eV, so the photons have much higher energy (E = hc/λ), very short wavelength (~0.01–10 nm) and great penetrating power."),
 C(18, 4, 131, "18.7", "Is energy conserved when an atom emits a photon of light? Describe how.",
   "Yes. An excited atom drops from a higher level E₂ to a lower level E₁, and the energy lost by the atom is carried away by the photon: hf = E₂ − E₁. The atom's loss of energy equals exactly the photon's energy (apart from a negligible recoil energy), so total energy is conserved."),
 C(18, 5, 131, "18.7", "How can the spectrum of the hydrogen atom contain many spectral lines when the hydrogen atom contains one electron only?",
   "A hydrogen gas sample contains a huge number of atoms. When excited, different atoms have their electron in different higher levels (n = 2, 3, 4, ...) and each electron can return by different jumps, e.g. 3 → 2, 3 → 1, 4 → 2, ... Each jump gives a photon of definite energy hf = Eₙ − Eₘ, so all these transitions together produce many lines (Lyman, Balmer, Paschen series)."),
 C(18, 6, 131, "18.8", "What should be the speed of an electron if it is to be confined in a box of the size of the nucleus?",
   "Nuclear size Δx ≈ 10⁻¹⁴ m. From Δx Δp ≈ h: Δp ≈ 6.63 × 10⁻³⁴/10⁻¹⁴ = 6.6 × 10⁻²⁰ kg m s⁻¹, so v ≈ Δp/m = 6.6 × 10⁻²⁰/9.11 × 10⁻³¹ ≈ 7 × 10¹⁰ m s⁻¹ (even with ħ/2 it is ~6 × 10⁹ m s⁻¹), greater than the speed of light. Since this is impossible, an electron cannot be confined inside a nucleus."),
 C(18, 7, 131, "18.3", "An incident X-ray on a metal surface is scattered. What is the wavelength, frequency, energy and speed of the scattered X-ray as compared to the incident X-ray?",
   "In Compton scattering the X-ray photon gives part of its energy to an electron. So the scattered X-ray has a longer wavelength (λ′ = λ + (h/m₀c)(1 − cos θ)), lower frequency and lower energy (E = hf) than the incident X-ray, but the same speed c, because all electromagnetic radiation travels at c."),
 C(18, 8, 131, "18.3", "Why do energy and momentum conservation play a key role in describing the Compton effect?",
   "Compton treated the X-ray as a photon of energy hf and momentum h/λ colliding elastically with a free electron, like billiard balls. Applying conservation of energy (hf = hf′ + K.E. of electron) and of momentum along and perpendicular to the incident direction gives Δλ = (h/m₀c)(1 − cos θ), which matched experiment. This success proved that photons carry momentum and behave as particles."),
 C(18, 9, 131, "18.7", "Describe how a line emission spectrum leads to an understanding of the existence of discrete electron energy levels in atoms.",
   "A line spectrum contains only certain sharp wavelengths. Each line means photons of one definite energy E = hc/λ. If electrons could have any energy, the emitted photons would have all energies and the spectrum would be continuous. Since only definite energies appear, the electron must jump between fixed, discrete energy levels with hf = E₂ − E₁; the wavelengths of hydrogen lines fit 1/λ = R_H(1/p² − 1/n²), i.e. levels Eₙ = −13.6/n² eV."),
 X("CRQ", 18, 10, "18.3", "The mass of a photon is considered zero. How can it have momentum?"),

 X("Comprehensive", 18, 1, "18.2", "What is the photoelectric effect? Describe its experimental arrangement and observations, and explain them using Einstein's photoelectric equation."),
 D(18, 2, 131, "18.4", "Describe de Broglie waves associated with material particles and discuss wave-particle duality.",
   "De Broglie (1924) proposed that, as light has a dual nature, moving material particles also have a wave nature. A particle of mass m moving with speed v (momentum p = mv) has a wavelength λ = h/p = h/mv (from E = hf = pc for a photon, λ = h/p). For an electron accelerated through V volts, p = √(2meV), so λ = h/√(2meV); for 100 V, λ ≈ 0.12 nm, comparable with atomic spacing. For everyday objects λ is far too small to detect (a 0.1 kg ball at 10 m s⁻¹ has λ ≈ 6.6 × 10⁻³⁴ m). Evidence: Davisson–Germer and G. P. Thomson showed electron diffraction by crystals, matching λ = h/mv; electron microscopes use it. Wave-particle duality: light shows wave nature in interference and diffraction and particle nature in photoelectric and Compton effects; electrons show particle nature (definite charge and mass, tracks) and wave nature (diffraction). Both natures are complementary: a given experiment shows one or the other, never both at once."),
 D(18, 3, 131, "18.7", "Explain the appearance and formation of emission and absorption line spectra from excited atoms. How can they be used to identify the presence of various elements in a mixture of vapours?",
   "Atoms have discrete energy levels. Emission: when a gas or vapour is excited (by heating or an electric discharge), electrons rise to higher levels and then fall back, emitting photons hf = E₂ − E₁; through a spectrometer these appear as bright coloured lines on a dark background (emission line spectrum). Absorption: when white light passes through a cooler gas, atoms absorb only photons whose energy equals a difference of their levels and jump up; the transmitted spectrum is continuous with dark lines at exactly those wavelengths (absorption spectrum, e.g. Fraunhofer lines in sunlight). The emission and absorption lines of an element are at the same wavelengths. Identification: every element has its own unique set of energy levels and so its own pattern of lines (a 'fingerprint'), e.g. sodium's yellow doublet at 589 nm. The spectrum of a mixture contains the line patterns of all elements present; matching the observed lines with known patterns identifies each element (spectral analysis, used for stars and in industry)."),
 D(18, 4, 131, "18.6", "Describe the transmission electron microscope. What are the similarities and differences between an electron microscope and an optical microscope?",
   "Principle: fast electrons have a very short de Broglie wavelength λ = h/√(2meV) (~0.005 nm at 50 kV), so the resolving power is far higher than with light. Construction (TEM): an electron gun (heated filament) emits electrons accelerated by a high voltage in an evacuated column; magnetic (or electric) condenser lens focuses the beam onto a very thin specimen; electrons passing through the specimen are focused by the objective lens and the image is magnified by projector lenses onto a fluorescent screen or photographic plate / camera. Similarities with an optical microscope: both use a source, condenser, objective and projector (eyepiece) lenses to form a magnified image, and both have resolution limited by wavelength. Differences: electron beam instead of light; magnetic/electric lenses instead of glass lenses; works in vacuum; specimen must be very thin (or coated); image seen on a screen, not by the eye directly; magnification ~10⁵–10⁶ and resolution ~0.1–0.5 nm compared with ~2000× and ~200 nm for an optical microscope; an electron microscope is expensive and cannot view living specimens."),
 X("Comprehensive", 18, 5, "18.8", "State and explain the uncertainty principle. What is its significance?"),

 X("Numerical", 18, 1, "18.1", "A photon has a wavelength of 350 nm. Find its energy in joules and in eV."),
 N(18, 2, 131, "18.7", "A certain atom has a separation in energy of 3 × 10⁻¹⁹ J between two of its energy levels. What frequency photon is required to make the atom change from the lower state to the higher state?",
   "hf = ΔE, so f = ΔE/h = 3 × 10⁻¹⁹ J / 6.63 × 10⁻³⁴ J s = 4.5 × 10¹⁴ Hz."),
 N(18, 3, 132, "18.1", "What is the wavelength of a photon with an energy of 10 × 10⁻¹⁹ J?",
   "E = hc/λ, so λ = hc/E = (6.63 × 10⁻³⁴ × 3 × 10⁸)/(10 × 10⁻¹⁹) = 1.99 × 10⁻⁷ m (199 nm)."),
 N(18, 4, 132, "18.2", "Calculate the threshold frequency for sodium metal whose work function is 2.28 eV and the value of h is 6.63 × 10⁻³⁴ J s.",
   "φ = 2.28 × 1.6 × 10⁻¹⁹ = 3.65 × 10⁻¹⁹ J. φ = hf₀, so f₀ = φ/h = 3.65 × 10⁻¹⁹/6.63 × 10⁻³⁴ = 5.5 × 10¹⁴ Hz."),
 N(18, 5, 132, "18.2", "What can be the longest wavelength for photoelectric emission from tungsten if its work function is 4.54 eV?",
   "λ₀ = hc/φ = (6.63 × 10⁻³⁴ × 3 × 10⁸)/(4.54 × 1.6 × 10⁻¹⁹) = 2.74 × 10⁻⁷ m ≈ 273 nm (hc = 1240 eV nm gives 273 nm)."),
 N(18, 6, 132, "18.4", "An electron is accelerated in an evacuated tube from rest through a potential difference of 550 V. What will be its final momentum? Calculate the wavelength associated with this electron.",
   "K.E. = eV = p²/2m, so p = √(2meV) = √(2 × 9.11 × 10⁻³¹ × 1.6 × 10⁻¹⁹ × 550) = 1.27 × 10⁻²³ N s. λ = h/p = 6.63 × 10⁻³⁴/1.266 × 10⁻²³ = 5.24 × 10⁻¹¹ m (the book, rounding p to 1.27 × 10⁻²³, gives 5.22 × 10⁻¹¹ m)."),
 N(18, 7, 132, "18.8", "The position of a free electron is determined with an uncertainty of 10⁻⁷ m. What is the uncertainty in its velocity? What would be the position of the electron after one second?",
   "Δx Δp ≥ ħ/2 with Δp = mΔv: Δv = h/(4π m Δx) = 6.63 × 10⁻³⁴/(4π × 9.11 × 10⁻³¹ × 10⁻⁷) = 5.8 × 10² ≈ 6 × 10² m s⁻¹. After 1 s the position is uncertain by Δv × t ≈ 6 × 10² m: the electron could be anywhere within a distance of about 6 × 10² m."),
 N(18, 8, 132, "18.3", "A stationary nickel nucleus of mass 9.95 × 10⁻²⁶ kg emits a photon of energy 1.17 MeV. Find: (i) the wavelength of the photon and its momentum, (ii) the speed of the nucleus after the emission of the photon.",
   "E = 1.17 × 10⁶ × 1.6 × 10⁻¹⁹ = 1.87 × 10⁻¹³ J. (i) λ = hc/E = (6.63 × 10⁻³⁴ × 3 × 10⁸)/1.87 × 10⁻¹³ = 1.06 × 10⁻¹² m; p = E/c = h/λ = 6.24 × 10⁻²² N s (book 6.25 × 10⁻²²). (ii) Momentum is conserved (initially zero), so the nucleus recoils with momentum 6.24 × 10⁻²² N s: v = p/M = 6.24 × 10⁻²²/9.95 × 10⁻²⁶ = 6.27 × 10³ m s⁻¹ (book 6.29 × 10³ m s⁻¹)."),
 N(18, 9, 132, "18.2", "The work function of a metal is 3.5 eV. Light of wavelength 450 nm is incident on the surface. Find out whether electrons will be emitted from the surface by the photoelectric effect.",
   "Photon energy E = hc/λ = (6.63 × 10⁻³⁴ × 3 × 10⁸)/(450 × 10⁻⁹) = 4.42 × 10⁻¹⁹ J = 2.76 eV. Since 2.76 eV < φ = 3.5 eV, no electrons will be emitted."),
 N(18, 10, 132, "18.3", "A 90 keV X-ray photon is fired at a carbon target and Compton scattering occurs. Find the wavelength of the incident photon and the wavelength of the scattered photon for scattering angles of (a) 30° (b) 60°.",
   "λ = hc/E = (6.63 × 10⁻³⁴ × 3 × 10⁸)/(90 × 10³ × 1.6 × 10⁻¹⁹) = 1.38 × 10⁻¹¹ m = 13.8 pm. Δλ = (h/m₀c)(1 − cos θ) with h/m₀c = 2.43 pm. (a) θ = 30°: Δλ = 2.43 × 0.134 = 0.33 pm, λ′ = 14.1 pm. (b) θ = 60°: Δλ = 2.43 × 0.5 = 1.21 pm, λ′ = 15.0 pm."),
]

globals().update(split(ITEMS))
