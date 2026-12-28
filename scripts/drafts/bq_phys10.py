# -*- coding: utf-8 -*-
"""Balochistan (BTBB) Physics 10 — bilingual (English + Urdu). Written by PaperBank in our own words from the
BTBB Physics 10 book (National Curriculum 2006 edition, the edition prescribed for Class 10 in Balochistan;
chapters 10-18). Numericals checked by scripts/check_bq_phys10.py (g = 10 m s⁻²).
Formulas/numbers/symbols wrapped in ⟨ ⟩ for LTR in Urdu; answers English only.
MCQ: (sec, diff, q_en, q_ur, [en x4], [ur x4], why). SHORT: (sec, diff, q_en, q_ur, ans) — 2-mark short answers.
LONG: 5-mark detailed questions; NUM: 4-mark numericals (sec, diff, q_en, q_ur, ans)."""

U = {}

# ───────── Chapter 10: Simple Harmonic Motion and Waves ─────────
U[10] = dict(MCQ=[
 ("10.1", "easy", "In simple harmonic motion, the acceleration of a body is always directed towards:", "سادہ ہارمونک حرکت میں جسم کا اسراع ہمیشہ کس طرف ہوتا ہے؟",
  ["The mean position", "The extreme position", "The direction of motion", "Away from the mean position"], ["اوسط مقام کی طرف", "انتہائی مقام کی طرف", "حرکت کی سمت میں", "اوسط مقام سے دور"], "In SHM, a = −kx/m, so acceleration always points to the mean position."),
 ("10.1", "medium", "The time period of a simple pendulum depends on:", "سادہ رقاص کا عرصۂ ارتعاش کس پر منحصر ہے؟",
  ["Its length", "The mass of the bob", "The amplitude (small)", "The material of the bob"], ["اس کی لمبائی", "گولے کی کمیت", "چھوٹا حیطہ", "گولے کا مادہ"], "T = 2π√(l/g): it depends on length and g only."),
 ("10.4", "easy", "Sound waves in air are:", "ہوا میں آواز کی لہریں ہوتی ہیں:",
  ["Longitudinal waves", "Transverse waves", "Electromagnetic waves", "Stationary waves"], ["طولی لہریں", "عرضی لہریں", "برقی مقناطیسی لہریں", "ساکن لہریں"], "Particles of air vibrate along the direction of the wave."),
 ("10.3", "medium", "The relation between speed v, frequency f and wavelength λ of a wave is:", "لہر کی رفتار ⟨v⟩، تعدد ⟨f⟩ اور طولِ موج ⟨λ⟩ میں تعلق ہے:",
  ["v = fλ", "v = f/λ", "v = λ/f", "v = f + λ"], ["⟨v = fλ⟩", "⟨v = f/λ⟩", "⟨v = λ/f⟩", "⟨v = f + λ⟩"], "Wave equation: v = fλ."),
 ("10.2", "medium", "Oscillations whose amplitude decreases with time are called:", "وہ ارتعاشات جن کا حیطہ وقت کے ساتھ کم ہوتا جائے، کہلاتے ہیں:",
  ["Damped oscillations", "Forced oscillations", "Free oscillations", "Resonant oscillations"], ["میرا ارتعاش (damped)", "جبری ارتعاش", "آزاد ارتعاش", "گمگ والا ارتعاش"], "Friction removes energy, so the amplitude dies away."),
], SHORT=[
 ("10.1", "easy", "Define simple harmonic motion.", "سادہ ہارمونک حرکت کی تعریف کیجیے۔",
  "Simple harmonic motion is the to-and-fro motion of a body in which its acceleration is directly proportional to its displacement from the mean position and is always directed towards the mean position."),
 ("10.1", "easy", "Define time period and frequency of a vibrating body.", "ارتعاشی جسم کے عرصۂ ارتعاش اور تعدد کی تعریف کیجیے۔",
  "Time period is the time taken to complete one vibration. Frequency is the number of vibrations completed in one second; f = 1/T and its unit is hertz (Hz)."),
 ("10.4", "medium", "Differentiate between transverse and longitudinal waves.", "عرضی اور طولی لہروں میں فرق بیان کیجیے۔",
  "In transverse waves the particles of the medium vibrate perpendicular to the direction of the wave (e.g. water waves). In longitudinal waves the particles vibrate along the direction of the wave (e.g. sound waves)."),
 ("10.3", "easy", "What is a wave? What does it transfer?", "لہر کیا ہے؟ یہ کیا منتقل کرتی ہے؟",
  "A wave is a disturbance that travels through a medium or space. It transfers energy from one place to another without carrying the matter along."),
 ("10.1", "medium", "What is amplitude?", "حیطہ (amplitude) کیا ہے؟",
  "Amplitude is the maximum displacement of a vibrating body on either side of its mean position."),
], LONG=[
 ("10.1", "medium", "What is simple harmonic motion? Show that the motion of a mass attached to a spring on a frictionless surface is simple harmonic.", "سادہ ہارمونک حرکت کیا ہے؟ ثابت کیجیے کہ بےرگڑ سطح پر سپرنگ سے بندھی کمیت کی حرکت سادہ ہارمونک ہے۔",
  "SHM: acceleration ∝ displacement and directed to the mean position. For a mass m on a spring of constant k, displaced by x, the restoring force is F = −kx (Hooke's law). By Newton's second law ma = −kx, so a = −(k/m)x. Since k/m is constant, a ∝ −x: the acceleration is proportional to displacement and directed towards the mean position, so the motion is SHM. Its time period is T = 2π√(m/k)."),
 ("10.5", "medium", "Describe the ripple tank. How does it show reflection and refraction of water waves?", "ریپل ٹینک کی وضاحت کیجیے۔ اس سے پانی کی لہروں کا انعکاس اور انعطاف کیسے دکھایا جاتا ہے؟",
  "A ripple tank is a shallow glass-bottomed tray of water with a lamp above and a white screen below; a vibrating bar makes plane waves whose crests appear as bright lines. Reflection: a straight barrier placed in the path turns the waves back so that the angle of incidence equals the angle of reflection. Refraction: a glass plate placed under part of the water makes it shallow; waves slow down there, their wavelength becomes shorter and they bend at the boundary, while the frequency stays the same."),
], NUM=[
 ("10.1", "easy", "A simple pendulum completes 40 vibrations in 20 s. Find its time period and frequency.", "ایک سادہ رقاص ⟨20 s⟩ میں ⟨40⟩ ارتعاشات مکمل کرتا ہے۔ اس کا عرصۂ ارتعاش اور تعدد معلوم کیجیے۔",
  "T = t/n = 20/40 = 0.5 s; f = 1/T = 1/0.5 = 2 Hz."),
 ("10.3", "easy", "A wave has a frequency of 50 Hz and a wavelength of 0.4 m. Find its speed.", "ایک لہر کا تعدد ⟨50 Hz⟩ اور طولِ موج ⟨0.4 m⟩ ہے۔ اس کی رفتار معلوم کیجیے۔",
  "v = fλ = 50 × 0.4 = 20 m s⁻¹."),
 ("10.1", "medium", "A mass of 0.5 kg is attached to a spring of spring constant 200 N m⁻¹. Find the time period of its vibration. (Take π = 3.14)", "⟨0.5 kg⟩ کمیت ⟨200 N m⁻¹⟩ سپرنگ مستقل والے سپرنگ سے بندھی ہے۔ اس کا عرصۂ ارتعاش معلوم کیجیے۔ ⟨(π = 3.14)⟩",
  "T = 2π√(m/k) = 2 × 3.14 × √(0.5/200) = 6.28 × 0.05 = 0.314 s."),
])

# ───────── Chapter 11: Sound ─────────
U[11] = dict(MCQ=[
 ("11.4", "easy", "Sound travels fastest in:", "آواز سب سے تیز کس میں سفر کرتی ہے؟",
  ["Solids", "Liquids", "Gases", "Vacuum"], ["ٹھوس", "مائع", "گیس", "خلا"], "Particles of solids are closest, so sound is fastest in solids; it cannot travel in vacuum."),
 ("11.2", "medium", "The pitch of a sound depends on its:", "آواز کی پچ کس پر منحصر ہے؟",
  ["Frequency", "Amplitude", "Speed", "Quality"], ["تعدد", "حیطہ", "رفتار", "کوالٹی"], "Higher frequency gives a higher pitch."),
 ("11.6", "easy", "The audible frequency range of the human ear is:", "انسانی کان کی سننے کی تعدد کی حد ہے:",
  ["20 Hz to 20 000 Hz", "2 Hz to 2000 Hz", "200 Hz to 200 000 Hz", "0 Hz to 20 Hz"], ["⟨20 Hz⟩ سے ⟨20 000 Hz⟩", "⟨2 Hz⟩ سے ⟨2000 Hz⟩", "⟨200 Hz⟩ سے ⟨200 000 Hz⟩", "⟨0 Hz⟩ سے ⟨20 Hz⟩"], "Humans hear about 20 Hz to 20 kHz."),
 ("11.3", "medium", "To hear a distinct echo, the reflecting surface must be at least about ... away (speed of sound 340 m s⁻¹):", "واضح بازگشت سننے کے لیے منعکس کرنے والی سطح کم از کم تقریباً ... دور ہونی چاہیے (آواز کی رفتار ⟨340 m s⁻¹⟩):",
  ["17 m", "34 m", "51 m", "68 m"], ["⟨17 m⟩", "⟨34 m⟩", "⟨51 m⟩", "⟨68 m⟩"], "The echo must come back after 0.1 s: d = 340 × 0.1 / 2 = 17 m."),
], SHORT=[
 ("11.3", "easy", "What is an echo?", "بازگشت (echo) کیا ہے؟",
  "An echo is the sound heard again after it is reflected from a distant surface such as a wall or a hill."),
 ("11.2", "medium", "Define loudness and state the factors on which it depends.", "بلندیٔ آواز کی تعریف کیجیے اور وہ عوامل لکھیے جن پر یہ منحصر ہے۔",
  "Loudness is the characteristic of sound by which a loud sound can be distinguished from a faint one. It depends on the amplitude of the vibrating body, the area of the vibrating body, the distance from the source and the sensitivity of the ear."),
 ("11.6", "medium", "What are ultrasonics? Give two uses.", "الٹرا سونک آوازیں کیا ہیں؟ دو استعمال لکھیے۔",
  "Sounds of frequency higher than 20 000 Hz are called ultrasonics. They are used to look at organs inside the body (ultrasound scanning) and to find the depth of the sea (sonar)."),
 ("11.5", "easy", "What is noise pollution?", "صوتی آلودگی کیا ہے؟",
  "Unwanted, loud and unpleasant sound in the environment that harms people's health and comfort is called noise pollution."),
], LONG=[
 ("11.2", "medium", "What are the characteristics of sound? Explain loudness, pitch and quality.", "آواز کی خصوصیات کیا ہیں؟ بلندی، پچ اور کوالٹی کی وضاحت کیجیے۔",
  "Loudness: the property by which loud and faint sounds are distinguished; it increases with amplitude and vibrating area and decreases with distance. Pitch: the property by which a shrill sound is distinguished from a grave one; it depends on frequency (higher frequency, higher pitch). Quality (timbre): the property by which two sounds of the same loudness and pitch from different instruments are distinguished; it depends on the waveform, that is, the overtones present."),
 ("11.5", "easy", "What is noise pollution? Describe its sources, harmful effects and ways to reduce it.", "صوتی آلودگی کیا ہے؟ اس کے ذرائع، نقصانات اور کم کرنے کے طریقے بیان کیجیے۔",
  "Noise pollution is unwanted loud sound in the environment. Sources: traffic, aeroplanes, factories, loudspeakers and generators. Effects: hearing loss, headache, stress, high blood pressure and lack of sleep. Control: silencers on vehicles and machines, planting trees along roads, sound-absorbing materials (curtains, carpets, acoustic tiles) in buildings, keeping industries away from homes and limiting the use of loudspeakers."),
], NUM=[
 ("11.3", "easy", "A boy hears the echo of his shout from a cliff 2 s after shouting. If the speed of sound is 340 m s⁻¹, how far is the cliff?", "ایک لڑکا آواز دینے کے ⟨2 s⟩ بعد ایک چٹان سے اس کی بازگشت سنتا ہے۔ اگر آواز کی رفتار ⟨340 m s⁻¹⟩ ہو تو چٹان کتنی دور ہے؟",
  "Sound goes to the cliff and back: 2d = vt, so d = 340 × 2 / 2 = 340 m."),
 ("11.4", "easy", "A sound wave of frequency 680 Hz travels in air with a speed of 340 m s⁻¹. Find its wavelength.", "⟨680 Hz⟩ تعدد کی آواز کی لہر ہوا میں ⟨340 m s⁻¹⟩ کی رفتار سے چلتی ہے۔ اس کا طولِ موج معلوم کیجیے۔",
  "λ = v/f = 340/680 = 0.5 m."),
])

# ───────── Chapter 12: Geometrical Optics ─────────
U[12] = dict(MCQ=[
 ("12.3", "medium", "The refractive index of water is about:", "پانی کا انڈیکس آف ریفریکشن تقریباً ہے:",
  ["1.33", "1.50", "1.00", "2.42"], ["⟨1.33⟩", "⟨1.50⟩", "⟨1.00⟩", "⟨2.42⟩"], "n(water) ≈ 1.33; glass ≈ 1.5; diamond ≈ 2.42."),
 ("12.4", "medium", "Optical fibres work on the principle of:", "آپٹیکل فائبر کس اصول پر کام کرتا ہے؟",
  ["Total internal reflection", "Refraction only", "Dispersion", "Diffraction"], ["کلی اندرونی انعکاس", "صرف انعطاف", "انتشار", "انعراج"], "Light is trapped inside the fibre by repeated total internal reflection."),
 ("12.7", "easy", "Short-sightedness (myopia) is corrected by using a:", "کم نظری (مائیوپیا) کو درست کرنے کے لیے استعمال ہوتا ہے:",
  ["Concave lens", "Convex lens", "Plane mirror", "Prism"], ["مقعر عدسہ", "محدب عدسہ", "سادہ آئینہ", "منشور"], "A diverging (concave) lens moves the image back onto the retina."),
 ("12.5", "medium", "The power of a lens of focal length 0.5 m is:", "⟨0.5 m⟩ فوکل لمبائی والے عدسے کی طاقت ہے:",
  ["2 D", "0.5 D", "5 D", "1 D"], ["⟨2 D⟩", "⟨0.5 D⟩", "⟨5 D⟩", "⟨1 D⟩"], "P = 1/f = 1/0.5 = 2 dioptres."),
 ("12.2", "easy", "A concave mirror is used as a:", "مقعر آئینہ استعمال ہوتا ہے بطور:",
  ["Shaving mirror", "Rear-view mirror in cars", "Looking-glass only", "Periscope mirror only"], ["شیو کرنے کا آئینہ", "گاڑی کا پیچھے دیکھنے والا آئینہ", "صرف عام آئینہ", "صرف پیرسکوپ کا آئینہ"], "Close to a concave mirror the face looks erect and magnified."),
], SHORT=[
 ("12.4", "medium", "Define critical angle.", "فاصل زاویہ (critical angle) کی تعریف کیجیے۔",
  "The critical angle is the angle of incidence in a denser medium for which the angle of refraction in the rarer medium is 90°."),
 ("12.3", "easy", "Define refractive index.", "انڈیکس آف ریفریکشن کی تعریف کیجیے۔",
  "Refractive index of a medium is the ratio of the speed of light in air (vacuum) to the speed of light in that medium: n = c/v."),
 ("12.5", "easy", "Define the power of a lens and give its unit.", "عدسے کی طاقت کی تعریف کیجیے اور اس کی اکائی بتائیے۔",
  "The power of a lens is the reciprocal of its focal length in metres, P = 1/f. Its unit is the dioptre (D)."),
 ("12.2", "medium", "Define magnification.", "تکبیر (magnification) کی تعریف کیجیے۔",
  "Magnification is the ratio of the size (height) of the image to the size of the object; it also equals the image distance divided by the object distance (m = q/p)."),
 ("12.7", "medium", "What is long-sightedness and how is it corrected?", "دور نظری کیا ہے اور اسے کیسے درست کیا جاتا ہے؟",
  "In long-sightedness (hypermetropia) a person sees far objects clearly but not near ones, because the image of a near object forms behind the retina. It is corrected with a convex (converging) lens."),
], LONG=[
 ("12.4", "medium", "What is total internal reflection? State its conditions and describe how an optical fibre carries light.", "کلی اندرونی انعکاس کیا ہے؟ اس کی شرائط لکھیے اور بیان کیجیے کہ آپٹیکل فائبر روشنی کیسے لے جاتا ہے۔",
  "When light going from a denser to a rarer medium strikes the boundary at an angle greater than the critical angle, it is reflected back completely into the denser medium; this is total internal reflection. Conditions: light must travel from a denser to a rarer medium, and the angle of incidence must be greater than the critical angle. An optical fibre has a glass core of higher refractive index covered by cladding of lower refractive index. Light entering one end strikes the core-cladding boundary at angles greater than the critical angle, so it is totally reflected again and again and comes out at the other end with very little loss. Fibres are used in telephone and internet links and in endoscopes."),
 ("12.6", "hard", "Describe the construction and working of a compound microscope with the help of a ray diagram.", "شعاعی خاکے کی مدد سے مرکب خوردبین کی ساخت اور کام بیان کیجیے۔",
  "A compound microscope has two convex lenses: an objective of very short focal length near the object and an eyepiece of larger focal length near the eye. The object is placed just beyond the focal point of the objective, which forms a real, inverted and magnified image. This image lies within the focal length of the eyepiece, which acts as a magnifying glass and forms a final virtual, much more magnified image. Total magnification = magnification of objective × magnification of eyepiece. (Diagram: object beyond F of objective, real image inside F of eyepiece, final virtual image.)"),
], NUM=[
 ("12.2", "medium", "An object is placed 30 cm in front of a concave mirror of focal length 10 cm. Find the position of the image and the magnification.", "⟨10 cm⟩ فوکل لمبائی والے مقعر آئینے کے سامنے ⟨30 cm⟩ پر ایک جسم رکھا ہے۔ عکس کا مقام اور تکبیر معلوم کیجیے۔",
  "1/f = 1/p + 1/q, so 1/q = 1/10 − 1/30 = 2/30, q = 15 cm (in front of the mirror, real). m = q/p = 15/30 = 0.5: the image is real, inverted and half the size of the object."),
 ("12.3", "easy", "The speed of light in a glass is 2 × 10⁸ m s⁻¹. Find the refractive index of the glass. (Speed of light in air = 3 × 10⁸ m s⁻¹)", "ایک شیشے میں روشنی کی رفتار ⟨2 × 10⁸ m s⁻¹⟩ ہے۔ شیشے کا انڈیکس آف ریفریکشن معلوم کیجیے۔ (ہوا میں روشنی کی رفتار ⟨3 × 10⁸ m s⁻¹⟩)",
  "n = c/v = (3 × 10⁸)/(2 × 10⁸) = 1.5."),
 ("12.5", "medium", "An object is placed 10 cm from a convex lens of focal length 15 cm. Find the image distance and magnification and state the nature of the image.", "⟨15 cm⟩ فوکل لمبائی والے محدب عدسے سے ⟨10 cm⟩ پر جسم رکھا ہے۔ عکس کا فاصلہ اور تکبیر معلوم کیجیے اور عکس کی نوعیت بتائیے۔",
  "1/q = 1/f − 1/p = 1/15 − 1/10 = −1/30, so q = −30 cm (on the same side as the object). m = |q|/p = 30/10 = 3. The image is virtual, erect and three times larger."),
])

# ───────── Chapter 13: Electrostatics ─────────
U[13] = dict(MCQ=[
 ("13.3", "easy", "The strength of the electric field at a point is called:", "کسی نقطے پر برقی میدان کی شدت کہلاتی ہے:",
  ["Electric field intensity", "Electric potential", "Electric force", "Capacitance"], ["برقی میدان کی شدت", "برقی پوٹینشل", "برقی قوت", "کپیسیٹینس"], "Field intensity E = F/q is the strength of the field."),
 ("13.5", "medium", "The SI unit of capacitance is:", "کپیسیٹینس کی ایس آئی اکائی ہے:",
  ["Farad", "Coulomb", "Volt", "Ohm"], ["فیراڈ", "کولمب", "وولٹ", "اوہم"], "C = Q/V; 1 farad = 1 coulomb per volt."),
 ("13.2", "medium", "If the distance between two charges is doubled, the force between them becomes:", "اگر دو چارجوں کا درمیانی فاصلہ دوگنا کر دیا جائے تو ان کے درمیان قوت ہو جائے گی:",
  ["One-fourth", "Half", "Double", "Four times"], ["ایک چوتھائی", "آدھی", "دوگنی", "چار گنا"], "F ∝ 1/r², so doubling r gives F/4."),
 ("13.4", "easy", "The unit of electric potential is:", "برقی پوٹینشل کی اکائی ہے:",
  ["Volt", "Ampere", "Newton", "Joule"], ["وولٹ", "ایمپیئر", "نیوٹن", "جول"], "1 volt = 1 joule per coulomb."),
], SHORT=[
 ("13.2", "easy", "State Coulomb's law.", "کولمب کا قانون بیان کیجیے۔",
  "The force of attraction or repulsion between two point charges is directly proportional to the product of the charges and inversely proportional to the square of the distance between them: F = kq₁q₂/r²."),
 ("13.5", "easy", "What is a capacitor? Define capacitance.", "کپیسیٹر کیا ہے؟ کپیسیٹینس کی تعریف کیجیے۔",
  "A capacitor is a device that stores electric charge; it has two conducting plates separated by an insulator. Capacitance is the ratio of the charge stored on a plate to the potential difference between the plates: C = Q/V."),
 ("13.3", "medium", "What are electric field lines? Write two properties.", "برقی میدان کی لکیریں کیا ہیں؟ دو خصوصیات لکھیے۔",
  "Electric field lines are imaginary lines showing the direction of the electric field. They start from positive charges and end on negative charges, and they never cross each other; where they are closer the field is stronger."),
 ("13.4", "medium", "Define electric potential.", "برقی پوٹینشل کی تعریف کیجیے۔",
  "Electric potential at a point is the work done in bringing a unit positive charge from infinity to that point against the electric field. Its unit is the volt."),
], LONG=[
 ("13.5", "hard", "What is a capacitor? Derive the formula for the equivalent capacitance of capacitors connected in series.", "کپیسیٹر کیا ہے؟ سلسلہ وار جڑے کپیسیٹرز کی مساوی کپیسیٹینس کا فارمولا اخذ کیجیے۔",
  "A capacitor stores charge on two plates separated by an insulator (C = Q/V). In series each capacitor gets the same charge Q, and the total voltage is the sum: V = V₁ + V₂ + V₃. Since V = Q/C, Q/C = Q/C₁ + Q/C₂ + Q/C₃. Dividing by Q: 1/C = 1/C₁ + 1/C₂ + 1/C₃. So the equivalent capacitance in series is less than the smallest capacitance."),
 ("13.2", "medium", "State and explain Coulomb's law. What is the effect of the medium on the force?", "کولمب کا قانون بیان کیجیے اور وضاحت کیجیے۔ واسطے کا قوت پر کیا اثر ہوتا ہے؟",
  "Coulomb's law: the electrostatic force between two point charges is directly proportional to the product of the charges and inversely proportional to the square of the distance between them. F ∝ q₁q₂ and F ∝ 1/r², so F = k q₁q₂/r², where k = 9 × 10⁹ N m² C⁻² in vacuum (air). Like charges repel and unlike charges attract. If the charges are placed in a medium other than air, the force becomes smaller, because k depends on the medium."),
], NUM=[
 ("13.2", "medium", "Two point charges of 2 μC and 4 μC are 0.3 m apart in air. Find the force between them. (k = 9 × 10⁹ N m² C⁻²)", "ہوا میں ⟨2 μC⟩ اور ⟨4 μC⟩ کے دو نقطی چارج ⟨0.3 m⟩ کے فاصلے پر ہیں۔ ان کے درمیان قوت معلوم کیجیے۔ ⟨(k = 9 × 10⁹ N m² C⁻²)⟩",
  "F = kq₁q₂/r² = 9 × 10⁹ × (2 × 10⁻⁶)(4 × 10⁻⁶)/(0.3)² = 0.072/0.09 = 0.8 N (repulsive)."),
 ("13.5", "easy", "A 50 μF capacitor is connected to a 12 V battery. How much charge does it store?", "⟨50 μF⟩ کا کپیسیٹر ⟨12 V⟩ کی بیٹری سے جڑا ہے۔ یہ کتنا چارج ذخیرہ کرے گا؟",
  "Q = CV = 50 × 10⁻⁶ × 12 = 6 × 10⁻⁴ C (600 μC)."),
])

# ───────── Chapter 14: Current Electricity ─────────
U[14] = dict(MCQ=[
 ("14.4", "medium", "When resistors are connected in series, the potential difference across each resistor is:", "جب مزاحمتیں سلسلہ وار جوڑی جائیں تو ہر مزاحمت پر پوٹینشل ڈیفرنس ہوتا ہے:",
  ["Different (in proportion to resistance)", "The same", "Zero", "Equal to the battery voltage"], ["مختلف (مزاحمت کے تناسب سے)", "یکساں", "صفر", "بیٹری کے وولٹیج کے برابر"], "Same current flows, so V = IR differs with R."),
 ("14.1", "easy", "The SI unit of electric current is:", "برقی کرنٹ کی ایس آئی اکائی ہے:",
  ["Ampere", "Volt", "Ohm", "Watt"], ["ایمپیئر", "وولٹ", "اوہم", "واٹ"], "Current is measured in amperes."),
 ("14.5", "medium", "One kilowatt-hour is equal to:", "ایک کلو واٹ آور برابر ہے:",
  ["3.6 × 10⁶ J", "1000 J", "3600 J", "3.6 × 10³ J"], ["⟨3.6 × 10⁶ J⟩", "⟨1000 J⟩", "⟨3600 J⟩", "⟨3.6 × 10³ J⟩"], "1 kWh = 1000 W × 3600 s = 3.6 × 10⁶ J."),
 ("14.2", "medium", "The graph between voltage and current for an ohmic conductor is:", "اوہمک موصل کے لیے وولٹیج اور کرنٹ کا گراف ہوتا ہے:",
  ["A straight line through the origin", "A curve", "A horizontal line", "A vertical line"], ["مبدا سے گزرنے والا خطِ مستقیم", "خم دار لکیر", "افقی لکیر", "عمودی لکیر"], "V ∝ I, so the V-I graph is a straight line through the origin."),
 ("14.6", "easy", "A fuse is connected in the:", "فیوز جوڑا جاتا ہے:",
  ["Live wire", "Neutral wire", "Earth wire", "Any wire"], ["لائیو تار میں", "نیوٹرل تار میں", "ارتھ تار میں", "کسی بھی تار میں"], "The fuse must cut the live wire so the appliance becomes safe."),
], SHORT=[
 ("14.2", "easy", "State Ohm's law.", "اوہم کا قانون بیان کیجیے۔",
  "The current through a conductor is directly proportional to the potential difference across its ends, provided the temperature and other physical conditions stay the same: V = IR."),
 ("14.1", "easy", "Define electric current and conventional current.", "برقی کرنٹ اور روایتی کرنٹ کی تعریف کیجیے۔",
  "Electric current is the rate of flow of charge, I = Q/t, measured in amperes. Conventional current is the current taken to flow from the positive terminal to the negative terminal, opposite to the flow of electrons."),
 ("14.3", "medium", "Define resistance and give its unit.", "مزاحمت کی تعریف کیجیے اور اس کی اکائی لکھیے۔",
  "Resistance is the opposition a conductor offers to the flow of current; R = V/I. Its unit is the ohm (Ω)."),
 ("14.6", "medium", "What is the function of an earth wire?", "ارتھ تار کا کام کیا ہے؟",
  "The earth wire connects the metal body of an appliance to the ground. If the live wire touches the body, current flows to earth and the fuse blows, so the user does not get a shock."),
 ("14.5", "medium", "What is electric power? Give its unit.", "برقی طاقت کیا ہے؟ اس کی اکائی لکھیے۔",
  "Electric power is the rate at which electrical energy is used: P = VI = I²R. Its unit is the watt (W)."),
], LONG=[
 ("14.2", "medium", "State Ohm's law. Describe an experiment to verify it and state its limitations.", "اوہم کا قانون بیان کیجیے۔ اس کی تصدیق کا تجربہ بیان کیجیے اور اس کی حدود لکھیے۔",
  "Ohm's law: I ∝ V at constant temperature, V = IR. Experiment: connect a resistor, an ammeter in series, a voltmeter across the resistor, a rheostat and a battery. Change the rheostat to get different currents and note the voltmeter and ammeter readings each time. V/I comes out the same each time, and the V-I graph is a straight line through the origin, which verifies the law. Limitations: it holds only at constant temperature and for ohmic conductors (metals); it does not hold for filament lamps, diodes and electrolytes."),
 ("14.4", "medium", "Derive the formula for the equivalent resistance of resistors connected in parallel.", "متوازی جڑی مزاحمتوں کی مساوی مزاحمت کا فارمولا اخذ کیجیے۔",
  "In parallel each resistor has the same voltage V, and the total current is the sum of the branch currents: I = I₁ + I₂ + I₃. Using I = V/R: V/R = V/R₁ + V/R₂ + V/R₃. Dividing by V: 1/R = 1/R₁ + 1/R₂ + 1/R₃. The equivalent resistance is smaller than the smallest resistance."),
 ("14.6", "easy", "Describe the dangers of electricity and the safety measures used in household wiring.", "بجلی کے خطرات اور گھریلو وائرنگ میں حفاظتی تدابیر بیان کیجیے۔",
  "Dangers: damaged insulation, damp conditions and overloading can cause electric shock and fires. Safety: use fuses or circuit breakers in the live wire to cut the current when it is too large; earth the metal bodies of appliances; use switches in the live wire; use wires of the right thickness; avoid touching switches with wet hands; do not overload sockets; repair damaged insulation at once."),
], NUM=[
 ("14.4", "medium", "Three resistors of 4 Ω, 6 Ω and 12 Ω are connected in parallel to a 12 V battery. Find the equivalent resistance and the total current.", "⟨4 Ω⟩، ⟨6 Ω⟩ اور ⟨12 Ω⟩ کی تین مزاحمتیں ⟨12 V⟩ کی بیٹری کے ساتھ متوازی جڑی ہیں۔ مساوی مزاحمت اور کل کرنٹ معلوم کیجیے۔",
  "1/R = 1/4 + 1/6 + 1/12 = (3 + 2 + 1)/12 = 1/2, so R = 2 Ω. I = V/R = 12/2 = 6 A."),
 ("14.5", "easy", "A 100 W bulb is used for 5 hours a day for 30 days. Find the energy used in kWh and its cost at Rs 50 per kWh.", "⟨100 W⟩ کا بلب روزانہ ⟨5⟩ گھنٹے، ⟨30⟩ دن تک جلتا ہے۔ استعمال شدہ توانائی ⟨kWh⟩ میں اور ⟨50⟩ روپے فی ⟨kWh⟩ کے حساب سے خرچ معلوم کیجیے۔",
  "Energy = P × t = 0.1 kW × (5 × 30) h = 15 kWh. Cost = 15 × 50 = Rs 750."),
 ("14.4", "medium", "Resistors of 3 Ω and 5 Ω are connected in series to a 16 V supply. Find the current and the voltage across each resistor.", "⟨3 Ω⟩ اور ⟨5 Ω⟩ کی مزاحمتیں ⟨16 V⟩ کے ساتھ سلسلہ وار جڑی ہیں۔ کرنٹ اور ہر مزاحمت پر وولٹیج معلوم کیجیے۔",
  "R = 3 + 5 = 8 Ω; I = V/R = 16/8 = 2 A. V₁ = IR₁ = 2 × 3 = 6 V; V₂ = 2 × 5 = 10 V (6 + 10 = 16 V)."),
])

# ───────── Chapter 15: Electromagnetism ─────────
U[15] = dict(MCQ=[
 ("15.4", "medium", "Lenz's law is a consequence of the law of conservation of:", "لینز کا قانون کس قانون کا نتیجہ ہے؟",
  ["Energy", "Mass", "Momentum", "Charge"], ["توانائی کی بقا", "کمیت کی بقا", "مومینٹم کی بقا", "چارج کی بقا"], "The induced current opposes its cause, so no energy is created."),
 ("15.6", "easy", "A transformer works on:", "ٹرانسفارمر کام کرتا ہے:",
  ["Alternating current only", "Direct current only", "Both AC and DC", "Neither"], ["صرف آلٹرنیٹنگ کرنٹ پر", "صرف ڈائریکٹ کرنٹ پر", "دونوں پر", "کسی پر نہیں"], "Only a changing (AC) current gives a changing flux to induce a voltage."),
 ("15.3", "medium", "The part of a DC motor that reverses the current in the coil every half turn is the:", "ڈی سی موٹر کا وہ حصہ جو ہر آدھے چکر پر کوائل میں کرنٹ کی سمت الٹ دیتا ہے:",
  ["Commutator", "Brushes", "Armature", "Field magnet"], ["کمیوٹیٹر", "برشز", "آرمیچر", "فیلڈ مقناطیس"], "The split-ring commutator reverses the current so the coil keeps turning one way."),
], SHORT=[
 ("15.4", "medium", "State Faraday's law of electromagnetic induction.", "فیراڈے کا برقی مقناطیسی امالہ کا قانون بیان کیجیے۔",
  "The emf induced in a coil is directly proportional to the rate of change of magnetic flux linked with the coil."),
 ("15.4", "medium", "State Lenz's law.", "لینز کا قانون بیان کیجیے۔",
  "The direction of the induced current is always such that it opposes the change that produces it."),
 ("15.6", "easy", "What is a transformer? Name its two types.", "ٹرانسفارمر کیا ہے؟ اس کی دو اقسام کے نام لکھیے۔",
  "A transformer is a device that changes an alternating voltage from one value to another. Its types are the step-up transformer and the step-down transformer."),
 ("15.1", "easy", "State the right-hand grip rule.", "دائیں ہاتھ کی گرفت کا اصول بیان کیجیے۔",
  "Grip a current-carrying straight wire with the right hand so that the thumb points in the direction of the current; the curled fingers then show the direction of the magnetic field lines around it."),
], LONG=[
 ("15.3", "medium", "Describe the construction and working of a DC motor.", "ڈی سی موٹر کی ساخت اور کام بیان کیجیے۔",
  "Construction: a rectangular coil (armature) on an axle between the poles of a magnet; the ends of the coil are joined to a split-ring commutator; carbon brushes press on the commutator and connect it to a battery. Working: current in the coil in a magnetic field produces equal and opposite forces on its two sides, making a turning effect (couple), so the coil rotates. After every half turn the commutator reverses the current in the coil, so the forces keep turning it in the same direction. The speed increases with more current, more turns and a stronger magnet."),
 ("15.6", "medium", "Explain the construction and working of a transformer. Write the transformer equation.", "ٹرانسفارمر کی ساخت اور کام کی وضاحت کیجیے۔ ٹرانسفارمر کی مساوات لکھیے۔",
  "A transformer has two coils, primary and secondary, wound on a soft-iron laminated core. An alternating voltage on the primary sends an alternating current that produces a changing magnetic flux in the core. This changing flux links the secondary coil and induces an alternating emf in it (mutual induction). Vs/Vp = Ns/Np. If Ns > Np it is step-up; if Ns < Np it is step-down. For an ideal transformer, power in = power out: VpIp = VsIs."),
 ("15.4", "hard", "State Faraday's law of electromagnetic induction. Describe an experiment showing that a changing magnetic field induces a current in a coil.", "فیراڈے کا قانون بیان کیجیے۔ ایسا تجربہ بیان کیجیے جو ظاہر کرے کہ بدلتا مقناطیسی میدان کوائل میں کرنٹ پیدا کرتا ہے۔",
  "Faraday's law: induced emf ∝ rate of change of magnetic flux. Experiment: connect a coil to a galvanometer. Push a bar magnet into the coil: the galvanometer deflects. Hold it still: no deflection. Pull it out: deflection in the opposite direction. Moving it faster gives a larger deflection, and a coil with more turns gives more. So a current is induced only while the flux through the coil is changing, and its size depends on the rate of change."),
], NUM=[
 ("15.6", "easy", "An ideal transformer changes 220 V AC to 12 V AC. Its primary coil has 1100 turns. Find the number of turns in the secondary coil.", "ایک مثالی ٹرانسفارمر ⟨220 V⟩ کو ⟨12 V⟩ میں بدلتا ہے۔ اس کی پرائمری کوائل میں ⟨1100⟩ چکر ہیں۔ سیکنڈری کوائل کے چکر معلوم کیجیے۔",
  "Ns/Np = Vs/Vp, so Ns = 1100 × 12/220 = 60 turns."),
 ("15.6", "medium", "A step-up transformer has 200 turns in the primary and 2000 turns in the secondary. If 230 V AC is applied to the primary, find the secondary voltage.", "ایک اسٹیپ اپ ٹرانسفارمر کی پرائمری میں ⟨200⟩ اور سیکنڈری میں ⟨2000⟩ چکر ہیں۔ اگر پرائمری پر ⟨230 V⟩ لگایا جائے تو سیکنڈری وولٹیج معلوم کیجیے۔",
  "Vs = Vp × Ns/Np = 230 × 2000/200 = 2300 V."),
])

# ───────── Chapter 16: Basic Electronics ─────────
U[16] = dict(MCQ=[
 ("16.1", "easy", "The particles emitted from a hot metal surface are:", "گرم دھاتی سطح سے خارج ہونے والے ذرات ہیں:",
  ["Electrons", "Protons", "Neutrons", "Positrons"], ["الیکٹران", "پروٹان", "نیوٹران", "پوزیٹران"], "Thermionic emission gives off electrons."),
 ("16.4", "medium", "The output of a NOT gate is 1 when its input is:", "نوٹ گیٹ کا آؤٹ پٹ ⟨1⟩ ہوتا ہے جب اس کا ان پٹ ہو:",
  ["0", "1", "Either 0 or 1", "Both 0 and 1"], ["⟨0⟩", "⟨1⟩", "⟨0⟩ یا ⟨1⟩", "⟨0⟩ اور ⟨1⟩ دونوں"], "NOT gate inverts the input."),
 ("16.4", "medium", "The output of an AND gate is 1 only when:", "اینڈ گیٹ کا آؤٹ پٹ صرف تب ⟨1⟩ ہوتا ہے جب:",
  ["All inputs are 1", "Any one input is 1", "All inputs are 0", "One input is 0"], ["تمام ان پٹ ⟨1⟩ ہوں", "کوئی ایک ان پٹ ⟨1⟩ ہو", "تمام ان پٹ ⟨0⟩ ہوں", "ایک ان پٹ ⟨0⟩ ہو"], "AND: X = A·B."),
], SHORT=[
 ("16.1", "easy", "What is thermionic emission?", "تھرمیونک اخراج کیا ہے؟",
  "The emission of electrons from the surface of a hot metal is called thermionic emission."),
 ("16.3", "medium", "Differentiate between analogue and digital quantities.", "اینالاگ اور ڈیجیٹل مقداروں میں فرق بیان کیجیے۔",
  "Analogue quantities change continuously and can have any value (e.g. temperature). Digital quantities change in steps and have only certain values, such as 0 and 1."),
 ("16.4", "medium", "What is a logic gate? Name the basic logic gates.", "لاجک گیٹ کیا ہے؟ بنیادی لاجک گیٹس کے نام لکھیے۔",
  "A logic gate is an electronic circuit that produces an output according to a logical rule applied to its inputs. The basic gates are AND, OR and NOT."),
], LONG=[
 ("16.4", "medium", "Explain the NAND gate. Draw its symbol and write its truth table.", "نینڈ گیٹ کی وضاحت کیجیے۔ اس کی علامت بنائیے اور ٹروتھ ٹیبل لکھیے۔",
  "A NAND gate is an AND gate followed by a NOT gate: X = NOT(A·B). Its output is 0 only when all inputs are 1; otherwise it is 1. Truth table (A, B, X): 0 0 1; 0 1 1; 1 0 1; 1 1 0. Symbol: the AND gate shape with a small circle at the output."),
 ("16.2", "hard", "What is thermionic emission? Describe the construction and uses of a cathode ray oscilloscope (CRO).", "تھرمیونک اخراج کیا ہے؟ کیتھوڈ رے آسیلوسکوپ کی ساخت اور استعمالات بیان کیجیے۔",
  "Thermionic emission is the emission of electrons from a hot metal surface. A CRO has an electron gun (heated cathode that emits electrons, a grid that controls brightness and anodes that accelerate and focus the beam), two pairs of deflecting plates (Y-plates move the beam up and down, X-plates move it sideways using a time-base voltage) and a fluorescent screen that glows where the beam strikes. Uses: displaying waveforms, measuring voltage, frequency and time intervals, and in heart (ECG) monitoring."),
 ("16.4", "medium", "Explain the AND, OR and NOT gates with their symbols and truth tables.", "اینڈ، اور اور نوٹ گیٹس کی علامات اور ٹروتھ ٹیبلز کے ساتھ وضاحت کیجیے۔",
  "AND: X = A·B, output 1 only when both inputs are 1 (00→0, 01→0, 10→0, 11→1). OR: X = A + B, output 1 when any input is 1 (00→0, 01→1, 10→1, 11→1). NOT: X = Ā, one input, output is the opposite of the input (0→1, 1→0). Symbols: AND has a D shape, OR a curved arrow shape, NOT a triangle with a small circle."),
], NUM=[])

# ───────── Chapter 17: Information and Communication Technology ─────────
U[17] = dict(MCQ=[
 ("17.3", "easy", "Which of the following is an example of an output device?", "درج ذیل میں سے آؤٹ پٹ ڈیوائس کی مثال کون سی ہے؟",
  ["Printer", "Keyboard", "Mouse", "Scanner"], ["پرنٹر", "کی بورڈ", "ماؤس", "اسکینر"], "A printer gives information out of the computer."),
 ("17.2", "medium", "Information is carried through an optical fibre in the form of:", "آپٹیکل فائبر میں معلومات کس شکل میں منتقل ہوتی ہیں؟",
  ["Light", "Sound", "Electric current", "Radio waves"], ["روشنی", "آواز", "برقی کرنٹ", "ریڈیائی لہریں"], "Optical fibres carry light pulses."),
 ("17.3", "easy", "Which of these is a storage device?", "ان میں سے ذخیرہ کرنے والا آلہ کون سا ہے؟",
  ["Hard disk", "Monitor", "Speaker", "Microphone"], ["ہارڈ ڈسک", "مانیٹر", "اسپیکر", "مائیکرو فون"], "A hard disk stores data."),
], SHORT=[
 ("17.1", "easy", "What is information and communication technology (ICT)?", "انفارمیشن اینڈ کمیونیکیشن ٹیکنالوجی کیا ہے؟",
  "ICT is the use of electronic devices such as computers, telephones and the internet to store, process and send information from one place to another."),
 ("17.3", "medium", "Differentiate between primary memory and secondary memory.", "پرائمری میموری اور سیکنڈری میموری میں فرق بیان کیجیے۔",
  "Primary memory (RAM, ROM) is the computer's main memory, which the processor uses directly; RAM loses data when power is off. Secondary memory (hard disk, USB drive, CD) stores data permanently and holds much more."),
 ("17.4", "easy", "What is the internet?", "انٹرنیٹ کیا ہے؟",
  "The internet is a worldwide network of computers linked together, through which people share information and send e-mail and messages."),
], LONG=[
 ("17.2", "medium", "Describe how information is transmitted through telephone, radio waves, satellites and optical fibres.", "بیان کیجیے کہ ٹیلی فون، ریڈیائی لہروں، مصنوعی سیاروں اور آپٹیکل فائبر کے ذریعے معلومات کیسے منتقل ہوتی ہیں۔",
  "Telephone: the microphone turns sound into electrical signals that travel along wires to the receiver, whose speaker turns them back into sound. Radio waves: signals are carried by electromagnetic waves from a transmitting aerial to receivers, e.g. radio, TV and mobile phones. Satellites: signals sent from a ground station to a satellite are amplified and sent back to distant parts of the Earth, so communication covers the whole world. Optical fibres: signals are changed into light pulses that travel inside glass fibres by total internal reflection; they carry a lot of data fast with little loss."),
 ("17.3", "easy", "What are storage devices? Describe the hard disk, the compact disc and the flash drive.", "ذخیرہ کرنے والے آلات کیا ہیں؟ ہارڈ ڈسک، کمپیکٹ ڈسک اور فلیش ڈرائیو کی وضاحت کیجیے۔",
  "Storage devices keep data for later use. Hard disk: magnetic disks inside a sealed case store large amounts of data in a computer. Compact disc (CD): a plastic disc on which data are stored as tiny pits and read by a laser beam; it is used for music and software. Flash (USB) drive: a small portable device that stores data on memory chips and is easy to carry and use."),
], NUM=[])

# ───────── Chapter 18: Atomic and Nuclear Physics ─────────
U[18] = dict(MCQ=[
 ("18.2", "medium", "When ²¹⁰₈₂Pb decays by emitting an alpha particle, the atomic number of the daughter element is:", "جب ⟨²¹⁰₈₂Pb⟩ ایک الفا ذرہ خارج کرتا ہے تو حاصل ہونے والے عنصر کا ایٹمی نمبر ہوگا:",
  ["80", "82", "84", "78"], ["⟨80⟩", "⟨82⟩", "⟨84⟩", "⟨78⟩"], "Alpha emission lowers Z by 2: 82 − 2 = 80."),
 ("18.2", "easy", "Which radiation has the greatest penetrating power?", "کس شعاع کی نفوذ کرنے کی طاقت سب سے زیادہ ہے؟",
  ["Gamma rays", "Alpha particles", "Beta particles", "All are equal"], ["گاما شعاعیں", "الفا ذرات", "بیٹا ذرات", "سب برابر"], "Gamma rays are high-energy electromagnetic waves with no charge."),
 ("18.3", "medium", "After two half-lives, the fraction of a radioactive sample left is:", "دو ہاف لائف کے بعد ریڈیو ایکٹو نمونے کا کتنا حصہ باقی رہ جاتا ہے؟",
  ["1/4", "1/2", "1/8", "None"], ["⟨1/4⟩", "⟨1/2⟩", "⟨1/8⟩", "کچھ نہیں"], "(1/2)² = 1/4."),
], SHORT=[
 ("18.2", "easy", "What is radioactivity?", "ریڈیو ایکٹیویٹی کیا ہے؟",
  "Radioactivity is the spontaneous emission of radiation (alpha, beta or gamma) from the nuclei of unstable heavy elements."),
 ("18.3", "easy", "Define half-life.", "ہاف لائف کی تعریف کیجیے۔",
  "The half-life of a radioactive element is the time in which half of the nuclei present in a sample decay."),
 ("18.6", "medium", "Differentiate between nuclear fission and nuclear fusion.", "نیوکلیئر فشن اور نیوکلیئر فیوژن میں فرق بیان کیجیے۔",
  "In fission a heavy nucleus (e.g. uranium-235) splits into two lighter nuclei with the release of energy. In fusion two light nuclei (e.g. hydrogen) join to form a heavier nucleus with the release of energy."),
 ("18.1", "medium", "What are isotopes? Give an example.", "آئسوٹوپس کیا ہیں؟ مثال دیجیے۔",
  "Isotopes are atoms of the same element with the same atomic number but different mass numbers, e.g. ¹H, ²H and ³H (hydrogen) or ¹²C and ¹⁴C."),
], LONG=[
 ("18.2", "medium", "What is radioactivity? Describe the properties of alpha, beta and gamma radiations.", "ریڈیو ایکٹیویٹی کیا ہے؟ الفا، بیٹا اور گاما شعاعوں کی خصوصیات بیان کیجیے۔",
  "Radioactivity is the spontaneous emission of radiation from unstable nuclei. Alpha: helium nuclei (2 protons, 2 neutrons), charge +2e, highest ionising power, lowest penetration (stopped by paper), deflected by fields. Beta: fast electrons, charge −e, medium ionising and penetrating power (stopped by a few mm of aluminium), deflected more than alpha. Gamma: electromagnetic waves, no charge, least ionising, highest penetration (reduced by thick lead), not deflected by electric or magnetic fields."),
 ("18.5", "easy", "Describe the uses of radioisotopes in medicine, industry and agriculture, and the precautions needed when handling them.", "طب، صنعت اور زراعت میں ریڈیو آئسوٹوپس کے استعمالات اور انہیں استعمال کرتے وقت احتیاطی تدابیر بیان کیجیے۔",
  "Medicine: cobalt-60 to treat cancer, iodine-131 to check the thyroid, sterilising instruments. Industry: finding leaks in pipes, checking the thickness of sheets, studying wear in machines. Agriculture: tracing how plants take in fertiliser (phosphorus-32), developing better seeds, preserving food. Precautions: handle sources with tongs, keep them in lead boxes, wear protective clothing and badges, and keep exposure time short."),
 ("18.6", "medium", "Explain nuclear fission and nuclear fusion with one example each.", "نیوکلیئر فشن اور نیوکلیئر فیوژن کی ایک ایک مثال کے ساتھ وضاحت کیجیے۔",
  "Fission: a slow neutron strikes uranium-235, which splits into two medium nuclei (e.g. barium and krypton) and gives 2 or 3 neutrons and a large amount of energy; the neutrons can cause a chain reaction, used in nuclear power stations. Fusion: two light nuclei join to make a heavier nucleus, e.g. hydrogen nuclei fuse into helium in the Sun, releasing huge energy; it needs a very high temperature."),
], NUM=[
 ("18.3", "easy", "The half-life of a radioactive element is 3 days. How much of a 160 g sample will be left after 12 days?", "ایک ریڈیو ایکٹو عنصر کی ہاف لائف ⟨3⟩ دن ہے۔ ⟨160 g⟩ نمونے میں سے ⟨12⟩ دن بعد کتنا باقی رہ جائے گا؟",
  "Number of half-lives = 12/3 = 4. Mass left = 160 × (1/2)⁴ = 160/16 = 10 g."),
 ("18.4", "medium", "Radium-226 (atomic number 88) emits one alpha particle. Find the mass number and atomic number of the new nucleus and name it.", "ریڈیم ⟨226⟩ (ایٹمی نمبر ⟨88⟩) ایک الفا ذرہ خارج کرتا ہے۔ نئے مرکزے کا کمیتی نمبر اور ایٹمی نمبر معلوم کیجیے اور اس کا نام لکھیے۔",
  "Alpha emission lowers A by 4 and Z by 2: A = 226 − 4 = 222, Z = 88 − 2 = 86. The new nucleus is radon-222."),
])
