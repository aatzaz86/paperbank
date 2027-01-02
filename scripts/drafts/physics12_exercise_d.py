# -*- coding: utf-8 -*-
"""Class 12 Physics (Punjab) - the book's END-OF-CHAPTER EXERCISE, chapters 19-21. See physics12_exercise_helpers.py.
Exercise pages (printed): ch19 p. 149-151, ch20 p. 162-164, ch21 p. 179-182.
Left out: Numerical 19.4 - printed as "32 g sample of a radioactive material remain after 18 years. What is its half-life?
(Ans: 3 years)": no starting amount, impossible as printed (the 3-year answer fits "1/64 of the sample remains"; the bank
already has that corrected form, "Of a radioactive sample, 1/64 of the original amount remains after 18 years...").
Numbering: the book prints two MCQs numbered 19.9 (tracers; K.E. of fission fragments); the second is entered as MCQ 19.10.
Misprints/wording fixed: "radio nuclide" -> radionuclide; "radiam" -> radium; "deuterium" -> deuteron (its mass is given);
"a radioactive tracers" -> radioactive tracers; "different to" -> different from; "neutron are" -> neutrons are; "How we can,
calculate" -> How can we calculate; "continues X-rays" -> continuous X-rays;
Short 20.8 "k" -> K (Kα, Kβ, Kγ); Numerical 19.1 units kg added to m_p, m_n.
Book answers corrected: Numerical 19.5 book 1.68 × 10⁷ m s⁻¹, working (m_α = 6.64 × 10⁻²⁷ kg) gives 1.64 × 10⁷ m s⁻¹;
Numerical 19.6 book 19.2 MeV, the given masses give Δm = 0.01861 u -> 17.3 MeV; Numerical 21.6 book "0.067 m" - redshift
has no unit (z = 0.067). Numerical 19.1 book 2.23 MeV; with c = 3 × 10⁸ m s⁻¹ it is 2.25 MeV (rounding only).
CRQ 19.4: the power of ten is small in the scan; read as 10 × 10⁴ Bq (the bank's "10 × 10⁶ Bq" version is therefore not
treated as the same question).
MCQ 21.5: no option names the Wien + Stefan-Boltzmann combination; (b) Stefan-Boltzmann's law (R = √(L/4πσT⁴)) is the only usable one.
ALP numbers vs topics (ALP 1258 lists; rem is automatic):
 ch19 MCQ 19.3 cadmium rods, 19.5 moderator (reactor, removed topic 19.3) fit; 19.9 fits both printed 19.9s (tracers = removed
 19.6; the second one, K.E. of fission fragments -> heat, is reactor 19.3); MCQ 19.4 critical mass is on live topic 19.2
 (possible number mismatch). Short 19.4 natural uranium as fuel and 19.5 tracers fit (removed 19.3 / 19.6); Short 19.6 energy in the
 Sun is live 19.4 (mismatch). CRQ 19.1 nuclear vs fossil power station fits (19.3); CRQ 19.2 fusion reactors (live 19.4) and CRQ 19.6
 nuclear vs chemical reaction (live 19.2) mismatch. CQ 19.3 reactor, 19.5 tracers fit. Numerical 19.5 alpha velocity (live 19.5) and
 19.6 Li-7 reaction energy (live 19.1) mismatch. On a removed topic but not listed: CRQ 19.7 boron rods (19.3), MCQ 19.10 (19.3).
 ch20 MCQ 20.1, 20.2 (PET), 20.6, 20.9 (CT) fit; Short 20.1 (PET) fits; Short 20.6 ultrasound at a tissue boundary is live 20.2
 (mismatch); CRQ 20.1, 20.5, 20.6 (PET), 20.4 (CT) fit; CQ 20.4, 20.5 (CT) fit. Removed topic, not listed: Short 20.5 and 20.7 (CT).
 ch21 MCQ 21.6 redshift fits (removed 21.7); MCQ 21.9 Coriolis (live 21.12) and 21.10 thermohaline (live 21.14) mismatch. Short 21.5
 star radius (live 21.5) and 21.7 climate components (live 21.9) mismatch. CRQ 21.3 redshift fits (21.7); CRQ 21.1 radiant flux
 (live 21.2), 21.5 Sun/equator-pole imbalance (live 21.11), 21.6 greenhouse imbalance (live 21.11) mismatch. CQ 21.5 redshift fits;
 CQ 21.6 climate system/thermohaline (live 21.14) mismatch. Numerical 21.6, 21.7 redshift fit (21.7). Removed topic, not listed:
 CRQ 21.4 (spectrum if the universe were not expanding, cosmic redshift 21.7).
Duplicates (X): 63 items already in the bank (same wording/meaning, same options or numbers)."""
exec(open("scripts/drafts/physics12_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 19: Nuclear and Particle Physics (exercise p. 149-151)
 X("MCQ", 19, 1, "19.5", "If 1/16 of a radionuclide remains after 2 h, its half-life is:"),
 X("MCQ", 19, 2, "19.5", "Gamma rays are emitted due to:"),
 M(19, 3, 149, "19.3", "Cadmium rods are used in a nuclear reactor for:",
   ["slowing down fast neutrons", "speeding up slow neutrons", "absorbing neutrons", "starting the nuclear reaction"], 2,
   "Cadmium has a large neutron-capture cross-section; control rods absorb neutrons to control the chain reaction."),
 M(19, 4, 149, "19.2", "The mass of fissionable material needed for a self-sustaining chain reaction is called:",
   ["supercritical mass", "Fermi mass", "critical mass", "sub-critical mass"], 2,
   "The minimum mass in which the chain reaction just sustains itself is the critical mass."),
 M(19, 5, 149, "19.3", "Graphite and heavy water are two common moderators used in a nuclear reactor. The function of the moderator is:",
   ["to slow down the neutrons to thermal energies", "to absorb the neutrons and stop the chain reaction", "to cool the reactor",
    "to control the energy released in the reactor"], 0,
   "A moderator slows fast fission neutrons to thermal speeds, at which they cause fission of U-235 most readily."),
 M(19, 6, 149, "19.1", "The mass of a nucleus is always:",
   ["an integral number of proton masses", "equal to the mass of all other nuclei of the same element",
    "equal to the sum of the masses of protons and neutrons", "less than the sum of masses of the constituent particles"], 3,
   "Mass defect: part of the nucleons' mass appears as binding energy, so the nucleus is lighter than its free nucleons."),
 M(19, 7, 149, "19.1", "Binding energy per nucleon is:",
   ["greater for heavy nuclei", "least for heavy nuclei", "greater for light nuclei", "greater for medium weight nuclei"], 3,
   "The B.E./nucleon curve peaks (about 8.8 MeV) for medium nuclei near iron-56."),
 X("MCQ", 19, 8, "19.4", "What remains unchanged in a fusion event?"),
 M(19, 9, 149, "19.6", "Radioactive tracers are also employed to follow the path that various chemicals or food constituents take in:",
   ["human bodies", "animals", "plants", "all of these"], 3,
   "Tracers are used in medicine, animal studies and agriculture (e.g. P-32 uptake by plants)."),
 M(19, 10, 150, "19.3", "The K.E. of the fission fragments is ultimately converted to:",
   ["potential energy", "heat energy", "magnetic energy", "chemical energy"], 1,
   "The fragments are stopped by collisions in the fuel and moderator, so their K.E. becomes heat (used to make steam)."),

 X("Short", 19, 1, "19.1", "Define binding energy. How is it calculated?"),
 X("Short", 19, 2, "19.5", "Comment: 'In radioactive decay, if the probability of decay per unit time is doubled, its half-life is also doubled.'"),
 X("Short", 19, 3, "19.5", "After four half-lives, what percentage of a radioactive sample remains?"),
 S(19, 4, 150, "19.3", "Why is natural uranium said to be a low grade nuclear fuel? Describe briefly.",
   "Natural uranium is about 99.3% U-238 and only about 0.7% fissile U-235. U-238 does not fission with slow neutrons and captures many neutrons, so a chain reaction is hard to sustain; the fuel has to be enriched to about 3% U-235 for reactors."),
 S(19, 5, 150, "19.6", "Give an application of radioactive tracers in medicine.",
   "Iodine-131 is given to a patient and its uptake by the thyroid gland is measured with a detector to diagnose thyroid disorders (Tc-99m is used similarly to image organs; tracers also locate blood clots and tumours)."),
 X("Short", 19, 6, "19.4", "How is energy generated in the Sun?"),
 X("Short", 19, 7, "19.5", "What is meant by the half-life of a radioactive material?"),
 X("Short", 19, 8, "19.2", "What is meant by controlled and uncontrolled fission chain reaction?"),

 C(19, 1, 150, "19.3", "In what ways is a nuclear power station different from a fossil fuel burning power station called a thermal power plant?",
   "Both boil water to drive a steam turbine and generator. A nuclear station gets its heat from controlled fission of U-235 in a reactor (with moderator, control rods and shielding), needs very little fuel, emits no CO₂ or smoke, but produces radioactive waste; a thermal plant burns coal, oil or gas, needs huge amounts of fuel and emits CO₂ and other pollutants."),
 C(19, 2, 150, "19.4", "If fusion reactors are developed, what advantages are they likely to have over fission nuclear reactors?",
   "Fuel (deuterium from sea water, tritium bred from lithium) is practically unlimited and cheap; energy released per unit mass is larger; the products (helium) are not radioactive, so there is little long-lived waste; a runaway chain reaction is impossible, so they are inherently safer."),
 X("CRQ", 19, 3, "19.5", "The activity of a sample falls by 10% in a year. What will it be after another year?"),
 C(19, 4, 150, "19.5", "A source has an activity of 10 × 10⁴ Bq and a half-life of 20 minutes. What will be the activity of the source after one hour?",
   "1 hour = 60 min = 3 half-lives. A = A₀/2³ = (10 × 10⁴ Bq)/8 = 1.25 × 10⁴ Bq."),
 X("CRQ", 19, 5, "19.4", "What factors make a fusion reaction difficult to achieve?"),
 X("CRQ", 19, 6, "19.2", "How is a nuclear reaction different from a chemical reaction?"),
 C(19, 7, 150, "19.3", "Suggest a reason why neutrons are absorbed in the boron rods and the rods become hot as a result of this reaction.",
   "Boron-10 has a very large cross-section for capturing slow neutrons (¹⁰B + n → ⁷Li + α). The α-particle and lithium nucleus produced carry kinetic energy (about 2.8 MeV) which they lose by collisions inside the rod, so the rod heats up; the rods therefore also need cooling."),

 X("Comprehensive", 19, 1, "19.1", "Define mass defect and binding energy. What information is given by the curve of binding energy per nucleon against nucleon number?"),
 X("Comprehensive", 19, 2, "19.2", "What is nuclear fission? Explain critical mass and the fission chain reaction."),
 D(19, 3, 150, "19.3", "Describe a nuclear power reactor with its components and their functions.",
   "A nuclear reactor produces heat by a controlled fission chain reaction. Components: (1) Fuel rods - enriched uranium (about 3% U-235) or plutonium; fission releases about 200 MeV per nucleus plus 2-3 neutrons. (2) Moderator - graphite, heavy or ordinary water; slows fast neutrons to thermal energies so that they cause further fission. (3) Control rods - cadmium or boron; absorb neutrons; lowered or raised to keep exactly one neutron per fission causing a new fission (controlled chain reaction, k = 1). (4) Coolant - water, heavy water or CO₂ gas; carries heat from the core to a heat exchanger where water is boiled to steam. (5) Heat exchanger, turbine and generator - steam drives the turbine which turns the generator; steam is condensed and recycled. (6) Shielding - thick concrete and steel absorb neutrons and γ-rays and protect workers. Radioactive spent fuel is stored safely."),
 X("Comprehensive", 19, 4, "19.1", "Explain why very light and very heavy nuclei are unstable and how they can be a source of huge energy."),
 D(19, 5, 150, "19.6", "What are radioactive tracers? Give some applications in medical diagnostics and treatment.",
   "A radioactive tracer is a radioisotope (usually a γ-emitter of short half-life) mixed with or attached to a substance so that the path, location or concentration of that substance can be followed with a detector (GM counter, gamma camera), because a radioisotope behaves chemically like the stable isotope. Diagnostics: I-131 uptake shows thyroid function; Tc-99m (6 h half-life) is used to image bone, heart, brain, kidneys and liver; Na-24 in blood locates clots and blockages; F-18 (as FDG) is used in PET scans to find tumours. Treatment: I-131 in larger doses destroys overactive or cancerous thyroid tissue; Co-60 γ-rays (radiotherapy) kill cancer cells; P-32 treats some blood disorders; radioactive seeds are implanted in tumours (brachytherapy). Doses are kept low and half-lives short to limit harm."),
 X("Comprehensive", 19, 6, "19.5", "What is half-life? Derive the relation between number of half-lives and time, and explain how to calculate remaining and decayed quantity."),

 X("Numerical", 19, 1, "19.1", "Find the mass defect and binding energy of a deuteron (mass 3.3435 × 10⁻²⁷ kg). m_p = 1.6726 × 10⁻²⁷ kg, m_n = 1.6749 × 10⁻²⁷ kg."),
 X("Numerical", 19, 2, "19.5", "The decay constant of strontium is 1.99 × 10⁻⁵ s⁻¹. Find its half-life."),
 X("Numerical", 19, 3, "19.5", "The half-life of krypton is 3.16 min. How much of 40 g will be left after 12.64 min?"),
 # Numerical 19.4 left out: impossible as printed (see docstring).
 N(19, 5, 151, "19.5", "An alpha particle has an energy of 5.56 MeV when released from a radium atom. Determine its velocity. (mass of alpha particle = 6.64 × 10⁻²⁷ kg)",
   "E = 5.56 MeV = 5.56 × 10⁶ × 1.6 × 10⁻¹⁹ = 8.90 × 10⁻¹³ J. ½mv² = E ⇒ v = √(2E/m) = √(2 × 8.90 × 10⁻¹³ / 6.64 × 10⁻²⁷) = √(2.68 × 10¹⁴) = 1.64 × 10⁷ m s⁻¹. (The book prints 1.68 × 10⁷ m s⁻¹.)"),
 N(19, 6, 151, "19.1", "Find the energy released during the nuclear reaction: ⁷₃Li + ¹₁H → 2 ⁴₂He. Mass of ⁴₂He = 4.00388 u, ¹₁H = 1.00814 u and ⁷₃Li = 7.01823 u.",
   "Mass before = 7.01823 + 1.00814 = 8.02637 u; mass after = 2 × 4.00388 = 8.00776 u. Δm = 0.01861 u. Energy released E = Δm × 931 MeV = 0.01861 × 931 = 17.3 MeV. (The book prints 19.2 MeV, which does not follow from the given masses.)"),

 # ---- Chapter 20: Medical Physics (exercise p. 162-164)
 M(20, 1, 162, "20.5", "What kind of radiation is detected in a PET scan after positron annihilation?",
   ["Beta particles", "Gamma rays", "X-rays", "Alpha particles"], 1,
   "e⁺ + e⁻ → two 511 keV γ-ray photons moving in opposite directions."),
 M(20, 2, 162, "20.5", "What is the role of coincidence detection in PET scanning?",
   ["To control the temperature of the scanner", "To detect gamma rays arriving simultaneously", "To block unwanted radiation",
    "To generate X-rays"], 1,
   "Only two γ-photons arriving at opposite detectors at the same time are counted, fixing the line on which annihilation occurred."),
 X("MCQ", 20, 3, "20.1", "Ultrasound transducers emit and detect sound waves using the:"),
 X("MCQ", 20, 4, "20.2", "Which body part is commonly examined using ultrasound?"),
 X("MCQ", 20, 5, "20.3", "In X-ray imaging, contrast mainly depends on:"),
 M(20, 6, 162, "20.4", "What advantage does a CT scan have over a standard X-ray image?",
   ["Less radiation exposure", "Simpler equipment", "Produces 3D images from 2D slices", "Uses sound waves instead of X-rays"], 2,
   "CT combines many cross-sectional X-ray slices by computer into a 3-D image, removing overlap of organs."),
 X("MCQ", 20, 7, "20.1", "Ultrasound used in imaging is a:"),
 X("MCQ", 20, 8, "20.3", "Characteristic X-rays are produced due to:"),
 M(20, 9, 162, "20.4", "What does CT stand for in medical imaging?",
   ["Combined Tomography", "Computed Telemetry", "Computed Tomography", "Centralized Therapy"], 2,
   "CT = Computed Tomography (computer-built images of body slices)."),

 S(20, 1, 162, "20.5", "Which type of radiation is produced during a PET scan?",
   "Gamma radiation: a positron from the tracer (e.g. F-18) annihilates with an electron producing two 0.511 MeV γ-ray photons travelling in opposite directions."),
 X("Short", 20, 2, "20.1", "Which physical effect enables ultrasound transducers to produce sound waves?"),
 X("Short", 20, 3, "20.2", "Mention one area of the body commonly examined using ultrasound."),
 X("Short", 20, 4, "20.3", "What causes contrast in X-ray images of different body tissues?"),
 S(20, 5, 163, "20.4", "State one major difference between a CT scan and a standard X-ray image.",
   "A standard X-ray gives a single 2-D shadow image in which organs overlap; a CT scan takes X-ray images from many angles and a computer builds cross-sectional slices (and a 3-D image), so overlapping structures are separated."),
 S(20, 6, 163, "20.2", "What occurs when ultrasound hits the boundary between two tissues?",
   "Part of the ultrasound is reflected as an echo and the rest is transmitted; the fraction reflected depends on the difference in acoustic impedance (Z = ρc) of the two tissues. The echo time gives the depth of the boundary."),
 S(20, 7, 163, "20.4", "What does the abbreviation \"CT\" stand for, and how does it improve imaging?",
   "CT stands for Computed Tomography. A rotating X-ray tube and detectors record many projections, and a computer reconstructs thin cross-sectional slices; this removes overlap of organs, shows small density differences of soft tissues and allows 3-D images."),
 S(20, 8, 163, "20.3", "What do you know about the terms Kα, Kβ, Kγ X-rays?",
   "They are characteristic X-ray lines of the K-series: after an electron is knocked out of the K-shell, the vacancy is filled by an electron from the L-shell (Kα), M-shell (Kβ) or N-shell (Kγ), emitting an X-ray photon of energy equal to the energy difference; E(Kγ) > E(Kβ) > E(Kα)."),

 C(20, 1, 163, "20.5", "What does a time difference in detecting gamma rays at two detectors indicate in a PET scan?",
   "The two 511 keV photons travel in opposite directions at speed c; if one reaches its detector Δt earlier, the annihilation point is nearer to that detector by cΔt/2 from the midpoint of the line joining the detectors. So the time difference locates the source along that line (time-of-flight PET)."),
 X("CRQ", 20, 2, "20.2", "Why is ultrasound not effective for imaging air-filled organs like the lungs?"),
 X("CRQ", 20, 3, "20.3", "What happens when X-ray contrast between two tissues is too low? Suggest a solution."),
 C(20, 4, 163, "20.4", "How does CT scanning reduce the overlapping of organs seen in plain X-rays?",
   "A plain X-ray adds up the absorption of all tissues along each ray, so organs overlap in one shadow. CT records X-ray attenuation through a thin slice from hundreds of angles while the tube rotates; a computer reconstructs the attenuation at each point of the slice, so every organ appears in its true position in separate slices without overlap."),
 C(20, 5, 163, "20.5", "What could be a possible medical cause of uneven tracer concentration seen in a PET brain scan?",
   "The tracer (FDG, a glucose analogue) collects where metabolism is high. A spot of very high uptake may be a tumour or the focus of epileptic activity; areas of low uptake may show damage from a stroke, injury or dementia such as Alzheimer's disease."),
 C(20, 6, 163, "20.5", "What is the purpose of lead collimators in PET gamma-ray detectors?",
   "Lead strongly absorbs γ-rays. Collimators (septa) let only γ-rays travelling along the required directions reach each detector and block scattered and stray photons, reducing random and false coincidences and so improving the sharpness and contrast of the image."),

 X("Comprehensive", 20, 1, "20.1", "What is the piezoelectric effect? How does it allow a transducer to both emit and detect ultrasound?"),
 X("Comprehensive", 20, 2, "20.2", "Describe how an ultrasound image is created using echoes and reflected sound waves."),
 X("Comprehensive", 20, 3, "20.3", "Explain how the absorption (attenuation) of X-rays by different tissues creates contrast in the image. Give an example."),
 D(20, 4, 163, "20.4", "Compare CT and conventional X-ray imaging with respect to image clarity and diagnostic value.",
   "Conventional X-ray: X-rays pass once through the body onto film or a digital detector giving one 2-D shadow image; all structures along a ray overlap; good for bones (high contrast) and chest, but soft tissues of similar density are hard to tell apart; quick, cheap, low dose. CT: a rotating X-ray tube and detector ring take many projections; a computer reconstructs thin cross-sectional slices and 3-D images; no overlap, much better contrast resolution (small density differences of soft tissue, e.g. brain, liver, tumours, bleeding), exact position and size of a lesion can be measured; can be enhanced with contrast media. Drawbacks of CT: higher radiation dose, costly equipment, longer procedure. So CT has higher clarity and diagnostic value for complex internal injuries and soft-tissue disease, while plain X-ray is preferred for simple fractures and routine chest checks."),
 D(20, 5, 163, "20.4", "Define tomography and explain how CT scanning creates 3D images using 2D slices.",
   "Tomography is imaging of the body section by section (slices) using a penetrating wave. In CT, the patient lies on a couch inside a gantry; a thin fan-shaped X-ray beam from a tube rotating around the patient passes through one slice and the transmitted intensity is measured by a ring of detectors at many angles. The attenuation along each ray is recorded; a computer divides the slice into small elements (voxels/pixels) and, by back-projection, calculates the attenuation coefficient of each element, displaying it as a grey level - a 2-D cross-sectional image. The couch is then moved (or moves continuously in spiral CT) and many consecutive slices are taken. The computer stacks these 2-D slices to build a 3-D image that can be rotated and viewed from any direction."),
 X("Comprehensive", 20, 6, "20.3", "Explain the production of continuous and characteristic X-rays."),

 X("Numerical", 20, 1, "20.3", "An electron jumps from E₁ = −3.5 × 10⁻¹⁹ J to E₂ = −12.0 × 10⁻¹⁹ J. Find the wavelength of the emitted radiation."),
 X("Numerical", 20, 2, "20.3", "Electrons in an X-ray tube are accelerated through 3000 V. Find the minimum wavelength of the X-rays produced."),
 N(20, 3, 164, "20.3", "The wavelength of Kα X-ray from copper is 1.377 × 10⁻¹⁰ m. What is the energy difference between the two levels from which this transition results?",
   "ΔE = hc/λ = (6.63 × 10⁻³⁴ × 3 × 10⁸)/(1.377 × 10⁻¹⁰) = 1.44 × 10⁻¹⁵ J = 1.44 × 10⁻¹⁵/1.6 × 10⁻¹⁹ eV = 9.03 × 10³ eV = 9.03 keV."),
 N(20, 4, 164, "20.3", "A tungsten target is struck by electrons that have been accelerated from rest through 40 kV potential difference. Find the shortest wavelength of the bremsstrahlung radiation emitted.",
   "eV = hc/λ_min ⇒ λ_min = hc/eV = (6.63 × 10⁻³⁴ × 3 × 10⁸)/(1.6 × 10⁻¹⁹ × 40 × 10³) = 3.1 × 10⁻¹¹ m = 0.31 × 10⁻¹⁰ m."),

 # ---- Chapter 21: Space and Environment (exercise p. 179-182)
 X("MCQ", 21, 1, "21.1", "Luminosity of a star is:"),
 X("MCQ", 21, 2, "21.3", "Standard candles are important because:"),
 X("MCQ", 21, 3, "21.4", "According to Wien's law, when a star's surface temperature increases, its peak wavelength:"),
 M(21, 4, 180, "21.4", "Which equation correctly represents the Stefan-Boltzmann law?",
   ["L = 4πr²σT⁴", "L = σrT²", "L = πr²T", "L = 4πr²"], 0,
   "Power per unit area σT⁴ times the surface area 4πr² of the star."),
 M(21, 5, 180, "21.5", "To estimate a star's radius, which combination of laws is most useful?",
   ["Inverse-square law and Hubble's law", "Stefan-Boltzmann's law", "Wien's law", "Thermohaline circulation and Wien's law"], 1,
   "L = 4πr²σT⁴ gives r = √(L/4πσT⁴) (T itself from Wien's law)."),
 M(21, 6, 180, "21.7", "What does a redshift in the spectral lines of a distant galaxy indicate?",
   ["The galaxy is cooling down", "The galaxy is moving towards us", "The galaxy is rotating faster",
    "The wavelength of emitted light is increasing"], 3,
   "Redshift: observed wavelengths are longer than emitted, because the galaxy is receding."),
 X("MCQ", 21, 7, "21.8", "Hubble's law states that the velocity of a galaxy is proportional to its:"),
 X("MCQ", 21, 8, "21.9", "Which is NOT one of the five components of Earth's climate system?"),
 X("MCQ", 21, 9, "21.12", "Air moving towards the equator in the northern hemisphere is deflected to the right because of:"),
 X("MCQ", 21, 10, "21.14", "The thermohaline circulation is mainly driven by differences in:"),

 X("Short", 21, 1, "21.1", "Define luminosity of a star."),
 X("Short", 21, 2, "21.2", "State the inverse-square law for radiant flux intensity and give its significance."),
 X("Short", 21, 3, "21.3", "What is a standard candle and how is it used to measure distances to galaxies?"),
 X("Short", 21, 4, "21.4", "State Stefan–Boltzmann's law and the quantities it relates."),
 X("Short", 21, 5, "21.5", "How can you estimate the radius of a star using Wien's and Stefan–Boltzmann's laws?"),
 X("Short", 21, 6, "21.8", "State Hubble's law. What is its connection with the Big Bang theory?"),
 X("Short", 21, 7, "21.9", "List the five major components of Earth's climate system."),

 X("CRQ", 21, 1, "21.2", "Why do astronomers use radiant flux intensity instead of total power to compare stars at different distances?"),
 C(21, 2, 181, "21.3", "What is the role of standard candles in determining distances to far away galaxies? Explain why their known luminosity is critical for accurate measurements.",
   "A standard candle (e.g. a Cepheid variable or a type Ia supernova) is an object whose luminosity L is known. Measuring its radiant flux F at Earth and using F = L/4πd² gives d = √(L/4πF). Since d depends on L, any error in the assumed luminosity gives a wrong distance, so L must be accurately known (calibrated)."),
 C(21, 3, 181, "21.7", "Why do the lines in the emission or absorption spectra of distant galaxies appear at longer wavelengths than expected, and what does this tell us about their motion?",
   "Because the galaxies are moving away from us (and space itself is expanding), the light is Doppler / cosmologically red-shifted: z = Δλ/λ = v/c. The longer wavelengths show the galaxies are receding, and the larger the redshift the faster they recede - evidence for an expanding universe."),
 X("CRQ", 21, 4, "21.7", "How would the spectrum of light from galaxies look if the universe were not expanding?"),
 C(21, 5, 181, "21.11", "Describe how energy transfer from the Sun influences global climate patterns. How does the imbalance of solar energy between the equator and the poles affect atmospheric circulation?",
   "Solar radiation heats the Earth's surface and drives winds, ocean currents, evaporation and rainfall. The equator receives sunlight nearly vertically (more energy per unit area) while the poles receive slanting rays, so the tropics have an energy surplus and the poles a deficit. Warm air rises at the equator and moves poleward, cold air sinks and returns, forming the Hadley, Ferrel and polar cells; these circulations (with ocean currents) carry heat from the equator to the poles and set global wind and rainfall patterns."),
 X("CRQ", 21, 6, "21.11", "Explain how increasing greenhouse gases can create an imbalance in Earth's energy budget."),

 X("Comprehensive", 21, 1, "21.2", "How does luminosity help astronomers understand stars? How is the inverse-square law used to find how bright a star appears from Earth?"),
 X("Comprehensive", 21, 2, "21.3", "Explain how astronomers use standard candles to measure distances to galaxies. What makes an object suitable as a standard candle?"),
 X("Comprehensive", 21, 3, "21.4", "How does Wien's displacement law help determine the temperature of a star? Explain with an example."),
 X("Comprehensive", 21, 4, "21.4", "State the Stefan–Boltzmann law. How can it be used to find a star's luminosity and radius?"),
 D(21, 5, 181, "21.7", "What is redshift, and how does the shifting of spectral lines support the idea that the universe is expanding? Explain using the redshift formula and describe how this leads to Hubble's law and the Big Bang Theory.",
   "Redshift is the increase in wavelength of light from a receding source; spectral lines of known elements (e.g. hydrogen 656 nm) appear shifted towards the red end. Redshift z = Δλ/λ₀ = (λ_observed − λ₀)/λ₀ ≈ v/c for v ≪ c, so the recession speed v = zc. Observations show the spectra of almost all distant galaxies are red-shifted, i.e. they are moving away from us in every direction. Hubble (1929) found that the recession speed is proportional to distance: v = H₀d (H₀ ≈ 70 km s⁻¹ Mpc⁻¹); this is Hubble's law. Galaxies far away recede faster, which is what happens if space itself is stretching uniformly - the universe is expanding. Running the expansion backwards, all matter was once together in an extremely hot, dense state; the universe began with the Big Bang about 1/H₀ ≈ 13.8 billion years ago. (Supported also by the cosmic microwave background radiation.) Example: a line at 656 nm seen at 700 nm gives z = 0.067, v ≈ 2.0 × 10⁷ m s⁻¹, d = v/H₀ ≈ 290 Mpc."),
 X("Comprehensive", 21, 6, "21.9", "Describe Earth's climate system and explain how salinity and thermohaline circulation transport heat from the equator toward the poles."),

 X("Numerical", 21, 1, "21.2", "A star radiates a total power of 3.6 × 10²⁶ W. What radiant flux does the Earth receive at 1.5 × 10¹¹ m from it?"),
 X("Numerical", 21, 2, "21.3", "A supernova used as a standard candle has luminosity 1.0 × 10³⁶ W. If the observed flux at Earth is 2.0 × 10⁻¹² W m⁻², find its distance."),
 X("Numerical", 21, 3, "21.4", "The peak wavelength of radiation from a star is 500 nm. Estimate its surface temperature."),
 X("Numerical", 21, 4, "21.4", "Calculate the luminosity of a star of radius 7.0 × 10⁸ m and surface temperature 6000 K."),
 X("Numerical", 21, 5, "21.5", "A star emits a total power of 3.9 × 10²⁶ W and has a surface temperature of 5800 K. Estimate its radius."),
 N(21, 6, 182, "21.7", "A spectral line that normally appears at 656 nm is observed from a distant galaxy at 700 nm. Calculate the redshift of the galaxy.",
   "z = (λ − λ₀)/λ₀ = (700 − 656)/656 = 44/656 = 0.067 (no unit; the book prints 0.067 m). The galaxy recedes at v ≈ zc = 2.0 × 10⁷ m s⁻¹."),
 N(21, 7, 182, "21.7", "Light from a galaxy is redshifted, showing a shift value of 0.1. Determine the speed at which the galaxy is receding from the Earth.",
   "z = v/c ⇒ v = zc = 0.1 × 3 × 10⁸ m s⁻¹ = 3 × 10⁷ m s⁻¹ = 30,000 km s⁻¹."),
 X("Numerical", 21, 8, "21.8", "A galaxy recedes from the Earth at 2.1 × 10⁷ m s⁻¹. Using H₀ = 70 km s⁻¹ Mpc⁻¹, find its distance."),
]

globals().update(split(ITEMS))
