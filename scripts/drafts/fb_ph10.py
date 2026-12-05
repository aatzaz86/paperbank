"""Federal Board Physics 10 (SSC-II, NCP 2022-23), FBISE Assessment Framework 2025 content areas (model paper ToS columns):
1 Heat Capacity and Heat Transfer, 2 Thermal Expansion and Change of State, 3 Waves, 4 Sound, 5 Optics, 6 Electrostatics,
7 Current Electricity, 8 Electric Circuits, 9 Electronics, 10 Electromagnetism, 11 Electromagnetic Waves, 12 Nuclear Physics.
SLO keys are topic keys of this bank (C heat, D waves, E electricity and magnetism, F modern physics, as in the AF domains).
MCQ: (slo, diff, q, [correct, w, w, w], why); SRQ (3 marks) / ERQ (5 marks): (slo, diff, q, ans)."""

U = {}

U[1] = dict(MCQ=[
("C-01", "easy", "The SI unit of specific heat capacity is:", ["J kg⁻¹ K⁻¹", "J K⁻¹", "J kg⁻¹", "W m⁻¹ K⁻¹"], "c = Q ÷ (mΔT)."),
("C-01", "medium", "A girl warms her hands by holding them near a fire. The heat reaches her hands mainly by:", ["Convection and radiation", "Conduction only", "Radiation only", "Conduction and convection"], "Hot air rises; infrared radiation."),
("C-01", "medium", "Water is used in car radiators because it has:", ["A high specific heat capacity", "A low boiling point", "A low density", "High conductivity of electricity"], "Absorbs much heat."),
("C-02", "easy", "Heat transfer in a vacuum takes place by:", ["Radiation", "Conduction", "Convection", "All of these"], "No medium needed."),
("C-02", "medium", "Land and sea breezes are caused by:", ["Convection currents", "Conduction in soil", "Radiation from the Moon", "Evaporation only"], "Unequal heating."),
("C-01", "hard", "The heat needed to raise the temperature of 2 kg of water by 10 K (c = 4200 J kg⁻¹ K⁻¹) is:", ["84 000 J", "8400 J", "42 000 J", "840 J"], "2 × 4200 × 10."),
("C-02", "medium", "Which surface is the best emitter of thermal radiation?", ["Dull black", "Shiny white", "Polished silver", "Shiny black"], "Dull black absorbs and emits best."),
("C-01", "medium", "Heat capacity of a body is:", ["Heat needed to raise its temperature by 1 K", "Heat needed to melt it", "Heat per unit mass to raise 1 K", "Its total internal energy"], "Definition."),
], SRQ=[
("C-01", "easy", "What is meant by specific heat capacity of a substance? Write its formula and SI unit.", "Heat needed to raise the temperature of 1 kg of a substance by 1 K. c = Q ÷ (mΔT). Unit: J kg⁻¹ K⁻¹."),
("C-02", "medium", "How do land and sea breezes form? What role does the temperature difference between land and sea play?", "By day land heats faster (lower specific heat), air above it rises and cool air from the sea moves in: sea breeze. At night land cools faster, air over the sea is warmer and rises, air moves from land to sea: land breeze. The temperature difference drives the convection current."),
("C-01", "medium", "Calculate the heat required to raise the temperature of 500 g of water from 20 °C to 80 °C. (c = 4200 J kg⁻¹ K⁻¹)", "Q = mcΔT = 0.5 × 4200 × 60 = 126 000 J."),
("C-01", "medium", "Give three everyday effects of the large specific heat of water.", "Coastal areas have mild climate; water is used as coolant in car radiators; hot-water bottles stay warm for a long time (oceans heat and cool slowly)."),
("C-02", "medium", "Why are cooking pots made of metal but their handles of plastic or wood?", "Metals are good conductors and pass heat to food quickly; plastic/wood are poor conductors (insulators), so handles stay cool and safe to hold."),
("C-02", "easy", "Explain why a vacuum flask keeps liquids hot.", "Vacuum between double walls stops conduction and convection; silvered walls reduce radiation; stopper reduces convection and evaporation."),
("C-01", "medium", "A 2 kg metal block absorbs 18 000 J and its temperature rises by 20 K. Find its specific heat capacity.", "c = Q ÷ (mΔT) = 18 000 ÷ (2 × 20) = 450 J kg⁻¹ K⁻¹."),
], ERQ=[
("C-02", "medium", "What is conduction? Explain it on the basis of the kinetic theory of solids. State the factors affecting the rate of conduction.", "Conduction: heat transfer through a solid without the material moving. Particles at the hot end vibrate faster and pass energy to neighbours by collisions; in metals free electrons carry energy quickly. Rate Q/t = kAΔT/L depends on area, temperature difference, thickness and nature (k) of the material."),
("C-02", "medium", "Explain convection and radiation with two examples each. Why is the freezer placed at the top of a refrigerator?", "Convection: heat carried by moving fluid (sea breeze, boiling water). Radiation: by electromagnetic waves without a medium (Sun's heat, heat from fire). Freezer at top cools air which sinks; warm air rises to the freezer, setting up convection currents that cool the whole fridge."),
("C-01", "hard", "300 g of water at 80 °C is mixed with 200 g of water at 20 °C. Find the final temperature. Also state the principle used.", "Heat lost = heat gained: 0.3 × c × (80 - T) = 0.2 × c × (T - 20) → 24 - 0.3T = 0.2T - 4 → T = 56 °C. Principle of calorimetry (conservation of energy)."),
])

U[2] = dict(MCQ=[
("C-03", "medium", "The relation between the coefficient of linear expansion α and volume expansion β is:", ["β = 3α", "α = 3β", "β = α", "β = 2α"], "Volume expands in three dimensions."),
("C-03", "easy", "Gaps are left between railway tracks because of:", ["Thermal expansion", "Corrosion", "Friction", "Gravity"], "Rails expand in summer."),
("C-04", "easy", "During melting, the temperature of ice:", ["Remains constant", "Increases", "Decreases", "First rises then falls"], "Latent heat breaks bonds."),
("C-04", "medium", "Evaporation causes:", ["Cooling", "Heating", "No change in temperature", "Boiling"], "Fast molecules escape."),
("C-04", "medium", "The SI unit of specific latent heat is:", ["J kg⁻¹", "J kg⁻¹ K⁻¹", "J", "J K⁻¹"], "L = Q ÷ m."),
("C-03", "medium", "In which state do particles have the weakest intermolecular forces?", ["Gas", "Solid", "Liquid", "All equal"], "Kinetic theory."),
("C-03", "medium", "A bimetallic strip bends on heating because the two metals have different:", ["Coefficients of linear expansion", "Densities", "Colours", "Melting points"], "Unequal expansion."),
], SRQ=[
("C-04", "easy", "Differentiate between evaporation and boiling of liquids.", "Evaporation: at any temperature, only from the surface, slow, causes cooling. Boiling: at a fixed temperature (boiling point), throughout the liquid with bubbles, fast, temperature stays constant."),
("C-03", "medium", "Give three applications of thermal expansion in daily life.", "Gaps in railway tracks and bridges; bimetallic strip in thermostats and fire alarms; loosening a tight metal lid by warming it (also riveting, liquid thermometers)."),
("C-04", "medium", "State three factors that affect the rate of evaporation.", "Temperature, surface area, wind (air movement) and humidity of air (also nature of liquid)."),
("C-04", "medium", "How much heat is needed to melt 2 kg of ice at 0 °C? (Lf = 3.36 × 10⁵ J kg⁻¹)", "Q = mLf = 2 × 3.36 × 10⁵ = 6.72 × 10⁵ J."),
("C-03", "medium", "A steel rod 2 m long is heated through 50 K. Find the increase in its length. (α = 1.2 × 10⁻⁵ K⁻¹)", "ΔL = αL₀ΔT = 1.2 × 10⁻⁵ × 2 × 50 = 1.2 × 10⁻³ m = 1.2 mm."),
("C-03", "medium", "Using the kinetic theory, compare the arrangement and motion of particles in solids, liquids and gases.", "Solids: closely packed, fixed positions, vibrate. Liquids: close but can slide past each other. Gases: far apart, move randomly at high speed, weak forces."),
], ERQ=[
("C-03", "hard", "A solid cube of side 5 cm at 15 °C is heated to 100 °C. Calculate (a) its initial volume (b) increase in volume (c) final volume. (β = 9 × 10⁻⁶ K⁻¹)", "(a) V₀ = 5³ = 125 cm³. (b) ΔV = βV₀ΔT = 9 × 10⁻⁶ × 125 × 85 = 0.0956 cm³. (c) V = 125.0956 cm³ ≈ 125.1 cm³."),
("C-04", "medium", "Define specific latent heat of fusion and vaporisation. Explain, with the heating curve of water from -10 °C ice to steam, what happens at each stage.", "Lf: heat to melt 1 kg at constant temperature; Lv: heat to vaporise 1 kg. Curve: ice warms to 0 °C (slope), melts at 0 °C (flat, latent heat of fusion), water warms to 100 °C (slope), boils at 100 °C (flat, latent heat of vaporisation), steam heats."),
("C-03", "medium", "Explain linear, area and volume expansion of solids. Write their formulas and relation between their coefficients. Give one disadvantage of thermal expansion.", "ΔL = αL₀ΔT; ΔA = 2αA₀ΔT; ΔV = βV₀ΔT with β = 3α. Disadvantage: bridges/rails may buckle, glass may crack with sudden heating."),
])

U[3] = dict(MCQ=[
("D-01", "medium", "Which characteristic of a wave is independent of the others?", ["Amplitude", "Speed", "Frequency", "Wavelength"], "v = fλ links the others."),
("D-01", "easy", "Sound waves in air are:", ["Longitudinal", "Transverse", "Electromagnetic", "Stationary only"], "Compressions and rarefactions."),
("D-01", "medium", "A wave has frequency 50 Hz and wavelength 2 m. Its speed is:", ["100 m s⁻¹", "25 m s⁻¹", "52 m s⁻¹", "0.04 m s⁻¹"], "v = fλ."),
("D-01", "easy", "Waves transfer:", ["Energy without transferring matter", "Matter only", "Both matter and energy", "Neither"], "Particles oscillate in place."),
("D-01", "medium", "If the frequency of a wave is doubled at constant speed, its wavelength:", ["Is halved", "Is doubled", "Stays the same", "Becomes four times"], "λ = v ÷ f."),
("D-01", "medium", "Bending of waves around an obstacle is called:", ["Diffraction", "Reflection", "Refraction", "Dispersion"], "Spreading at edges."),
], SRQ=[
("D-01", "easy", "How do longitudinal waves differ from transverse waves? Give real-life examples of each.", "Longitudinal: particles vibrate parallel to wave direction, compressions and rarefactions (sound, slinky push). Transverse: particles vibrate perpendicular, crests and troughs (light, water ripples, waves on a string)."),
("D-01", "medium", "How does the wavelength of a wave change if its frequency is doubled while its speed remains constant?", "v = fλ, so λ = v ÷ f; doubling f halves λ."),
("D-01", "medium", "A wave on a rope has a speed of 12 m s⁻¹ and wavelength 0.6 m. Find its frequency and time period.", "f = v ÷ λ = 12 ÷ 0.6 = 20 Hz; T = 1 ÷ f = 0.05 s."),
("D-01", "easy", "Define amplitude, wavelength and frequency of a wave.", "Amplitude: maximum displacement from mean position. Wavelength: distance between two consecutive crests (or compressions). Frequency: number of waves passing a point per second (Hz)."),
("D-01", "medium", "What is diffraction? When is it most noticeable?", "Spreading of waves when they pass through a gap or around an obstacle; most noticeable when the gap size is about equal to the wavelength."),
], ERQ=[
("D-01", "medium", "Describe the properties of waves: reflection, refraction and diffraction, using water waves in a ripple tank. Draw labelled sketches.", "Reflection: waves bounce off a barrier at equal angle. Refraction: entering shallow water waves slow down, wavelength decreases and direction changes. Diffraction: waves spread through a narrow gap; frequency stays the same throughout."),
("D-01", "medium", "Derive v = fλ. A radio station broadcasts at 100 MHz. Calculate the wavelength of its waves. (c = 3 × 10⁸ m s⁻¹)", "In one period T the wave travels λ, so v = λ ÷ T = fλ. λ = c ÷ f = 3 × 10⁸ ÷ 10⁸ = 3 m."),
])

U[4] = dict(MCQ=[
("D-02", "easy", "Sound cannot travel through:", ["Vacuum", "Water", "Steel", "Air"], "Needs a medium."),
("D-02", "medium", "The minimum distance to hear a clear echo in air (v = 340 m s⁻¹) is about:", ["17 m", "34 m", "340 m", "10 m"], "Persistence of hearing 0.1 s."),
("D-02", "easy", "The pitch of a sound depends on its:", ["Frequency", "Amplitude", "Speed", "Quality"], "Higher frequency, higher pitch."),
("D-02", "medium", "Ultrasound has frequency:", ["Above 20 000 Hz", "Below 20 Hz", "Between 20 and 20 000 Hz", "Exactly 1000 Hz"], "Beyond hearing."),
("D-02", "medium", "Loudness of sound depends on:", ["Amplitude", "Frequency only", "Wavelength only", "Speed"], "Energy of vibration."),
("D-02", "medium", "Sound travels fastest in:", ["Solids", "Liquids", "Gases", "Vacuum"], "Closely packed particles."),
], SRQ=[
("D-02", "medium", "What is an echo? Calculate the minimum distance between source and obstacle to hear an echo in air. (v = 340 m s⁻¹)", "Echo: reflected sound heard after the original. Echo must arrive 0.1 s later: 2d = vt → d = 340 × 0.1 ÷ 2 = 17 m."),
("D-02", "medium", "A ship sends ultrasound to the sea bed and receives the echo after 2 s. If the speed of sound in water is 1500 m s⁻¹, find the depth.", "d = vt ÷ 2 = 1500 × 2 ÷ 2 = 1500 m."),
("D-02", "easy", "Give three uses of ultrasound.", "Medical imaging of the unborn baby (sonography); SONAR to find sea depth and fish; cleaning delicate parts and detecting cracks in metals."),
("D-02", "medium", "Differentiate between loudness and pitch of sound.", "Loudness depends on amplitude (energy), measured in decibels; pitch depends on frequency, high frequency gives shrill sound."),
("D-02", "medium", "What is noise pollution? Give two ways to reduce it.", "Unwanted loud sound harmful to health; reduce by silencers on vehicles, sound-absorbing materials, planting trees, limiting horns."),
], ERQ=[
("D-02", "medium", "What is sound? Explain how sound is produced and how it travels through air as a longitudinal wave. Why can sound not travel through a vacuum?", "Sound is a mechanical wave produced by a vibrating body; it pushes air layers forming compressions and pulls forming rarefactions that pass energy along; in a vacuum there are no particles to vibrate."),
("D-02", "medium", "Explain the characteristics of sound: loudness, pitch and quality. A sound wave has frequency 680 Hz in air (v = 340 m s⁻¹). Find its wavelength.", "Loudness ∝ amplitude; pitch ∝ frequency; quality (timbre) depends on overtones and waveform. λ = v ÷ f = 340 ÷ 680 = 0.5 m."),
])

U[5] = dict(MCQ=[
("D-03", "medium", "When light passes from air into glass, which property remains constant?", ["Frequency", "Speed", "Wavelength", "Direction"], "Frequency is set by the source."),
("D-03", "medium", "The speed of light in a medium of refractive index 1.5 is:", ["2 × 10⁸ m s⁻¹", "3 × 10⁸ m s⁻¹", "4.5 × 10⁸ m s⁻¹", "1.5 × 10⁸ m s⁻¹"], "v = c ÷ n."),
("D-03", "medium", "Total internal reflection occurs when light travels from:", ["Denser to rarer medium at an angle greater than the critical angle", "Rarer to denser medium", "Denser to rarer at a small angle", "Air to glass"], "Conditions."),
("D-03", "easy", "A convex lens is also called a:", ["Converging lens", "Diverging lens", "Plane lens", "Prism"], "Brings rays together."),
("D-03", "medium", "The sky appears blue because blue light is:", ["Scattered most by air molecules", "Absorbed by air", "Reflected by clouds", "Refracted by the Sun"], "Short wavelength scatters more."),
("D-03", "medium", "Power of a lens of focal length 50 cm is:", ["+2 D", "+0.5 D", "+50 D", "-2 D"], "P = 1 ÷ f (m)."),
("D-03", "medium", "Optical fibres work on the principle of:", ["Total internal reflection", "Diffraction", "Dispersion", "Scattering"], "Light trapped inside."),
], SRQ=[
("D-03", "medium", "Calculate the speed of light in a medium of refractive index 1.5. (c = 3 × 10⁸ m s⁻¹)", "v = c ÷ n = 3 × 10⁸ ÷ 1.5 = 2 × 10⁸ m s⁻¹."),
("D-03", "medium", "A convex lens of focal length 10 cm forms an image of a 5 cm tall object placed 30 cm from it. Calculate the image distance and image height.", "1/f = 1/p + 1/q → 1/q = 1/10 - 1/30 = 2/30 → q = 15 cm. m = q/p = 0.5, image height = 2.5 cm (real, inverted)."),
("D-03", "medium", "When will a converging lens act as a magnifying glass? Show it by a ray diagram.", "When the object is placed between the lens and its focal point (p < f); the image is virtual, erect and magnified on the same side as the object. Diagram: ray parallel to axis refracts through F; ray through optical centre goes straight; extended backwards they meet behind the object."),
("D-03", "easy", "Why does the sky appear blue during the day?", "Sunlight is scattered by air molecules; shorter (blue) wavelengths scatter much more than red, so scattered blue light reaches our eyes from all directions."),
("D-03", "medium", "Find the critical angle for glass of refractive index 1.5.", "sin C = 1 ÷ n = 0.667 → C ≈ 41.8°."),
("D-03", "medium", "Differentiate between myopia and hypermetropia and how they are corrected.", "Myopia (short sight): image forms in front of retina, corrected by concave lens. Hypermetropia (long sight): image forms behind retina, corrected by convex lens."),
("D-03", "easy", "State the laws of refraction of light.", "Incident ray, refracted ray and normal lie in the same plane; sin i ÷ sin r is constant for two media (Snell's law, = refractive index)."),
], ERQ=[
("D-03", "medium", "Explain total internal reflection. What are its necessary conditions? Derive the formula for refractive index of a medium in terms of critical angle.", "When light goes from denser to rarer medium at angle greater than the critical angle, it is wholly reflected. Conditions: denser to rarer; i > C. At i = C, r = 90°: n = sin 90° ÷ sin C → n = 1 ÷ sin C."),
("D-03", "medium", "Describe the construction and working of optical fibres. Give two uses in medicine and communication.", "Thin glass core of higher refractive index surrounded by cladding of lower index; light entering at one end undergoes repeated total internal reflection and comes out at the other end. Uses: endoscope to see inside the body; fast internet and telephone signals."),
("D-03", "hard", "An object 4 cm high is placed 15 cm from a concave mirror of focal length 10 cm. Find the position, size and nature of the image.", "1/q = 1/f - 1/p = 1/10 - 1/15 = 1/30 → q = 30 cm (in front, real). m = q/p = 2; image height = 8 cm, real, inverted, magnified."),
])

U[6] = dict(MCQ=[
("E-01", "easy", "A plastic rod rubbed with a cloth becomes positively charged because it has:", ["Lost electrons", "Gained electrons", "Gained protons", "Lost protons"], "Only electrons move."),
("E-01", "easy", "The SI unit of charge is:", ["Coulomb", "Ampere", "Volt", "Ohm"], "C."),
("E-01", "medium", "Electric field strength is defined as force per unit:", ["Positive charge", "Mass", "Area", "Current"], "E = F ÷ q."),
("E-01", "medium", "Like charges:", ["Repel each other", "Attract each other", "Do not interact", "Neutralise"], "Basic law."),
("E-01", "medium", "Charging a neutral body by bringing a charged body near it without touching is called:", ["Induction", "Conduction", "Friction", "Earthing"], "Charge separation."),
("E-01", "medium", "A gold leaf electroscope is used to:", ["Detect charge", "Measure current", "Measure voltage", "Store charge"], "Leaves diverge."),
], SRQ=[
("E-01", "medium", "Define electric field. How is it expressed mathematically? Is it a vector quantity?", "Region around a charge where another charge feels a force. E = F ÷ q₀ (N C⁻¹). Yes, it has magnitude and direction (direction of force on a positive charge)."),
("E-01", "medium", "What are the common methods used to discharge an insulator? Briefly explain one.", "Passing it through a flame, exposing it to moist air/steam, or using an ionising source. Flame: ions in the hot gases are attracted to the charge and neutralise it."),
("E-01", "easy", "Give three uses of electrostatics.", "Photocopiers and laser printers; electrostatic spray painting; electrostatic precipitators that remove smoke particles (also dust collectors)."),
("E-01", "medium", "Explain charging by induction with steps.", "Bring a charged rod near a neutral conductor: opposite charge gathers near the rod. Earth the far side; like charges flow away. Remove earth, then rod: conductor keeps opposite charge."),
("E-01", "medium", "Why do aircraft tyres conduct and why are petrol tankers earthed?", "Friction with air or fuel builds up static charge that could cause a spark and fire; conducting tyres and earthing chains let the charge flow safely to the ground."),
], ERQ=[
("E-01", "medium", "Describe the construction and working of a gold leaf electroscope. How can it detect the type of charge on a body?", "Metal rod with cap and two gold leaves in a glass case. Charge on the cap spreads to leaves; leaves repel and diverge. Charge it positively; bring the body near: if divergence increases, body is positive; if it decreases, body is negative (or neutral)."),
("E-01", "medium", "What is an electric field? Draw field lines for (a) an isolated positive charge (b) two equal unlike charges. State two properties of field lines.", "Region where a charge experiences force. (a) radially outward lines. (b) lines from + to - curving between them. Properties: start on + and end on -; never cross; closer lines mean stronger field."),
])

U[7] = dict(MCQ=[
("E-02", "medium", "A bulb filament carries 1 A. The number of electrons passing a cross-section in 16 s is:", ["10²⁰", "10¹⁹", "10⁻²⁰", "10⁻¹⁹"], "Q = It = 16 C; n = 16 ÷ 1.6 × 10⁻¹⁹."),
("E-02", "easy", "Ohm's law holds when the temperature of the conductor is:", ["Constant", "Increasing", "Decreasing", "Very high"], "Condition."),
("E-02", "easy", "The SI unit of resistance is:", ["Ohm", "Volt", "Ampere", "Watt"], "Ω."),
("E-02", "medium", "The resistance of a wire increases when its:", ["Length increases", "Area increases", "Temperature falls", "Length decreases"], "R = ρL ÷ A."),
("E-02", "medium", "The SI unit of electrical energy used on electricity bills is:", ["Kilowatt-hour", "Watt", "Volt", "Ampere"], "Commercial unit."),
("E-02", "medium", "The power of a device that draws 2 A at 220 V is:", ["440 W", "110 W", "222 W", "880 W"], "P = VI."),
], SRQ=[
("E-02", "medium", "What is the cost of running four 100 W bulbs for 6 hours daily for a 30-day month at Rs. 12 per kWh?", "Energy = 4 × 0.1 kW × 6 h × 30 = 72 kWh; cost = 72 × 12 = Rs. 864."),
("E-02", "medium", "How are electrical energy and electrical power related? How can you calculate each in a simple circuit?", "Power is the rate of energy transfer: P = E ÷ t. P = VI = I²R = V²/R; E = Pt = VIt."),
("E-02", "easy", "State Ohm's law. What are its limitations?", "Current through a conductor is directly proportional to the voltage across it at constant temperature (V = IR). Not valid if temperature changes, for diodes, filaments, electrolytes and gases (non-ohmic)."),
("E-02", "medium", "A current of 0.5 A flows through a 12 Ω resistor for 2 minutes. Find the charge passed and the energy dissipated.", "Q = It = 0.5 × 120 = 60 C; V = IR = 6 V; E = VQ = 360 J."),
("E-02", "medium", "Distinguish between ohmic and non-ohmic conductors with I-V graphs.", "Ohmic: straight line through origin (metal wire at constant temperature). Non-ohmic: curved graph (filament lamp, diode)."),
("E-02", "medium", "Define resistivity. How does resistance depend on length and area of a wire?", "Resistance of a 1 m long wire of 1 m² cross-section; R = ρL ÷ A, so R ∝ L and R ∝ 1/A."),
], ERQ=[
("E-02", "medium", "State Ohm's law. Describe an experiment to verify it with a circuit diagram and graph.", "V ∝ I at constant temperature. Circuit: battery, rheostat, ammeter in series with resistor, voltmeter across it. Vary rheostat, record V and I; V/I constant; V-I graph is a straight line through origin."),
("E-02", "medium", "Explain electric power and energy. A house uses a 1500 W heater for 4 h and a 200 W TV for 5 h daily. Find the monthly (30 days) bill at Rs. 20 per unit.", "P = E ÷ t; E = Pt. Daily energy = 6 + 1 = 7 kWh; monthly = 210 kWh; bill = Rs. 4200."),
])

U[8] = dict(MCQ=[
("E-03", "medium", "Two identical 1.5 V cells connected in series give an emf of:", ["3.0 V", "1.5 V", "0.75 V", "2.25 V"], "Emfs add."),
("E-03", "medium", "The equivalent resistance of 6 Ω and 3 Ω in parallel is:", ["2 Ω", "9 Ω", "4.5 Ω", "18 Ω"], "6 × 3 ÷ 9."),
("E-03", "easy", "In a series circuit, the same quantity through every component is:", ["Current", "Voltage", "Resistance", "Power"], "Single path."),
("E-03", "medium", "Household appliances are connected in parallel because:", ["Each gets full mains voltage and works independently", "It uses less current", "It increases resistance", "It is cheaper"], "Independent switching."),
("E-03", "medium", "A fuse is always connected in the:", ["Live wire", "Neutral wire", "Earth wire", "Any wire"], "Breaks supply."),
("E-03", "medium", "Three 4 Ω resistors in series have equivalent resistance:", ["12 Ω", "4/3 Ω", "4 Ω", "8 Ω"], "Sum."),
], SRQ=[
("E-03", "medium", "Two identical batteries, each of emf 1.5 V, are connected (a) in series (b) in parallel. Calculate the total emf in each case.", "(a) Series: 1.5 + 1.5 = 3.0 V. (b) Parallel: 1.5 V (but longer lasting/more current capacity)."),
("E-03", "medium", "Compare series and parallel combinations of resistors (any three points).", "Series: same current, voltages add, R = R₁ + R₂; one fails all stop. Parallel: same voltage, currents add, 1/R = 1/R₁ + 1/R₂; others keep working."),
("E-03", "medium", "Resistors of 2 Ω, 3 Ω and 5 Ω are in series with a 20 V supply. Find the current and the voltage across each.", "R = 10 Ω; I = 2 A; V = 4 V, 6 V, 10 V."),
("E-03", "easy", "Explain the functions of the fuse and earth wire in household wiring.", "Fuse melts when current exceeds its rating and cuts the live supply; earth wire connects metal body to ground so a fault current flows to earth instead of through a person."),
("E-03", "medium", "What is a circuit breaker? How is it better than a fuse?", "An automatic switch that opens when current is too high; it can be reset instead of replaced and acts faster."),
], ERQ=[
("E-03", "medium", "Three resistors 5 Ω, 10 Ω and 15 Ω are connected in parallel across a 30 V battery. Calculate the equivalent resistance, total current and current in each resistor.", "1/R = 1/5 + 1/10 + 1/15 = 11/30 → R = 2.73 Ω. Currents: 6 A, 3 A, 2 A; total 11 A."),
("E-03", "medium", "Derive the formula for equivalent resistance of resistors in series and in parallel.", "Series: V = V₁ + V₂ + V₃ = I(R₁ + R₂ + R₃) → R = R₁ + R₂ + R₃. Parallel: I = I₁ + I₂ + I₃ = V(1/R₁ + 1/R₂ + 1/R₃) → 1/R = Σ1/Rᵢ."),
])

U[9] = dict(MCQ=[
("E-04", "medium", "Which pair of logic gates gives HIGH output when both inputs are HIGH?", ["AND and OR", "AND and NOR", "NAND and NOR", "NAND and OR"], "1·1 = 1, 1+1 = 1."),
("E-04", "easy", "A diode allows current to flow:", ["In one direction only", "In both directions", "In no direction", "Only in AC"], "Rectifier."),
("E-04", "medium", "In forward bias, the p-side of a diode is connected to the:", ["Positive terminal", "Negative terminal", "Earth", "No terminal"], "Lower barrier."),
("E-04", "easy", "A NOT gate:", ["Inverts its input", "Adds inputs", "Has two inputs", "Always gives 1"], "Inverter."),
("E-04", "medium", "The output of a NOR gate is HIGH only when:", ["Both inputs are LOW", "Both inputs are HIGH", "One input is HIGH", "Any input is HIGH"], "NOT OR."),
("E-04", "medium", "Digital signals have:", ["Only two levels, 0 and 1", "Continuous values", "Infinite levels", "Only negative values"], "Discrete."),
], SRQ=[
("E-04", "medium", "What is meant by biasing of a diode? What are its types?", "Applying a dc voltage across a p-n junction. Forward bias: p to positive, current flows. Reverse bias: p to negative, almost no current."),
("E-04", "medium", "Draw the symbol and truth table of a NAND gate.", "Symbol: AND with a bubble at output. Truth table: 00→1, 01→1, 10→1, 11→0."),
("E-04", "easy", "Differentiate between analogue and digital quantities with examples.", "Analogue: continuous values (temperature, mercury thermometer, voltage of a microphone). Digital: discrete values 0/1 (digital watch, computer data)."),
("E-04", "medium", "What is rectification? How does a single diode act as a half-wave rectifier?", "Converting AC to DC. The diode conducts only in the positive half-cycle and blocks the negative, so output is pulsating DC."),
("E-04", "medium", "State two applications of logic gates in daily life.", "Burglar/house alarms (OR/AND), automatic street lights and safety interlocks in machines (e.g. a car buzzer if door open AND engine on)."),
], ERQ=[
("E-04", "medium", "Differentiate between digital and analogue electronics. What makes digital systems better than analogue systems?", "Analogue: continuous signals; digital: two levels. Digital is better: less affected by noise, easy to store and process by computers, accurate copying, data compression and encryption possible."),
("E-04", "medium", "Explain AND, OR and NOT gates with symbols, Boolean expressions and truth tables. Design a gate to switch on a light only when it is dark AND someone is present.", "AND: X = A·B, 1 only if both 1. OR: X = A + B, 1 if any is 1. NOT: X = Ā. Light: AND gate with inputs from darkness sensor and motion sensor."),
])

U[10] = dict(MCQ=[
("E-05", "medium", "The force on a current-carrying conductor in a magnetic field is maximum when the angle between them is:", ["90°", "45°", "0°", "180°"], "F = BIL sin θ."),
("E-05", "medium", "In a DC motor, the commutator:", ["Reverses the current in the coil every half turn", "Produces the magnetic field", "Measures current", "Stops the coil"], "Keeps rotation one way."),
("E-05", "easy", "A transformer works on:", ["AC only", "DC only", "Both AC and DC", "Batteries"], "Needs changing flux."),
("E-05", "medium", "Lenz's law is a consequence of conservation of:", ["Energy", "Charge", "Mass", "Momentum"], "Opposes the cause."),
("E-05", "medium", "A step-up transformer has 100 primary turns and 500 secondary turns. With 20 V input, the output is:", ["100 V", "4 V", "20 V", "2500 V"], "Vs = Vp × Ns ÷ Np."),
("E-05", "easy", "An AC generator converts:", ["Mechanical energy into electrical energy", "Electrical into mechanical energy", "Heat into light", "Chemical into electrical energy"], "Induction."),
("E-05", "medium", "The rule used to find the direction of force on a conductor in a motor is:", ["Fleming's left-hand rule", "Fleming's right-hand rule", "Right-hand grip rule", "Lenz's rule"], "Motor rule."),
], SRQ=[
("E-05", "medium", "With the help of an example, show that Lenz's law follows the law of conservation of energy.", "Pushing a magnet's N-pole into a coil induces N-pole at the coil's face that repels it; work must be done against this repulsion, and this work becomes electrical energy, so energy is conserved."),
("E-05", "medium", "Elaborate the differences between alternating current and direct current using current-time graphs.", "DC flows in one direction with constant value: horizontal line. AC changes direction periodically: sine curve above and below the time axis (50 Hz in Pakistan)."),
("E-05", "medium", "A transformer has 200 turns in the primary and 50 turns in the secondary. If the input is 220 V, find the output voltage. Is it step-up or step-down?", "Vs = 220 × 50 ÷ 200 = 55 V; step-down."),
("E-05", "easy", "State Faraday's law of electromagnetic induction.", "The emf induced in a coil is directly proportional to the rate of change of magnetic flux linked with it."),
("E-05", "medium", "Give three factors that increase the turning effect of a DC motor.", "Larger current, stronger magnetic field, more turns of coil (and larger area of coil)."),
("E-05", "medium", "Why is AC used for power transmission over long distances?", "AC voltage can be stepped up by transformers; high voltage means low current, so less I²R heat loss in cables; then stepped down for homes."),
], ERQ=[
("E-05", "medium", "What is a transformer? Explain the working of a simple iron-cored transformer. Give the transformer equation.", "Device that changes AC voltage. Primary and secondary coils on a soft iron core; AC in the primary produces changing flux in the core which induces emf in the secondary by mutual induction. Vs/Vp = Ns/Np (ideal: VpIp = VsIs)."),
("E-05", "medium", "Describe the construction and working of a DC motor. What is the role of the commutator?", "Coil between magnet poles, split-ring commutator and carbon brushes. Current in the coil gives opposite forces on its sides (Fleming's left-hand rule), forming a couple that rotates it; the commutator reverses the current every half turn so rotation continues in one direction."),
("E-05", "medium", "Explain the working of an AC generator with a labelled diagram. How does the induced emf vary during one rotation?", "Coil rotated in a magnetic field cuts flux; emf induced (Faraday); slip rings and brushes give AC output. Emf is zero when coil plane is perpendicular to field, maximum when parallel; one rotation gives one sine cycle."),
])

U[11] = dict(MCQ=[
("E-06", "easy", "All electromagnetic waves travel in vacuum with the speed of:", ["3 × 10⁸ m s⁻¹", "340 m s⁻¹", "3 × 10⁶ m s⁻¹", "1500 m s⁻¹"], "Speed of light."),
("E-06", "medium", "Which electromagnetic wave has the highest frequency?", ["Gamma rays", "Radio waves", "Infrared", "Visible light"], "Order of spectrum."),
("E-06", "easy", "Infrared radiation is used in:", ["TV remote controls", "Bone imaging", "Sterilising instruments", "Radio broadcast"], "Application."),
("E-06", "medium", "X-rays are used in hospitals for:", ["Imaging bones", "Cooking", "Mobile phones", "Night vision"], "Penetrate soft tissue."),
("E-06", "medium", "Electromagnetic waves are:", ["Transverse waves", "Longitudinal waves", "Mechanical waves", "Sound waves"], "Oscillating E and B fields."),
], SRQ=[
("E-06", "easy", "What is the electromagnetic spectrum? Give its order based on frequency.", "The family of electromagnetic waves arranged by frequency/wavelength. Increasing frequency: radio waves, microwaves, infrared, visible light, ultraviolet, X-rays, gamma rays."),
("E-06", "medium", "Give one use and one danger of ultraviolet radiation and X-rays.", "UV: sterilising/vitamin D; danger: sunburn, skin cancer. X-rays: bone imaging; danger: damage to cells, cancer from overexposure."),
("E-06", "medium", "State three properties common to all electromagnetic waves.", "Travel at 3 × 10⁸ m s⁻¹ in vacuum; transverse; need no medium (also can be reflected, refracted, carry energy)."),
("E-06", "medium", "Microwaves have a wavelength of 3 cm. Find their frequency.", "f = c ÷ λ = 3 × 10⁸ ÷ 0.03 = 10¹⁰ Hz."),
], ERQ=[
("E-06", "medium", "Describe the electromagnetic spectrum. Give one use of each region in daily life.", "Radio: broadcasting; microwaves: cooking, mobile phones, satellites; infrared: remote controls, thermal imaging; visible: seeing, optical fibres; UV: sterilisation, detecting fake notes; X-rays: medical imaging; gamma: cancer treatment, sterilising instruments."),
])

U[12] = dict(MCQ=[
("F-01", "medium", "Which has the greatest ionising power?", ["Alpha particle", "Beta particle", "Gamma ray", "Neutron"], "Heavy, doubly charged."),
("F-01", "easy", "Isotopes of an element have the same number of:", ["Protons", "Neutrons", "Nucleons", "Mass number"], "Same atomic number."),
("F-01", "medium", "After two half-lives, the fraction of a radioactive sample left is:", ["1/4", "1/2", "1/8", "3/4"], "(1/2)²."),
("F-01", "medium", "When a nucleus emits an alpha particle, its mass number:", ["Decreases by 4", "Increases by 4", "Decreases by 2", "Stays the same"], "Alpha = He-4."),
("F-01", "medium", "Gamma rays can be stopped best by:", ["Thick lead", "Paper", "Thin aluminium", "Air"], "Most penetrating."),
("F-01", "medium", "In E = mc², c stands for:", ["Speed of light", "Specific heat", "Charge", "Coulomb constant"], "Mass-energy relation."),
("F-01", "easy", "The process in which a heavy nucleus splits into two lighter nuclei is:", ["Nuclear fission", "Nuclear fusion", "Ionisation", "Radiation"], "Used in reactors."),
], SRQ=[
("F-01", "easy", "What is meant by isotopes of an element? Give three isotopes of any element.", "Atoms of the same element with the same number of protons but different numbers of neutrons. Hydrogen: protium ¹H, deuterium ²H, tritium ³H."),
("F-01", "medium", "A radioactive substance has a half-life of 6 hours. Its initial amount is 300 g. Calculate the amount left after 18 hours.", "18 h = 3 half-lives; 300 → 150 → 75 → 37.5 g."),
("F-01", "medium", "Compare alpha, beta and gamma radiations in terms of nature, ionising power and penetrating power.", "Alpha: helium nucleus, highest ionising, lowest penetration (stopped by paper). Beta: fast electron, medium both (aluminium). Gamma: EM wave, lowest ionising, highest penetration (thick lead)."),
("F-01", "medium", "Give three uses of radioisotopes.", "Cancer treatment (cobalt-60), tracing leaks/medical tracers (iodine-131), carbon dating of fossils (also sterilising, smoke detectors)."),
("F-01", "medium", "Differentiate between nuclear fission and fusion.", "Fission: heavy nucleus splits into lighter ones releasing energy (nuclear reactors). Fusion: light nuclei join to form heavier one at very high temperature (Sun)."),
("F-01", "medium", "Complete the decay: ²³⁸₉₂U → ? + ⁴₂He.", "²³⁴₉₀Th (mass number decreases by 4, atomic number by 2)."),
], ERQ=[
("F-01", "medium", "What is radioactivity? Describe the properties of alpha, beta and gamma radiations and their deflection in electric and magnetic fields.", "Spontaneous emission of radiation by unstable nuclei. Alpha: +2e, heavy, deflected slightly towards negative plate; beta: -e, light, deflected strongly in opposite direction; gamma: no charge, not deflected; penetration and ionising powers as gamma > beta > alpha and alpha > beta > gamma respectively."),
("F-01", "medium", "Define half-life. A sample of 800 mg of a radioisotope decays to 50 mg in 20 days. Find its half-life. Give two hazards of radiation and two safety measures.", "Time for half the nuclei to decay. 800 → 400 → 200 → 100 → 50: 4 half-lives in 20 days → 5 days. Hazards: cell damage, cancer/burns. Safety: lead shielding, keep distance and use tongs, limit exposure time, wear dosimeter."),
])
