# -*- coding: utf-8 -*-
"""Balochistan (BTBB) Physics 9 — bilingual (English + Urdu). Written by PaperBank in our own words from the
BTBB Physics 9 book (National Curriculum 2022-23), units 1-11 (units 12-13 pending a complete PDF).
Numericals follow the book's own values (g = 9.8 m/s^2) and are verified by scripts/check_bq_ph9.py.
Built with the bilingual chapter-engine pipeline (build_sd_ph9.build): formulas/numbers/English symbols
read left-to-right, so they are wrapped in ⟨ ⟩ in the Urdu text. The English answer (ans) is not translated.
Format — MCQ: (sec, diff, q_en, q_ur, [en opts x4], [ur opts x4], why); SHORT/LONG: (sec, diff, q_en, q_ur, ans)."""

U = {}

# ───────── Unit 1: Introduction ─────────
U[1] = dict(MCQ=[
 ("1.2", "easy", "The study of matter, energy and their mutual interactions is called:", "مادّہ، توانائی اور ان کے باہمی تعامل کے مطالعے کو کہتے ہیں:",
  ["Physics", "Mechanics", "Optics", "Heat"], ["طبیعیات", "میکانیات", "بصریات", "حرارت"], "Physics studies matter, energy and their interactions."),
 ("1.2", "easy", "The branch of Physics that deals with the conversion of heat into other forms of energy is:", "طبیعیات کی وہ شاخ جو حرارت کو توانائی کی دوسری اشکال میں تبدیل کرنے سے بحث کرتی ہے:",
  ["Thermodynamics", "Mechanics", "Atomic Physics", "Acoustics"], ["حرحرکیات", "میکانیات", "جوہری طبیعیات", "صوتیات"], "Thermodynamics deals with heat and its conversion to other energies."),
 ("1.2", "easy", "The study of the structure and properties of atoms is called:", "ایٹموں کی ساخت اور خواص کے مطالعے کو کہتے ہیں:",
  ["Atomic Physics", "Thermodynamics", "Optics", "Nuclear Physics"], ["جوہری طبیعیات", "حرحرکیات", "بصریات", "نیوکلیائی طبیعیات"], "Atomic Physics studies the structure and properties of atoms."),
 ("1.2", "medium", "The branch that studies devices based on the behaviour of electrons in semiconductors is:", "وہ شاخ جو نیم موصلوں میں برقیوں کے رویّے پر مبنی آلات کا مطالعہ کرتی ہے:",
  ["Semiconductor Physics", "Quantum Mechanics", "Plasma Physics", "Solid State Physics"], ["نیم موصل طبیعیات", "کوانٹم میکانیات", "پلازما طبیعیات", "ٹھوس حالت طبیعیات"], "Semiconductor Physics deals with semiconductor-based electronic devices."),
 ("1.2", "medium", "The study of the production and properties of the ionic (plasma) state of matter is called:", "مادّے کی آئنی (پلازما) حالت کی پیداوار اور خواص کے مطالعے کو کہتے ہیں:",
  ["Plasma Physics", "Atomic Physics", "Nuclear Physics", "Solid State Physics"], ["پلازما طبیعیات", "جوہری طبیعیات", "نیوکلیائی طبیعیات", "ٹھوس حالت طبیعیات"], "Plasma Physics studies the ionised (plasma) state of matter."),
 ("1.5", "easy", "A statement that has been tested many times with positive results is called a:", "ایسا بیان جسے کئی بار آزما کر مثبت نتائج ملے ہوں، کہلاتا ہے:",
  ["Theory", "Hypothesis", "Guess", "Law"], ["نظریہ", "مفروضہ", "اندازہ", "قانون"], "A well-tested hypothesis becomes a theory."),
 ("1.5", "medium", "A relation among parameters found to be empirically true in all cases is called a:", "مختلف مقداروں کے درمیان ایسا تعلق جو ہر صورت میں تجرباتی طور پر درست ثابت ہو، کہلاتا ہے:",
  ["Law", "Hypothesis", "Theory", "Model"], ["قانون", "مفروضہ", "نظریہ", "نمونہ"], "A law is an empirically true relation that holds in all cases."),
], SHORT=[
 ("1.1", "easy", "Define science and name its two main branches.", "سائنس کی تعریف کیجیے اور اس کی دو بڑی شاخوں کے نام لکھیے۔",
  "Science is the systematic study of the natural world and the laws that govern it. Its two broad branches are the physical sciences and the biological sciences."),
 ("1.2", "easy", "Define Physics.", "طبیعیات کی تعریف کیجیے۔",
  "Physics is the branch of science that studies matter, energy and the mutual interactions between them."),
 ("1.2", "medium", "Name any four branches of classical Physics.", "کلاسیکی طبیعیات کی کوئی چار شاخوں کے نام لکھیے۔",
  "Mechanics, heat and thermodynamics, sound (acoustics), light (optics) and electromagnetism are branches of classical Physics."),
 ("1.4", "easy", "Who is a physicist?", "طبیعیات دان کون ہوتا ہے؟",
  "A physicist is a scientist who studies the laws of nature relating to matter and energy and applies them to understand physical phenomena."),
 ("1.5", "medium", "Differentiate between a theory and a law.", "نظریے اور قانون میں فرق واضح کیجیے۔",
  "A theory is a well-tested explanation of a natural phenomenon, while a law is a concise statement of a relation among quantities that is found to be true in all tested cases."),
 ("1.6", "medium", "What is meant by falsifiability of a theory?", "کسی نظریے کی ابطال پذیری سے کیا مراد ہے؟",
  "Falsifiability is the property of a statement or theory that it can, in principle, be shown to be wrong by observation or experiment."),
 ("1.7", "medium", "Differentiate among science, technology and engineering.", "سائنس، ٹیکنالوجی اور انجینئرنگ میں فرق واضح کیجیے۔",
  "Science is the study of natural phenomena and their laws, technology is the practical application of scientific knowledge, and engineering uses scientific knowledge to design and build solutions to real problems."),
], LONG=[])

# ───────── Unit 2: Physical Quantities ─────────
U[2] = dict(MCQ=[
 ("2.2", "easy", "The quantities that are defined in terms of base quantities are called:", "وہ مقداریں جو بنیادی مقداروں کی مدد سے بیان کی جاتی ہیں، کہلاتی ہیں:",
  ["Derived quantities", "Base quantities", "Non-physical quantities", "Scalar quantities"], ["مشتق مقداریں", "بنیادی مقداریں", "غیر طبیعی مقداریں", "اسکیلر مقداریں"], "Derived quantities are expressed in terms of base quantities."),
 ("2.3", "easy", "The number of base quantities in the International System of Units is:", "بین الاقوامی نظامِ اکائیوں میں بنیادی مقداروں کی تعداد ہے:",
  ["Seven", "Three", "Five", "Nine"], ["سات", "تین", "پانچ", "نو"], "There are seven base quantities and units in SI."),
 ("2.6", "easy", "A physical quantity that is described completely by magnitude only is called a:", "وہ طبیعی مقدار جو صرف مقدار (عدد) سے مکمل بیان ہو جائے، کہلاتی ہے:",
  ["Scalar quantity", "Vector quantity", "Base quantity", "Derived quantity"], ["اسکیلر مقدار", "ویکٹر مقدار", "بنیادی مقدار", "مشتق مقدار"], "A scalar has magnitude only; a vector also needs direction."),
 ("2.6", "medium", "A physical quantity that needs both magnitude and direction is a:", "وہ طبیعی مقدار جس کے لیے مقدار اور سمت دونوں درکار ہوں، کہلاتی ہے:",
  ["Vector quantity", "Scalar quantity", "Base quantity", "Fundamental quantity"], ["ویکٹر مقدار", "اسکیلر مقدار", "بنیادی مقدار", "اساسی مقدار"], "A vector quantity requires magnitude and direction."),
 ("2.8", "medium", "The least count of a Vernier callipers is:", "ورنیئر کیلیپرز کی کم از کم پیمائش (لیسٹ کاؤنٹ) ہے:",
  ["0.01 cm", "0.1 cm", "1 cm", "0.001 cm"], ["⟨0.01 cm⟩", "⟨0.1 cm⟩", "⟨1 cm⟩", "⟨0.001 cm⟩"], "The least count of a Vernier callipers is 0.01 cm (0.1 mm)."),
 ("2.8", "medium", "The least count of a screw gauge (micrometer) is:", "سکرو گیج (مائیکرو میٹر) کی کم از کم پیمائش ہے:",
  ["0.001 cm", "0.01 cm", "0.1 cm", "1 cm"], ["⟨0.001 cm⟩", "⟨0.01 cm⟩", "⟨0.1 cm⟩", "⟨1 cm⟩"], "The least count of a screw gauge is 0.001 cm (0.01 mm)."),
 ("2.8", "medium", "The instrument most suitable for measuring the diameter of a thin metallic wire is the:", "باریک دھاتی تار کا قطر ناپنے کے لیے سب سے موزوں آلہ ہے:",
  ["Screw gauge", "Vernier callipers", "Metre rule", "Measuring tape"], ["سکرو گیج", "ورنیئر کیلیپرز", "میٹر رول", "پیمائشی فیتہ"], "A screw gauge measures very small thicknesses such as a wire's diameter."),
 ("2.12", "medium", "The number of significant figures in 0.000529 s is:", "⟨0.000529 s⟩ میں بامعنی ہندسوں کی تعداد ہے:",
  ["Three", "Two", "Four", "Six"], ["تین", "دو", "چار", "چھ"], "The significant figures are 5, 2 and 9, so there are three."),
], SHORT=[
 ("2.1", "easy", "Differentiate between physical and non-physical quantities with examples.", "طبیعی اور غیر طبیعی مقداروں میں مثالوں سمیت فرق واضح کیجیے۔",
  "A physical quantity can be measured (e.g. length, time, mass), while a non-physical quantity cannot be measured with instruments (e.g. love, honesty)."),
 ("2.2", "medium", "Differentiate between base and derived quantities with examples.", "بنیادی اور مشتق مقداروں میں مثالوں سمیت فرق واضح کیجیے۔",
  "Base quantities are independent and not defined in terms of others (e.g. length, mass, time); derived quantities are obtained from base quantities (e.g. speed, force, area)."),
 ("2.3", "medium", "Name the seven base quantities and their SI units.", "سات بنیادی مقداروں اور ان کی ایس آئی اکائیوں کے نام لکھیے۔",
  "Length (metre), mass (kilogram), time (second), temperature (kelvin), electric current (ampere), amount of substance (mole) and luminous intensity (candela)."),
 ("2.5", "medium", "What is meant by scientific notation?", "سائنسی اندازِ تحریر (scientific notation) سے کیا مراد ہے؟",
  "Scientific notation writes a number as a value between 1 and 10 multiplied by a power of ten, which makes very large or very small numbers easy to write."),
 ("2.6", "medium", "State the head-to-tail rule for the addition of vectors.", "ویکٹروں کے جمع کرنے کا سر تا دُم (head-to-tail) اصول بیان کیجیے۔",
  "Draw the vectors to scale one after another so that the tail of each begins at the head of the previous one; the resultant is drawn from the tail of the first vector to the head of the last."),
 ("2.11", "medium", "What is meant by the zero error of an instrument?", "کسی آلے کی صفر غلطی (zero error) سے کیا مراد ہے؟",
  "Zero error occurs when an instrument does not read zero when it should; the reading is corrected by subtracting (or adding) the zero error."),
], LONG=[
 ("2.12", "medium", "State the number of significant figures in each: (a) 234567 m (b) 2003 kg (c) 0.000529 s (d) 5.98×10^24 kg (e) 15.30 J.", "ہر ایک میں بامعنی ہندسوں کی تعداد بتائیے: ⟨(a) 234567 m (b) 2003 kg (c) 0.000529 s (d) 5.98×10^24 kg (e) 15.30 J⟩۔",
  "(a) 6 (b) 4 (c) 3 (d) 4 (e) 4 significant figures. Trailing zeros after a decimal and zeros between non-zero digits are significant; leading zeros are not."),
 ("2.12", "medium", "Round off each number to three significant figures: (a) 8.724 (b) 8.725 (c) 8.735 (d) 8.737.", "ہر عدد کو تین بامعنی ہندسوں تک قریب کیجیے: ⟨(a) 8.724 (b) 8.725 (c) 8.735 (d) 8.737⟩۔",
  "(a) 8.72 (b) 8.72 (c) 8.74 (d) 8.74. The digit after the third significant figure decides rounding."),
])

# ───────── Unit 3: Kinematics ─────────
U[3] = dict(MCQ=[
 ("3.3", "easy", "The shortest directed distance between two points is called:", "دو نقطوں کے درمیان مختصر ترین باسمت فاصلہ کہلاتا ہے:",
  ["Displacement", "Distance", "Speed", "Path length"], ["ازاحت", "فاصلہ", "رفتار", "راہ کی لمبائی"], "Displacement is the shortest straight-line distance in a given direction."),
 ("3.4", "easy", "The distance covered by a body in unit time is called its:", "کسی جسم کا فی اکائی وقت میں طے شدہ فاصلہ کہلاتا ہے اس کی:",
  ["Speed", "Displacement", "Acceleration", "Momentum"], ["رفتار", "ازاحت", "اسراع", "معیارِ حرکت"], "Speed is distance covered per unit time."),
 ("3.4", "medium", "A quantity defined as the rate of change of displacement is:", "ازاحت کی تبدیلی کی شرح کہلاتی ہے:",
  ["Velocity", "Speed", "Acceleration", "Distance"], ["سمتی رفتار", "رفتار", "اسراع", "فاصلہ"], "Velocity is the rate of change of displacement (a vector)."),
 ("3.5", "medium", "The rate of change of velocity of a body is called its:", "کسی جسم کی سمتی رفتار کی تبدیلی کی شرح کہلاتی ہے اس کا:",
  ["Acceleration", "Speed", "Displacement", "Momentum"], ["اسراع", "رفتار", "ازاحت", "معیارِ حرکت"], "Acceleration is the rate of change of velocity."),
 ("3.2", "easy", "The spinning of a body about its own axis is called:", "کسی جسم کا اپنے محور کے گرد گھومنا کہلاتا ہے:",
  ["Rotatory motion", "Translatory motion", "Vibratory motion", "Circular motion"], ["دورانی حرکت", "انتقالی حرکت", "ارتعاشی حرکت", "دائروی حرکت"], "Rotatory motion is spinning about an axis passing through the body."),
 ("3.6", "medium", "The slope of a distance-time graph gives the:", "فاصلہ-وقت گراف کی ڈھلان ظاہر کرتی ہے:",
  ["Speed", "Acceleration", "Distance", "Displacement"], ["رفتار", "اسراع", "فاصلہ", "ازاحت"], "The slope of a distance-time graph equals speed."),
 ("3.6", "medium", "The slope of a speed-time graph gives the:", "رفتار-وقت گراف کی ڈھلان ظاہر کرتی ہے:",
  ["Acceleration", "Speed", "Distance", "Displacement"], ["اسراع", "رفتار", "فاصلہ", "ازاحت"], "The slope of a speed-time graph equals acceleration."),
], SHORT=[
 ("3.1", "easy", "Differentiate between rest and motion.", "سکون اور حرکت میں فرق واضح کیجیے۔",
  "A body is at rest if it does not change its position with respect to its surroundings, and in motion if it changes its position with respect to its surroundings with time."),
 ("3.3", "medium", "Differentiate between distance and displacement.", "فاصلہ اور ازاحت میں فرق واضح کیجیے۔",
  "Distance is the total path length covered and is a scalar; displacement is the shortest directed distance between the initial and final positions and is a vector."),
 ("3.4", "medium", "Differentiate between speed and velocity.", "رفتار اور سمتی رفتار میں فرق واضح کیجیے۔",
  "Speed is distance per unit time and is a scalar; velocity is displacement per unit time in a particular direction and is a vector."),
 ("3.2", "medium", "Name the three types of translatory motion.", "انتقالی حرکت کی تین اقسام کے نام لکھیے۔",
  "Linear motion (along a straight line), circular motion (along a circular path) and random motion (along an irregular, unpredictable path)."),
 ("3.6", "medium", "What does the area under a speed-time graph represent?", "رفتار-وقت گراف کے نیچے کا رقبہ کیا ظاہر کرتا ہے؟",
  "The area under a speed-time graph represents the distance covered by the body."),
 ("3.8", "medium", "What is meant by motion under gravity?", "کششِ ثقل کے تحت حرکت سے کیا مراد ہے؟",
  "It is the motion of a freely falling body under the action of gravity alone, with an acceleration equal to g (about 9.8 m/s^2) directed downward."),
], LONG=[
 ("3.7", "hard", "A stone is dropped from a height of 80 m. Taking g = 9.8 m/s^2, find its velocity just before hitting the ground, given that it reaches the ground in 5 s.", "ایک پتھر ⟨80 m⟩ اونچائی سے گرایا جاتا ہے۔ ⟨g = 9.8 m/s^2⟩ لیتے ہوئے زمین سے ٹکرانے سے عین پہلے اس کی رفتار معلوم کیجیے، جبکہ وہ ⟨5 s⟩ میں زمین پر پہنچتا ہے۔",
  "Using v = u + gt with u = 0: v = 0 + 9.8 × 5 = 49 m/s. The stone strikes the ground at about 49 m/s."),
 ("3.7", "hard", "A ball is thrown vertically upward with a speed of 49 m/s. Taking g = 9.8 m/s^2, find (a) the time to reach the highest point and (b) the height it rises.", "ایک گیند ⟨49 m/s⟩ کی رفتار سے عمودی اوپر پھینکی جاتی ہے۔ ⟨g = 9.8 m/s^2⟩ لیتے ہوئے معلوم کیجیے: (a) بلند ترین نقطے تک پہنچنے کا وقت، (b) کتنی اونچائی تک جاتی ہے۔",
  "(a) At the top v = 0, so t = u/g = 49/9.8 = 5 s. (b) Height h = u t − ½ g t² = 49×5 − ½×9.8×25 = 245 − 122.5 = 122.5 m."),
 ("3.6", "medium", "For a train whose speed is 0, 5, 10, 15, 20, 20, 20, 10, 0 m/s at times 0, 20, 40, 60, 80, 100, 120, 140, 160 s, find the acceleration in the first and last parts and the total distance.", "ایک ریل گاڑی کی رفتار بالترتیب اوقات ⟨0, 20, 40, 60, 80, 100, 120, 140, 160 s⟩ پر ⟨0, 5, 10, 15, 20, 20, 20, 10, 0 m/s⟩ ہے۔ پہلے اور آخری حصے میں اسراع اور کل فاصلہ معلوم کیجیے۔",
  "First 80 s: a = (20−0)/80 = 0.25 m/s². Middle part (80–120 s): constant speed, a = 0. Last part (120–160 s): a = (0−20)/40 = −0.5 m/s². Total distance = area under the graph = 2000 m."),
])

# ───────── Unit 4: Dynamics and Forces ─────────
U[4] = dict(MCQ=[
 ("4.1", "easy", "The quantity of matter contained in a body is called its:", "کسی جسم میں موجود مادّے کی مقدار کہلاتی ہے اس کی:",
  ["Mass", "Weight", "Density", "Force"], ["کمیت", "وزن", "کثافت", "قوت"], "Mass is the quantity of matter in a body and is measured in kilograms."),
 ("4.4", "medium", "The force with which the Earth attracts a body towards its centre is called its:", "وہ قوت جس سے زمین کسی جسم کو اپنے مرکز کی طرف کھینچتی ہے، کہلاتی ہے:",
  ["Weight", "Mass", "Momentum", "Inertia"], ["وزن", "کمیت", "معیارِ حرکت", "جمود"], "Weight is the gravitational force on a body, W = mg."),
 ("4.1", "medium", "The property of a body by which it resists any change in its state of rest or motion is called:", "کسی جسم کی وہ خاصیت جس کی بنا پر وہ اپنی حالتِ سکون یا حرکت میں تبدیلی کی مزاحمت کرتا ہے، کہلاتی ہے:",
  ["Inertia", "Force", "Momentum", "Friction"], ["جمود", "قوت", "معیارِ حرکت", "رگڑ"], "Inertia is the resistance of a body to a change in its state of motion."),
 ("4.7", "medium", "Newton's second law of motion gives the relation:", "نیوٹن کا حرکت کا دوسرا قانون یہ تعلق دیتا ہے:",
  ["F = ma", "F = mv", "F = m/a", "F = a/m"], ["⟨F = ma⟩", "⟨F = mv⟩", "⟨F = m/a⟩", "⟨F = a/m⟩"], "The second law states that force equals mass times acceleration."),
 ("4.2", "easy", "The SI unit of force is the:", "قوت کی ایس آئی اکائی ہے:",
  ["Newton", "Joule", "Watt", "Pascal"], ["نیوٹن", "جول", "واٹ", "پاسکل"], "Force is measured in newtons (N)."),
 ("4.10", "medium", "The force that opposes the motion of one surface over another is called:", "وہ قوت جو ایک سطح کی دوسری سطح پر حرکت کی مخالفت کرتی ہے، کہلاتی ہے:",
  ["Friction", "Weight", "Tension", "Thrust"], ["رگڑ", "وزن", "تناؤ", "دھکیل"], "Friction opposes relative motion between surfaces in contact."),
 ("4.9", "medium", "A body that returns to its original position after being slightly disturbed is in:", "وہ جسم جو ہلکی سی چھیڑ کے بعد اپنی اصل حالت پر واپس آ جائے، ہوتا ہے:",
  ["Stable equilibrium", "Unstable equilibrium", "Neutral equilibrium", "Dynamic equilibrium"], ["مستحکم توازن", "غیر مستحکم توازن", "غیر جانبدار توازن", "متحرک توازن"], "In stable equilibrium a body returns to its original position after a slight disturbance."),
], SHORT=[
 ("4.1", "easy", "Differentiate between mass and weight.", "کمیت اور وزن میں فرق واضح کیجیے۔",
  "Mass is the quantity of matter in a body, is constant everywhere and is measured in kilograms; weight is the gravitational force on the body (W = mg), changes with location and is measured in newtons."),
 ("4.3", "medium", "Differentiate between contact and non-contact forces with examples.", "رابطہ اور بلا رابطہ قوتوں میں مثالوں سمیت فرق واضح کیجیے۔",
  "Contact forces act when bodies touch (e.g. friction, tension); non-contact forces act at a distance (e.g. gravitational, electric and magnetic forces)."),
 ("4.7", "medium", "State Newton's first law of motion.", "نیوٹن کا حرکت کا پہلا قانون بیان کیجیے۔",
  "A body at rest remains at rest and a body in uniform motion continues in a straight line unless acted upon by a net external force."),
 ("4.7", "medium", "Define one newton.", "ایک نیوٹن کی تعریف کیجیے۔",
  "One newton is the force that produces an acceleration of 1 m/s² in a body of mass 1 kg."),
 ("4.10", "medium", "Differentiate between static and kinetic friction.", "جامد اور حرکی رگڑ میں فرق واضح کیجیے۔",
  "Static friction acts between surfaces at rest and prevents motion up to a maximum value; kinetic (sliding) friction acts between surfaces in relative motion and is usually slightly less than the maximum static friction."),
 ("4.13", "medium", "Give any two methods of reducing friction.", "رگڑ کم کرنے کے کوئی دو طریقے بتائیے۔",
  "Friction can be reduced by using lubricants (oil or grease) and by using ball or roller bearings; polishing surfaces and streamlining also help."),
], LONG=[
 ("4.7", "hard", "A car of mass 1500 kg is moving with a velocity of 20 m/s. It is stopped in 5 s by applying brakes. Find (a) the average acceleration, (b) the force applied and (c) the distance covered before stopping.", "ایک گاڑی جس کی کمیت ⟨1500 kg⟩ ہے ⟨20 m/s⟩ کی رفتار سے چل رہی ہے۔ بریک لگا کر اسے ⟨5 s⟩ میں روک دیا جاتا ہے۔ معلوم کیجیے: (a) اوسط اسراع، (b) لگائی گئی قوت، (c) رکنے سے پہلے طے شدہ فاصلہ۔",
  "(a) a = (v−u)/t = (0−20)/5 = −4 m/s². (b) F = ma = 1500 × (−4) = −6000 N, i.e. a retarding force of 6000 N. (c) distance S = (u+v)/2 × t = (20+0)/2 × 5 = 50 m."),
 ("4.4", "medium", "The mass of an object is 1500 kg. Taking g = 9.8 m/s², find its weight; and if the weight of another object on Earth is 490 N, find its mass.", "ایک جسم کی کمیت ⟨1500 kg⟩ ہے۔ ⟨g = 9.8 m/s²⟩ لیتے ہوئے اس کا وزن معلوم کیجیے؛ اور اگر زمین پر ایک دوسرے جسم کا وزن ⟨490 N⟩ ہو تو اس کی کمیت معلوم کیجیے۔",
  "Weight W = mg = 1500 × 9.8 = 14700 N = 1.47×10⁴ N. For the second object, mass m = W/g = 490/9.8 = 50 kg."),
 ("4.7", "medium", "A block of 100 kg is pushed horizontally by a force of 250 N. Find the acceleration produced; and find the acceleration when a force of 30 N acts on a 5 kg block on a smooth surface.", "⟨100 kg⟩ کے بلاک کو ⟨250 N⟩ کی قوت سے افقی دھکیلا جاتا ہے۔ پیدا ہونے والا اسراع معلوم کیجیے؛ اور وہ اسراع بھی جب ⟨5 kg⟩ کے بلاک پر ہموار سطح پر ⟨30 N⟩ قوت لگے۔",
  "a = F/m = 250/100 = 2.5 m/s². For the second case, a = 30/5 = 6 m/s²."),
])

# ───────── Unit 5: Momentum ─────────
U[5] = dict(MCQ=[
 ("5.1", "easy", "The product of the mass and velocity of a body is called its:", "کسی جسم کی کمیت اور سمتی رفتار کے حاصل ضرب کو کہتے ہیں اس کا:",
  ["Momentum", "Force", "Impulse", "Acceleration"], ["معیارِ حرکت", "قوت", "دھکا (امپلس)", "اسراع"], "Momentum p = m v."),
 ("5.1", "easy", "The SI unit of momentum is:", "معیارِ حرکت کی ایس آئی اکائی ہے:",
  ["kg m/s", "N s⁻¹", "kg m/s²", "N m"], ["⟨kg m/s⟩", "⟨N s⁻¹⟩", "⟨kg m/s²⟩", "⟨N m⟩"], "Momentum is measured in kg·m/s (equivalent to N·s)."),
 ("5.4", "medium", "The product of force and the time for which it acts is called:", "قوت اور اس کے عمل کرنے کے وقت کے حاصل ضرب کو کہتے ہیں:",
  ["Impulse", "Momentum", "Power", "Work"], ["دھکا (امپلس)", "معیارِ حرکت", "طاقت", "کام"], "Impulse = force × time = change in momentum."),
 ("5.2", "medium", "When a bullet is fired, the gun recoils. This is explained by the law of conservation of:", "جب گولی چلائی جاتی ہے تو بندوق پیچھے کو جھٹکا کھاتی ہے۔ یہ کس کے بقا کے قانون سے واضح ہوتا ہے:",
  ["Momentum", "Energy", "Mass", "Force"], ["معیارِ حرکت", "توانائی", "کمیت", "قوت"], "The recoil of the gun follows from conservation of momentum."),
], SHORT=[
 ("5.1", "easy", "Define momentum and give its SI unit.", "معیارِ حرکت کی تعریف کیجیے اور اس کی ایس آئی اکائی لکھیے۔",
  "Momentum is the product of the mass and velocity of a body, p = m v; its SI unit is kilogram metre per second (kg·m/s)."),
 ("5.2", "medium", "State the law of conservation of momentum.", "معیارِ حرکت کے بقا کا قانون بیان کیجیے۔",
  "In the absence of an external force, the total momentum of a system of bodies before an interaction equals the total momentum after it."),
 ("5.2", "medium", "Why does a gun recoil when a bullet is fired?", "گولی چلانے پر بندوق پیچھے کیوں ہٹتی ہے؟",
  "Before firing the total momentum is zero; the bullet gains forward momentum, so the gun must gain equal and opposite momentum backward, which is the recoil."),
 ("5.4", "medium", "What is meant by the impulse of a force?", "کسی قوت کے دھکے (امپلس) سے کیا مراد ہے؟",
  "Impulse is the product of a force and the time for which it acts; it equals the change in momentum it produces."),
], LONG=[
 ("5.1", "medium", "A sprinter of mass 45 kg runs with a velocity of 36 km/h. Calculate his momentum.", "ایک دوڑنے والا جس کی کمیت ⟨45 kg⟩ ہے ⟨36 km/h⟩ کی رفتار سے دوڑتا ہے۔ اس کا معیارِ حرکت معلوم کیجیے۔",
  "First convert: 36 km/h = 10 m/s. Momentum p = m v = 45 × 10 = 450 kg·m/s."),
 ("5.2", "hard", "A rifle of mass 5.0 kg fires a bullet of 8 g with a speed of 400 m/s. Calculate the recoil speed of the rifle.", "ایک رائفل جس کی کمیت ⟨5.0 kg⟩ ہے ⟨8 g⟩ کی گولی ⟨400 m/s⟩ کی رفتار سے چلاتی ہے۔ رائفل کے پیچھے ہٹنے کی رفتار معلوم کیجیے۔",
  "By conservation of momentum, m_bullet × v_bullet = m_gun × v_gun. (0.008 × 400) = 5.0 × v, so v = 3.2/5.0 = 0.64 m/s. The rifle recoils at about 0.64 m/s."),
])

# ───────── Unit 6: Turning Effect of Forces ─────────
U[6] = dict(MCQ=[
 ("6.2", "easy", "The turning effect of a force about a point is called:", "کسی نقطے کے گرد قوت کے گھماؤ کے اثر کو کہتے ہیں:",
  ["Torque", "Momentum", "Impulse", "Work"], ["ٹارک (عزمِ قوت)", "معیارِ حرکت", "دھکا", "کام"], "The moment (torque) measures the turning effect of a force."),
 ("6.2", "medium", "The moment of a force is calculated as:", "عزمِ قوت (ٹارک) کا حساب لگایا جاتا ہے:",
  ["Force × moment arm", "Force ÷ moment arm", "Force × time", "Force × velocity"], ["قوت × بازوئے عزم", "قوت ÷ بازوئے عزم", "قوت × وقت", "قوت × سمتی رفتار"], "Torque = force × perpendicular distance (moment arm)."),
 ("6.4", "medium", "The point at which the entire weight of a body appears to act is its:", "وہ نقطہ جہاں کسی جسم کا سارا وزن عمل کرتا محسوس ہو، کہلاتا ہے اس کا:",
  ["Centre of gravity", "Centre of circle", "Mid-point", "Pivot"], ["مرکزِ ثقل", "مرکزِ دائرہ", "وسطی نقطہ", "محور"], "The whole weight of a body acts at its centre of gravity."),
 ("6.1", "easy", "Two parallel forces acting in the same direction are called:", "ایک ہی سمت میں عمل کرنے والی دو متوازی قوتیں کہلاتی ہیں:",
  ["Like parallel forces", "Unlike parallel forces", "Equal forces", "Action-reaction forces"], ["ہم جہت متوازی قوتیں", "مخالف جہت متوازی قوتیں", "مساوی قوتیں", "عمل و ردِعمل قوتیں"], "Like parallel forces act in the same direction."),
], SHORT=[
 ("6.2", "medium", "Define the moment of a force (torque).", "عزمِ قوت (ٹارک) کی تعریف کیجیے۔",
  "The moment of a force about a point is the product of the force and the perpendicular distance from the point to the line of action of the force."),
 ("6.2", "medium", "Why is a long spanner preferred to loosen a tight nut?", "تنگ نٹ کھولنے کے لیے لمبے پانے کو کیوں ترجیح دی جاتی ہے؟",
  "A longer spanner provides a larger moment arm, so the same force produces a greater turning effect (torque), making the nut easier to loosen."),
 ("6.3", "medium", "State the principle of moments.", "اصولِ عزم (principle of moments) بیان کیجیے۔",
  "A body is in equilibrium when the sum of the clockwise moments about a point equals the sum of the anticlockwise moments about the same point."),
 ("6.5", "medium", "How can the stability of an object be improved?", "کسی جسم کے استحکام کو کیسے بہتر بنایا جا سکتا ہے؟",
  "Stability is improved by lowering the centre of gravity and by widening the base of the object."),
], LONG=[
 ("6.2", "medium", "A force of 150 N is applied perpendicularly on a spanner at a distance of 20 cm from the nut. Calculate the torque produced.", "ایک پانے پر نٹ سے ⟨20 cm⟩ کے فاصلے پر عمودی طور پر ⟨150 N⟩ قوت لگائی جاتی ہے۔ پیدا ہونے والا ٹارک معلوم کیجیے۔",
  "Convert 20 cm = 0.2 m. Torque = force × moment arm = 150 × 0.2 = 30 N·m."),
 ("6.3", "hard", "A uniform rod AB is balanced at point C. A force of 20 N acts at A, which is 10 m from C, and a force F acts at B, which is 5 m from C. Find F.", "ایک یکساں چھڑ ⟨AB⟩ نقطہ ⟨C⟩ پر متوازن ہے۔ ⟨A⟩ پر ⟨20 N⟩ قوت عمل کرتی ہے جو ⟨C⟩ سے ⟨10 m⟩ دور ہے، اور ⟨B⟩ پر قوت ⟨F⟩ عمل کرتی ہے جو ⟨C⟩ سے ⟨5 m⟩ دور ہے۔ ⟨F⟩ معلوم کیجیے۔",
  "By the principle of moments, anticlockwise moment = clockwise moment: 20 × 10 = F × 5, so F = 200/5 = 40 N."),
])

# ───────── Unit 7: Centripetal Force ─────────
U[7] = dict(MCQ=[
 ("7.2", "easy", "The force that keeps a body moving in a circular path and is directed towards the centre is called:", "وہ قوت جو کسی جسم کو دائروی راہ پر رکھتی ہے اور مرکز کی طرف عمل کرتی ہے، کہلاتی ہے:",
  ["Centripetal force", "Centrifugal force", "Friction", "Gravity"], ["مرکز مائل قوت", "مرکز گریز قوت", "رگڑ", "کششِ ثقل"], "Centripetal force acts towards the centre of the circular path."),
 ("7.2", "medium", "The formula for centripetal force is:", "مرکز مائل قوت کا کلیہ ہے:",
  ["F = mv²/r", "F = mv/r", "F = mr/v²", "F = m r v"], ["⟨F = mv²/r⟩", "⟨F = mv/r⟩", "⟨F = mr/v²⟩", "⟨F = m r v⟩"], "Centripetal force F = mv²/r."),
 ("7.3", "medium", "The apparent outward force experienced by a body moving in a circle is called:", "دائرے میں حرکت کرتے جسم کو محسوس ہونے والی ظاہری باہر کی طرف قوت کہلاتی ہے:",
  ["Centrifugal force", "Centripetal force", "Gravitational force", "Normal force"], ["مرکز گریز قوت", "مرکز مائل قوت", "ثقلی قوت", "عمودی قوت"], "Centrifugal force is the apparent outward reaction in circular motion."),
], SHORT=[
 ("7.1", "easy", "What is circular motion?", "دائروی حرکت کیا ہے؟",
  "Circular motion is the motion of a body along a circular path."),
 ("7.2", "medium", "Define centripetal force.", "مرکز مائل قوت کی تعریف کیجیے۔",
  "Centripetal force is the force needed to keep a body moving along a circular path; it is always directed towards the centre of the circle."),
 ("7.3", "medium", "Differentiate between centripetal and centrifugal force.", "مرکز مائل اور مرکز گریز قوت میں فرق واضح کیجیے۔",
  "Centripetal force acts towards the centre of the circular path and is a real force; centrifugal force is the apparent outward reaction felt by the rotating body."),
], LONG=[
 ("7.2", "hard", "Find the force required to keep a car of mass 2000 kg moving in an arc of radius 5 m at a speed of 10 m/s.", "⟨2000 kg⟩ کمیت والی گاڑی کو ⟨5 m⟩ رداس والے قوس پر ⟨10 m/s⟩ کی رفتار سے چلانے کے لیے درکار قوت معلوم کیجیے۔",
  "Centripetal force F = mv²/r = 2000 × (10)² / 5 = 2000 × 100 / 5 = 40000 N = 4×10⁴ N."),
])

# ───────── Unit 8: Work, Energy and Power ─────────
U[8] = dict(MCQ=[
 ("8.1", "easy", "Work is done when a force moves a body in the direction of the force; its SI unit is the:", "کام تب ہوتا ہے جب قوت کسی جسم کو قوت کی سمت میں حرکت دے؛ اس کی ایس آئی اکائی ہے:",
  ["Joule", "Newton", "Watt", "Pascal"], ["جول", "نیوٹن", "واٹ", "پاسکل"], "Work is measured in joules (1 J = 1 N·m)."),
 ("8.4", "medium", "The energy possessed by a body due to its motion is called:", "کسی جسم کی حرکت کی وجہ سے موجود توانائی کہلاتی ہے:",
  ["Kinetic energy", "Potential energy", "Heat energy", "Chemical energy"], ["حرکی توانائی", "قوّتِ وضعی توانائی", "حرارتی توانائی", "کیمیائی توانائی"], "Kinetic energy is the energy of motion, KE = ½mv²."),
 ("8.5", "medium", "The energy stored in a body due to its position or height is called:", "کسی جسم کی حالت یا اونچائی کی وجہ سے ذخیرہ شدہ توانائی کہلاتی ہے:",
  ["Potential energy", "Kinetic energy", "Sound energy", "Electrical energy"], ["قوّتِ وضعی توانائی", "حرکی توانائی", "صوتی توانائی", "برقی توانائی"], "Gravitational potential energy PE = mgh."),
 ("8.12", "easy", "The rate of doing work is called:", "کام کرنے کی شرح کہلاتی ہے:",
  ["Power", "Energy", "Force", "Momentum"], ["طاقت", "توانائی", "قوت", "معیارِ حرکت"], "Power is the rate of doing work; its unit is the watt."),
 ("8.10", "medium", "Which of the following is a renewable source of energy?", "درج ذیل میں سے توانائی کا قابلِ تجدید ذریعہ کون سا ہے؟",
  ["Wind energy", "Coal", "Petroleum", "Natural gas"], ["ہوا کی توانائی", "کوئلہ", "پٹرولیم", "قدرتی گیس"], "Wind energy is renewable; coal, petroleum and gas are fossil fuels."),
 ("8.12", "medium", "One watt is equal to:", "ایک واٹ برابر ہے:",
  ["One joule per second", "One newton per second", "One joule per metre", "One newton metre"], ["ایک جول فی سیکنڈ", "ایک نیوٹن فی سیکنڈ", "ایک جول فی میٹر", "ایک نیوٹن میٹر"], "1 watt = 1 joule/second."),
], SHORT=[
 ("8.1", "easy", "Define work and give its SI unit.", "کام کی تعریف کیجیے اور اس کی ایس آئی اکائی لکھیے۔",
  "Work is done when a force moves a body in the direction of the force; it is the product of force and distance moved in that direction, W = F d. Its SI unit is the joule (J)."),
 ("8.2", "medium", "Name any two renewable and two non-renewable sources of energy.", "توانائی کے کوئی دو قابلِ تجدید اور دو ناقابلِ تجدید ذرائع کے نام لکھیے۔",
  "Renewable: solar energy and wind energy. Non-renewable: coal and petroleum (fossil fuels)."),
 ("8.11", "medium", "What is meant by the efficiency of a system?", "کسی نظام کی کارکردگی (efficiency) سے کیا مراد ہے؟",
  "Efficiency is the ratio of useful output energy to the total input energy, usually expressed as a percentage."),
 ("8.11", "medium", "Is it possible to make a perpetual machine? Why?", "کیا دائمی مشین بنانا ممکن ہے؟ کیوں؟",
  "No. A perpetual machine would give more output than input energy, which violates the principle of conservation of energy."),
 ("8.12", "medium", "Define power and give its SI unit.", "طاقت کی تعریف کیجیے اور اس کی ایس آئی اکائی لکھیے۔",
  "Power is the rate at which work is done or energy is transferred, P = W/t; its SI unit is the watt (W)."),
], LONG=[
 ("8.1", "medium", "A force of 150 N is applied on a box and the box moves 7.5 m in the direction of the force. Calculate the work done.", "ایک ڈبے پر ⟨150 N⟩ قوت لگائی جاتی ہے اور ڈبہ قوت کی سمت میں ⟨7.5 m⟩ حرکت کرتا ہے۔ کیا گیا کام معلوم کیجیے۔",
  "Work W = F × d = 150 × 7.5 = 1125 J."),
 ("8.4", "hard", "The mass of a girl is 45 kg. If she is running at 10 m/s, calculate her kinetic energy.", "ایک لڑکی کی کمیت ⟨45 kg⟩ ہے۔ اگر وہ ⟨10 m/s⟩ سے دوڑ رہی ہو تو اس کی حرکی توانائی معلوم کیجیے۔",
  "KE = ½ m v² = ½ × 45 × (10)² = ½ × 45 × 100 = 2250 J."),
 ("8.12", "hard", "A man lifts a weight of 300 N through a vertical height of 2 m in 6 s. What power does he develop?", "ایک آدمی ⟨300 N⟩ وزن کو ⟨6 s⟩ میں ⟨2 m⟩ عمودی اونچائی تک اٹھاتا ہے۔ وہ کتنی طاقت پیدا کرتا ہے؟",
  "Work W = F × h = 300 × 2 = 600 J. Power P = W/t = 600/6 = 100 W."),
])

# ───────── Unit 9: Pressure ─────────
U[9] = dict(MCQ=[
 ("9.1", "easy", "The force acting normally per unit area is called:", "فی اکائی رقبہ عمودی طور پر عمل کرنے والی قوت کہلاتی ہے:",
  ["Pressure", "Thrust", "Weight", "Density"], ["دباؤ", "دھکیل", "وزن", "کثافت"], "Pressure = force / area; its SI unit is the pascal."),
 ("9.1", "easy", "The SI unit of pressure is the:", "دباؤ کی ایس آئی اکائی ہے:",
  ["Pascal", "Newton", "Joule", "Watt"], ["پاسکل", "نیوٹن", "جول", "واٹ"], "1 pascal = 1 N/m²."),
 ("9.5", "medium", "The pressure at a depth h in a liquid of density ρ is given by:", "کثافت ⟨ρ⟩ والے مائع میں گہرائی ⟨h⟩ پر دباؤ ہوتا ہے:",
  ["ρgh", "ρg/h", "ρh/g", "gh/ρ"], ["⟨ρgh⟩", "⟨ρg/h⟩", "⟨ρh/g⟩", "⟨gh/ρ⟩"], "Liquid pressure P = ρ g h."),
 ("9.7", "medium", "The principle that pressure applied to an enclosed liquid is transmitted equally in all directions is:", "یہ اصول کہ بند مائع پر لگایا گیا دباؤ ہر سمت میں یکساں منتقل ہوتا ہے، کہلاتا ہے:",
  ["Pascal's law", "Archimedes' principle", "Hooke's law", "Boyle's law"], ["پاسکل کا قانون", "ارشمیدس کا اصول", "ہُک کا قانون", "بوائل کا قانون"], "Pascal's law governs transmission of pressure in enclosed liquids."),
 ("9.3", "medium", "Atmospheric pressure is measured by a:", "فضائی دباؤ ناپا جاتا ہے:",
  ["Barometer", "Thermometer", "Manometer only", "Hydrometer"], ["بیرو میٹر", "تھرما میٹر", "صرف مینو میٹر", "ہائیڈرو میٹر"], "A (mercury) barometer measures atmospheric pressure."),
], SHORT=[
 ("9.1", "easy", "Define pressure and give its SI unit.", "دباؤ کی تعریف کیجیے اور اس کی ایس آئی اکائی لکھیے۔",
  "Pressure is the force acting normally (perpendicularly) per unit area, P = F/A; its SI unit is the pascal (Pa), equal to 1 N/m²."),
 ("9.3", "medium", "Why can water not be used as a barometric liquid?", "پانی کو بیرو میٹری مائع کے طور پر کیوں استعمال نہیں کیا جا سکتا؟",
  "Water has a low density, so an impractically tall column (about 10 m) would be needed to balance atmospheric pressure; mercury, being much denser, needs only about 0.76 m."),
 ("9.7", "medium", "State Pascal's law.", "پاسکل کا قانون بیان کیجیے۔",
  "Pressure applied to an enclosed liquid is transmitted without loss, equally in all directions, to every part of the liquid and the walls of the container."),
 ("9.7", "medium", "Name any one application of Pascal's law.", "پاسکل کے قانون کا کوئی ایک اطلاق بتائیے۔",
  "The hydraulic jack (and hydraulic brakes and the hydraulic press) work on Pascal's law."),
], LONG=[
 ("9.5", "hard", "The length, width and height of a water tank are 8 m, 5 m and 1.5 m. It is filled with water of density 1×10³ kg/m³ (g = 9.8 m/s²). Find (a) the pressure at the bottom and (b) the force on the bottom.", "ایک پانی کی ٹنکی کی لمبائی، چوڑائی اور اونچائی ⟨8 m, 5 m, 1.5 m⟩ ہے۔ یہ ⟨1×10³ kg/m³⟩ کثافت والے پانی سے بھری ہے (⟨g = 9.8 m/s²⟩)۔ معلوم کیجیے: (a) تہہ پر دباؤ، (b) تہہ پر قوت۔",
  "(a) P = ρ g h = 1000 × 9.8 × 1.5 = 14700 N/m² = 1.47×10⁴ Pa. (b) Area of base = 8 × 5 = 40 m²; force F = P × A = 14700 × 40 = 588000 N = 5.88×10⁵ N."),
 ("9.1", "medium", "A hammer exerts a force of 2.5 N on a nail of tip area 1 mm². Calculate the pressure on the nail.", "ایک ہتھوڑا ⟨1 mm²⟩ نوک والے کیل پر ⟨2.5 N⟩ قوت لگاتا ہے۔ کیل پر دباؤ معلوم کیجیے۔",
  "Area = 1 mm² = 1×10⁻⁶ m². Pressure P = F/A = 2.5 / (1×10⁻⁶) = 2.5×10⁶ N/m²."),
])

# ───────── Unit 10: Deformation of Solids ─────────
U[10] = dict(MCQ=[
 ("10.2", "easy", "According to Hooke's law, within the elastic limit the extension of a spring is directly proportional to the:", "ہُک کے قانون کے مطابق لچکی حد کے اندر کسی اسپرنگ کا کھنچاؤ براہِ راست متناسب ہوتا ہے:",
  ["Applied force", "Length of spring", "Mass of spring", "Area of spring"], ["لگائی گئی قوت کے", "اسپرنگ کی لمبائی کے", "اسپرنگ کی کمیت کے", "اسپرنگ کے رقبے کے"], "Hooke's law: extension ∝ applied force within the elastic limit."),
 ("10.2", "medium", "The constant of proportionality between force and extension of a spring is called the:", "کسی اسپرنگ کی قوت اور کھنچاؤ کے درمیان تناسب کا مستقل کہلاتا ہے:",
  ["Spring constant", "Elastic limit", "Density", "Stress"], ["اسپرنگ مستقل", "لچکی حد", "کثافت", "اجہاد (stress)"], "F = k x, where k is the spring constant."),
 ("10.2", "medium", "The SI unit of spring constant is:", "اسپرنگ مستقل کی ایس آئی اکائی ہے:",
  ["N/m", "N·m", "N", "m/N"], ["⟨N/m⟩", "⟨N·m⟩", "⟨N⟩", "⟨m/N⟩"], "Spring constant k = F/x has units of newton per metre (N/m)."),
], SHORT=[
 ("10.2", "medium", "State Hooke's law.", "ہُک کا قانون بیان کیجیے۔",
  "Within the elastic limit, the extension produced in a body is directly proportional to the applied force (stretching force)."),
 ("10.2", "medium", "What is meant by the spring constant?", "اسپرنگ مستقل سے کیا مراد ہے؟",
  "The spring constant is the force required to produce unit extension in a spring, k = F/x; its unit is N/m."),
 ("10.2", "medium", "What are the limitations of Hooke's law?", "ہُک کے قانون کی حدود کیا ہیں؟",
  "Hooke's law holds only up to the elastic limit; beyond it the body does not return to its original shape and extension is no longer proportional to the force."),
], LONG=[
 ("10.2", "hard", "A spring stretches by 5 mm when a weight of 10 N is attached to it. Calculate the spring constant.", "ایک اسپرنگ ⟨10 N⟩ وزن لٹکانے پر ⟨5 mm⟩ کھنچ جاتا ہے۔ اسپرنگ مستقل معلوم کیجیے۔",
  "Convert 5 mm = 0.005 m. Spring constant k = F/x = 10 / 0.005 = 2000 N/m."),
])

# ───────── Unit 11: Density ─────────
U[11] = dict(MCQ=[
 ("11.1", "easy", "The mass per unit volume of a substance is called its:", "کسی مادّے کی فی اکائی حجم کمیت کہلاتی ہے اس کی:",
  ["Density", "Weight", "Pressure", "Volume"], ["کثافت", "وزن", "دباؤ", "حجم"], "Density ρ = mass / volume."),
 ("11.1", "easy", "The SI unit of density is:", "کثافت کی ایس آئی اکائی ہے:",
  ["kg/m³", "kg·m³", "g/cm²", "N/m³"], ["⟨kg/m³⟩", "⟨kg·m³⟩", "⟨g/cm²⟩", "⟨N/m³⟩"], "Density is measured in kilograms per cubic metre."),
 ("11.1", "medium", "The density of water is approximately:", "پانی کی کثافت تقریباً ہے:",
  ["1000 kg/m³", "100 kg/m³", "10 kg/m³", "10000 kg/m³"], ["⟨1000 kg/m³⟩", "⟨100 kg/m³⟩", "⟨10 kg/m³⟩", "⟨10000 kg/m³⟩"], "The density of water is about 1000 kg/m³ (1 g/cm³)."),
], SHORT=[
 ("11.1", "easy", "Define density and give its SI unit.", "کثافت کی تعریف کیجیے اور اس کی ایس آئی اکائی لکھیے۔",
  "Density is the mass of a substance per unit volume, ρ = m/V; its SI unit is kilogram per cubic metre (kg/m³)."),
 ("11.3", "medium", "How can the density of an irregularly shaped solid be found?", "بے قاعدہ شکل والے ٹھوس کی کثافت کیسے معلوم کی جا سکتی ہے؟",
  "Its mass is found with a balance and its volume by the displacement of water in a measuring cylinder; density is then mass divided by volume."),
 ("11.1", "medium", "Why does a piece of ice float on water?", "برف کا ٹکڑا پانی پر کیوں تیرتا ہے؟",
  "The density of ice is less than that of water, so the upthrust is enough to support it and it floats."),
], LONG=[
 ("11.4", "hard", "An empty beaker has a mass of 150.7 g. When 100 mL of cooking oil is poured into it, the balance reads 222.5 g. Calculate the density of the cooking oil.", "ایک خالی بیکر کی کمیت ⟨150.7 g⟩ ہے۔ جب اس میں ⟨100 mL⟩ کھانے کا تیل ڈالا جاتا ہے تو ترازو ⟨222.5 g⟩ دکھاتا ہے۔ کھانے کے تیل کی کثافت معلوم کیجیے۔",
  "Mass of oil = 222.5 − 150.7 = 71.8 g. Volume = 100 mL = 100 cm³. Density = 71.8/100 = 0.718 g/cm³ = 718 kg/m³."),
 ("11.1", "medium", "The side of an iron cube is 20 cm and the density of iron is 7900 kg/m³ (g = 9.8 m/s²). Find (a) the volume and (b) the mass of the cube.", "لوہے کے مکعب کا ضلع ⟨20 cm⟩ اور لوہے کی کثافت ⟨7900 kg/m³⟩ ہے (⟨g = 9.8 m/s²⟩)۔ معلوم کیجیے: (a) مکعب کا حجم، (b) مکعب کی کمیت۔",
  "(a) Side = 0.2 m; volume V = (0.2)³ = 8×10⁻³ m³. (b) Mass m = ρ V = 7900 × 8×10⁻³ = 63.2 kg."),
])

# ───────── Unit 12: Particle Theory of Matter ─────────
# Built from the National Curriculum 2022-23 SLOs and the BTBB book's own contents (sections 12.1-12.9);
# the uploaded/official PDF is cut off after p235, so the full prose of this unit was not available.
U[12] = dict(MCQ=[
 ("12.3", "easy", "Which state of matter has a fixed volume but takes the shape of its container?", "مادے کی کون سی حالت کا حجم مقرر ہوتا ہے مگر وہ اپنے برتن کی شکل اختیار کر لیتی ہے؟",
  ["Liquid", "Solid", "Gas", "Plasma"], ["مائع", "ٹھوس", "گیس", "پلازما"], "A liquid has a fixed volume but no fixed shape."),
 ("12.4", "medium", "The fourth state of matter, made of ions and free electrons, is:", "مادے کی چوتھی حالت، جو آئنوں اور آزاد الیکٹرانوں پر مشتمل ہے:",
  ["Plasma", "Solid", "Liquid", "Gas"], ["پلازما", "ٹھوس", "مائع", "گیس"], "Plasma, found in stars and neon lights, is the fourth state of matter."),
 ("12.5", "medium", "The lowest possible temperature, called absolute zero, is approximately:", "ممکنہ کم ترین درجہ حرارت، جسے مطلق صفر کہتے ہیں، تقریباً ہے:",
  ["−273 °C", "0 °C", "100 °C", "−100 °C"], ["⟨−273 °C⟩", "⟨0 °C⟩", "⟨100 °C⟩", "⟨−100 °C⟩"], "Absolute zero is about −273 °C (0 K), where particles have least kinetic energy."),
 ("12.6", "medium", "As the temperature of an object rises, the average kinetic energy of its particles:", "جب کسی جسم کا درجہ حرارت بڑھتا ہے تو اس کے ذرات کی اوسط حرکی توانائی:",
  ["Increases", "Decreases", "Stays the same", "Becomes zero"], ["بڑھتی ہے", "گھٹتی ہے", "ایک جیسی رہتی ہے", "صفر ہو جاتی ہے"], "Higher temperature means greater average kinetic energy of particles."),
 ("12.7", "medium", "The two fixed points used to calibrate a Celsius thermometer are the ice point and the:", "سینٹی گریڈ ترمامیٹر کی درجہ بندی کے لیے دو مقررہ نقاط نقطۂ انجماد اور ... ہیں:",
  ["Steam point", "Boiling point of oil", "Room temperature", "Body temperature"], ["نقطۂ بخارات (steam point)", "تیل کا نقطۂ ابال", "کمرے کا درجہ حرارت", "جسم کا درجہ حرارت"], "The lower fixed point is the ice point (0 °C) and the upper is the steam point (100 °C)."),
], SHORT=[
 ("12.2", "easy", "State the main ideas of the particle theory of matter.", "مادے کے ذراتی نظریے کے بنیادی نکات بیان کیجیے۔",
  "Matter is made of tiny particles; these particles are in constant motion; they attract one another; and the spacing and motion of the particles differ in solids, liquids and gases."),
 ("12.3", "medium", "Differentiate between the arrangement of particles in a solid and a gas.", "ٹھوس اور گیس میں ذرات کی ترتیب میں فرق واضح کیجیے۔",
  "In a solid the particles are closely packed in a regular pattern, vibrate about fixed positions and have strong forces between them; in a gas the particles are far apart, move freely and fast in all directions, and have very weak forces between them."),
 ("12.5", "medium", "What is absolute zero?", "مطلق صفر (absolute zero) کیا ہے؟",
  "Absolute zero is the lowest possible temperature, about −273 °C (0 on the Kelvin scale), at which the particles of matter have the least possible kinetic energy."),
 ("12.7", "medium", "What is meant by the ice point and the steam point of a thermometer?", "ترمامیٹر کے نقطۂ انجماد اور نقطۂ بخارات سے کیا مراد ہے؟",
  "The ice point is the temperature of pure melting ice (0 °C) and the steam point is the temperature of steam from water boiling at standard pressure (100 °C); these are the two fixed points used to mark a Celsius thermometer."),
], LONG=[
 ("12.5", "hard", "The temperature of a body is 27 °C. Convert it to the Kelvin (absolute) scale, and also convert 373 K back to the Celsius scale.", "ایک جسم کا درجہ حرارت ⟨27 °C⟩ ہے۔ اسے کیلون (مطلق) پیمانے میں تبدیل کیجیے، اور ⟨373 K⟩ کو واپس سینٹی گریڈ پیمانے میں تبدیل کیجیے۔",
  "Kelvin = Celsius + 273, so 27 °C = 27 + 273 = 300 K. And Celsius = Kelvin − 273, so 373 K = 373 − 273 = 100 °C."),
 ("12.3", "medium", "Using the particle theory, explain the three states of matter (solid, liquid and gas).", "ذراتی نظریے کی مدد سے مادے کی تین حالتوں (ٹھوس، مائع اور گیس) کی وضاحت کیجیے۔",
  "In a solid the particles are tightly packed in a fixed, regular arrangement with strong forces; they only vibrate in place, so a solid has a fixed shape and volume. In a liquid the particles are close but not fixed, with weaker forces; they can slide past one another, so a liquid keeps its volume but takes the shape of its container. In a gas the particles are far apart with very weak forces and move rapidly in all directions, so a gas has neither a fixed shape nor a fixed volume and fills its container."),
])

# ───────── Unit 13: Magnetism ─────────
# Built from the National Curriculum 2022-23 SLOs and the BTBB book's own contents (sections 13.1-13.7);
# this unit begins on book page 250, which is beyond the end of the available PDF, so the book prose was not available.
U[13] = dict(MCQ=[
 ("13.1", "easy", "A freely suspended bar magnet always comes to rest pointing:", "آزادانہ لٹکا ہوا سلاخی مقناطیس ہمیشہ کس سمت ٹھہرتا ہے؟",
  ["North–south", "East–west", "Up–down", "Any direction"], ["شمالاً جنوباً", "مشرقاً مغرباً", "اوپر نیچے", "کسی بھی سمت"], "A freely suspended magnet aligns itself in the north–south direction."),
 ("13.2", "easy", "Which of the following is a magnetic material?", "درج ذیل میں سے کون سا مقناطیسی مادہ ہے؟",
  ["Iron", "Wood", "Plastic", "Copper"], ["لوہا", "لکڑی", "پلاسٹک", "تانبا"], "Iron (like nickel and cobalt) is attracted by a magnet; wood, plastic and copper are non-magnetic."),
 ("13.3", "medium", "When the like poles of two magnets are brought close, they:", "جب دو مقناطیسوں کے ہم نام قطب قریب لائے جائیں تو وہ:",
  ["Repel each other", "Attract each other", "Do nothing", "Join together"], ["ایک دوسرے کو دفع کرتے ہیں", "ایک دوسرے کو کھینچتے ہیں", "کچھ نہیں کرتے", "جڑ جاتے ہیں"], "Like poles repel; unlike poles attract."),
 ("13.5", "medium", "A magnet that keeps its magnetism for a long time is called a:", "وہ مقناطیس جو اپنی مقناطیسیت دیر تک برقرار رکھے، کہلاتا ہے:",
  ["Permanent magnet", "Temporary magnet", "Electromagnet", "Weak magnet"], ["مستقل مقناطیس", "عارضی مقناطیس", "برقی مقناطیس", "کمزور مقناطیس"], "A permanent magnet (e.g. steel) retains its magnetism, unlike a temporary one (soft iron)."),
 ("13.6", "medium", "The region around a magnet where its force can be detected is called the:", "مقناطیس کے گرد وہ خطہ جہاں اس کی قوت محسوس کی جا سکے، کہلاتا ہے:",
  ["Magnetic field", "Magnetic pole", "Neutral point", "Axis"], ["مقناطیسی میدان", "مقناطیسی قطب", "نیوٹرل نقطہ", "محور"], "The magnetic field is the region where a magnet's force acts."),
], SHORT=[
 ("13.2", "easy", "Differentiate between magnetic and non-magnetic materials with one example of each.", "مقناطیسی اور غیر مقناطیسی مادوں میں فرق ایک ایک مثال سمیت واضح کیجیے۔",
  "Magnetic materials are attracted by a magnet, e.g. iron; non-magnetic materials are not attracted by a magnet, e.g. wood or plastic."),
 ("13.4", "medium", "What is induced magnetism?", "القائی مقناطیسیت (induced magnetism) کیا ہے؟",
  "Induced magnetism is the temporary magnetism produced in a magnetic material (such as a piece of soft iron) when it is brought near or placed in contact with a magnet; it is lost when the magnet is removed."),
 ("13.5", "medium", "Differentiate between a temporary and a permanent magnet.", "عارضی اور مستقل مقناطیس میں فرق واضح کیجیے۔",
  "A temporary magnet (e.g. soft iron) is easy to magnetise but loses its magnetism quickly; a permanent magnet (e.g. steel) is harder to magnetise but keeps its magnetism for a long time."),
], LONG=[
 ("13.6", "medium", "What is a magnetic field? Describe the properties of magnetic field lines.", "مقناطیسی میدان کیا ہے؟ مقناطیسی میدانی خطوط کی خصوصیات بیان کیجیے۔",
  "A magnetic field is the region around a magnet in which its magnetic force can be felt by another magnet or magnetic material. Its direction and strength are shown by magnetic field lines, which have these properties: they run from the north pole to the south pole outside the magnet; they never cross one another; they are closer together where the field is stronger (near the poles) and farther apart where it is weaker; and each line forms a closed loop."),
])
