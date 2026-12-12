# -*- coding: utf-8 -*-
"""Sindh boards Physics XI (HSSC-I) — STBB "Fundamentals of Physics for Class XI", Sindh revised curriculum.
Chapters and section names follow the ZUEB Grade XI Physics exam syllabus 2025. Written in our own words from the
standard HSSC-I Physics curriculum; every item carries English and Urdu (⟨ ⟩ = text that reads left-to-right).
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT (4 marks): (sec, diff, q, q_ur, ans)
LONGA / LONGB (8 marks each — the two parts of an extended-response question): (sec, diff, q, q_ur, ans)
All numericals use g = 10 m s⁻² unless a value is given."""

U = {}

# ───────────────────────── Chapter 1: Scope of Physics ─────────────────────────
U[1] = dict(MCQ=[
("1.2", "easy", "The number of base units in the International System of Units (SI) is:", "بین الاقوامی نظامِ اکائیات (ایس آئی) میں بنیادی اکائیوں کی تعداد ہے:",
 ["7", "5", "3", "9"], ["⟨7⟩", "⟨5⟩", "⟨3⟩", "⟨9⟩"], "SI has seven base units."),
("1.2", "easy", "The SI base unit of the amount of substance is the:", "مقدارِ مادہ کی ایس آئی بنیادی اکائی ہے:",
 ["mole", "kilogram", "candela", "kelvin"], ["مول", "کلوگرام", "کینڈیلا", "کیلون"], "Amount of substance is measured in moles."),
("1.5", "medium", "The dimensions of force are:", "قوت کی جہتیں ہیں:",
 ["[MLT⁻²]", "[ML²T⁻²]", "[MLT⁻¹]", "[ML⁻¹T⁻²]"], ["⟨[MLT⁻²]⟩", "⟨[ML²T⁻²]⟩", "⟨[MLT⁻¹]⟩", "⟨[ML⁻¹T⁻²]⟩"], "F = ma = mass × acceleration."),
("1.5", "medium", "Which pair of quantities has the same dimensions?", "کن مقداروں کے جوڑے کی جہتیں ایک جیسی ہیں؟",
 ["Work and torque", "Force and momentum", "Power and energy", "Pressure and force"], ["کام اور ٹارک", "قوت اور مومینٹم", "طاقت اور توانائی", "دباؤ اور قوت"], "Both have dimensions [ML²T⁻²]."),
("1.4", "medium", "The number of significant figures in 0.00708 is:", "⟨0.00708⟩ میں اہم اعداد کی تعداد ہے:",
 ["3", "4", "5", "2"], ["⟨3⟩", "⟨4⟩", "⟨5⟩", "⟨2⟩"], "Leading zeros are not significant; 7, 0, 8 are."),
("1.3", "easy", "The zero error of a screw gauge is an example of a:", "سکریو گیج کا زیرو ایرر مثال ہے:",
 ["systematic error", "random error", "personal error", "no error"], ["نظامی خطا کی", "اتفاقی خطا کی", "ذاتی خطا کی", "کوئی خطا نہیں"], "A constant instrumental error is systematic."),
("1.1", "easy", "Which one of the following is a derived quantity?", "درج ذیل میں سے کون سی مشتق مقدار ہے؟",
 ["Force", "Mass", "Time", "Length"], ["قوت", "کمیت", "وقت", "طول"], "Force is derived from mass, length and time."),
], SHORT=[
("1.1", "easy", "Differentiate between base and derived physical quantities with two examples of each.", "بنیادی اور مشتق طبیعی مقداروں میں فرق دو دو مثالوں سے واضح کیجیے۔",
 "Base quantities are chosen by convention and not defined in terms of others (e.g. length, mass, time). Derived quantities are obtained by combining base quantities (e.g. force = mass × acceleration, speed = distance ÷ time)."),
("1.3", "medium", "Define precision and accuracy of a measurement.", "پیمائش کی درستی (precision) اور صحت (accuracy) کی تعریف کیجیے۔",
 "Accuracy is how close a measured value is to the true value. Precision is how close repeated measurements are to one another (the fineness of the measurement / smallness of random scatter)."),
("1.4", "medium", "State any three rules for counting significant figures.", "اہم اعداد (سگنیفیکنٹ فگرز) گننے کے کوئی سے تین اصول بیان کیجیے۔",
 "(i) All non-zero digits are significant. (ii) Zeros between non-zero digits are significant. (iii) In a decimal fraction, zeros to the right of the last non-zero digit are significant; leading zeros are not."),
("1.5", "medium", "What is meant by the dimensions of a physical quantity? Write the dimensions of pressure.", "کسی طبیعی مقدار کی جہتوں سے کیا مراد ہے؟ دباؤ کی جہتیں لکھیے۔",
 "The dimensions of a quantity show how it is made up of the base quantities (M, L, T, …). Pressure = force ÷ area = [MLT⁻²] ÷ [L²] = [ML⁻¹T⁻²]."),
("1.3", "medium", "The length of a rod is measured as 25.0 cm with an uncertainty of 0.1 cm. Find the percentage uncertainty.", "ایک راڈ کی لمبائی ⟨25.0 cm⟩ ناپی گئی جس میں ⟨0.1 cm⟩ غیر یقینیت ہے۔ فیصد غیر یقینیت معلوم کیجیے۔",
 "Percentage uncertainty = (0.1 ÷ 25.0) × 100 = 0.4%."),
], LONGA=[
("1.5", "medium", "What is dimensional analysis? State its uses, and use dimensions to check whether the equation v = u + at is homogeneous.", "جہتی تجزیہ (dimensional analysis) کیا ہے؟ اس کے استعمال بیان کیجیے، اور جہتوں کی مدد سے جانچیے کہ مساوات ⟨v = u + at⟩ ہم جہت (homogeneous) ہے یا نہیں۔",
 "Dimensional analysis expresses quantities in terms of base dimensions. Uses: to check the homogeneity of an equation, to derive relations between quantities, and to convert units. For v = u + at: [v] = [LT⁻¹], [u] = [LT⁻¹], [at] = [LT⁻²][T] = [LT⁻¹]. All terms have the same dimensions [LT⁻¹], so the equation is dimensionally homogeneous."),
("1.3", "medium", "Explain the different types of errors in measurement and how the uncertainty in a measurement is assessed.", "پیمائش میں خطاؤں کی مختلف اقسام اور پیمائش میں غیر یقینیت کا اندازہ لگانے کا طریقہ بیان کیجیے۔",
 "Errors are of two main types. Systematic errors are constant and arise from faulty instruments or method (e.g. zero error); they can be reduced by correcting the instrument. Random errors vary unpredictably (e.g. reaction time) and are reduced by taking the mean of several readings. The uncertainty in a single reading is taken as the least count of the instrument; for repeated readings it is estimated from their scatter about the mean."),
], LONGB=[
("1.2", "medium", "Describe the International System of Units (SI): its base units and derived units, giving examples.", "بین الاقوامی نظامِ اکائیات (ایس آئی) بیان کیجیے: اس کی بنیادی اور مشتق اکائیاں، مثالوں سمیت۔",
 "SI is the modern internationally agreed system of units. It has seven base units: metre (length), kilogram (mass), second (time), ampere (electric current), kelvin (temperature), mole (amount of substance) and candela (luminous intensity). Derived units are formed by combining base units, e.g. the newton (kg m s⁻²) for force, the joule (kg m² s⁻²) for energy, and the pascal (N m⁻²) for pressure."),
("1.4", "easy", "State the rules for rounding off, and round 3.6457 and 0.0821 each to three significant figures.", "اعداد کو مختصر (round off) کرنے کے اصول بیان کیجیے، اور ⟨3.6457⟩ اور ⟨0.0821⟩ کو تین تین اہم اعداد تک مختصر کیجیے۔",
 "If the digit to be dropped is less than 5, the last retained digit is unchanged; if greater than 5, it is increased by one; if exactly 5, the retained digit is made even. 3.6457 → 3.65 (3 s.f.). 0.0821 already has three significant figures → 0.0821."),
])

# ───────────────────────── Chapter 2: Scalars and Vectors ─────────────────────────
U[2] = dict(MCQ=[
("2.1", "easy", "A physical quantity that has both magnitude and direction is called a:", "وہ طبیعی مقدار جس کی مقدار اور سمت دونوں ہوں کہلاتی ہے:",
 ["vector", "scalar", "unit", "dimension"], ["ویکٹر", "اسکیلر", "اکائی", "جہت"], "Vectors need direction; scalars do not."),
("2.1", "easy", "Which one of the following is a scalar quantity?", "درج ذیل میں سے کون سی اسکیلر مقدار ہے؟",
 ["Energy", "Velocity", "Force", "Acceleration"], ["توانائی", "رفتار (ویلاسٹی)", "قوت", "اسراع"], "Energy has magnitude only."),
("2.2", "medium", "The horizontal component of a vector F making an angle θ with the x-axis is:", "⟨x⟩ محور سے زاویہ ⟨θ⟩ بناتے ہوئے ویکٹر ⟨F⟩ کا افقی جزو ہے:",
 ["F cos θ", "F sin θ", "F tan θ", "F / cos θ"], ["⟨F cos θ⟩", "⟨F sin θ⟩", "⟨F tan θ⟩", "⟨F / cos θ⟩"], "Fx = F cos θ."),
("2.4", "medium", "The scalar product of two perpendicular vectors is:", "دو عمودی ویکٹروں کا اسکیلر ضرب ہے:",
 ["zero", "maximum", "unity", "negative"], ["صفر", "زیادہ سے زیادہ", "ایک", "منفی"], "A·B = AB cos 90° = 0."),
("2.5", "medium", "The magnitude of the vector product of two parallel vectors is:", "دو متوازی ویکٹروں کے ویکٹر ضرب کی مقدار ہے:",
 ["zero", "AB", "maximum", "one"], ["صفر", "⟨AB⟩", "زیادہ سے زیادہ", "ایک"], "A×B = AB sin 0° = 0."),
("2.4", "medium", "The value of the dot product î·î is:", "⟨î·î⟩ کی قیمت ہے:",
 ["1", "0", "î", "−1"], ["⟨1⟩", "⟨0⟩", "⟨î⟩", "⟨−1⟩"], "Unit vectors: î·î = 1."),
("2.3", "medium", "Two forces of 3 N and 4 N act at right angles. Their resultant is:", "⟨3 N⟩ اور ⟨4 N⟩ کی دو قوتیں قائمہ زاویے پر عمل کرتی ہیں۔ ان کا حاصل (resultant) ہے:",
 ["5 N", "7 N", "1 N", "12 N"], ["⟨5 N⟩", "⟨7 N⟩", "⟨1 N⟩", "⟨12 N⟩"], "√(3² + 4²) = 5 N."),
], SHORT=[
("2.1", "easy", "Define scalar and vector quantities, giving two examples of each.", "اسکیلر اور ویکٹر مقداروں کی تعریف دو دو مثالوں سے کیجیے۔",
 "A scalar has magnitude only (e.g. mass, temperature, energy). A vector has both magnitude and direction (e.g. velocity, force, displacement)."),
("2.2", "medium", "What are the rectangular components of a vector? Write expressions for them.", "کسی ویکٹر کے قائمہ زاویہ اجزا (rectangular components) کیا ہیں؟ ان کے اظہار لکھیے۔",
 "A vector A making angle θ with the x-axis can be split into two mutually perpendicular components: Ax = A cos θ along the x-axis and Ay = A sin θ along the y-axis. Then A = √(Ax² + Ay²) and tan θ = Ay/Ax."),
("2.4", "medium", "Define the scalar (dot) product and state two of its properties.", "اسکیلر (ڈاٹ) ضرب کی تعریف کیجیے اور اس کی دو خصوصیات بیان کیجیے۔",
 "The scalar product A·B = AB cos θ, where θ is the angle between them; the result is a scalar. Properties: it is commutative (A·B = B·A); for perpendicular vectors it is zero; for parallel vectors it equals AB."),
("2.5", "medium", "Define the vector (cross) product and give its direction.", "ویکٹر (کراس) ضرب کی تعریف کیجیے اور اس کی سمت بتائیے۔",
 "The vector product A×B has magnitude AB sin θ and is itself a vector. Its direction is perpendicular to the plane containing A and B, given by the right-hand rule."),
("2.3", "medium", "A boy walks 3 m east and then 4 m north. Find the magnitude of his resultant displacement.", "ایک لڑکا ⟨3 m⟩ مشرق کی طرف پھر ⟨4 m⟩ شمال کی طرف چلتا ہے۔ اس کے حاصل ہٹاؤ کی مقدار معلوم کیجیے۔",
 "Resultant = √(3² + 4²) = √25 = 5 m."),
], LONGA=[
("2.2", "medium", "Define rectangular components of a vector and derive expressions for finding a vector from its components.", "کسی ویکٹر کے قائمہ زاویہ اجزا کی تعریف کیجیے اور اجزا سے ویکٹر معلوم کرنے کے اظہار اخذ کیجیے۔",
 "The rectangular components of a vector A are its projections Ax and Ay on two mutually perpendicular axes. If A makes an angle θ with the x-axis, then Ax = A cos θ and Ay = A sin θ. Conversely, the magnitude A = √(Ax² + Ay²) and the direction θ = tan⁻¹(Ay/Ax). These let any vector be replaced by, or rebuilt from, its two perpendicular components."),
("2.3", "medium", "State and explain the head-to-tail rule for the addition of vectors.", "ویکٹروں کے جمع کے لیے سر تا دم (head-to-tail) اصول بیان اور واضح کیجیے۔",
 "To add vectors by the head-to-tail rule, draw the first vector to scale; from its head draw the second vector, and so on, each new vector starting at the head of the previous one. The resultant is the single vector drawn from the tail of the first to the head of the last. Its length (to scale) gives the magnitude and the arrow gives the direction of the sum."),
], LONGB=[
("2.4", "medium", "Define the scalar product of two vectors and prove that A·B = AxBx + AyBy + AzBz.", "دو ویکٹروں کے اسکیلر ضرب کی تعریف کیجیے اور ثابت کیجیے کہ ⟨A·B = AxBx + AyBy + AzBz⟩۔",
 "The scalar product A·B = AB cos θ. Using unit vectors, î·î = ĵ·ĵ = k̂·k̂ = 1 and î·ĵ = ĵ·k̂ = k̂·î = 0. Writing A = Axî + Ayĵ + Azk̂ and B = Bxî + Byĵ + Bzk̂ and multiplying term by term, only the like terms survive, giving A·B = AxBx + AyBy + AzBz."),
("2.5", "medium", "Define the vector product and list its main properties with examples.", "ویکٹر ضرب کی تعریف کیجیے اور اس کی اہم خصوصیات مثالوں سمیت لکھیے۔",
 "The vector product A×B = AB sin θ n̂, where n̂ is a unit vector perpendicular to the plane of A and B (right-hand rule). Properties: it is not commutative (A×B = −B×A); for parallel vectors it is zero; its magnitude is maximum (AB) for perpendicular vectors; î×ĵ = k̂, ĵ×k̂ = î, k̂×î = ĵ. Example: torque τ = r×F."),
])

# ───────────────────────── Chapter 3: Motion ─────────────────────────
U[3] = dict(MCQ=[
("3.1", "easy", "The rate of change of velocity is called:", "رفتار کی تبدیلی کی شرح کہلاتی ہے:",
 ["acceleration", "speed", "displacement", "momentum"], ["اسراع", "سرعت", "ہٹاؤ", "مومینٹم"], "a = Δv/Δt."),
("3.4", "easy", "The SI unit of momentum is:", "مومینٹم کی ایس آئی اکائی ہے:",
 ["kg m s⁻¹", "kg m s⁻²", "N s⁻¹", "kg m² s⁻¹"], ["⟨kg m s⁻¹⟩", "⟨kg m s⁻²⟩", "⟨N s⁻¹⟩", "⟨kg m² s⁻¹⟩"], "p = mv."),
("3.3", "medium", "Newton's second law of motion gives the relation:", "نیوٹن کا دوسرا قانونِ حرکت یہ تعلق دیتا ہے:",
 ["F = ma", "F = mv", "F = m/a", "F = v/t"], ["⟨F = ma⟩", "⟨F = mv⟩", "⟨F = m/a⟩", "⟨F = v/t⟩"], "Force = mass × acceleration."),
("3.4", "medium", "The product of force and the time for which it acts is called:", "قوت اور اس کے عمل کے وقت کا حاصل ضرب کہلاتا ہے:",
 ["impulse", "power", "work", "energy"], ["دھکیل (امپلس)", "طاقت", "کام", "توانائی"], "Impulse = F·t = change in momentum."),
("3.6", "medium", "In a perfectly elastic collision, the quantity that is conserved along with momentum is:", "مکمل لچکدار تصادم میں مومینٹم کے ساتھ جو مقدار محفوظ رہتی ہے وہ ہے:",
 ["kinetic energy", "temperature", "mass only", "potential energy"], ["حرکی توانائی", "درجہ حرارت", "صرف کمیت", "وضعی توانائی"], "Both momentum and KE are conserved in an elastic collision."),
("3.2", "medium", "A body starts from rest and moves with acceleration 2 m s⁻² for 5 s. Its final velocity is:", "ایک جسم سکون سے شروع ہو کر ⟨2 m s⁻²⟩ اسراع سے ⟨5 s⟩ تک چلتا ہے۔ اس کی آخری رفتار ہے:",
 ["10 m s⁻¹", "7 m s⁻¹", "2.5 m s⁻¹", "25 m s⁻¹"], ["⟨10 m s⁻¹⟩", "⟨7 m s⁻¹⟩", "⟨2.5 m s⁻¹⟩", "⟨25 m s⁻¹⟩"], "v = u + at = 0 + 2×5 = 10 m s⁻¹."),
], SHORT=[
("3.3", "easy", "State Newton's three laws of motion.", "نیوٹن کے تینوں قوانینِ حرکت بیان کیجیے۔",
 "First law: a body stays at rest or in uniform motion unless acted on by a net force. Second law: the net force equals the rate of change of momentum, F = ma. Third law: to every action there is an equal and opposite reaction."),
("3.4", "medium", "Define momentum and impulse, and state the relation between them.", "مومینٹم اور امپلس کی تعریف کیجیے اور ان کے درمیان تعلق بیان کیجیے۔",
 "Momentum p = mv is the product of mass and velocity. Impulse is the product of force and the time it acts, F·t. By Newton's second law, impulse equals the change in momentum: F·t = Δp = m(v − u)."),
("3.5", "medium", "State the law of conservation of linear momentum.", "خطی مومینٹم کے بقا کا قانون بیان کیجیے۔",
 "For an isolated system (no external force), the total linear momentum before an interaction equals the total linear momentum after it: m₁u₁ + m₂u₂ = m₁v₁ + m₂v₂."),
("3.6", "medium", "Differentiate between elastic and inelastic collisions.", "لچکدار اور غیر لچکدار تصادم میں فرق کیجیے۔",
 "In an elastic collision both momentum and kinetic energy are conserved and the bodies separate after impact. In an inelastic collision momentum is conserved but some kinetic energy changes to heat/sound; in a perfectly inelastic collision the bodies stick together."),
("3.2", "medium", "A car moving at 20 m s⁻¹ is brought to rest in 4 s. Find its acceleration.", "⟨20 m s⁻¹⟩ سے چلتی ہوئی گاڑی ⟨4 s⟩ میں رک جاتی ہے۔ اس کا اسراع معلوم کیجیے۔",
 "a = (v − u)/t = (0 − 20)/4 = −5 m s⁻². The negative sign shows deceleration."),
], LONGA=[
("3.3", "medium", "State Newton's second law of motion and derive F = ma from the rate of change of momentum.", "نیوٹن کا دوسرا قانونِ حرکت بیان کیجیے اور مومینٹم کی تبدیلی کی شرح سے ⟨F = ma⟩ اخذ کیجیے۔",
 "Newton's second law: the net force on a body equals the rate of change of its momentum. If a force F acts on mass m for time t, changing its velocity from u to v, the momentum changes from mu to mv. Rate of change of momentum = (mv − mu)/t = m(v − u)/t = ma, since a = (v − u)/t. Taking the constant of proportionality as 1 in SI units, F = ma."),
("3.5", "medium", "State and prove the law of conservation of momentum for two bodies colliding head-on.", "دو جسموں کے سامنے سے تصادم کے لیے مومینٹم کے بقا کا قانون بیان اور ثابت کیجیے۔",
 "Two bodies of masses m₁, m₂ moving with velocities u₁, u₂ collide and move off with v₁, v₂. During impact each exerts an equal and opposite force on the other (Newton's third law) for the same time t, so the impulses are equal and opposite: m₁(v₁ − u₁) = −m₂(v₂ − u₂). Rearranging, m₁u₁ + m₂u₂ = m₁v₁ + m₂v₂, i.e. total momentum before = total momentum after."),
], LONGB=[
("3.2", "medium", "Derive the three equations of motion for uniformly accelerated motion.", "یکساں اسراعی حرکت کے لیے حرکت کی تینوں مساوات اخذ کیجیے۔",
 "For uniform acceleration a, with initial velocity u and final velocity v after time t: (1) a = (v − u)/t gives v = u + at. (2) Distance = average velocity × time = ½(u + v)t; substituting v gives S = ut + ½at². (3) Eliminating t between these two gives v² = u² + 2aS. These are the three equations of uniformly accelerated motion."),
("3.6", "medium", "For a one-dimensional elastic collision of two bodies, show that the relative velocity of approach equals the relative velocity of separation.", "دو جسموں کے یک جہتی لچکدار تصادم کے لیے ثابت کیجیے کہ قربت کی اضافی رفتار علیحدگی کی اضافی رفتار کے برابر ہوتی ہے۔",
 "Conservation of momentum gives m₁u₁ + m₂u₂ = m₁v₁ + m₂v₂. Conservation of kinetic energy gives ½m₁u₁² + ½m₂u₂² = ½m₁v₁² + ½m₂v₂². Dividing the energy equation (after grouping m₁ and m₂ terms) by the momentum equation leads to u₁ + v₁ = u₂ + v₂, i.e. u₁ − u₂ = v₂ − v₁. So the relative velocity of approach (u₁ − u₂) equals the relative velocity of separation (v₂ − v₁)."),
])

# ───────────────────────── Chapter 4: Motion in Two Dimensions ─────────────────────────
U[4] = dict(MCQ=[
("4.1", "easy", "At the highest point of its path, the vertical component of a projectile's velocity is:", "اپنے راستے کے بلند ترین نقطے پر پراجیکٹائل کی عمودی رفتار کا جزو ہوتا ہے:",
 ["zero", "maximum", "equal to g", "equal to u"], ["صفر", "زیادہ سے زیادہ", "⟨g⟩ کے برابر", "⟨u⟩ کے برابر"], "Vertical velocity is momentarily zero at the top."),
("4.1", "medium", "A projectile has maximum range when it is projected at an angle of:", "پراجیکٹائل کی رینج زیادہ سے زیادہ ہوتی ہے جب اسے اس زاویے پر پھینکا جائے:",
 ["45°", "30°", "60°", "90°"], ["⟨45°⟩", "⟨30°⟩", "⟨60°⟩", "⟨90°⟩"], "R = u² sin 2θ / g is maximum at 2θ = 90°."),
("4.2", "easy", "In uniform circular motion the speed is constant but the body still accelerates because its:", "یکساں دائروی حرکت میں سرعت مستقل ہوتی ہے مگر جسم پھر بھی اسراع رکھتا ہے کیونکہ اس کی:",
 ["direction changes", "mass changes", "speed changes", "weight changes"], ["سمت بدلتی ہے", "کمیت بدلتی ہے", "سرعت بدلتی ہے", "وزن بدلتا ہے"], "Velocity changes in direction, so there is acceleration."),
("4.3", "medium", "The centripetal acceleration of a body moving in a circle of radius r with speed v is:", "⟨r⟩ نصف قطر کے دائرے میں ⟨v⟩ سرعت سے حرکت کرتے جسم کا مرکز مائل اسراع ہے:",
 ["v²/r", "v/r", "vr", "v²r"], ["⟨v²/r⟩", "⟨v/r⟩", "⟨vr⟩", "⟨v²r⟩"], "a = v²/r directed to the centre."),
("4.3", "medium", "The force that keeps a body moving in a circular path is directed:", "جسم کو دائروی راستے پر حرکت دینے والی قوت کی سمت ہوتی ہے:",
 ["towards the centre", "away from the centre", "along the tangent", "vertically down"], ["مرکز کی طرف", "مرکز سے دور", "مماس کے ساتھ", "عمودی نیچے"], "Centripetal force points to the centre."),
("4.3", "medium", "A 2 kg body moves in a circle of radius 0.5 m at 3 m s⁻¹. The centripetal force is:", "⟨2 kg⟩ کا جسم ⟨0.5 m⟩ نصف قطر کے دائرے میں ⟨3 m s⁻¹⟩ سے حرکت کرتا ہے۔ مرکز مائل قوت ہے:",
 ["36 N", "12 N", "6 N", "18 N"], ["⟨36 N⟩", "⟨12 N⟩", "⟨6 N⟩", "⟨18 N⟩"], "F = mv²/r = 2×9/0.5 = 36 N."),
], SHORT=[
("4.1", "easy", "What is projectile motion? Give one example.", "پراجیکٹائل حرکت کیا ہے؟ ایک مثال دیجیے۔",
 "Projectile motion is the two-dimensional motion of a body thrown near the Earth's surface under gravity alone, following a parabolic path. Example: a ball thrown at an angle, or a shell fired from a gun."),
("4.1", "medium", "Write expressions for the time of flight and horizontal range of a projectile.", "پراجیکٹائل کے وقتِ پرواز (time of flight) اور افقی رینج کے اظہار لکھیے۔",
 "Time of flight T = 2u sin θ / g. Horizontal range R = u² sin 2θ / g, where u is the launch speed and θ the angle of projection."),
("4.2", "medium", "Define angular displacement and angular velocity, and give their units.", "زاویائی ہٹاؤ اور زاویائی رفتار کی تعریف اور ان کی اکائیاں بتائیے۔",
 "Angular displacement is the angle swept by the radius line, measured in radians. Angular velocity ω is the rate of change of angular displacement, ω = Δθ/Δt, measured in radian per second (rad s⁻¹)."),
("4.3", "medium", "Define centripetal force and centripetal acceleration.", "مرکز مائل قوت اور مرکز مائل اسراع کی تعریف کیجیے۔",
 "Centripetal acceleration is the acceleration directed towards the centre that keeps a body on a circular path, a = v²/r. Centripetal force is the net force producing this acceleration, F = mv²/r, also directed to the centre."),
("4.1", "medium", "A ball is thrown horizontally. Explain why its horizontal velocity stays constant while its vertical velocity increases.", "ایک گیند افقی طور پر پھینکی جاتی ہے۔ وضاحت کیجیے کہ اس کی افقی رفتار مستقل کیوں رہتی ہے جبکہ عمودی رفتار بڑھتی ہے۔",
 "The two motions are independent. There is no horizontal force (ignoring air resistance), so the horizontal velocity is unchanged. Gravity acts vertically downward, so the vertical velocity increases steadily at g."),
], LONGA=[
("4.1", "medium", "Define projectile motion and derive expressions for its maximum height and horizontal range.", "پراجیکٹائل حرکت کی تعریف کیجیے اور اس کی زیادہ سے زیادہ بلندی اور افقی رینج کے اظہار اخذ کیجیے۔",
 "A projectile launched with speed u at angle θ has horizontal component u cos θ (constant) and vertical component u sin θ (acted on by g). Maximum height is reached when the vertical velocity is zero: using v² = u² − 2gH with v = 0, H = u² sin²θ / (2g). The time of flight T = 2u sin θ / g, and the range R = horizontal speed × T = u cos θ × 2u sin θ / g = u² sin 2θ / g. R is maximum at θ = 45°."),
("4.2", "medium", "Explain uniform circular motion and derive the expression for centripetal acceleration a = v²/r.", "یکساں دائروی حرکت کی وضاحت کیجیے اور مرکز مائل اسراع ⟨a = v²/r⟩ کا اظہار اخذ کیجیے۔",
 "In uniform circular motion a body moves in a circle at constant speed; its velocity changes direction continuously, so it is accelerated towards the centre. In a small time Δt the velocity vector turns through the same angle Δθ as the radius. From the similar triangles of the position and velocity vectors, Δv/v = Δs/r. Dividing by Δt: Δv/Δt = (v/r)(Δs/Δt) = v·v/r. Hence the centripetal acceleration a = v²/r, directed towards the centre."),
], LONGB=[
("4.3", "medium", "Define centripetal force and derive F = mv²/r. Give two everyday examples of it.", "مرکز مائل قوت کی تعریف کیجیے اور ⟨F = mv²/r⟩ اخذ کیجیے۔ اس کی دو روزمرہ مثالیں دیجیے۔",
 "Centripetal force is the net inward force that keeps a body of mass m moving on a circular path of radius r. Since the body has a centripetal acceleration a = v²/r directed to the centre, by Newton's second law F = ma = mv²/r. Examples: the tension in a string whirling a stone in a circle; the friction between tyres and road that lets a car turn a bend; gravity holding a satellite in orbit."),
("4.1", "medium", "A ball is projected at 20 m s⁻¹ at 30° to the horizontal (g = 10 m s⁻²). Find its time of flight, maximum height and range.", "ایک گیند ⟨20 m s⁻¹⟩ سے افق سے ⟨30°⟩ پر پھینکی جاتی ہے (⟨g = 10 m s⁻²⟩)۔ اس کا وقتِ پرواز، زیادہ سے زیادہ بلندی اور رینج معلوم کیجیے۔",
 "u sin θ = 20 × 0.5 = 10 m s⁻¹; u cos θ = 20 × 0.866 = 17.3 m s⁻¹. Time of flight T = 2u sin θ / g = 20/10 = 2 s. Maximum height H = (u sin θ)²/(2g) = 100/20 = 5 m. Range R = u² sin 2θ / g = 400 × sin 60° / 10 = 400 × 0.866 / 10 = 34.6 m."),
])

# ───────────────────────── Chapter 5: Torque, Angular Momentum and Equilibrium ─────────────────────────
U[5] = dict(MCQ=[
("5.1", "easy", "The turning effect of a force about a point is called:", "کسی نقطے کے گرد قوت کے گھمانے کے اثر کو کہتے ہیں:",
 ["torque", "momentum", "impulse", "power"], ["ٹارک", "مومینٹم", "امپلس", "طاقت"], "Torque = force × moment arm."),
("5.1", "easy", "The SI unit of torque is:", "ٹارک کی ایس آئی اکائی ہے:",
 ["N m", "N", "J", "N s"], ["⟨N m⟩", "⟨N⟩", "⟨J⟩", "⟨N s⟩"], "τ = r × F, unit newton metre."),
("5.2", "medium", "Two equal and opposite parallel forces not acting along the same line form a:", "دو مساوی اور مخالف متوازی قوتیں جو ایک ہی خط پر نہ ہوں بناتی ہیں:",
 ["couple", "resultant force", "single force", "zero torque"], ["جوڑا (کپل)", "حاصل قوت", "واحد قوت", "صفر ٹارک"], "Such a pair is a couple, producing pure rotation."),
("5.3", "medium", "A body is in complete equilibrium when the resultant force and the resultant:", "کوئی جسم مکمل توازن میں ہوتا ہے جب حاصل قوت اور حاصل:",
 ["torque are both zero", "velocity is zero", "mass is zero", "weight is zero"], ["ٹارک دونوں صفر ہوں", "رفتار صفر ہو", "کمیت صفر ہو", "وزن صفر ہو"], "First and second conditions of equilibrium."),
("5.4", "medium", "The angular momentum of a body is given by:", "کسی جسم کا زاویائی مومینٹم دیا جاتا ہے:",
 ["L = Iω", "L = mv", "L = Fr", "L = ½Iω²"], ["⟨L = Iω⟩", "⟨L = mv⟩", "⟨L = Fr⟩", "⟨L = ½Iω²⟩"], "Angular momentum = moment of inertia × angular velocity."),
("5.1", "medium", "A force of 20 N acts at the end of a spanner 0.25 m long, perpendicular to it. The torque is:", "⟨20 N⟩ قوت ⟨0.25 m⟩ لمبے پانے کے سرے پر عمودی عمل کرتی ہے۔ ٹارک ہے:",
 ["5 N m", "80 N m", "0.0125 N m", "20 N m"], ["⟨5 N m⟩", "⟨80 N m⟩", "⟨0.0125 N m⟩", "⟨20 N m⟩"], "τ = F × r = 20 × 0.25 = 5 N m."),
], SHORT=[
("5.1", "easy", "Define torque. On what factors does it depend?", "ٹارک کی تعریف کیجیے۔ یہ کن عوامل پر منحصر ہے؟",
 "Torque is the turning effect of a force about a point or axis, τ = F × moment arm (τ = rF sin θ). It depends on the magnitude of the force and the perpendicular distance of its line of action from the axis."),
("5.2", "medium", "What is a couple? Write an expression for its torque.", "جوڑا (couple) کیا ہے؟ اس کے ٹارک کا اظہار لکھیے۔",
 "A couple is a pair of equal, opposite, parallel forces whose lines of action do not coincide; it produces only rotation. Its torque = one force × the perpendicular distance between the forces, τ = F × d."),
("5.3", "easy", "State the two conditions of equilibrium.", "توازن کی دو شرائط بیان کیجیے۔",
 "First condition: the vector sum of all forces acting on the body is zero (ΣF = 0). Second condition: the sum of all torques about any point is zero (Στ = 0)."),
("5.3", "medium", "Differentiate between stable and unstable equilibrium.", "پائیدار (stable) اور ناپائیدار (unstable) توازن میں فرق کیجیے۔",
 "In stable equilibrium a body returns to its original position after a slight displacement (its centre of gravity rises when disturbed). In unstable equilibrium it moves further away (its centre of gravity falls when disturbed)."),
("5.4", "medium", "Define angular momentum and state its unit.", "زاویائی مومینٹم کی تعریف کیجیے اور اس کی اکائی بتائیے۔",
 "Angular momentum is the quantity of rotational motion of a body, L = Iω (moment of inertia × angular velocity), or L = mvr for a particle. Its SI unit is kg m² s⁻¹ (equivalently J s)."),
], LONGA=[
("5.3", "medium", "State the two conditions of equilibrium and explain them with an example.", "توازن کی دو شرائط بیان کیجیے اور ایک مثال سے ان کی وضاحت کیجیے۔",
 "For a body to be in equilibrium two conditions must hold. The first (translational) condition is that the resultant of all forces is zero, ΣFx = 0 and ΣFy = 0, so the body has no linear acceleration. The second (rotational) condition is that the resultant torque about any point is zero, Στ = 0, so there is no angular acceleration. Example: a uniform ladder resting against a wall is in equilibrium because the forces (weight, normal reactions, friction) balance and their torques about any point cancel."),
("5.1", "medium", "Define torque and explain its dependence on force and moment arm with a diagram in words.", "ٹارک کی تعریف کیجیے اور قوت اور بازوئے عزم (moment arm) پر اس کے انحصار کی وضاحت کیجیے۔",
 "Torque measures the turning effect of a force about an axis. If a force F acts at a point whose position vector from the axis is r, making angle θ with F, then τ = rF sin θ; the factor r sin θ is the moment arm — the perpendicular distance from the axis to the line of action of the force. Torque is largest when the force acts perpendicular to r (θ = 90°) and zero when the force passes through the axis (θ = 0). This is why a door opens most easily when pushed at its outer edge, at right angles to it."),
], LONGB=[
("5.4", "medium", "State the law of conservation of angular momentum and give two examples.", "زاویائی مومینٹم کے بقا کا قانون بیان کیجیے اور دو مثالیں دیجیے۔",
 "If no net external torque acts on a system, its total angular momentum remains constant: Iω = constant. So if the moment of inertia decreases, the angular velocity increases, and vice versa. Examples: an ice-skater spins faster when she pulls her arms in (I decreases, ω increases); a diver curls up to somersault faster and stretches out to slow the spin before entering the water."),
("5.1", "medium", "A uniform metre rule is pivoted at its centre. A 2 N weight hangs at the 30 cm mark. Where must a 1 N weight be hung to balance it? (Principle of moments.)", "ایک یکساں میٹر رول اپنے مرکز پر معلق ہے۔ ⟨2 N⟩ وزن ⟨30 cm⟩ کے نشان پر لٹکایا گیا ہے۔ ⟨1 N⟩ وزن کہاں لٹکایا جائے کہ یہ متوازن ہو؟ (اصولِ عزم)",
 "The pivot is at the 50 cm mark. Anticlockwise moment of the 2 N weight = 2 N × (50 − 30) cm = 2 × 20 = 40 N cm. By the principle of moments, the clockwise moment of the 1 N weight must also be 40 N cm, so its distance from the pivot = 40 ÷ 1 = 40 cm. It must therefore hang at the (50 + 40) = 90 cm mark."),
])

# ───────────────────────── Chapter 6: Gravitation ─────────────────────────
U[6] = dict(MCQ=[
("6.1", "easy", "According to Newton's law of gravitation, the force between two masses is proportional to:", "نیوٹن کے قانونِ ثقل کے مطابق دو کمیتوں کے درمیان قوت متناسب ہے:",
 ["product of masses", "sum of masses", "difference of masses", "ratio of masses"], ["کمیتوں کے حاصل ضرب کے", "کمیتوں کے مجموعے کے", "کمیتوں کے فرق کے", "کمیتوں کی نسبت کے"], "F = Gm₁m₂/r²."),
("6.1", "medium", "The gravitational force between two bodies becomes one-fourth when the distance between them is:", "دو جسموں کے درمیان ثقلی قوت چوتھائی ہو جاتی ہے جب ان کے درمیان فاصلہ:",
 ["doubled", "halved", "tripled", "unchanged"], ["دگنا کر دیا جائے", "آدھا کر دیا جائے", "تین گنا کر دیا جائے", "برقرار رہے"], "F ∝ 1/r²; doubling r makes F one-fourth."),
("6.2", "easy", "The value of g at the surface of the Earth is about:", "زمین کی سطح پر ⟨g⟩ کی قیمت تقریباً ہے:",
 ["9.8 m s⁻²", "6.4 m s⁻²", "11 m s⁻²", "3.0 m s⁻²"], ["⟨9.8 m s⁻²⟩", "⟨6.4 m s⁻²⟩", "⟨11 m s⁻²⟩", "⟨3.0 m s⁻²⟩"], "Standard gravity ≈ 9.8 m s⁻²."),
("6.2", "medium", "As we go higher above the Earth's surface, the value of g:", "جیسے جیسے ہم زمین کی سطح سے اوپر جاتے ہیں، ⟨g⟩ کی قیمت:",
 ["decreases", "increases", "stays constant", "becomes zero at once"], ["کم ہوتی ہے", "بڑھتی ہے", "مستقل رہتی ہے", "فوراً صفر ہو جاتی ہے"], "g = GM/(R+h)² decreases with height."),
("6.4", "medium", "The minimum orbital speed of a satellite close to the Earth's surface is about:", "زمین کی سطح کے قریب سیارچے کی کم از کم مداری رفتار تقریباً ہے:",
 ["8 km s⁻¹", "3 km s⁻¹", "11 km s⁻¹", "2 km s⁻¹"], ["⟨8 km s⁻¹⟩", "⟨3 km s⁻¹⟩", "⟨11 km s⁻¹⟩", "⟨2 km s⁻¹⟩"], "Orbital speed near Earth ≈ 7.9 km s⁻¹."),
("6.3", "medium", "A geostationary satellite completes one orbit of the Earth in:", "جیو سٹیشنری سیارچہ زمین کے گرد ایک چکر مکمل کرتا ہے:",
 ["24 hours", "1 hour", "12 hours", "365 days"], ["⟨24⟩ گھنٹوں میں", "⟨1⟩ گھنٹے میں", "⟨12⟩ گھنٹوں میں", "⟨365⟩ دنوں میں"], "Its period matches the Earth's rotation (about 24 h)."),
], SHORT=[
("6.1", "easy", "State Newton's law of universal gravitation and write its mathematical form.", "نیوٹن کا عالمگیر قانونِ ثقل بیان کیجیے اور اس کی ریاضیاتی صورت لکھیے۔",
 "Every two bodies attract each other with a force directly proportional to the product of their masses and inversely proportional to the square of the distance between their centres: F = G m₁m₂ / r², where G is the universal gravitational constant."),
("6.2", "medium", "How does the value of g vary with altitude and with depth?", "⟨g⟩ کی قیمت بلندی اور گہرائی کے ساتھ کیسے بدلتی ہے؟",
 "With altitude h above the surface, g = GM/(R+h)², so g decreases as we go higher. With depth below the surface g also decreases, becoming zero at the centre of the Earth."),
("6.3", "medium", "What is a geostationary satellite? Give one of its uses.", "جیو سٹیشنری سیارچہ کیا ہے؟ اس کا ایک استعمال بتائیے۔",
 "A geostationary satellite orbits the Earth above the equator with a period of about 24 hours, so it appears fixed over one point of the Earth. It is used for communication, TV broadcasting and weather observation."),
("6.4", "medium", "Derive an expression for the orbital speed of a satellite close to the Earth.", "زمین کے قریب سیارچے کی مداری رفتار کا اظہار اخذ کیجیے۔",
 "For a satellite of mass m in a circular orbit of radius r, gravity provides the centripetal force: GMm/r² = mv²/r, so v = √(GM/r). Close to the surface r ≈ R and GM = gR², giving v = √(gR) ≈ 7.9 km s⁻¹."),
("6.1", "medium", "Define the gravitational constant G and give its SI unit.", "ثقلی مستقل ⟨G⟩ کی تعریف کیجیے اور اس کی ایس آئی اکائی بتائیے۔",
 "G is the force of attraction between two unit masses placed a unit distance apart. From F = Gm₁m₂/r², G = Fr²/(m₁m₂); its SI unit is N m² kg⁻² and its value is 6.67 × 10⁻¹¹ N m² kg⁻²."),
], LONGA=[
("6.1", "medium", "State Newton's law of gravitation and use it to find an expression for the mass of the Earth.", "نیوٹن کا قانونِ ثقل بیان کیجیے اور اس کی مدد سے زمین کی کمیت کا اظہار معلوم کیجیے۔",
 "Newton's law: F = G m₁m₂ / r². For a body of mass m on the Earth's surface, the gravitational force is its weight: mg = GMm/R², where M is the Earth's mass and R its radius. Cancelling m gives g = GM/R², so M = gR²/G. Putting g = 9.8 m s⁻², R = 6.4 × 10⁶ m and G = 6.67 × 10⁻¹¹ gives M ≈ 6 × 10²⁴ kg."),
("6.2", "medium", "Explain how the value of g changes with altitude and derive the relation g_h = g R²/(R+h)².", "⟨g⟩ کی قیمت بلندی کے ساتھ کیسے بدلتی ہے، وضاحت کیجیے اور تعلق ⟨g_h = g R²/(R+h)²⟩ اخذ کیجیے۔",
 "At the surface g = GM/R². At height h the distance from the centre is (R+h), so g_h = GM/(R+h)². Dividing, g_h/g = R²/(R+h)², hence g_h = g R²/(R+h)². Since (R+h) > R, g_h < g: gravity weakens with altitude. For small h this gives the approximate decrease g_h ≈ g(1 − 2h/R)."),
], LONGB=[
("6.4", "medium", "What is meant by weightlessness? Explain why an astronaut in an orbiting spacecraft feels weightless.", "بے وزنی (weightlessness) سے کیا مراد ہے؟ وضاحت کیجیے کہ مدار میں گردش کرتے خلائی جہاز میں خلا باز بے وزن کیوں محسوس کرتا ہے۔",
 "Apparent weight is the force a surface exerts on a body (the normal reaction). In an orbiting spacecraft both the astronaut and the craft are in free fall towards the Earth with the same acceleration g, so the floor presses on the astronaut with no reaction force. With zero normal reaction the astronaut feels weightless, even though gravity is still acting and provides the centripetal force for the orbit."),
("6.4", "medium", "A satellite orbits the Earth at a height where g = 9.0 m s⁻² and the orbital radius is 6.9 × 10⁶ m. Find its orbital speed.", "ایک سیارچہ زمین کے گرد ایسی بلندی پر گردش کرتا ہے جہاں ⟨g = 9.0 m s⁻²⟩ اور مداری نصف قطر ⟨6.9 × 10⁶ m⟩ ہے۔ اس کی مداری رفتار معلوم کیجیے۔",
 "Gravity supplies the centripetal force, so v = √(g r) = √(9.0 × 6.9 × 10⁶) = √(6.21 × 10⁷) ≈ 7.9 × 10³ m s⁻¹ ≈ 7.9 km s⁻¹."),
])

# ───────────────────────── Chapter 7: Work, Power and Energy ─────────────────────────
U[7] = dict(MCQ=[
("7.1", "easy", "Work is done when a force produces:", "کام تب ہوتا ہے جب قوت پیدا کرے:",
 ["displacement in its direction", "only heat", "no motion", "sound"], ["اپنی سمت میں ہٹاؤ", "صرف حرارت", "کوئی حرکت نہیں", "آواز"], "W = F·d cos θ; needs displacement."),
("7.1", "easy", "The SI unit of work and energy is the:", "کام اور توانائی کی ایس آئی اکائی ہے:",
 ["joule", "watt", "newton", "pascal"], ["جول", "واٹ", "نیوٹن", "پاسکل"], "1 joule = 1 N m."),
("7.2", "easy", "The rate of doing work is called:", "کام کرنے کی شرح کہلاتی ہے:",
 ["power", "energy", "force", "momentum"], ["طاقت", "توانائی", "قوت", "مومینٹم"], "Power = work ÷ time."),
("7.3", "medium", "The kinetic energy of a body of mass m moving with speed v is:", "⟨m⟩ کمیت کے ⟨v⟩ سرعت سے حرکت کرتے جسم کی حرکی توانائی ہے:",
 ["½mv²", "mv", "mgh", "mv²"], ["⟨½mv²⟩", "⟨mv⟩", "⟨mgh⟩", "⟨mv²⟩"], "KE = ½mv²."),
("7.1", "medium", "Work done by a force is zero when the angle between force and displacement is:", "قوت کا کیا ہوا کام صفر ہوتا ہے جب قوت اور ہٹاؤ کے درمیان زاویہ ہو:",
 ["90°", "0°", "45°", "180°"], ["⟨90°⟩", "⟨0°⟩", "⟨45°⟩", "⟨180°⟩"], "W = Fd cos 90° = 0."),
("7.2", "medium", "A machine does 600 J of work in 4 s. Its power is:", "ایک مشین ⟨4 s⟩ میں ⟨600 J⟩ کام کرتی ہے۔ اس کی طاقت ہے:",
 ["150 W", "2400 W", "604 W", "15 W"], ["⟨150 W⟩", "⟨2400 W⟩", "⟨604 W⟩", "⟨15 W⟩"], "P = W/t = 600/4 = 150 W."),
], SHORT=[
("7.1", "easy", "Define work and write its expression. When is the work done zero?", "کام کی تعریف اور اظہار لکھیے۔ کام کب صفر ہوتا ہے؟",
 "Work is done when a force moves its point of application through a distance: W = F d cos θ, where θ is the angle between the force and the displacement. Work is zero when there is no displacement, or when the force is perpendicular to the displacement (θ = 90°)."),
("7.2", "easy", "Define power and give its units.", "طاقت کی تعریف اور اکائیاں بتائیے۔",
 "Power is the rate of doing work (or the rate of transfer of energy): P = W/t. Its SI unit is the watt (1 W = 1 J s⁻¹); a larger unit is the kilowatt, and the horsepower (1 hp ≈ 746 W)."),
("7.3", "medium", "Define kinetic and potential energy with one example of each.", "حرکی اور وضعی توانائی کی تعریف ایک ایک مثال سے کیجیے۔",
 "Kinetic energy is the energy of a body due to its motion, KE = ½mv² (e.g. a moving car). Potential energy is the energy due to a body's position or state, e.g. gravitational PE = mgh of a raised object."),
("7.4", "medium", "State the work-energy principle.", "کام-توانائی اصول (work-energy principle) بیان کیجیے۔",
 "The work done by the net force on a body equals the change in its kinetic energy: W = ΔKE = ½mv² − ½mu²."),
("7.3", "medium", "A 2 kg ball is raised 5 m. Find its gain in potential energy (g = 10 m s⁻²).", "⟨2 kg⟩ کی گیند ⟨5 m⟩ اوپر اٹھائی جاتی ہے۔ اس کی وضعی توانائی میں اضافہ معلوم کیجیے (⟨g = 10 m s⁻²⟩)۔",
 "PE = mgh = 2 × 10 × 5 = 100 J."),
], LONGA=[
("7.3", "medium", "Derive an expression for the kinetic energy of a moving body (KE = ½mv²).", "حرکت پذیر جسم کی حرکی توانائی (⟨KE = ½mv²⟩) کا اظہار اخذ کیجیے۔",
 "Kinetic energy equals the work needed to bring a body of mass m from rest to speed v. A constant force F acting through distance S does work W = FS = maS. Using v² = u² + 2aS with u = 0, aS = v²/2. Therefore W = m(v²/2) = ½mv². This work is stored as the body's kinetic energy, KE = ½mv²."),
("7.5", "medium", "State the law of conservation of energy and illustrate it for a freely falling body.", "توانائی کے بقا کا قانون بیان کیجیے اور آزادانہ گرتے جسم کے لیے اس کی وضاحت کیجیے۔",
 "The law of conservation of energy states that energy can neither be created nor destroyed, only changed from one form to another; the total energy of an isolated system is constant. For a body falling from height h: at the top it has PE = mgh and no KE. As it falls, PE changes into KE; at any point the sum (PE + KE) stays equal to mgh. Just before hitting the ground all the PE has become KE = ½mv² = mgh."),
], LONGB=[
("7.2", "medium", "Define power and show that power can be written as P = F v.", "طاقت کی تعریف کیجیے اور ثابت کیجیے کہ طاقت کو ⟨P = F v⟩ لکھا جا سکتا ہے۔",
 "Power is the rate of doing work, P = W/t. If a constant force F moves a body through displacement d in its own direction, the work done is W = F d, so P = F d / t. Since d/t is the speed v of the body, P = F v. Thus the power delivered by a force equals the product of the force and the velocity of its point of application."),
("7.4", "medium", "A 1000 kg car accelerates from 10 m s⁻¹ to 20 m s⁻¹. Using the work-energy principle, find the work done by the engine.", "⟨1000 kg⟩ کی گاڑی ⟨10 m s⁻¹⟩ سے ⟨20 m s⁻¹⟩ تک اسراع پکڑتی ہے۔ کام-توانائی اصول سے انجن کا کیا ہوا کام معلوم کیجیے۔",
 "Work done = change in kinetic energy = ½m(v² − u²) = ½ × 1000 × (20² − 10²) = 500 × (400 − 100) = 500 × 300 = 150000 J = 1.5 × 10⁵ J."),
])

# ───────────────────────── Chapter 8: Wave Motion and Sound ─────────────────────────
U[8] = dict(MCQ=[
("8.1", "easy", "A wave in which the particles vibrate perpendicular to the direction of travel is a:", "وہ موج جس میں ذرات سفر کی سمت کے عمودی مرتعش ہوں کہلاتی ہے:",
 ["transverse wave", "longitudinal wave", "sound wave", "matter wave"], ["مستعرض (ٹرانسورس) موج", "طولی (لانگیچوڈینل) موج", "صوتی موج", "مادی موج"], "Particle vibration ⟂ propagation = transverse."),
("8.1", "easy", "Sound waves in air are:", "ہوا میں صوتی امواج ہوتی ہیں:",
 ["longitudinal", "transverse", "electromagnetic", "stationary only"], ["طولی", "مستعرض", "برقناطیسی", "صرف ساکن"], "Air carries sound as compressions and rarefactions (longitudinal)."),
("8.2", "medium", "The relation between speed v, frequency f and wavelength λ of a wave is:", "موج کی سرعت ⟨v⟩، تعدد ⟨f⟩ اور طولِ موج ⟨λ⟩ کے درمیان تعلق ہے:",
 ["v = f λ", "v = f / λ", "v = λ / f", "v = f + λ"], ["⟨v = f λ⟩", "⟨v = f / λ⟩", "⟨v = λ / f⟩", "⟨v = f + λ⟩"], "Wave equation v = fλ."),
("8.3", "easy", "The pitch of a sound depends on its:", "آواز کا پچ (pitch) منحصر ہے اس کے:",
 ["frequency", "amplitude", "speed", "medium only"], ["تعدد پر", "سعت (amplitude) پر", "سرعت پر", "صرف میڈیم پر"], "Higher frequency = higher pitch."),
("8.5", "medium", "The periodic rise and fall in the loudness of sound from two nearly equal frequencies is called:", "دو تقریباً مساوی تعددوں سے آواز کی بلندی میں باقاعدہ کمی بیشی کہلاتی ہے:",
 ["beats", "echo", "resonance", "interference of light"], ["بیٹس (beats)", "گونج (echo)", "ریزونینس", "روشنی کی مداخلت"], "Beats arise from close frequencies."),
("8.2", "medium", "A wave has frequency 500 Hz and wavelength 0.68 m. Its speed is:", "ایک موج کا تعدد ⟨500 Hz⟩ اور طولِ موج ⟨0.68 m⟩ ہے۔ اس کی سرعت ہے:",
 ["340 m s⁻¹", "735 m s⁻¹", "500 m s⁻¹", "68 m s⁻¹"], ["⟨340 m s⁻¹⟩", "⟨735 m s⁻¹⟩", "⟨500 m s⁻¹⟩", "⟨68 m s⁻¹⟩"], "v = fλ = 500 × 0.68 = 340 m s⁻¹."),
], SHORT=[
("8.1", "easy", "Differentiate between transverse and longitudinal waves with one example of each.", "مستعرض اور طولی امواج میں فرق ایک ایک مثال سے کیجیے۔",
 "In a transverse wave the particles vibrate perpendicular to the direction of travel (e.g. waves on a string, light). In a longitudinal wave the particles vibrate along the direction of travel, forming compressions and rarefactions (e.g. sound in air)."),
("8.2", "easy", "Define frequency, wavelength and time period of a wave.", "موج کے تعدد، طولِ موج اور وقفہ (time period) کی تعریف کیجیے۔",
 "Frequency f is the number of waves passing a point per second (hertz). Wavelength λ is the distance between two consecutive identical points (e.g. crest to crest). Time period T is the time for one complete wave; T = 1/f."),
("8.3", "medium", "What is the difference between pitch and loudness of a sound?", "آواز کے پچ اور بلندی (loudness) میں کیا فرق ہے؟",
 "Pitch is how high or low a sound seems and depends on its frequency. Loudness is how strong the sound seems and depends mainly on the amplitude (and intensity) of the wave."),
("8.4", "medium", "On what factors does the speed of sound in a gas depend?", "گیس میں آواز کی سرعت کن عوامل پر منحصر ہے؟",
 "The speed of sound in a gas increases with temperature and depends on the nature of the gas (its density and elasticity). It is greater in less dense gases and rises by about 0.6 m s⁻¹ for each 1 °C rise in air temperature. It does not depend on pressure if temperature is fixed."),
("8.5", "medium", "What is resonance? Give one example.", "ریزونینس (گونج) کیا ہے؟ ایک مثال دیجیے۔",
 "Resonance occurs when a body is made to vibrate by a periodic force whose frequency equals the body's natural frequency, giving a large amplitude. Example: pushing a swing in time with its natural swing, or a tuning fork setting an air column vibrating."),
], LONGA=[
("8.2", "medium", "Define a wave and derive the wave equation v = f λ.", "موج کی تعریف کیجیے اور موجی مساوات ⟨v = f λ⟩ اخذ کیجیے۔",
 "A wave is a disturbance that transfers energy from one place to another without transferring matter. In one time period T the wave moves forward a distance of one wavelength λ. So the speed v = distance/time = λ/T. Since the frequency f = 1/T, substituting gives v = λ × f, i.e. v = f λ. Thus the speed of a wave equals the product of its frequency and wavelength."),
("8.1", "medium", "Describe the main properties of waves (reflection, refraction, diffraction).", "امواج کی اہم خصوصیات (انعکاس، انکسار، تفرق) بیان کیجیے۔",
 "Waves show several common properties. Reflection: a wave bounces back when it meets a barrier, obeying the law of reflection. Refraction: a wave bends when it passes from one medium to another because its speed changes, while its frequency stays the same. Diffraction: a wave bends round the edges of an obstacle or spreads out on passing through a gap, most noticeably when the gap is about equal to the wavelength."),
], LONGB=[
("8.4", "medium", "Explain how temperature affects the speed of sound in air, and find the speed at 25 °C if it is 331 m s⁻¹ at 0 °C.", "وضاحت کیجیے کہ درجہ حرارت ہوا میں آواز کی سرعت کو کیسے متاثر کرتا ہے، اور اگر ⟨0 °C⟩ پر سرعت ⟨331 m s⁻¹⟩ ہو تو ⟨25 °C⟩ پر معلوم کیجیے۔",
 "The speed of sound in air rises with temperature because the molecules move faster and pass on the disturbance more quickly; it increases by about 0.61 m s⁻¹ for each 1 °C. At 25 °C the speed ≈ 331 + 0.61 × 25 = 331 + 15.3 ≈ 346 m s⁻¹."),
("8.5", "medium", "What are beats? How are they produced, and how is the beat frequency related to the two frequencies?", "بیٹس کیا ہیں؟ یہ کیسے پیدا ہوتی ہیں، اور بیٹ فریکوئنسی کا دونوں تعددوں سے کیا تعلق ہے؟",
 "Beats are the regular rise and fall in loudness heard when two notes of slightly different frequencies sound together. They are produced by the superposition (interference in time) of the two waves: where they arrive in phase the sound is loud, where out of phase it is faint. The number of beats per second (beat frequency) equals the difference of the two frequencies, f_beat = |f₁ − f₂|."),
])

# ───────────────────────── Chapter 9: Nature of Light ─────────────────────────
U[9] = dict(MCQ=[
("9.2", "medium", "The bright and dark fringes in Young's double-slit experiment are due to:", "ینگ کے دو شگاف تجربے میں روشن اور تاریک دھاریاں بنتی ہیں:",
 ["interference", "reflection", "refraction", "polarization"], ["مداخلت کی وجہ سے", "انعکاس کی وجہ سے", "انکسار کی وجہ سے", "قطبیت کی وجہ سے"], "Superposition of coherent light = interference."),
("9.2", "medium", "For constructive interference, the path difference between two waves must be:", "تعمیری مداخلت کے لیے دو امواج کے درمیان راہ کا فرق ہونا چاہیے:",
 ["a whole number of wavelengths", "an odd number of half wavelengths", "zero always", "one wavelength only"], ["طولِ موج کے صحیح عدد گنا", "نصف طولِ موج کے طاق گنا", "ہمیشہ صفر", "صرف ایک طولِ موج"], "Path difference = mλ gives constructive interference."),
("9.3", "medium", "The spreading of light as it passes through a narrow slit is called:", "تنگ شگاف سے گزرتے وقت روشنی کے پھیلاؤ کو کہتے ہیں:",
 ["diffraction", "dispersion", "reflection", "refraction"], ["تفرق (diffraction)", "تفریق (dispersion)", "انعکاس", "انکسار"], "Bending/spreading at a slit is diffraction."),
("9.4", "medium", "Polarization of light proves that light waves are:", "روشنی کی قطبیت ثابت کرتی ہے کہ روشنی کی امواج ہیں:",
 ["transverse", "longitudinal", "mechanical", "stationary"], ["مستعرض", "طولی", "میکانکی", "ساکن"], "Only transverse waves can be polarized."),
("9.1", "easy", "Which phenomenon cannot be explained by the wave theory of light alone?", "کون سا مظہر صرف روشنی کے موجی نظریے سے بیان نہیں کیا جا سکتا؟",
 ["photoelectric effect", "interference", "diffraction", "polarization"], ["فوٹو الیکٹرک اثر", "مداخلت", "تفرق", "قطبیت"], "The photoelectric effect needs the particle (photon) theory."),
("9.2", "medium", "In a double-slit experiment the fringe spacing increases if the:", "دو شگاف تجربے میں دھاریوں کا فاصلہ بڑھتا ہے اگر:",
 ["slit separation is decreased", "slit separation is increased", "screen is moved closer", "wavelength is decreased"], ["شگافوں کا فاصلہ کم کیا جائے", "شگافوں کا فاصلہ بڑھایا جائے", "پردہ قریب لایا جائے", "طولِ موج کم کی جائے"], "Fringe spacing y = λL/d; smaller d → larger y."),
], SHORT=[
("9.2", "easy", "What is interference of light? State its two types.", "روشنی کی مداخلت کیا ہے؟ اس کی دو اقسام بیان کیجیے۔",
 "Interference is the superposition of two coherent light waves giving a pattern of bright and dark regions. Constructive interference (bright) occurs where the waves arrive in phase; destructive interference (dark) occurs where they arrive out of phase."),
("9.2", "medium", "What are the conditions for observable (sustained) interference of light?", "روشنی کی قابلِ مشاہدہ (مستقل) مداخلت کی شرائط کیا ہیں؟",
 "The two sources must be coherent (constant phase difference) and of the same frequency/wavelength. They should have nearly equal amplitudes, be narrow and close together, and ideally be derived from a single source."),
("9.3", "medium", "What is diffraction of light? On what does it depend?", "روشنی کا تفرق کیا ہے؟ یہ کس پر منحصر ہے؟",
 "Diffraction is the bending or spreading of light round the edges of an obstacle or on passing through a narrow slit. It is most noticeable when the size of the slit or obstacle is comparable to the wavelength of the light."),
("9.4", "medium", "What is meant by polarization of light?", "روشنی کی قطبیت سے کیا مراد ہے؟",
 "Polarization is the restriction of the vibrations of a light wave to a single plane. Ordinary light vibrates in all directions perpendicular to its path; after passing through a polarizer it vibrates in only one plane. It shows that light is a transverse wave."),
], LONGA=[
("9.2", "medium", "Describe Young's double-slit experiment and explain how it demonstrates the interference of light.", "ینگ کا دو شگاف تجربہ بیان کیجیے اور وضاحت کیجیے کہ یہ روشنی کی مداخلت کیسے ظاہر کرتا ہے۔",
 "Monochromatic light is passed through a single slit and then through two close parallel slits, which act as two coherent sources. The light spreading from the two slits overlaps on a screen. Where the waves arrive in phase (path difference = mλ) they reinforce and give a bright fringe; where they arrive out of phase (path difference = (m+½)λ) they cancel and give a dark fringe. The resulting regular pattern of bright and dark fringes can only be explained if light behaves as a wave, so the experiment demonstrates interference."),
("9.3", "medium", "Explain diffraction of light and the use of a diffraction grating.", "روشنی کے تفرق اور تفرق گریٹنگ (diffraction grating) کے استعمال کی وضاحت کیجیے۔",
 "Diffraction is the spreading of light as it passes the edge of an obstacle or a narrow slit; it becomes clear when the slit width is close to the wavelength. A diffraction grating is a plate ruled with very many equally spaced parallel slits. When light falls on it, the waves from the slits interfere and produce sharp bright beams (orders) in directions given by d sin θ = mλ. Because the beams are sharp and their positions depend on wavelength, a grating is used to separate light into its colours and to measure wavelengths accurately."),
], LONGB=[
("9.4", "medium", "What is polarization of light? Describe how it shows that light is a transverse wave.", "روشنی کی قطبیت کیا ہے؟ بیان کیجیے کہ یہ کیسے ظاہر کرتی ہے کہ روشنی ایک مستعرض موج ہے۔",
 "In unpolarized light the electric vibrations occur in all directions perpendicular to the direction of travel. A polarizer (e.g. a Polaroid) transmits vibrations in only one plane, giving plane-polarized light. If this light is passed through a second Polaroid and the second is rotated, the transmitted light fades to zero when the two are 'crossed'. Such behaviour is possible only if the vibrations are perpendicular to the direction of travel — that is, only for a transverse wave. Longitudinal waves (like sound) cannot be polarized, so polarization proves light is transverse."),
("9.2", "medium", "In a double-slit experiment the slits are 0.5 mm apart, the screen is 1 m away, and the fringe spacing is 1.2 mm. Find the wavelength of the light.", "دو شگاف تجربے میں شگافوں کا فاصلہ ⟨0.5 mm⟩، پردہ ⟨1 m⟩ دور اور دھاریوں کا فاصلہ ⟨1.2 mm⟩ ہے۔ روشنی کا طولِ موج معلوم کیجیے۔",
 "Fringe spacing y = λL/d, so λ = y d / L = (1.2 × 10⁻³ × 0.5 × 10⁻³) / 1 = 6.0 × 10⁻⁷ m = 600 nm."),
])

# ───────────────────────── Chapter 10: Geometrical Optics ─────────────────────────
U[10] = dict(MCQ=[
("10.1", "easy", "For a plane mirror the image formed is:", "چپٹے آئینے سے بننے والا عکس ہوتا ہے:",
 ["virtual and erect", "real and inverted", "real and erect", "virtual and inverted"], ["ظاہری اور سیدھا", "حقیقی اور الٹا", "حقیقی اور سیدھا", "ظاہری اور الٹا"], "Plane mirror: virtual, erect, same size."),
("10.2", "medium", "When light passes from air into glass, it bends:", "جب روشنی ہوا سے شیشے میں داخل ہوتی ہے تو مڑتی ہے:",
 ["towards the normal", "away from the normal", "along the surface", "not at all"], ["عمود کی طرف", "عمود سے دور", "سطح کے ساتھ", "بالکل نہیں"], "Entering a denser medium, light bends towards the normal."),
("10.2", "medium", "The refractive index of a medium is the ratio of the speed of light in:", "کسی میڈیم کا انکساری اشاریہ (refractive index) روشنی کی سرعت کی نسبت ہے:",
 ["vacuum to that in the medium", "medium to that in vacuum", "glass to water", "air to glass only"], ["خلا میں اس کی میڈیم میں سرعت سے", "میڈیم میں اس کی خلا میں سرعت سے", "شیشے کی پانی سے", "صرف ہوا کی شیشے سے"], "n = c / v."),
("10.3", "easy", "The lens used to correct short-sightedness (myopia) is a:", "قریب نظری (myopia) درست کرنے کے لیے استعمال ہونے والا عدسہ ہے:",
 ["concave lens", "convex lens", "plane glass", "cylindrical lens"], ["مقعر (concave) عدسہ", "محدب (convex) عدسہ", "چپٹا شیشہ", "اسطوانی عدسہ"], "A diverging (concave) lens corrects myopia."),
("10.3", "medium", "The power of a lens of focal length 0.25 m is:", "⟨0.25 m⟩ محرقی فاصلے والے عدسے کی طاقت ہے:",
 ["4 D", "0.25 D", "2.5 D", "25 D"], ["⟨4 D⟩", "⟨0.25 D⟩", "⟨2.5 D⟩", "⟨25 D⟩"], "P = 1/f = 1/0.25 = 4 dioptre."),
("10.3", "medium", "A convex lens forms a real image only when the object is placed:", "محدب عدسہ حقیقی عکس تب بناتا ہے جب جسم رکھا جائے:",
 ["beyond the focus", "between the lens and focus", "at the lens", "at infinity only"], ["بُعد (focus) سے آگے", "عدسے اور بُعد کے درمیان", "عدسے پر", "صرف لامتناہی پر"], "Object inside f gives a virtual image; beyond f gives a real image."),
], SHORT=[
("10.1", "easy", "State the laws of reflection of light.", "روشنی کے انعکاس کے قوانین بیان کیجیے۔",
 "(1) The incident ray, the reflected ray and the normal at the point of incidence all lie in the same plane. (2) The angle of incidence equals the angle of reflection."),
("10.2", "easy", "State the laws of refraction (Snell's law).", "انکسار کے قوانین (سنیل کا قانون) بیان کیجیے۔",
 "(1) The incident ray, the refracted ray and the normal lie in the same plane. (2) The ratio sin i / sin r is a constant for two given media, equal to the refractive index: sin i / sin r = n."),
("10.2", "medium", "Define refractive index. The speed of light in glass is 2 × 10⁸ m s⁻¹; find its refractive index.", "انکساری اشاریہ کی تعریف کیجیے۔ شیشے میں روشنی کی سرعت ⟨2 × 10⁸ m s⁻¹⟩ ہے؛ اس کا انکساری اشاریہ معلوم کیجیے۔",
 "Refractive index n = speed of light in vacuum ÷ speed in the medium = c/v. n = (3 × 10⁸)/(2 × 10⁸) = 1.5."),
("10.3", "medium", "Define the power of a lens and give its unit.", "عدسے کی طاقت کی تعریف اور اس کی اکائی بتائیے۔",
 "The power of a lens is its ability to converge or diverge light; it is the reciprocal of the focal length in metres, P = 1/f. Its unit is the dioptre (D); a convex lens has positive and a concave lens negative power."),
("10.4", "medium", "Name two optical instruments and state their main use.", "دو بصری آلات کے نام اور ان کا بنیادی استعمال بتائیے۔",
 "A compound microscope is used to view very small near objects greatly magnified. A telescope is used to view distant objects such as stars and planets."),
], LONGA=[
("10.3", "medium", "Define a thin lens and derive/state the lens formula, explaining the sign convention.", "باریک عدسے کی تعریف کیجیے اور عدسے کا فارمولا بیان/اخذ کیجیے، نشان کے اصول (sign convention) سمیت۔",
 "A thin lens has two spherical surfaces whose thickness is negligible. The lens formula relates the object distance u, image distance v and focal length f: 1/f = 1/v − 1/u. Using the real-is-positive convention, distances measured in the direction of the incident light are positive; f is positive for a convex (converging) lens and negative for a concave (diverging) lens. The formula lets us locate and describe the image formed by a lens for any object position."),
("10.2", "medium", "Explain refraction of light and total internal reflection, and state the conditions for the latter.", "روشنی کے انکسار اور کلی داخلی انعکاس (total internal reflection) کی وضاحت کیجیے، اور اس کی شرائط بیان کیجیے۔",
 "Refraction is the bending of light when it passes from one medium to another because its speed changes; entering a denser medium it bends towards the normal. When light travels from a denser to a rarer medium and the angle of incidence exceeds a certain 'critical angle', no light is refracted and all of it is reflected back into the denser medium — this is total internal reflection. Conditions: (1) light must go from a denser to a rarer medium, and (2) the angle of incidence must be greater than the critical angle. It is used in optical fibres and totally reflecting prisms."),
], LONGB=[
("10.3", "medium", "An object is placed 30 cm from a convex lens of focal length 10 cm. Find the position and nature of the image.", "ایک جسم ⟨10 cm⟩ محرقی فاصلے والے محدب عدسے سے ⟨30 cm⟩ پر رکھا گیا ہے۔ عکس کا مقام اور نوعیت معلوم کیجیے۔",
 "Using the lens formula 1/f = 1/v − 1/u with f = 10 cm and object distance u = 30 cm: 1/v = 1/f + 1/u(numerically) = 1/10 − 1/30 = (3 − 1)/30 = 2/30, so v = 15 cm. The image is formed 15 cm from the lens on the far side. Magnification m = v/u = 15/30 = 0.5, so the image is real, inverted and diminished (half the object's size)."),
("10.1", "medium", "Describe the image formed by a concave mirror when the object is placed beyond the centre of curvature.", "مقعر آئینے سے بننے والے عکس کو بیان کیجیے جب جسم مرکزِ خمیدگی (centre of curvature) سے آگے رکھا جائے۔",
 "For a concave mirror with the object beyond the centre of curvature C, the reflected rays meet between the focus F and the centre of curvature C. The image formed there is real (can be caught on a screen), inverted, and diminished (smaller than the object). As the object moves from infinity towards C, the real image moves from F out towards C and grows in size."),
])
