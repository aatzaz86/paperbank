# Class 12 Physics (PECTAA 2026, English medium) - draft questions, chapters 16-18. Page = printed page (PDF page - 3).
# Sections: 16.1 potential difference, 16.2 electric potential, 16.3 electric potential energy, 16.4 capacitors (parallel plate),
# 16.5 dielectrics, 16.7 energy stored in a capacitor, 16.8 charging and discharging, 16.10 uses of capacitors;
# 17.1 alternating current and its characteristics (rms, average, power), 17.4 AC circuits, 17.5 AC through a resistor,
# 17.6 AC through an inductor, 17.7 choke, 17.8 AC through a capacitor, 17.12-17.13 RLC series/parallel, 17.16 self induction,
# 17.17 mutual induction, energy stored in an inductor;
# 18.1 quantum theory of radiation, 18.2 photoelectric effect, 18.3 Compton effect, 18.4 wave nature of particles, 18.8 uncertainty principle.
# ALP 2026-27 removals avoided: 16.6 combined capacitance, 16.9 exponential decay (time constant), examples 16.5-16.7, 16.10;
# 17.10 RC-series, 17.11 RL-series, rectification, example 17.1, 17.5; 18.5 wave-particle duality, 18.6 electron microscope,
# 18.7 atomic spectra. The ALP's chapter 17-18 page numbers and exercise numbers do not match this print, so removals are
# applied by topic. Long part (a) = 5 marks (descriptive), part (b) = 3 marks (numerical).

def M(ch, sec, page, diff, q, o, a, why): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
def L(ch, sec, page, diff, q, ans, kind=None):
    d = dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
    if kind: d["kind"] = kind
    return d

MCQ = [
 # ---- Chapter 16: Electrostatics
 M(16, "16.1", 59, "easy", "The work done on an electron by a potential difference of 100 V is:", ["1.6 × 10⁻¹⁹ eV", "100 eV", "6.25 × 10¹⁸ eV", "1 eV"], 1, "W = qV = e × 100 V = 100 eV."),
 M(16, "16.1", 59, "easy", "The SI unit of electric potential is:", ["joule", "volt", "coulomb", "farad"], 1, "1 V = 1 J C⁻¹."),
 M(16, "16.1", 60, "medium", "The potential at A is 50 V and at B is 80 V. Moving a positive charge from A to B:", ["needs no work", "work is done by the field", "work is done against the field", "is impossible"], 2, "The charge moves to a higher potential."),
 M(16, "16.2", 60, "medium", "The electric potential at distance r from a point charge q is:", ["kq/r²", "kq/r", "kqr", "kq²/r"], 1, "V = q/(4πε₀r)."),
 M(16, "16.2", 61, "medium", "Electric field intensity is equal to the:", ["positive gradient of potential", "negative gradient of potential", "product of potential and distance", "potential divided by charge"], 1, "E = −ΔV/Δr."),
 M(16, "16.2", 61, "medium", "The unit V m⁻¹ is equivalent to:", ["N C⁻¹", "J C⁻¹", "C N⁻¹", "N m"], 0, "Both are units of electric field."),
 M(16, "16.1", 60, "easy", "One electron volt is equal to:", ["1.6 × 10⁻¹⁹ J", "1.6 × 10¹⁹ J", "9.1 × 10⁻³¹ J", "1 J"], 0, "Energy gained by an electron through 1 V."),
 M(16, "16.3", 62, "medium", "The electric potential energy of a point charge q at a point where the potential is V is:", ["V/q", "qV", "q/V", "qV²"], 1, "U = qV."),
 M(16, "16.4", 64, "easy", "The SI unit of capacitance is:", ["volt", "farad", "henry", "coulomb"], 1, "1 F = 1 C V⁻¹."),
 M(16, "16.4", 65, "medium", "A 50 μF capacitor is connected to a 12 V battery. The charge on each plate is:", ["60 μC", "600 μC", "4.2 μC", "6 × 10⁻² C"], 1, "Q = CV = 50 × 12 = 600 μC."),
 M(16, "16.4", 65, "medium", "The capacitance of a parallel plate capacitor is:", ["ε₀A/d", "ε₀d/A", "Ad/ε₀", "ε₀Ad"], 0, "C = ε₀A/d (in vacuum)."),
 M(16, "16.4", 65, "medium", "If the separation between the plates of a capacitor is doubled, its capacitance:", ["doubles", "is halved", "remains the same", "becomes four times"], 1, "C ∝ 1/d."),
 M(16, "16.5", 66, "medium", "If a dielectric is inserted between the plates of a charged isolated capacitor, the potential difference:", ["increases", "decreases", "remains the same", "becomes zero"], 1, "C increases while Q is fixed, so V = Q/C falls."),
 M(16, "16.5", 66, "easy", "The dielectric constant of a medium is:", ["C_vacuum/C_medium", "C_medium/C_vacuum", "always less than 1", "measured in farad"], 1, "εᵣ = C_med/C_vac ≥ 1."),
 M(16, "16.7", 71, "easy", "In a charged capacitor, the energy resides in:", ["the positive plate", "the negative plate", "both plates", "the electric field between the plates"], 3, "Energy density ½ε₀E²."),
 M(16, "16.7", 71, "medium", "The energy stored in a capacitor is:", ["QV", "½CV²", "CV", "½Q²C"], 1, "U = ½QV = ½CV² = Q²/2C."),
 M(16, "16.8", 73, "medium", "The rate of charging or discharging a capacitor through a resistor depends on the product of resistance and:", ["charge", "potential difference", "current", "capacitance"], 3, "RC determines the rate."),
 M(16, "16.10", 77, "easy", "Capacitors are used in camera flash units because they:", ["store charge and release it quickly", "convert AC to DC", "increase resistance", "store magnetic energy"], 0, "A large current flows for a short time."),

 # ---- Chapter 17: Alternating Current
 M(17, "17.1", 83, "easy", "The rms value of an alternating voltage of peak V₀ is:", ["V₀/2", "V₀/√2", "√2 V₀", "V₀"], 1, "V_rms = 0.707 V₀."),
 M(17, "17.1", 83, "easy", "The average value of a sinusoidal AC over one complete cycle is:", ["V₀", "V₀/√2", "zero", "2V₀/π"], 2, "Positive and negative halves cancel."),
 M(17, "17.1", 84, "medium", "The mean power in a resistor carrying AC is:", ["equal to the maximum power", "half the maximum power", "zero", "twice the maximum power"], 1, "P = ½I₀²R."),
 M(17, "17.1", 82, "medium", "The AC mains in Pakistan has frequency 50 Hz. How many times does the current become zero in one second?", ["50", "100", "25", "200"], 1, "Twice per cycle."),
 M(17, "17.5", 89, "easy", "In an AC circuit, the emf and current are in phase through a:", ["resistor", "inductor", "capacitor", "choke"], 0, "Pure resistance gives no phase shift."),
 M(17, "17.6", 91, "medium", "In a purely inductive circuit, the current:", ["leads voltage by 90°", "lags voltage by 90°", "is in phase with voltage", "lags by 180°"], 1, "The induced emf opposes changes in current."),
 M(17, "17.6", 91, "medium", "The inductive reactance is:", ["1/ωL", "ωL", "ω/L", "L/ω"], 1, "X_L = 2πfL."),
 M(17, "17.8", 93, "medium", "The capacitive reactance is:", ["ωC", "1/ωC", "C/ω", "ω/C"], 1, "X_C = 1/(2πfC)."),
 M(17, "17.8", 94, "medium", "A 10 μF capacitor is connected to a 110 V, 60 Hz source. The current through it is:", ["0.0415 A", "0.415 A", "4.15 A", "41.5 mA"], 1, "I = 2πfCV = 2π × 60 × 10⁻⁵ × 110 ≈ 0.415 A."),
 M(17, "17.4", 89, "medium", "In a purely inductive or purely capacitive circuit, the average power consumed is:", ["equal to apparent power", "minimum", "maximum", "zero"], 3, "cos 90° = 0."),
 M(17, "17.8", 93, "easy", "A capacitor:", ["blocks AC and passes DC", "blocks DC and passes AC", "passes both equally", "blocks both"], 1, "X_C is infinite for f = 0."),
 M(17, "17.7", 93, "easy", "A choke coil is preferred over a resistor for controlling AC because it:", ["wastes little power", "is cheaper", "increases frequency", "stores charge"], 0, "Ideal inductor dissipates no power."),
 M(17, "17.12", 99, "medium", "The resonance frequency of an RLC series circuit is:", ["1/2π√(LC)", "2π√(LC)", "√(L/C)", "1/√(RC)"], 0, "X_L = X_C at resonance."),
 M(17, "17.12", 99, "hard", "If the capacitance in an RLC series circuit is made four times, the resonance frequency becomes:", ["half", "one third", "twice", "four times"], 0, "f ∝ 1/√C."),
 M(17, "17.12", 99, "medium", "At resonance, the impedance of an RLC series circuit is:", ["maximum", "minimum and equal to R", "zero", "infinite"], 1, "X_L and X_C cancel."),
 M(17, "17.16", 107, "easy", "The SI unit of inductance is:", ["ohm", "henry", "volt", "farad"], 1, "1 H = 1 V s A⁻¹."),
 M(17, "17.16", 108, "medium", "If the magnetic field in an inductor is doubled, the magnetic energy density becomes:", ["half", "four times", "six times", "unchanged"], 1, "u = B²/2μ₀."),
 M(17, "17.17", 110, "medium", "A current changing at 20 A s⁻¹ in one coil induces 50 mV in another coil. Their mutual inductance is:", ["5 mH", "2.5 mH", "25 mH", "0.25 mH"], 1, "M = ε/(ΔI/Δt) = 0.05/20 = 2.5 mH."),

 # ---- Chapter 18: Quantum Physics
 M(18, "18.1", 116, "easy", "According to Planck, the energy of a photon of frequency f is:", ["hf", "h/f", "hf²", "f/h"], 0, "E = hf."),
 M(18, "18.1", 116, "medium", "The dimensions of Planck's constant are the same as those of:", ["momentum", "torque", "angular momentum", "force"], 2, "J s = kg m² s⁻¹."),
 M(18, "18.1", 116, "medium", "Which has the most energetic photons?", ["light waves", "microwaves", "X-rays", "gamma rays"], 3, "Highest frequency."),
 M(18, "18.2", 116, "easy", "When UV light falls on a zinc surface, the particles emitted are:", ["photons", "positrons", "electrons", "alpha particles"], 2, "Photoelectric effect."),
 M(18, "18.2", 117, "medium", "Above the threshold frequency, increasing the intensity of light mainly increases the:", ["stopping potential", "photoelectric current", "work function", "threshold frequency"], 1, "More photons, more photoelectrons."),
 M(18, "18.2", 118, "medium", "The maximum K.E. of photoelectrons depends on:", ["intensity of light", "frequency of light", "area of the surface", "time of exposure"], 1, "K.E._max = hf − φ."),
 M(18, "18.2", 118, "medium", "The work function of a metal is related to the threshold frequency f₀ by:", ["φ = hf₀", "φ = f₀/h", "φ = h/f₀", "φ = ½hf₀"], 0, "Minimum energy to free an electron."),
 M(18, "18.2", 118, "medium", "The stopping potential V₀ is related to the maximum kinetic energy by:", ["K.E. = eV₀", "K.E. = V₀/e", "K.E. = hV₀", "K.E. = ½eV₀"], 0, "The field stops the fastest electrons."),
 M(18, "18.3", 120, "medium", "In Compton scattering, the scattered X-ray has:", ["a shorter wavelength", "a longer wavelength", "the same wavelength", "zero momentum"], 1, "It loses energy to the electron."),
 M(18, "18.3", 120, "hard", "The Compton shift is maximum when the scattering angle is:", ["0°", "45°", "90°", "180°"], 3, "Δλ = (h/m₀c)(1 − cos θ)."),
 M(18, "18.4", 122, "easy", "de Broglie waves are associated with:", ["moving charged particles only", "moving neutral particles only", "all moving particles", "particles at rest only"], 2, "λ = h/mv."),
 M(18, "18.4", 122, "medium", "The wave nature of electrons is supported by:", ["line spectra", "X-ray production", "the photoelectric effect", "electron diffraction by crystals"], 3, "Davisson–Germer experiment."),
 M(18, "18.4", 122, "hard", "An electron, proton, neutron and alpha particle have the same speed. Which has the shortest de Broglie wavelength?", ["electron", "proton", "neutron", "alpha particle"], 3, "λ = h/mv; largest mass."),
 M(18, "18.8", 128, "medium", "The uncertainty principle in terms of position and momentum is:", ["Δx Δp ≥ h/2π", "Δx Δp = 0", "Δx/Δp ≥ h", "Δx + Δp ≥ h"], 0, "Heisenberg's principle (≈ h/4π)."),
 M(18, "18.8", 129, "medium", "To observe the position of an electron more accurately, we must use light of:", ["longer wavelength", "shorter wavelength", "a single wavelength", "any wavelength"], 1, "Δx ~ λ."),
 M(18, "18.3", 121, "medium", "A photon has zero rest mass but possesses momentum equal to:", ["hλ", "h/λ", "λ/h", "hc"], 1, "p = E/c = h/λ."),
]

SHORT = [
 # ---- Chapter 16
 S(16, "16.2", 61, "medium", "If the absolute potential at a point is zero, what can you say about the electric intensity at that point?", "Not necessarily zero. E depends on the rate of change of potential with distance, not on its value; e.g. midway between equal and opposite charges V = 0 but E ≠ 0."),
 S(16, "16.1", 60, "easy", "Is electron-volt a unit of potential difference or of energy? Explain.", "Energy. It is the energy gained by an electron accelerated through a potential difference of 1 V: 1 eV = 1.6 × 10⁻¹⁹ J."),
 S(16, "16.4", 64, "easy", "Define capacitance and give its unit.", "The ratio of the charge on either plate to the potential difference between the plates, C = Q/V. Unit: farad (1 F = 1 C V⁻¹)."),
 S(16, "16.5", 66, "easy", "Define dielectric constant and give its mathematical form.", "The ratio of the capacitance with a dielectric between the plates to the capacitance with vacuum: εᵣ = C_med/C_vac (dimensionless, ≥ 1)."),
 S(16, "16.4", 65, "easy", "How does the capacitance of a capacitor change if the separation between its plates is increased?", "C = ε₀εᵣA/d, so increasing the separation decreases the capacitance in the same ratio."),
 S(16, "16.3", 62, "medium", "How is electric potential different from electric potential energy? Give an example.", "Potential is energy per unit charge (V = U/q, volts); potential energy is the energy of a particular charge (U = qV, joules). At a point of 10 V, a 2 C charge has 20 J of P.E. but the potential is still 10 V."),
 S(16, "16.2", 61, "medium", "How does electric potential help us understand the motion of charges in an electric field?", "Positive charges move from higher to lower potential and negative charges from lower to higher, losing P.E. and gaining K.E.; the gain in K.E. equals qΔV."),
 S(16, "16.2", 61, "medium", "The electric field is the negative gradient of potential. What does the negative sign indicate?", "E points in the direction in which potential decreases. E.g. between capacitor plates the field points from the positive (high V) to the negative (low V) plate."),
 S(16, "16.7", 71, "medium", "A capacitor stores energy. Is this energy on the plates, in the dielectric or in the field? Explain.", "In the electric field between the plates. Work done in moving charge against the field is stored as field energy, with density ½ε₀εᵣE²."),
 S(16, "16.5", 66, "medium", "Why does the capacitance increase when a dielectric is inserted between the plates?", "The dielectric is polarized; its induced surface charges produce a field opposite to the applied field, reducing E and V for the same charge, so C = Q/V increases by εᵣ."),
 S(16, "16.8", 73, "medium", "When a capacitor is charging, no charge crosses the gap between the plates, yet current is said to flow. Explain.", "Electrons flow in the external circuit from one plate to the battery and from the battery to the other plate, so current flows in the wires while the plates gain opposite charges."),
 S(16, "16.10", 77, "easy", "Give three uses of capacitors in household appliances.", "Camera flash, starting and running single-phase motors (fans, ACs), smoothing in power supplies and filters in radios/TVs, tuning circuits, touch screens."),
 # ---- Chapter 17
 S(17, "17.1", 83, "easy", "What is the difference between peak-to-peak value and amplitude of a sine wave?", "Amplitude (peak value) is the maximum value from zero to the crest. Peak-to-peak is from the positive peak to the negative peak, i.e. twice the amplitude."),
 S(17, "17.1", 82, "medium", "What happens when an AC line touches a DC line?", "The AC is superimposed on the DC; large unwanted currents flow, devices on either line may be damaged and there is a risk of short circuit and fire."),
 S(17, "17.7", 93, "easy", "Why are choke coils preferred over resistors for limiting current in AC circuits?", "A choke limits current by its inductive reactance without consuming power (current lags by 90°), while a resistor wastes energy as heat."),
 S(17, "17.8", 93, "medium", "How do capacitive and inductive reactance vary with frequency?", "X_L = 2πfL increases with frequency; X_C = 1/(2πfC) decreases with frequency."),
 S(17, "17.8", 94, "medium", "Describe the phase relation between current and voltage in a purely capacitive circuit.", "The current leads the voltage by 90° (π/2): the current is maximum when the capacitor is uncharged (V = 0) and zero when V is maximum."),
 S(17, "17.12", 99, "medium", "Give four applications of resonance in LRC circuits.", "Tuning radios and TVs, oscillators, filters selecting a frequency band, metal detectors, induction heating, wireless charging."),
 S(17, "17.1", 84, "easy", "What is meant by the rating of electrical appliances?", "The power (and voltage) at which an appliance is designed to work, e.g. 100 W, 220 V; it tells the energy used per second and the current drawn."),
 S(17, "17.16", 108, "medium", "The energy stored in an inductor is analogous to the kinetic energy of a moving mass. Justify.", "U = ½LI² is like K.E. = ½mv²: inductance plays the role of mass (inertia opposing change) and current the role of velocity."),
 S(17, "17.16", 107, "medium", "How does self-induction show itself when a current is switched on or off?", "On switching on, a back emf opposes the growth of current so it rises gradually. On switching off, the induced emf tries to maintain the current, often causing a spark across the switch."),
 S(17, "17.17", 110, "hard", "Is it possible to have mutual inductance using a combination of four coils? Justify.", "Yes. Each pair of coils whose magnetic flux links the other has a mutual inductance; changing current in any coil induces emfs in the other three if they share flux (e.g. wound on a common core)."),
 S(17, "17.1", 82, "medium", "Currents of the order of 0.1 A through the human body are fatal. Is death caused by heating or something else?", "Not mainly by heating. The current interferes with the nerve signals controlling the heart, causing ventricular fibrillation and stopping the heart and breathing."),
 S(17, "17.1", 83, "easy", "Define rms value of alternating current.", "The value of steady (DC) current that produces the same heat in a resistor in the same time: I_rms = I₀/√2 = 0.707 I₀."),
 S(17, "17.4", 89, "easy", "What are the safety measures when working with AC or DC?", "Switch off and isolate the supply, use insulated tools, shoes and gloves, earth the appliances, use fuses/circuit breakers, never touch wires with wet hands."),
 # ---- Chapter 18
 S(18, "18.1", 116, "easy", "State Planck's quantum relation and explain how photon energy depends on frequency.", "Radiation is emitted or absorbed in packets (quanta) of energy E = hf. Photon energy is directly proportional to frequency (inversely to wavelength)."),
 S(18, "18.2", 118, "medium", "Is the work function of a metal related to the threshold frequency? State briefly.", "Yes: φ = hf₀. A photon of frequency below f₀ cannot supply the minimum energy needed to free an electron."),
 S(18, "18.2", 118, "medium", "Radiation of a certain frequency ejects electrons from one metal but not from another. Why?", "The metals have different work functions. The photon energy hf exceeds the work function (threshold frequency) of the first metal but not of the second."),
 S(18, "18.2", 117, "easy", "How does the photoelectric current vary with the intensity of incident light?", "Above the threshold frequency, the current is directly proportional to intensity, since more photons eject more electrons per second."),
 S(18, "18.1", 116, "easy", "Which has more energy, a photon of UV radiation or a photon of yellow light?", "UV, because its frequency is higher and E = hf."),
 S(18, "18.4", 122, "medium", "Why can we observe wave-like properties of electrons but not of a flying tennis ball?", "λ = h/mv. For an electron, m is tiny and λ is comparable to atomic spacing, so diffraction is seen. For a tennis ball λ is about 10⁻³⁴ m, far too small to detect."),
 S(18, "18.2", 118, "medium", "Will high-frequency light eject more electrons than low-frequency light? Explain.", "Not necessarily. The number of electrons depends on intensity (number of photons). Higher frequency gives each electron more K.E., provided both frequencies are above the threshold."),
 S(18, "18.3", 120, "medium", "How does the wavelength of a scattered X-ray compare with the incident X-ray in Compton's effect?", "It is longer, because the photon gives part of its energy and momentum to the electron: Δλ = (h/m₀c)(1 − cos θ)."),
 S(18, "18.3", 121, "medium", "The mass of a photon is considered zero. How can it have momentum?", "Momentum comes from its energy: p = E/c = h/λ. Compton scattering and radiation pressure show that photons transfer momentum."),
 S(18, "18.2", 118, "medium", "Light can eject electrons from a metal and can also be diffracted. Comment.", "Light has a dual nature: the photoelectric effect shows its particle (photon) nature, and diffraction/interference show its wave nature."),
 S(18, "18.8", 129, "medium", "State the uncertainty principle and give one consequence.", "Position and momentum cannot be measured simultaneously with unlimited accuracy: Δx Δp ≥ h/2π (or ΔE Δt ≥ h/2π). Consequence: electrons cannot exist inside the nucleus."),
]

LONG_A = [
 # ---- Chapter 16
 L(16, "16.2", 60, "medium", "Derive an expression for the absolute electric potential at a point due to a point charge q.", "Work to bring a unit positive charge from infinity to distance r is found by dividing the path into small steps; in a step from r₂ to r₁ the average field is kq/(r₁r₂), so the work is kq(1/r₁ − 1/r₂). Adding all steps from ∞ to r gives V = kq/r = q/(4πε₀r)."),
 L(16, "16.4", 65, "medium", "What is a capacitor? Derive the capacitance of a parallel plate capacitor and explain the role of a dielectric.", "Two conductors separated by an insulator storing charge. For plates of area A, separation d, charge Q: E = σ/ε₀ = Q/(ε₀A), V = Ed = Qd/(ε₀A), so C = Q/V = ε₀A/d. A dielectric of constant εᵣ is polarized, reduces the field and raises C to εᵣε₀A/d; it also prevents breakdown and supports the plates."),
 L(16, "16.7", 71, "medium", "Determine the electric potential energy stored in a capacitor from the area under the potential–charge graph.", "While charging, V rises linearly with q (V = q/C). Work to add dq is V dq; total work = area under the V–q graph = triangle ½QV. So U = ½QV = ½CV² = Q²/2C. For a parallel plate capacitor this gives energy density ½ε₀εᵣE²."),
 L(16, "16.8", 73, "medium", "Explain the charging and discharging of a capacitor through a resistor with circuit diagrams and charge–time graphs.", "Charging (R, C, battery V in series): charge builds up and current falls as V_C grows; q rises along a curve approaching Q₀ = CV. Discharging (C through R): current flows in the opposite direction and q falls along a curve towards zero. The speed of both depends on the product RC; larger RC means slower charging/discharging."),
 L(16, "16.10", 77, "easy", "Describe some uses of capacitors in household appliances.", "Camera flash (stores and quickly releases energy), fans and air conditioners (motor start/run capacitors), power supplies (smoothing), radios and TVs (tuning and filtering), computer memory and keyboards, touch screens."),
 L(16, "16.3", 62, "medium", "Define electric potential energy. Find the potential energy of a system of two point charges.", "The work done in bringing a charge from infinity to a point in a field. Bringing q₂ from infinity to distance r from q₁ needs work W = q₂V₁ = kq₁q₂/r, which is stored: U = kq₁q₂/r (positive for like charges, negative for unlike)."),
 # ---- Chapter 17
 L(17, "17.8", 93, "medium", "Explain the behaviour of a capacitor in an AC circuit. Derive the expression for capacitive reactance and show why current leads voltage by 90°.", "With V = V₀ sin ωt across C, q = CV₀ sin ωt and i = dq/dt = ωCV₀ cos ωt = I₀ sin(ωt + 90°). So I₀ = V₀/(1/ωC) and X_C = 1/ωC = 1/(2πfC). The current is maximum when the capacitor is uncharged, so it leads the voltage by 90°; X_C falls as frequency rises (capacitor blocks DC)."),
 L(17, "17.6", 91, "medium", "Explain the behaviour of an inductor in an AC circuit. Derive the inductive reactance and show why current lags the voltage by 90°.", "With i = I₀ sin ωt, the back emf L di/dt must be balanced by the applied voltage: V = ωLI₀ cos ωt = V₀ sin(ωt + 90°). So V₀/I₀ = ωL: X_L = 2πfL. The voltage leads (current lags) by 90°; average power is zero; X_L increases with frequency."),
 L(17, "17.12", 99, "medium", "Explain the RLC series circuit. Find its impedance and the condition for resonance.", "V_R in phase with I, V_L leads I by 90°, V_C lags by 90°. Phasor sum: V = I√(R² + (X_L − X_C)²), so Z = √(R² + (X_L − X_C)²) and tan φ = (X_L − X_C)/R. At resonance X_L = X_C, Z = R (minimum), current is maximum and in phase with V; f₀ = 1/(2π√(LC)). Used in tuning circuits."),
 L(17, "17.1", 83, "medium", "Define the rms value of an alternating current. Show that I_rms = I₀/√2 and that the mean power in a resistor is half the peak power.", "rms value = steady current giving the same heat in a resistor. P = i²R = I₀²R sin²ωt; the mean of sin²ωt over a cycle is ½, so P_mean = ½I₀²R = I_rms²R with I_rms = I₀/√2. Hence mean power is half the maximum power I₀²R."),
 L(17, "17.16", 107, "medium", "What is self-induction? Derive the expression for the energy stored in an inductor.", "A changing current in a coil induces an emf in the same coil opposing the change: ε = −L ΔI/Δt. While the current grows from 0 to I, power εi = L i di/dt is supplied; work = ∫Li di = ½LI². Energy is stored in the magnetic field; energy density u = B²/2μ₀."),
 L(17, "17.17", 110, "medium", "What is mutual induction? Define mutual inductance and give its unit and applications.", "A changing current in one coil induces an emf in a neighbouring coil: ε₂ = −M ΔI₁/Δt. M is the emf induced in the secondary per unit rate of change of current in the primary; unit henry. It depends on the number of turns, area, separation and core. Applications: transformers, induction coils, wireless charging."),
 # ---- Chapter 18
 L(18, "18.2", 116, "medium", "What is the photoelectric effect? Describe its experimental arrangement and observations, and explain them using Einstein's photoelectric equation.", "Emission of electrons from a metal when light of suitable frequency falls on it. Setup: evacuated tube with metal cathode and anode, variable potential, ammeter. Observations: no emission below f₀ whatever the intensity; current ∝ intensity; K.E._max (= eV₀) depends on frequency only; emission is instantaneous. Einstein: each photon gives energy hf to one electron, hf = φ + ½mv²_max with φ = hf₀, explaining all observations."),
 L(18, "18.3", 120, "medium", "Explain the Compton effect. Write the expression for the Compton shift.", "When X-rays are scattered by loosely bound electrons, the scattered rays have longer wavelength. A photon collides elastically with an electron, conserving energy and momentum, and gives part of its energy to the electron. Δλ = (h/m₀c)(1 − cos θ); maximum (2h/m₀c) at θ = 180°. It proves the particle nature (momentum) of photons."),
 L(18, "18.4", 122, "medium", "Describe de Broglie waves associated with material particles and the experimental evidence for them.", "de Broglie proposed that moving particles have waves with λ = h/p = h/mv. For electrons accelerated through V, λ = h/√(2meV), comparable to atomic spacing. Davisson and Germer (and G.P. Thomson) observed electron diffraction by crystals, confirming the wave nature of particles; for large objects λ is too small to observe."),
 L(18, "18.8", 128, "medium", "State and explain the uncertainty principle. What is its significance?", "Heisenberg: it is impossible to measure position and momentum simultaneously with unlimited accuracy, Δx Δp ≥ h/2π; similarly ΔE Δt ≥ h/2π. Observing an electron with light of short wavelength (small Δx) gives it a large kick (large Δp). Significance: electrons cannot be inside the nucleus, orbits are replaced by probabilities, it is a basic law of the microscopic world."),
 L(18, "18.1", 116, "easy", "Explain Planck's quantum theory of radiation.", "Radiation is emitted or absorbed not continuously but in discrete packets (quanta/photons) of energy E = hf, h = 6.63 × 10⁻³⁴ J s. Energy of n photons = nhf. It explained black-body radiation and led to the photon concept used in the photoelectric and Compton effects."),
]

LONG_B = [
 # ---- Chapter 16
 L(16, "16.3", 81, "medium", "A particle with charge 0.1 μC starts from rest in a uniform field of 60 N C⁻¹. Find its K.E. after it has moved 2 m.", "K.E. = qEd = 0.1 × 10⁻⁶ × 60 × 2 = 1.2 × 10⁻⁵ J."),
 L(16, "16.1", 81, "easy", "Through what potential difference must an electron fall to acquire a speed of 2 × 10⁶ m s⁻¹?", "V = mv²/2e = 9.1 × 10⁻³¹ × 4 × 10¹² / 3.2 × 10⁻¹⁹ ≈ 11.4 V."),
 L(16, "16.1", 81, "medium", "V_A − V_B = 84 V and V_C − V_B = 24 V. Find the work done in moving a 40 μC charge from C to A.", "V_A − V_C = 60 V; W = qΔV = 40 × 10⁻⁶ × 60 = 2.4 × 10⁻³ J."),
 L(16, "16.5", 81, "medium", "A parallel plate capacitor has capacitance 6 μF with a dielectric. The plate area is 1.2 m² and the separation 9 × 10⁻⁶ m. Find the dielectric constant.", "εᵣ = Cd/(ε₀A) = 6 × 10⁻⁶ × 9 × 10⁻⁶ / (8.85 × 10⁻¹² × 1.2) ≈ 5.1."),
 L(16, "16.7", 81, "easy", "A 15 μF capacitor is charged to 300 V. Find the energy stored in it.", "U = ½CV² = ½ × 15 × 10⁻⁶ × 9 × 10⁴ = 0.675 J."),
 L(16, "16.4", 81, "medium", "A 3 μF capacitor is charged to 240 V. How many electrons have been transferred from one plate to the other?", "Q = CV = 7.2 × 10⁻⁴ C; n = Q/e = 7.2 × 10⁻⁴ / 1.6 × 10⁻¹⁹ = 4.5 × 10¹⁵."),
 L(16, "16.2", 60, "easy", "Find the electric potential at 0.3 m from a point charge of 5 nC.", "V = kq/r = 9 × 10⁹ × 5 × 10⁻⁹ / 0.3 = 150 V."),
 # ---- Chapter 17
 L(17, "17.1", 114, "easy", "An alternating current is I = 420 sin(100πt). Find the rms current and the frequency.", "I_rms = 420/√2 ≈ 297 A; ω = 100π → f = 50 Hz."),
 L(17, "17.17", 114, "medium", "A 50 Hz AC of peak value 1 A flows in the primary of a transformer. If the mutual inductance is 1.5 H, find the mean induced voltage in the secondary.", "In a quarter cycle (T/4 = 5 ms) current changes by 1 A: ε = M ΔI/Δt = 1.5 × 1 / 0.005 = 300 V."),
 L(17, "17.8", 114, "medium", "A 220 V, 2 kHz AC source is connected across a 10 μF capacitor. Find the reactance and the current.", "X_C = 1/(2π × 2000 × 10⁻⁵) ≈ 7.96 Ω; I = 220/7.96 ≈ 27.6 A."),
 L(17, "17.16", 114, "medium", "In a coil of inductance 150 mH, the current changes steadily from 50 mA to 30 mA in 164 ms. Find the magnitude and direction of the induced emf.", "ε = L ΔI/Δt = 0.15 × 0.02 / 0.164 ≈ 18.3 mV, in the same direction as the original current (opposing the decrease)."),
 L(17, "17.6", 91, "easy", "Find the reactance of a 0.2 H inductor at 50 Hz and the current when it is connected to 220 V.", "X_L = 2π × 50 × 0.2 ≈ 62.8 Ω; I = 220/62.8 ≈ 3.5 A."),
 L(17, "17.12", 99, "medium", "Find the resonance frequency of a series circuit with L = 0.5 H and C = 2 μF.", "f₀ = 1/(2π√(LC)) = 1/(2π√(10⁻⁶)) = 1/(2π × 10⁻³) ≈ 159 Hz."),
 # ---- Chapter 18
 L(18, "18.1", 132, "easy", "A photon has a wavelength of 350 nm. Find its energy in joules and in eV.", "E = hc/λ = 6.63 × 10⁻³⁴ × 3 × 10⁸ / 3.5 × 10⁻⁷ ≈ 5.68 × 10⁻¹⁹ J = 3.55 eV."),
 L(18, "18.2", 118, "medium", "Light of wavelength 400 nm falls on a metal of work function 2.0 eV. Find the maximum K.E. of the photoelectrons and the stopping potential.", "hf = 1240/400 = 3.1 eV; K.E._max = 3.1 − 2.0 = 1.1 eV = 1.76 × 10⁻¹⁹ J; V₀ = 1.1 V."),
 L(18, "18.2", 118, "medium", "The threshold wavelength of a metal is 600 nm. Find its work function in eV.", "φ = hc/λ₀ = 1240 eV nm / 600 nm ≈ 2.07 eV."),
 L(18, "18.3", 121, "medium", "X-rays are scattered at 90° by free electrons. Find the Compton shift.", "Δλ = (h/m₀c)(1 − cos 90°) = 6.63 × 10⁻³⁴ / (9.1 × 10⁻³¹ × 3 × 10⁸) = 2.43 × 10⁻¹² m."),
 L(18, "18.4", 123, "medium", "Find the de Broglie wavelength of an electron moving with speed 2 × 10⁶ m s⁻¹.", "λ = h/mv = 6.63 × 10⁻³⁴ / (9.1 × 10⁻³¹ × 2 × 10⁶) ≈ 3.6 × 10⁻¹⁰ m."),
 L(18, "18.8", 129, "hard", "The uncertainty in the position of an electron is 1 × 10⁻¹⁰ m. Find the minimum uncertainty in its momentum and velocity.", "Δp ≥ h/(2πΔx) = 6.63 × 10⁻³⁴ / (6.28 × 10⁻¹⁰) ≈ 1.06 × 10⁻²⁴ kg m s⁻¹; Δv = Δp/m ≈ 1.2 × 10⁶ m s⁻¹."),
]
