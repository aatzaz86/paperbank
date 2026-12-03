# Class 12 Physics (PECTAA 2026, English medium) - draft questions, chapters 19-21. Page = printed page (PDF page - 3).
# Sections: 19.1 mass defect and binding energy, 19.2 nuclear fission, 19.4 nuclear fusion, 19.5 activity and half-life;
# 20.1 ultrasound and piezoelectric effect, 20.2 diagnostic use of ultrasound, 20.3 X-rays (production, characteristic and
# continuous spectra, imaging and contrast); 21.1 luminosity, 21.2 radiant flux intensity, 21.3 standard candles,
# 21.4 blackbody radiation (Wien, Stefan-Boltzmann), 21.5 radius of a star, 21.8 Hubble's law, 21.9 Earth's climate system,
# 21.11 global climate and energy budget, 21.12 atmospheric circulation, 21.13 salt and density in ocean circulation,
# 21.14 thermohaline circulation.
# ALP 2026-27 removals avoided: 19.3 nuclear reactor, 19.6 radioactive tracers, 19.7 annihilation, example 19.4;
# 20.4 CT scanning, 20.5 PET scanning; 21.6 emission/absorption spectra of stars, 21.7 cosmic redshift, 21.10 ocean currents
# and wind patterns, 21.15 satellite remote sensing. Long part (a) = 5 marks (descriptive), part (b) = 3 marks (numerical).

def M(ch, sec, page, diff, q, o, a, why): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
def L(ch, sec, page, diff, q, ans, kind=None):
    d = dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
    if kind: d["kind"] = kind
    return d

MCQ = [
 # ---- Chapter 19: Nuclear and Particle Physics
 M(19, "19.1", 135, "easy", "The mass of a nucleus is always:", ["an integral number of proton masses", "equal to the sum of masses of its protons and neutrons", "less than the sum of masses of its constituent particles", "greater than the sum of masses of its nucleons"], 2, "The difference is the mass defect."),
 M(19, "19.1", 136, "medium", "Binding energy per nucleon is greatest for:", ["heavy nuclei", "light nuclei", "medium mass nuclei (around iron)", "hydrogen"], 2, "Peak of the curve near Fe-56."),
 M(19, "19.1", 135, "easy", "The energy equivalent of 1 u of mass is about:", ["931 MeV", "9.31 MeV", "0.511 MeV", "1 MeV"], 0, "E = mc² for 1.66 × 10⁻²⁷ kg."),
 M(19, "19.1", 135, "medium", "Binding energy of a nucleus is equal to:", ["Δm c²", "Δm/c²", "m c", "½Δm c²"], 0, "Energy equivalent of the mass defect."),
 M(19, "19.2", 137, "easy", "The splitting of a heavy nucleus into two medium nuclei is called:", ["fusion", "fission", "radioactivity", "annihilation"], 1, "e.g. U-235 + n."),
 M(19, "19.2", 138, "medium", "The minimum mass of fissionable material needed for a self-sustaining chain reaction is the:", ["supercritical mass", "critical mass", "subcritical mass", "atomic mass"], 1, "Neutron production balances losses."),
 M(19, "19.2", 137, "medium", "The energy released per fission of U-235 is about:", ["2 MeV", "20 MeV", "200 MeV", "2000 MeV"], 2, "≈ 200 MeV."),
 M(19, "19.4", 142, "easy", "Energy in the Sun is produced by:", ["fission of uranium", "fusion of hydrogen into helium", "chemical burning", "radioactive decay"], 1, "Proton–proton chain."),
 M(19, "19.4", 143, "medium", "What remains unchanged in a fusion event?", ["energy", "mass of nucleons", "the number of nucleons", "temperature"], 2, "Nucleon number is conserved."),
 M(19, "19.4", 143, "medium", "Fusion requires very high temperature because:", ["nuclei must overcome their electrostatic repulsion", "neutrons must be slowed down", "electrons must be removed only", "mass must increase"], 0, "Coulomb barrier."),
 M(19, "19.5", 144, "easy", "The SI unit of activity is:", ["curie", "becquerel", "gray", "sievert"], 1, "1 Bq = 1 decay s⁻¹."),
 M(19, "19.5", 145, "medium", "After four half-lives, the fraction of a radioactive sample remaining is:", ["1/4", "1/8", "1/16", "1/32"], 2, "(½)⁴."),
 M(19, "19.5", 145, "medium", "If 1/16 of a radionuclide remains after 2 h, its half-life is:", ["15 min", "30 min", "45 min", "60 min"], 1, "4 half-lives in 120 min."),
 M(19, "19.5", 145, "medium", "Half-life T½ and decay constant λ are related by:", ["T½ = 0.693λ", "T½ = 0.693/λ", "T½ = λ/0.693", "T½ = 1/λ²"], 1, "T½ = ln 2/λ."),
 M(19, "19.5", 144, "medium", "Gamma rays are emitted due to:", ["de-excitation of atoms", "excitation of atoms", "de-excitation of nuclei", "excitation of nuclei"], 2, "Excited nucleus falls to a lower level."),
 # ---- Chapter 20: Medical Physics
 M(20, "20.1", 154, "easy", "Ultrasound transducers emit and detect sound waves using the:", ["piezoelectric effect", "Doppler effect", "photoelectric effect", "thermoelectric effect"], 0, "Crystals vibrate with applied voltage and vice versa."),
 M(20, "20.1", 154, "easy", "Ultrasound used in imaging is a:", ["longitudinal sound wave", "transverse sound wave", "electromagnetic wave", "ionizing radiation"], 0, "Frequency above 20 kHz (MHz in medicine)."),
 M(20, "20.2", 155, "easy", "Which body part is commonly examined using ultrasound?", ["skull", "bones", "abdomen", "teeth"], 2, "Soft tissues and the fetus."),
 M(20, "20.2", 155, "medium", "Ultrasound images are formed by:", ["absorption of X-rays", "echoes reflected at tissue boundaries", "emission of gamma rays", "magnetic resonance"], 1, "Time delay gives depth."),
 M(20, "20.2", 156, "medium", "A coupling gel is used in ultrasound scanning to:", ["cool the skin", "reduce reflection at the skin by removing air", "increase the frequency", "absorb the waves"], 1, "Air causes almost total reflection."),
 M(20, "20.3", 157, "medium", "Characteristic X-rays are produced due to:", ["nuclear reactions", "inner shell electron transitions", "outer shell transitions", "ion collisions"], 1, "K and L shell vacancies."),
 M(20, "20.3", 158, "medium", "In X-ray imaging, contrast mainly depends on:", ["density and thickness of tissues", "heartbeat rate", "distance from the detector", "body surface temperature"], 0, "Different attenuation of tissues."),
 M(20, "20.3", 157, "hard", "The minimum wavelength of X-rays from a tube operated at V volts is:", ["hc/eV", "eV/hc", "hV/e", "ec/hV"], 0, "Electron's full K.E. into one photon."),
 M(20, "20.3", 157, "medium", "Bones appear white on an X-ray image because they:", ["reflect X-rays", "absorb X-rays strongly", "emit X-rays", "transmit X-rays easily"], 1, "High density and atomic number."),
 # ---- Chapter 21: Space and Environment
 M(21, "21.1", 167, "easy", "Luminosity of a star is:", ["its brightness as seen from Earth", "the total energy it absorbs", "the total power of radiation it emits", "the colour of its surface"], 2, "Measured in watts."),
 M(21, "21.3", 169, "easy", "A standard candle in astronomy is:", ["a star of unknown brightness", "an object with known intrinsic brightness", "a planet reflecting sunlight", "a black hole"], 1, "Its luminosity is known."),
 M(21, "21.3", 169, "medium", "Standard candles are important because:", ["they reflect light", "they measure temperatures", "their known luminosity gives distances to galaxies", "they are blackbody sources"], 2, "F = L/4πd² gives d."),
 M(21, "21.4", 170, "medium", "According to Wien's law, when a star's surface temperature increases, its peak wavelength:", ["increases", "remains the same", "first increases then decreases", "decreases"], 3, "λ_max T = constant."),
 M(21, "21.4", 170, "medium", "The Stefan–Boltzmann law for a star is:", ["L = 4πr²σT⁴", "L = σT²", "L = πrT", "L = 4πr⁴"], 0, "Power from a spherical blackbody."),
 M(21, "21.5", 171, "medium", "To estimate a star's radius, the most useful law is:", ["inverse-square and Hubble's law", "Stefan–Boltzmann law", "Wien's law alone", "thermohaline circulation"], 1, "r = √(L/4πσT⁴)."),
 M(21, "21.2", 168, "medium", "The radiant flux received from a star varies with distance d as:", ["d", "1/d", "1/d²", "d²"], 2, "F = L/4πd²."),
 M(21, "21.8", 173, "easy", "Hubble's law states that the velocity of a galaxy is proportional to its:", ["age", "temperature", "distance from the Earth", "size"], 2, "v = H₀d."),
 M(21, "21.9", 175, "medium", "Which is NOT one of the five components of Earth's climate system?", ["atmosphere", "lithosphere", "troposphere", "cryosphere"], 2, "Components: atmosphere, hydrosphere, cryosphere, lithosphere, biosphere."),
 M(21, "21.12", 178, "medium", "Air moving towards the equator in the northern hemisphere is deflected to the right because of:", ["conservation of angular momentum (Coriolis effect of Earth's rotation)", "Earth's axial tilt", "Earth's magnetic field", "gravity"], 0, "Rotation of the Earth."),
 M(21, "21.14", 179, "easy", "The thermohaline circulation is mainly driven by differences in:", ["tides and earthquakes", "temperature and salinity of sea water", "surface winds and volcanoes", "gravitational pull"], 1, "Density differences."),
 M(21, "21.11", 176, "medium", "The equator receives more solar energy per unit area than the poles because:", ["it is closer to the Sun", "sunlight falls on it more directly", "it has more clouds", "it reflects more light"], 1, "Angle of incidence."),
]

SHORT = [
 # ---- Chapter 19
 S(19, "19.1", 135, "easy", "Define binding energy. How is it calculated?", "The energy needed to break a nucleus into its separate nucleons (or released when it is formed). BE = Δm c², where Δm = (Zm_p + Nm_n) − m_nucleus; 1 u = 931 MeV."),
 S(19, "19.5", 145, "medium", "Comment: 'In radioactive decay, if the probability of decay per unit time is doubled, its half-life is also doubled.'", "Wrong. T½ = 0.693/λ, so doubling the decay constant λ halves the half-life."),
 S(19, "19.5", 145, "easy", "After four half-lives, what percentage of a radioactive sample remains?", "(½)⁴ = 1/16 = 6.25%."),
 S(19, "19.5", 144, "easy", "What is meant by the half-life of a radioactive material?", "The time in which half of the radioactive nuclei in a sample decay (activity falls to half). It is constant for a given nuclide."),
 S(19, "19.2", 138, "medium", "What is meant by controlled and uncontrolled fission chain reaction?", "Controlled: on average one neutron per fission causes another fission, so energy is released steadily (power reactor). Uncontrolled: more than one, so the reaction grows explosively (atom bomb)."),
 S(19, "19.5", 145, "medium", "The activity of a sample falls by 10% in a year. What will it be after another year?", "Decay is exponential: each year it becomes 0.9 of the previous value, so after two years 0.9 × 0.9 = 0.81, i.e. 81% of the original (a further 9% of the original)."),
 S(19, "19.5", 145, "medium", "A source has activity 10 × 10⁶ Bq and a half-life of 20 min. What is its activity after one hour?", "One hour = 3 half-lives: A = 10 × 10⁶/8 = 1.25 × 10⁶ Bq."),
 S(19, "19.4", 143, "medium", "What factors make a fusion reaction difficult to achieve?", "Nuclei are positively charged and repel strongly; extremely high temperature (~10⁷ K) and pressure/density are needed, and the hot plasma must be confined long enough."),
 S(19, "19.4", 143, "easy", "How is energy generated in the Sun?", "By nuclear fusion: hydrogen nuclei fuse into helium at about 10⁷ K in the core; the mass defect is released as energy (E = Δmc²)."),
 S(19, "19.1", 136, "medium", "Why are very light and very heavy nuclei less stable than medium nuclei?", "Their binding energy per nucleon is lower. Light nuclei gain stability by fusion, heavy nuclei by fission, both moving toward the peak (iron) and releasing energy."),
 S(19, "19.2", 137, "medium", "How is a nuclear reaction different from a chemical reaction?", "Nuclear reactions change nuclei (new elements may form) and release millions of eV per reaction; chemical reactions only rearrange outer electrons and release a few eV."),
 S(19, "19.1", 135, "easy", "Define mass defect.", "The difference between the total mass of the separate nucleons and the mass of the nucleus: Δm = Zm_p + Nm_n − M."),
 # ---- Chapter 20
 S(20, "20.1", 154, "easy", "Which physical effect enables ultrasound transducers to produce sound waves?", "The (inverse) piezoelectric effect: an alternating voltage across a quartz/PZT crystal makes it vibrate and emit ultrasound; returning echoes produce a voltage."),
 S(20, "20.2", 155, "easy", "Mention one area of the body commonly examined using ultrasound.", "The abdomen (liver, gall bladder, kidneys), the fetus during pregnancy, the heart (echocardiography)."),
 S(20, "20.3", 158, "easy", "What causes contrast in X-ray images of different body tissues?", "Different tissues absorb (attenuate) X-rays differently depending on density, thickness and atomic number; bone absorbs more than soft tissue, so they appear lighter."),
 S(20, "20.2", 156, "medium", "Why is ultrasound not effective for imaging air-filled organs like the lungs?", "Almost all ultrasound is reflected at a tissue–air boundary because their acoustic impedances differ greatly, so little energy enters the lungs to form an image."),
 S(20, "20.3", 158, "medium", "What happens when X-ray contrast between two tissues is too low? Suggest a solution.", "The tissues cannot be distinguished. A contrast medium (barium sulphate, iodine compound) which absorbs X-rays strongly can be given, or the tube voltage adjusted."),
 S(20, "20.3", 157, "medium", "What do you know about Kα and Kβ X-rays?", "Characteristic X-rays emitted when a vacancy in the K shell is filled: Kα by an electron from the L shell, Kβ (higher energy) by an electron from the M shell."),
 S(20, "20.2", 155, "medium", "How is the depth of a tissue boundary found in ultrasound imaging?", "From the time delay of the echo: depth d = vt/2, where v is the speed of sound in tissue (~1540 m s⁻¹) and t the round-trip time."),
 S(20, "20.1", 154, "easy", "Why is ultrasound safer than X-rays for imaging a fetus?", "Ultrasound is a mechanical (non-ionizing) wave and does not damage cells or DNA at imaging intensities; X-rays are ionizing."),
 S(20, "20.3", 157, "medium", "Distinguish between continuous and characteristic X-rays.", "Continuous X-rays (bremsstrahlung) are produced when electrons are decelerated in the target, giving all wavelengths above λ_min. Characteristic X-rays are sharp lines from inner-shell transitions of target atoms."),
 # ---- Chapter 21
 S(21, "21.1", 167, "easy", "Define luminosity of a star.", "The total power (energy per second) radiated by a star in all directions; unit watt."),
 S(21, "21.2", 168, "medium", "State the inverse-square law for radiant flux intensity and give its significance.", "F = L/4πd²: flux received falls as the square of distance. Knowing L and F, the distance can be found; it explains why a luminous star may look faint."),
 S(21, "21.3", 169, "medium", "What is a standard candle and how is it used to measure distances to galaxies?", "An object of known luminosity (Cepheid variables, type Ia supernovae). Measuring its flux F gives distance d = √(L/4πF)."),
 S(21, "21.4", 170, "easy", "State Stefan–Boltzmann's law and the quantities it relates.", "Power radiated per unit area of a blackbody is σT⁴; for a star L = 4πr²σT⁴ relates luminosity, radius and surface temperature."),
 S(21, "21.5", 171, "medium", "How can you estimate the radius of a star using Wien's and Stefan–Boltzmann's laws?", "Wien's law gives T from the peak wavelength (T = 2.9 × 10⁻³/λ_max). With L known, r = √(L/(4πσT⁴))."),
 S(21, "21.8", 173, "medium", "State Hubble's law. What is its connection with the Big Bang theory?", "v = H₀d: galaxies recede with speeds proportional to their distance. The universe is expanding, so it was once concentrated at a point, supporting the Big Bang."),
 S(21, "21.9", 175, "easy", "List the five major components of Earth's climate system.", "Atmosphere, hydrosphere (oceans), cryosphere (ice), lithosphere (land) and biosphere (living things)."),
 S(21, "21.2", 168, "medium", "Why do astronomers use radiant flux intensity instead of total power to compare stars at different distances?", "Only the flux reaching Earth can be measured directly; it depends on both luminosity and distance, so flux is used and corrected by the inverse-square law."),
 S(21, "21.8", 173, "medium", "How would the spectrum of light from galaxies look if the universe were not expanding?", "Spectral lines would appear at their laboratory wavelengths (no systematic redshift), apart from small random shifts due to local motions."),
 S(21, "21.11", 176, "medium", "Explain how increasing greenhouse gases can create an imbalance in Earth's energy budget.", "They absorb outgoing infrared radiation and re-emit part of it back to the surface, so less energy escapes than arrives; the extra energy warms the Earth."),
 S(21, "21.14", 179, "medium", "How do ocean salinity and temperature drive deep ocean circulation?", "Cold, salty water near the poles is dense and sinks, spreading along the ocean floor; warmer water flows in at the surface to replace it, forming the global conveyor belt."),
]

LONG_A = [
 # ---- Chapter 19
 L(19, "19.1", 135, "medium", "Define mass defect and binding energy. What information is given by the curve of binding energy per nucleon against nucleon number?", "Mass defect Δm = Zm_p + Nm_n − M; binding energy = Δm c². The curve rises steeply for light nuclei, peaks near A ≈ 56 (Fe, ~8.8 MeV per nucleon) and falls slowly for heavy nuclei. Medium nuclei are most stable; fusion of light nuclei and fission of heavy nuclei both increase BE per nucleon and release energy."),
 L(19, "19.2", 137, "medium", "What is nuclear fission? Explain critical mass and the fission chain reaction.", "A heavy nucleus (U-235) absorbs a slow neutron and splits into two medium nuclei plus 2–3 neutrons and ~200 MeV. These neutrons can cause further fissions: a chain reaction. Critical mass is the minimum mass in which, on average, one neutron per fission causes another fission so the reaction is self-sustaining; below it (subcritical) too many neutrons escape; above it (supercritical) the reaction grows rapidly."),
 L(19, "19.4", 142, "medium", "What is nuclear fusion? Why is a very high temperature needed? How is energy produced in the Sun?", "Light nuclei combine to form a heavier nucleus with release of energy (mass defect). Nuclei must overcome strong Coulomb repulsion, so temperatures of ~10⁷ K are needed (thermonuclear). In the Sun, hydrogen nuclei fuse through the proton–proton chain into helium, releasing about 26.7 MeV per helium nucleus formed."),
 L(19, "19.5", 144, "medium", "What is half-life? Derive the relation between number of half-lives and time, and explain how to calculate remaining and decayed quantity.", "Half-life is the time for half the nuclei to decay. After n half-lives, N = N₀(½)ⁿ with n = t/T½. Decayed amount = N₀ − N = N₀(1 − (½)ⁿ). Activity A = λN decreases the same way; T½ = 0.693/λ."),
 L(19, "19.1", 136, "medium", "Explain why very light and very heavy nuclei are unstable and how they can be a source of huge energy.", "Their binding energy per nucleon is less than that of medium nuclei. Heavy nuclei have large Coulomb repulsion between many protons; light nuclei have few nucleons to bind. When heavy nuclei split (fission) or light nuclei combine (fusion), products have higher BE per nucleon; the mass defect appears as large energy (E = Δmc²)."),
 # ---- Chapter 20
 L(20, "20.1", 154, "medium", "What is the piezoelectric effect? How does it allow a transducer to both emit and detect ultrasound?", "Certain crystals (quartz, PZT) produce a voltage when squeezed or stretched, and change shape when a voltage is applied. An alternating voltage at the crystal's resonant frequency makes it vibrate and emit ultrasound pulses. Returning echoes squeeze the crystal and generate small voltages, which are processed into an image."),
 L(20, "20.2", 155, "medium", "Describe how an ultrasound image is created using echoes and reflected sound waves.", "Short pulses from the transducer enter the body through a coupling gel. At each boundary between tissues with different acoustic impedance part of the wave is reflected. The time delay of each echo gives depth (d = vt/2) and its strength gives the nature of the boundary. Sweeping the beam (B-scan) builds a 2-D image of soft tissues; Doppler shifts show blood flow."),
 L(20, "20.3", 158, "medium", "Explain how the absorption (attenuation) of X-rays by different tissues creates contrast in the image. Give an example.", "X-ray intensity decreases exponentially through matter; attenuation depends on density, thickness and atomic number. Bone (Ca, high density) absorbs much more than muscle or fat, so less radiation reaches the film behind it and it appears white; air in lungs absorbs little and appears dark. Contrast media (barium meal) make soft organs like the gut visible."),
 L(20, "20.3", 157, "medium", "Explain the production of continuous and characteristic X-rays.", "In an X-ray tube electrons accelerated through high V strike a metal target. Continuous X-rays: electrons decelerate in the field of nuclei, emitting a range of photon energies up to eV (λ_min = hc/eV). Characteristic X-rays: an electron knocks out an inner (K) electron; an outer electron falls into the vacancy emitting a photon of definite energy (Kα from L, Kβ from M), giving sharp lines typical of the target."),
 # ---- Chapter 21
 L(21, "21.2", 168, "medium", "How does luminosity help astronomers understand stars? How is the inverse-square law used to find how bright a star appears from Earth?", "Luminosity is the total power radiated; it tells the size and temperature of a star (L = 4πr²σT⁴). It spreads over a sphere of area 4πd², so the flux at Earth is F = L/4πd². Example: the Sun, L = 3.8 × 10²⁶ W at 1.5 × 10¹¹ m, gives F ≈ 1.3 × 10³ W m⁻²."),
 L(21, "21.3", 169, "medium", "Explain how astronomers use standard candles to measure distances to galaxies. What makes an object suitable as a standard candle?", "A standard candle has a known luminosity L (from its type, e.g. Cepheid period–luminosity relation or type Ia supernova peak brightness). Measure its flux F; then d = √(L/4πF). It must be bright enough to see far away and have a reliably known luminosity."),
 L(21, "21.4", 170, "medium", "How does Wien's displacement law help determine the temperature of a star? Explain with an example.", "A star radiates like a blackbody; the wavelength of maximum emission is inversely proportional to temperature: λ_max T = 2.9 × 10⁻³ m K. Measuring λ_max from the spectrum gives T. E.g. λ_max = 500 nm gives T ≈ 5800 K (Sun); blue stars are hotter, red stars cooler."),
 L(21, "21.4", 170, "medium", "State the Stefan–Boltzmann law. How can it be used to find a star's luminosity and radius?", "Energy radiated per second per unit area of a blackbody is σT⁴ (σ = 5.67 × 10⁻⁸ W m⁻² K⁻⁴). For a star L = 4πr²σT⁴. If r and T are known, L follows; if L (from flux and distance) and T (from Wien's law) are known, r = √(L/4πσT⁴)."),
 L(21, "21.9", 175, "medium", "Describe Earth's climate system and explain how salinity and thermohaline circulation transport heat from the equator toward the poles.", "The climate system has five interacting parts: atmosphere, hydrosphere, cryosphere, lithosphere and biosphere, exchanging energy and matter. The equator receives more solar energy than the poles. Warm surface water flows poleward, cools and (with salt left behind when sea ice forms) becomes dense and sinks; it spreads along the ocean floor and rises elsewhere—a conveyor belt taking ~1000 years that carries heat to high latitudes."),
 L(21, "21.12", 178, "medium", "Explain atmospheric circulation and the formation of atmospheric cells.", "Warm air rises at the equator, flows poleward at height, cools and sinks near 30° (Hadley cell); surface winds return to the equator (trade winds). Similar Ferrel and Polar cells form at higher latitudes. Earth's rotation deflects winds (right in the northern hemisphere), so they blow at an angle; the cells move heat from the equator to the poles."),
]

LONG_B = [
 # ---- Chapter 19
 L(19, "19.1", 152, "medium", "Find the mass defect and binding energy of a deuteron (mass 3.3435 × 10⁻²⁷ kg). m_p = 1.6726 × 10⁻²⁷ kg, m_n = 1.6749 × 10⁻²⁷ kg.", "Δm = (1.6726 + 1.6749 − 3.3435) × 10⁻²⁷ = 0.0040 × 10⁻²⁷ kg; BE = Δmc² = 4.0 × 10⁻³⁰ × 9 × 10¹⁶ = 3.6 × 10⁻¹³ J ≈ 2.23 MeV."),
 L(19, "19.5", 152, "easy", "The decay constant of strontium is 1.99 × 10⁻⁵ s⁻¹. Find its half-life.", "T½ = 0.693/λ = 0.693/1.99 × 10⁻⁵ ≈ 3.48 × 10⁴ s ≈ 9.7 h."),
 L(19, "19.5", 152, "easy", "The half-life of krypton is 3.16 min. How much of 40 g will be left after 12.64 min?", "n = 12.64/3.16 = 4; left = 40/16 = 2.5 g."),
 L(19, "19.5", 152, "medium", "Of a radioactive sample, 1/64 of the original amount remains after 18 years. Find its half-life.", "(½)ⁿ = 1/64 → n = 6; T½ = 18/6 = 3 years."),
 L(19, "19.5", 145, "medium", "Americium-241 sample of mass 5.1 μg has activity 5.9 × 10⁵ Bq. Find the number of nuclei, decay constant and half-life.", "N = (5.1 × 10⁻⁹ kg / 0.241 kg mol⁻¹) × 6.02 × 10²³ ≈ 1.27 × 10¹⁶; λ = A/N ≈ 4.6 × 10⁻¹¹ s⁻¹; T½ = 0.693/λ ≈ 1.5 × 10¹⁰ s ≈ 480 years."),
 L(19, "19.1", 136, "medium", "The mass defect of a helium-4 nucleus is 0.0304 u. Find its binding energy and binding energy per nucleon.", "BE = 0.0304 × 931 ≈ 28.3 MeV; per nucleon = 28.3/4 ≈ 7.1 MeV."),
 # ---- Chapter 20
 L(20, "20.3", 164, "medium", "An electron jumps from E₁ = −3.5 × 10⁻¹⁹ J to E₂ = −12.0 × 10⁻¹⁹ J. Find the wavelength of the emitted radiation.", "ΔE = 8.5 × 10⁻¹⁹ J; λ = hc/ΔE = 6.63 × 10⁻³⁴ × 3 × 10⁸ / 8.5 × 10⁻¹⁹ ≈ 234 nm."),
 L(20, "20.3", 164, "easy", "Electrons in an X-ray tube are accelerated through 3000 V. Find the minimum wavelength of the X-rays produced.", "λ_min = hc/eV = 6.63 × 10⁻³⁴ × 3 × 10⁸ / (1.6 × 10⁻¹⁹ × 3000) ≈ 4.14 × 10⁻¹⁰ m."),
 L(20, "20.2", 156, "easy", "An ultrasound echo from a tissue boundary returns 65 μs after the pulse is sent. If the speed of sound in tissue is 1540 m s⁻¹, how deep is the boundary?", "d = vt/2 = 1540 × 65 × 10⁻⁶ / 2 ≈ 5.0 × 10⁻² m (5 cm)."),
 L(20, "20.1", 154, "medium", "Find the wavelength of 3.5 MHz ultrasound in soft tissue where its speed is 1540 m s⁻¹.", "λ = v/f = 1540/3.5 × 10⁶ = 4.4 × 10⁻⁴ m (0.44 mm)."),
 # ---- Chapter 21
 L(21, "21.2", 183, "medium", "A star radiates a total power of 3.6 × 10²⁶ W. What radiant flux does the Earth receive at 1.5 × 10¹¹ m from it?", "F = L/4πd² = 3.6 × 10²⁶ / (4π × 2.25 × 10²²) ≈ 1.3 × 10³ W m⁻²."),
 L(21, "21.3", 183, "medium", "A supernova used as a standard candle has luminosity 1.0 × 10³⁶ W. If the observed flux at Earth is 2.0 × 10⁻¹² W m⁻², find its distance.", "d = √(L/4πF) = √(10³⁶ / (4π × 2 × 10⁻¹²)) ≈ 2.0 × 10²³ m."),
 L(21, "21.4", 183, "easy", "The peak wavelength of radiation from a star is 500 nm. Estimate its surface temperature.", "T = 2.9 × 10⁻³ / 500 × 10⁻⁹ ≈ 5800 K."),
 L(21, "21.4", 183, "medium", "Calculate the luminosity of a star of radius 7.0 × 10⁸ m and surface temperature 6000 K.", "L = 4πr²σT⁴ = 4π × 4.9 × 10¹⁷ × 5.67 × 10⁻⁸ × 1.296 × 10¹⁵ ≈ 4.5 × 10²⁶ W."),
 L(21, "21.5", 183, "medium", "A star emits a total power of 3.9 × 10²⁶ W and has a surface temperature of 5800 K. Estimate its radius.", "r = √(L/4πσT⁴) = √(3.9 × 10²⁶ / (4π × 5.67 × 10⁻⁸ × 1.13 × 10¹⁵)) ≈ 7.0 × 10⁸ m."),
 L(21, "21.8", 183, "medium", "A galaxy recedes from the Earth at 2.1 × 10⁷ m s⁻¹. Using H₀ = 70 km s⁻¹ Mpc⁻¹, find its distance.", "d = v/H₀ = 2.1 × 10⁴ km s⁻¹ / 70 = 300 Mpc ≈ 300 × 3.09 × 10²² m ≈ 9.3 × 10²⁴ m."),
]
