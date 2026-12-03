# Class 12 Physics (Punjab, PECTAA 2026 English medium; 2027 exam) - draft questions, chapters 13-15.
# The book numbers its chapters 13-21 (the contents page shows 1-9). Page = printed page number (PDF page - 3).
# Written in our own words from the textbook. ALP 2026-27 (Notification 1258) removals avoided:
# ch 13: 13.6 stellar evolution, examples 13.3-13.5, MCQs 13.7-13.8, SAQs 13.7-13.8, CRQs 13.3-13.4, CQs 13.4, 13.6, NPs 13.5-13.6;
# Sections: 13.1 Brownian motion ... 13.5 statistical physics; 14.2 SHM, 14.3 practical SHM systems, 14.5 phase, 14.7 energy, 14.8 free and forced,
# 14.9 damped oscillations, 14.10 resonance; 15.1 wavefront, 15.2 Huygens, 15.3 interference, 15.5 Young's double slit, 15.6 thin films, 15.9 X-ray diffraction.
# ch 14: 14.4 SHM and uniform circular motion, example 14.3, 14.6 graphical representation, 14.11 sharpness of resonance,
#        MCQ 14.8, SAQs 14.5, 14.7, CRQs 14.4-14.5, CQ 14.2, NPs 14.1, 14.3, 14.4;
# ch 15: 15.4 interference of microwaves, 15.7 Newton's rings, 15.8 diffraction grating, MCQs 15.2, 15.3, 15.7, 15.8,
#        SAQs 15.6-15.9, CRQ 15.4, NPs 15.5-15.7.
# Long part (a) = 5 marks (descriptive), part (b) = 3 marks (numerical).

def M(ch, sec, page, diff, q, o, a, why): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
def L(ch, sec, page, diff, q, ans, kind=None):
    d = dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
    if kind: d["kind"] = kind
    return d

MCQ = [
 # ---- Chapter 13: Thermal Physics
 M(13, "13.1", 1, "easy", "The random, zig-zag motion of tiny particles suspended in a fluid is called:", ["Brownian motion", "diffusion only", "convection", "simple harmonic motion"], 0, "Observed by Robert Brown with pollen grains."),
 M(13, "13.1", 2, "medium", "Brownian motion is faster when the fluid has:", ["high viscosity", "low viscosity", "high density only", "low temperature"], 1, "Speed is inversely proportional to viscosity."),
 M(13, "13.1", 2, "medium", "In Brownian motion, lighter particles move:", ["more slowly", "faster", "at the same speed", "only in straight lines"], 1, "Lighter particles gain greater speeds from collisions."),
 M(13, "13.2", 2, "easy", "According to kinetic theory, collisions of gas molecules with the walls are:", ["perfectly inelastic", "perfectly elastic", "partly elastic", "sticky"], 1, "No kinetic energy is lost."),
 M(13, "13.2", 2, "medium", "Which statement is NOT an assumption of the kinetic theory of gases?", ["molecules are in random motion", "volume of molecules is negligible", "molecules undergo inelastic collisions", "there are no intermolecular forces between collisions"], 2, "Collisions are elastic."),
 M(13, "13.2", 12, "medium", "Most gases behave nearly ideally at:", ["low temperature and low pressure", "high temperature and low pressure", "low temperature and high pressure", "high temperature and high pressure"], 1, "Molecules are far apart and fast."),
 M(13, "13.3", 4, "medium", "When a molecule of mass m moving with speed vₓ rebounds elastically from a wall, its change of momentum is:", ["zero", "mvₓ", "−2mvₓ", "2mvₓ²"], 2, "Δp = −mvₓ − mvₓ."),
 M(13, "13.3", 5, "easy", "The pressure of a gas in terms of density ρ and mean-square speed is:", ["P = ρ<v²>", "P = ⅓ρ<v²>", "P = ⅔ρ<v²>", "P = 3ρ<v²>"], 1, "P = ⅓ρ<v²>."),
 M(13, "13.3", 5, "medium", "If the density of a gas is doubled at the same rms speed, its pressure:", ["is halved", "remains the same", "is doubled", "becomes four times"], 2, "P ∝ ρ."),
 M(13, "13.3", 13, "medium", "A gas of density 6 kg m⁻³ has pressure 3.2 × 10⁵ N m⁻². Its rms speed is:", ["400 m s⁻¹", "300 m s⁻¹", "250 m s⁻¹", "330 m s⁻¹"], 0, "v = √(3P/ρ) = √(1.6 × 10⁵) = 400 m s⁻¹."),
 M(13, "13.4", 7, "easy", "The average translational kinetic energy of a gas molecule is:", ["½k_BT", "3/2 k_BT", "3k_BT", "k_BT/3"], 1, "<K.E.> = (3/2)k_BT."),
 M(13, "13.4", 7, "medium", "The rms speed of a gas molecule is:", ["√(3k_BT/m)", "√(2k_BT/m)", "3k_BT/m", "√(k_BT/3m)"], 0, "½m v²rms = (3/2)k_BT."),
 M(13, "13.4", 13, "hard", "The rms speed of a gas is 300 m s⁻¹. If its absolute temperature is halved and molecular mass doubled, the rms speed becomes:", ["75 m s⁻¹", "150 m s⁻¹", "300 m s⁻¹", "600 m s⁻¹"], 1, "v ∝ √(T/m) → √(¼) = ½."),
 M(13, "13.4", 13, "medium", "The rms speed of a gas at 27 °C is v. At 327 °C it becomes:", ["v", "v/√2", "√2 v", "2v"], 2, "T doubles from 300 K to 600 K."),
 M(13, "13.4", 13, "medium", "The ratio of rms speeds of O₂ and H₂ at the same temperature is:", ["1 : 1", "1 : 4", "4 : 1", "1 : 16"], 1, "v ∝ 1/√M = √(2/32) = 1/4."),
 M(13, "13.4", 7, "medium", "At room temperature (300 K), k_BT is about:", ["0.026 eV", "1 eV", "0.26 eV", "2.6 eV"], 0, "8.62 × 10⁻⁵ × 300 ≈ 0.026 eV."),
 M(13, "13.4", 7, "easy", "The Boltzmann constant k_B is related to R and N_A by:", ["k_B = R N_A", "k_B = R/N_A", "k_B = N_A/R", "k_B = R + N_A"], 1, "Gas constant per molecule."),
 M(13, "13.5", 8, "medium", "The Boltzmann distribution law shows that more molecules occupy:", ["higher energy states", "lower energy states", "all states equally", "only the ground state"], 1, "Population falls as e^(−ΔE/k_BT)."),
 M(13, "13.5", 8, "medium", "The factor e^(−ΔE/k_BT) in statistical physics is called the:", ["Boltzmann factor", "Avogadro factor", "Maxwell constant", "Planck factor"], 0, "It gives the relative population of two levels."),
 M(13, "13.4", 7, "medium", "If the absolute temperature of a gas is doubled, the average translational K.E. of its molecules:", ["remains the same", "is doubled", "is halved", "becomes four times"], 1, "<K.E.> ∝ T."),

 # ---- Chapter 14: Simple Harmonic Motion
 M(14, "14.2", 18, "easy", "In simple harmonic motion, the acceleration is directly proportional to:", ["velocity", "displacement and directed towards the mean position", "time", "amplitude only"], 1, "a = −ω²x."),
 M(14, "14.2", 18, "easy", "At the extreme position of a body executing SHM, which quantity is zero?", ["acceleration", "speed", "displacement", "restoring force"], 1, "The body momentarily stops."),
 M(14, "14.2", 18, "medium", "At the mean position of SHM, the acceleration is:", ["maximum", "zero", "equal to g", "negative maximum"], 1, "x = 0 so a = 0."),
 M(14, "14.3", 19, "medium", "The time period of a mass–spring system is:", ["2π√(k/m)", "2π√(m/k)", "2π√(l/g)", "2π m k"], 1, "T = 2π√(m/k)."),
 M(14, "14.3", 19, "medium", "If the mass attached to a spring is made four times, its time period becomes:", ["half", "double", "four times", "unchanged"], 1, "T ∝ √m."),
 M(14, "14.3", 21, "easy", "The time period of a simple pendulum depends on:", ["mass of the bob", "length and g", "amplitude (large)", "material of the bob"], 1, "T = 2π√(l/g)."),
 M(14, "14.3", 21, "medium", "A pendulum clock that keeps correct time at Karachi, taken to Murree, will:", ["gain time", "lose time", "keep correct time", "stop"], 1, "g is smaller, T becomes larger."),
 M(14, "14.3", 21, "medium", "If a stone is dropped into a tunnel bored through the centre of the Earth, it will:", ["stop at the centre", "come out from the other side", "perform SHM", "fall with constant speed"], 2, "Force ∝ −x inside the Earth."),
 M(14, "14.7", 29, "medium", "In SHM, the total energy is proportional to:", ["amplitude", "square of amplitude", "square root of amplitude", "frequency only"], 1, "E = ½kx₀²."),
 M(14, "14.7", 29, "medium", "In SHM, the kinetic energy is maximum at:", ["extreme position", "mean position", "half the amplitude", "any position"], 1, "Speed is maximum at x = 0."),
 M(14, "14.7", 29, "hard", "At what displacement is the K.E. of a particle in SHM equal to its P.E.?", ["x₀/2", "x₀/√2", "x₀", "x₀/4"], 1, "½k(x₀² − x²) = ½kx² → x = x₀/√2."),
 M(14, "14.9", 33, "easy", "Oscillations whose amplitude decreases with time are called:", ["free oscillations", "damped oscillations", "forced oscillations", "resonant oscillations"], 1, "Energy is lost to friction."),
 M(14, "14.9", 33, "medium", "Shock absorbers in a car are an example of:", ["resonance", "damping", "free oscillation", "forced oscillation"], 1, "They convert oscillation energy to heat."),
 M(14, "14.10", 34, "medium", "When the driving frequency equals the natural frequency, the system is in:", ["damping", "resonance", "free oscillation", "equilibrium"], 1, "Amplitude becomes maximum."),
 M(14, "14.10", 34, "medium", "Tuning a radio to a station is an example of:", ["damping", "electrical resonance", "free oscillation", "beats"], 1, "LC circuit resonates at the station frequency."),
 M(14, "14.3", 19, "medium", "The angular frequency of a mass–spring system is:", ["√(k/m)", "√(m/k)", "k/m", "2πk/m"], 0, "ω = √(k/m)."),
 M(14, "14.2", 18, "medium", "The maximum velocity of a body in SHM with amplitude x₀ and angular frequency ω is:", ["ωx₀", "ω²x₀", "x₀/ω", "ωx₀²"], 0, "v = ω√(x₀² − x²), maximum at x = 0."),
 M(14, "14.3", 21, "hard", "The length of a second's pendulum (T = 2 s) on Earth is about:", ["0.5 m", "1 m", "2 m", "9.8 m"], 1, "l = gT²/4π² ≈ 0.99 m."),

 # ---- Chapter 15: Physical Optics
 M(15, "15.2", 43, "easy", "According to Huygens' principle, every point on a wavefront acts as a source of:", ["primary waves", "secondary wavelets", "photons", "longitudinal waves"], 1, "The new wavefront is the envelope of secondary wavelets."),
 M(15, "15.1", 42, "easy", "Light from a distant source reaches the Earth as:", ["spherical wavefronts", "plane wavefronts", "cylindrical wavefronts", "no wavefront"], 1, "At large distance the curvature is negligible."),
 M(15, "15.3", 44, "medium", "Two sources are coherent if they have:", ["the same amplitude only", "a constant phase difference", "different frequencies", "the same intensity only"], 1, "Necessary for a stable interference pattern."),
 M(15, "15.3", 44, "medium", "Light from two lamps on a screen gives no interference pattern because the lamps are:", ["not point sources", "of different amplitudes", "not coherent", "emitting white light"], 2, "Their phase difference changes randomly."),
 M(15, "15.5", 47, "medium", "In Young's double slit experiment, fringe spacing is:", ["λd/L", "λL/d", "Ld/λ", "d/λL"], 1, "Δy = λL/d."),
 M(15, "15.5", 47, "medium", "Constructive interference occurs when the path difference is:", ["(m + ½)λ", "mλ", "λ/4", "zero only"], 1, "Waves meet in phase."),
 M(15, "15.5", 47, "hard", "If the whole Young's double slit apparatus is placed in water, the fringe spacing:", ["increases", "decreases", "remains the same", "becomes zero"], 1, "Wavelength decreases in water."),
 M(15, "15.5", 47, "medium", "Increasing the slit separation in Young's experiment makes the fringes:", ["wider", "narrower", "disappear", "unchanged"], 1, "Δy ∝ 1/d."),
 M(15, "15.6", 49, "easy", "The colours on a soap bubble are due to:", ["reflection", "refraction", "interference in a thin film", "diffraction"], 2, "Reflected rays from two surfaces interfere."),
 M(15, "15.6", 49, "hard", "Light reflected from an optically denser medium suffers a phase change of:", ["0", "π/2", "π", "2π"], 2, "Equivalent to an extra path of λ/2."),
 M(15, "15.9", 53, "easy", "The bending of light around the edges of an obstacle is called:", ["refraction", "diffraction", "polarization", "dispersion"], 1, "Noticeable when the obstacle is comparable to λ."),
 M(15, "15.9", 53, "medium", "Bragg's equation for X-ray diffraction is:", ["2d sin θ = mλ", "d sin θ = mλ", "2d cos θ = mλ", "d = mλ sin θ"], 0, "Path difference between planes is 2d sin θ."),
 M(15, "15.9", 53, "medium", "X-ray diffraction is used to study:", ["the structure of crystals", "the speed of light", "polarization", "the Doppler shift"], 0, "Atomic spacing is comparable to X-ray wavelength."),
 M(15, "15.5", 47, "medium", "In Young's experiment, the central fringe is:", ["dark", "bright", "coloured", "absent"], 1, "Path difference is zero."),
]

SHORT = [
 # ---- Chapter 13
 S(13, "13.4", 7, "easy", "Do all gases have the same average translational kinetic energy at the same temperature? Justify your answer.", "Yes. <K.E.> = (3/2)k_BT depends only on absolute temperature, not on the mass or kind of molecule. Hydrogen and oxygen at the same temperature have equal average K.E., though hydrogen molecules move faster."),
 S(13, "13.4", 7, "medium", "A vessel contains a mixture of two different gases. Will the mean kinetic energy per molecule of both gases be equal? Explain.", "Yes. Both gases are at the same temperature, and the mean translational K.E. per molecule (3/2)k_BT depends only on temperature. The lighter molecules have a higher rms speed."),
 S(13, "13.3", 5, "easy", "If the density of a gas is doubled keeping other factors unchanged, what is the effect on its pressure?", "P = ⅓ρ<v²>. With the same mean-square speed, doubling the density doubles the pressure."),
 S(13, "13.3", 4, "easy", "A gas enclosed in a container is heated. What is the effect on the pressure?", "Heating raises the temperature, so molecules move faster. They hit the walls more often and with greater momentum change, so the pressure increases."),
 S(13, "13.4", 7, "medium", "The number of molecules of a gas in a container is doubled. What is the effect on the rms speed?", "None, if the temperature is unchanged: v_rms = √(3k_BT/m) depends only on temperature and molecular mass. (The pressure doubles.)"),
 S(13, "13.4", 7, "medium", "Why is it not possible to increase the temperature of a gas while keeping its volume and pressure constant?", "PV = nRT. With n fixed, constant P and V give constant T. Raising T would raise the molecular speeds and hence the pressure (or the volume)."),
 S(13, "13.4", 7, "medium", "What will be the kinetic energy of gas molecules near absolute zero? Explain.", "<K.E.> = (3/2)k_BT, so as T approaches 0 K the average translational K.E. approaches zero; molecular motion almost stops (in practice the gas liquefies first)."),
 S(13, "13.4", 7, "medium", "What is the average kinetic energy of oxygen and nitrogen molecules in a room at room temperature?", "Both have the same average translational K.E., (3/2)k_BT = 1.5 × 1.38 × 10⁻²³ × 300 ≈ 6.2 × 10⁻²¹ J, because it depends only on temperature."),
 S(13, "13.4", 7, "hard", "Is it possible to boil water at room temperature without heating? Explain.", "Yes, by lowering the pressure (e.g. with a vacuum pump). Water boils when its vapour pressure equals the outside pressure; at low pressure this happens at room temperature."),
 S(13, "13.1", 2, "easy", "Explain how a drop of ink in a beaker of water behaves.", "The ink slowly spreads through the water without stirring. Water molecules in random motion collide with ink particles and carry them in random directions (Brownian motion / diffusion) until the colour is uniform."),
 S(13, "13.1", 2, "easy", "What is Brownian motion? Give two factors on which it depends.", "The random zig-zag motion of tiny particles in a fluid due to collisions with fluid molecules. It is faster for lighter (smaller) particles and for fluids of lower viscosity (and higher temperature)."),
 S(13, "13.3", 5, "medium", "Why do we use the root-mean-square speed instead of the simple average velocity of gas molecules?", "Molecules move in all directions equally, so the average velocity is zero. Squaring the velocities before averaging gives a non-zero mean, whose square root is the rms speed."),
 S(13, "13.4", 8, "easy", "Give two daily-life examples of the kinetic theory of gases.", "Pumping air into a tyre increases the number of molecules and collisions, so the pressure rises. In popcorn, heated moisture becomes steam whose pressure bursts the kernel."),
 S(13, "13.5", 8, "medium", "State the Boltzmann distribution law.", "N₂/N₁ = e^(−ΔE/k_BT): the population of a higher energy state relative to a lower one falls exponentially with the energy difference divided by k_BT, so more molecules are in lower states."),
 S(13, "13.4", 7, "medium", "How does the kinetic theory explain Boyle's law?", "At constant temperature the average speed is constant. If the volume is reduced, the molecules hit the walls more often per unit area, so the pressure increases: PV = constant."),
 # ---- Chapter 14
 S(14, "14.2", 18, "easy", "Define simple harmonic motion and write its equation.", "Motion in which the acceleration is directly proportional to the displacement from the mean position and always directed towards it: a = −ω²x."),
 S(14, "14.9", 33, "easy", "What role do shock absorbers play in vehicles on a bumpy road?", "They provide damping: the oscillations of the body on its springs die out quickly because energy is absorbed (as heat in oil), giving a smooth ride."),
 S(14, "14.3", 21, "medium", "Will a pendulum that keeps correct time at Karachi be accurate at Murree or at the top of Mount Everest? Explain.", "No. T = 2π√(l/g). At height g is smaller, so T is larger and the clock loses time (runs slow)."),
 S(14, "14.9", 33, "medium", "A car crossing a bumpy road must not keep oscillating for a long time. Which damping is suitable and why?", "Critical damping: the body returns to its equilibrium position in the shortest time without oscillating."),
 S(14, "14.3", 21, "medium", "What happens to the time period of a simple pendulum if its length is made four times?", "T ∝ √l, so the time period is doubled."),
 S(14, "14.3", 19, "medium", "How does the time period of a mass–spring system change if the spring constant is doubled?", "T = 2π√(m/k), so T becomes 1/√2 times (decreases by about 29%)."),
 S(14, "14.7", 29, "medium", "Where is the kinetic energy maximum and where is potential energy maximum in SHM?", "K.E. is maximum at the mean position (speed maximum); P.E. is maximum at the extreme positions (displacement maximum). The total energy stays constant."),
 S(14, "14.10", 34, "easy", "What is resonance? Give one example.", "When a body is driven at its natural frequency, it absorbs maximum energy and oscillates with maximum amplitude. Example: tuning a radio, a swing pushed in step, microwave heating of water."),
 S(14, "14.10", 34, "medium", "Why are soldiers asked to break step while crossing a bridge?", "Their regular steps could match the natural frequency of the bridge and cause resonance, building up large, dangerous oscillations."),
 S(14, "14.8", 32, "easy", "Distinguish between free and forced oscillations.", "Free oscillations occur at the natural frequency after a single disturbance. Forced oscillations are produced by a periodic external force and occur at the driving frequency."),
 S(14, "14.2", 18, "medium", "Is the motion of a simple pendulum always SHM? Explain.", "Only for small amplitudes (about 10° or less), where sin θ ≈ θ and the restoring force is proportional to displacement."),
 S(14, "14.3", 21, "hard", "A pendulum clock is taken to the Moon. Will it run fast or slow? Why?", "Slow. g on the Moon is about 1/6 of Earth's, so T = 2π√(l/g) becomes larger and the clock loses time."),
 # ---- Chapter 15
 S(15, "15.2", 43, "easy", "State Huygens' principle.", "Every point on a wavefront acts as a source of secondary wavelets which spread out with the speed of the wave. The envelope of these wavelets after a time t gives the new position of the wavefront."),
 S(15, "15.9", 53, "medium", "What is the significance of the path difference in deriving Bragg's equation?", "X-rays reflected from successive crystal planes travel an extra distance 2d sin θ. They reinforce only when this path difference equals a whole number of wavelengths: 2d sin θ = mλ."),
 S(15, "15.5", 47, "medium", "In Young's double slit experiment, what happens to the fringe spacing if the apparatus is placed in water? Why?", "It decreases. The wavelength in water is λ/n (n ≈ 1.33), and fringe spacing Δy = λL/d is proportional to wavelength."),
 S(15, "15.5", 47, "medium", "Compare the double slit arrangements for light and for sound.", "Both need two coherent sources and give alternate maxima and minima. For light the slits and fringe spacing are tiny (λ ~ 10⁻⁷ m) and seen on a screen; for sound, two loudspeakers from one generator are metres apart and the loud/quiet regions are detected with a microphone or the ear."),
 S(15, "15.3", 44, "easy", "Why are coherent sources necessary for interference?", "Only sources with a constant phase difference produce a fixed pattern of bright and dark fringes. With changing phase, the pattern shifts too fast to be seen."),
 S(15, "15.6", 49, "medium", "Why does a soap film appear coloured in white light?", "Light reflected from the upper and lower surfaces of the film interferes. For a given thickness, some wavelengths interfere constructively and others destructively, so different colours are seen."),
 S(15, "15.6", 49, "medium", "Why does a thin soap film look black just before it breaks?", "When the film is much thinner than λ, the only path difference is the λ/2 from reflection at the denser surface, so all colours interfere destructively in reflection."),
 S(15, "15.9", 53, "easy", "Give two uses of X-ray diffraction.", "To find the arrangement and spacing of atoms in crystals, and to study the structure of biological molecules such as DNA and proteins."),
 S(15, "15.5", 47, "medium", "What will happen to the interference pattern if one of the two slits is covered?", "Interference disappears; only the single-slit diffraction pattern (a broad central maximum with weaker side bands) is seen."),
 S(15, "15.5", 47, "medium", "What will happen to the fringes in Young's experiment if white light is used?", "The central fringe is white; on either side coloured fringes appear because each wavelength has a different fringe spacing, violet nearest the centre and red farther out."),
]

LONG_A = [
 # ---- Chapter 13
 L(13, "13.3", 3, "medium", "Derive the expression for the pressure exerted by a gas on the walls of its container, P = ⅓ρ<v²>.", "A molecule of mass m moving with vₓ in a cube of side L has momentum change −2mvₓ per collision with a wall and returns after time 2L/vₓ, so force = mvₓ²/L and pressure = mvₓ²/L³. Summing over N molecules: P = (m/L³)(vₓ₁² + vₓ₂² + …) = (Nm/V)<vₓ²>. Random motion gives <vₓ²> = ⅓<v²>, so P = ⅓(Nm/V)<v²> = ⅓ρ<v²>, i.e. PV = ⅓Nm<v²>."),
 L(13, "13.4", 6, "medium", "Show that the temperature of an ideal gas is a direct measure of the average translational kinetic energy of its molecules.", "From kinetic theory PV = ⅓Nm<v²> = ⅔N(½m<v²>). The gas law gives PV = Nk_BT. Equating: ⅔N<K.E.> = Nk_BT, so <K.E.> = (3/2)k_BT. The average translational K.E. is proportional to absolute temperature, so temperature measures it directly."),
 L(13, "13.4", 7, "medium", "Write the expressions for the rms speed of a gas molecule and derive v_rms = √(3k_BT/m).", "From ½m<v²> = (3/2)k_BT, <v²> = 3k_BT/m, so v_rms = √(3k_BT/m) = √(3RT/M) = √(3P/ρ). Hence v_rms ∝ √T and ∝ 1/√M; e.g. at room temperature O₂ ≈ 481 m s⁻¹ and N₂ ≈ 515 m s⁻¹."),
 L(13, "13.5", 8, "medium", "Explain the Boltzmann distribution law on the basis of statistical physics.", "For a large number of molecules, statistical physics uses probability. Molecules can occupy energy levels E₁, E₂, …. The ratio of populations of two levels is N₂/N₁ = e^(−ΔE/k_BT), the Boltzmann factor. The probability of a state falls exponentially with its energy, so more molecules are in lower states; raising T increases the population of higher states. Maxwell–Boltzmann statistics also gives the speed distribution of molecules."),
 L(13, "13.1", 1, "easy", "What is Brownian motion? Explain the factors on which it depends and state the main assumptions of the kinetic theory of gases.", "Random zig-zag motion of tiny particles caused by unequal collisions of fluid molecules (Robert Brown, explained by Einstein 1905). It is faster for smaller/lighter particles, in less viscous fluids and at higher temperatures. Assumptions: huge number of tiny molecules far apart; constant random motion; perfectly elastic collisions; no forces except during collisions; average K.E. depends on temperature."),
 # ---- Chapter 14
 L(14, "14.3", 19, "medium", "Show that the motion of a mass attached to a horizontal spring is SHM and derive its time period.", "Restoring force F = −kx, so a = −(k/m)x = −ω²x with ω = √(k/m). Acceleration is proportional to displacement and opposite to it, so the motion is SHM. T = 2π/ω = 2π√(m/k), independent of amplitude; f = (1/2π)√(k/m)."),
 L(14, "14.3", 21, "medium", "Show that the motion of a simple pendulum is SHM for small amplitude and derive its time period.", "Restoring force along the arc = −mg sin θ ≈ −mgθ = −mg x/l for small θ. So a = −(g/l)x = −ω²x with ω = √(g/l). Hence SHM with T = 2π√(l/g), independent of mass and (small) amplitude."),
 L(14, "14.7", 29, "medium", "Explain the energy conservation in SHM. Show that the total energy is constant and draw the energy–displacement relation.", "P.E. = ½kx², K.E. = ½mv² = ½k(x₀² − x²) since v = ω√(x₀² − x²). Total E = ½kx₀², constant. At the mean position all energy is kinetic; at the extremes all is potential; the two curves are parabolas whose sum is a horizontal line."),
 L(14, "14.9", 33, "medium", "What are damped oscillations? Explain light, critical and heavy damping with examples.", "Oscillations whose amplitude decreases due to friction/resistance. Light (under) damping: many oscillations with slowly decreasing amplitude (pendulum in air). Critical damping: returns to equilibrium in the shortest time without oscillating (car shock absorbers, meters). Heavy (over) damping: returns very slowly without oscillating (pendulum in thick oil)."),
 L(14, "14.10", 34, "medium", "What are forced oscillations and resonance? Explain with examples.", "A system driven by a periodic force oscillates at the driving frequency (forced oscillations). When the driving frequency equals the natural frequency, energy transfer is maximum and amplitude becomes very large: resonance. Examples: pushing a swing, tuning a radio (LC circuit), microwave oven heating water molecules, bridges and marching soldiers; damping reduces the resonance amplitude."),
 # ---- Chapter 15
 L(15, "15.5", 47, "medium", "Describe Young's double slit experiment and derive the expression for fringe spacing.", "Monochromatic light through a single slit falls on two narrow slits S₁, S₂ (separation d) acting as coherent sources; fringes form on a screen at distance L. Path difference at angle θ is d sin θ. Bright fringes: d sin θ = mλ; dark: d sin θ = (m + ½)λ. For small θ, sin θ ≈ tan θ = y/L, so y_m = mλL/d and fringe spacing Δy = λL/d."),
 L(15, "15.6", 49, "medium", "Explain interference in thin films. Why do soap films and oil films appear coloured?", "Light is partly reflected from the top and bottom surfaces of a thin film. The two reflected rays have a path difference 2t (in the film, 2nt) plus a phase change of π (λ/2) at reflection from the denser medium. Constructive or destructive interference depends on thickness and wavelength, so with white light different colours are reinforced at different thicknesses, giving coloured bands."),
 L(15, "15.9", 53, "medium", "Explain the diffraction of X-rays by crystals and derive Bragg's equation.", "Atoms in a crystal form parallel planes with spacing d comparable to X-ray wavelengths. X-rays reflected from adjacent planes have path difference 2d sin θ (θ = glancing angle). Constructive interference occurs when 2d sin θ = mλ (Bragg's law). Measuring θ for known λ gives d; used to study crystal and molecular structure (e.g. DNA)."),
 L(15, "15.2", 43, "easy", "State Huygens' principle and use it to explain how a plane wavefront moves forward.", "Each point of a wavefront is a source of secondary wavelets moving with the wave speed. After time t each wavelet has radius vt; the common tangent (envelope) to all wavelets is the new wavefront. A plane wavefront remains plane and moves a distance vt; a spherical one grows in radius."),
]

LONG_B = [
 # ---- Chapter 13
 L(13, "13.3", 6, "easy", "An ideal gas has density 4.5 kg m⁻³ at a pressure of 9.3 × 10⁵ Pa. Find the rms speed of its molecules.", "v_rms = √(3P/ρ) = √(3 × 9.3 × 10⁵ / 4.5) = √(6.2 × 10⁵) ≈ 7.9 × 10² m s⁻¹."),
 L(13, "13.4", 6, "medium", "Find the rms speed of oxygen molecules (32 u) at 25 °C. (1 u = 1.66 × 10⁻²⁷ kg, k_B = 1.38 × 10⁻²³ J K⁻¹)", "m = 32 × 1.66 × 10⁻²⁷ = 5.3 × 10⁻²⁶ kg; v = √(3 × 1.38 × 10⁻²³ × 298 / 5.3 × 10⁻²⁶) ≈ 481 m s⁻¹."),
 L(13, "13.3", 14, "medium", "Calculate the rms velocity of hydrogen molecules at STP. Density of hydrogen at STP = 8.957 × 10⁻² kg m⁻³ (P = 1.013 × 10⁵ Pa).", "v = √(3P/ρ) = √(3 × 1.013 × 10⁵ / 0.08957) ≈ 1.84 × 10³ m s⁻¹."),
 L(13, "13.3", 14, "medium", "Find the pressure of oxygen gas at 0 °C if its density is 1.44 kg m⁻³ and rms speed is 456.4 m s⁻¹.", "P = ⅓ρv² = ⅓ × 1.44 × (456.4)² ≈ 1.0 × 10⁵ N m⁻²."),
 L(13, "13.4", 14, "medium", "At what temperature will the rms speed of gas molecules be three times its value at STP?", "v ∝ √T, so T = 9 × 273 = 2457 K = 2184 °C."),
 L(13, "13.4", 14, "medium", "A gas at 80 °C has pressure 5 × 10⁻¹⁰ N m⁻². Find the number of molecules per cubic metre. (k_B = 1.38 × 10⁻²³ J K⁻¹)", "n = P/(k_BT) = 5 × 10⁻¹⁰ / (1.38 × 10⁻²³ × 353) ≈ 1.02 × 10¹¹ molecules m⁻³."),
 L(13, "13.4", 7, "easy", "Find the average translational kinetic energy of a gas molecule at 27 °C, in joules and in electron volts.", "<K.E.> = 1.5 × 1.38 × 10⁻²³ × 300 = 6.21 × 10⁻²¹ J = 6.21 × 10⁻²¹ / 1.6 × 10⁻¹⁹ ≈ 0.039 eV."),
 # ---- Chapter 14
 L(14, "14.2", 18, "medium", "The displacement of a particle in SHM is x = 0.05 sin(4t + π/3) m. Find its velocity at displacement 0.03 m, its maximum velocity and amplitude.", "x₀ = 0.05 m, ω = 4 rad s⁻¹. v = ω√(x₀² − x²) = 4√(0.0025 − 0.0009) = 4 × 0.04 = 0.16 m s⁻¹; v_max = ωx₀ = 0.2 m s⁻¹."),
 L(14, "14.3", 19, "easy", "A 0.5 kg mass on a spring of constant 200 N m⁻¹ oscillates. Find its time period and frequency.", "T = 2π√(m/k) = 2π√(0.0025) = 2π × 0.05 ≈ 0.314 s; f = 1/T ≈ 3.18 Hz."),
 L(14, "14.3", 21, "easy", "Find the length of a simple pendulum whose time period is 2 s. (g = 9.8 m s⁻²)", "l = gT²/4π² = 9.8 × 4 / 39.48 ≈ 0.99 m."),
 L(14, "14.7", 29, "medium", "A body of mass 0.2 kg executes SHM with amplitude 0.1 m on a spring of k = 80 N m⁻¹. Find its total energy and its K.E. when x = 0.05 m.", "E = ½kx₀² = ½ × 80 × 0.01 = 0.4 J; P.E. at 0.05 m = ½ × 80 × 0.0025 = 0.1 J; K.E. = 0.3 J."),
 L(14, "14.3", 19, "medium", "A spring stretches 0.04 m when a 0.4 kg mass is hung from it. Find the spring constant and the period of oscillation. (g = 9.8 m s⁻²)", "k = mg/x = 3.92/0.04 = 98 N m⁻¹; T = 2π√(0.4/98) ≈ 0.40 s."),
 L(14, "14.2", 18, "medium", "A particle in SHM has amplitude 0.08 m and frequency 5 Hz. Find its maximum velocity and maximum acceleration.", "ω = 2πf = 31.4 rad s⁻¹; v_max = ωx₀ ≈ 2.51 m s⁻¹; a_max = ω²x₀ ≈ 79 m s⁻²."),
 # ---- Chapter 15
 L(15, "15.5", 47, "medium", "Coherent light of wavelength 450 nm falls on a pair of slits. On a screen 1.80 m away the distance between dark fringes is 3.90 mm. Find the slit separation.", "d = λL/Δy = 450 × 10⁻⁹ × 1.80 / 3.90 × 10⁻³ ≈ 2.08 × 10⁻⁴ m."),
 L(15, "15.5", 47, "easy", "In Young's experiment the slits are 0.5 mm apart and the screen is 2 m away. If λ = 600 nm, find the fringe spacing.", "Δy = λL/d = 600 × 10⁻⁹ × 2 / 5 × 10⁻⁴ = 2.4 × 10⁻³ m = 2.4 mm."),
 L(15, "15.5", 47, "medium", "In a double slit experiment the 5th bright fringe is 6 mm from the central fringe. The screen is 1.5 m away and the slits are 0.6 mm apart. Find the wavelength.", "y₅ = 5λL/d → λ = y d / 5L = 6 × 10⁻³ × 6 × 10⁻⁴ / 7.5 = 4.8 × 10⁻⁷ m = 480 nm."),
 L(15, "15.9", 54, "medium", "X-rays of wavelength 0.15 nm give a first-order Bragg reflection at a glancing angle of 15°. Find the spacing of the crystal planes.", "d = mλ/(2 sin θ) = 0.15 × 10⁻⁹ / (2 × 0.2588) ≈ 2.9 × 10⁻¹⁰ m."),
 L(15, "15.6", 50, "hard", "Find the minimum thickness of a soap film (n = 1.33) that strongly reflects light of wavelength 600 nm.", "With the λ/2 reflection phase change, constructive reflection needs 2nt = λ/2 → t = λ/4n = 600 / 5.32 ≈ 113 nm."),
]
