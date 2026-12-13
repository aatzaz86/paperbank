# -*- coding: utf-8 -*-
"""Sindh boards Physics XII (HSSC-II) — standard HSSC-II Physics content (chapters 11-19), complementing the Sindh XI
book (which ends at Geometrical Optics). Chapter numbering to be verified against the ZUEB Grade XII Physics syllabus
2025. Written in our own words; every item carries English and Urdu (⟨ ⟩ = text that reads LTR). Numericals use g = 10 m/s².
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT (4 marks): (sec, diff, q, q_ur, ans)
LONGA / LONGB (8 marks each): (sec, diff, q, q_ur, ans)"""

U = {}

# ───────────── Chapter 11: Heat and Thermodynamics ─────────────
U[11] = dict(MCQ=[
("11.1", "easy", "At constant temperature, the pressure of a gas is inversely proportional to its volume. This is:", "مستقل درجہ حرارت پر گیس کا دباؤ اس کے حجم کے بالعکس متناسب ہوتا ہے، یہ ہے:",
 ["Boyle's law", "Charles's law", "Gay-Lussac's law", "Avogadro's law"], ["بوائل کا قانون", "چارلس کا قانون", "گے لوساک کا قانون", "ایواگاڈرو کا قانون"],
 "Boyle's law: PV = constant at constant T."),
("11.2", "medium", "The first law of thermodynamics is a statement of the conservation of:", "تھرموڈائنامکس کا پہلا قانون کس کے بقا کا بیان ہے؟",
 ["energy", "momentum", "charge", "mass"], ["توانائی", "مومینٹم", "چارج", "کمیت"],
 "ΔU = Q − W expresses conservation of energy."),
("11.1", "medium", "The average translational kinetic energy of gas molecules depends only on the:", "گیس کے سالموں کی اوسط منتقلی حرکی توانائی صرف کس پر منحصر ہے؟",
 ["absolute temperature", "pressure", "volume", "molar mass"], ["مطلق درجہ حرارت", "دباؤ", "حجم", "مولر کمیت"],
 "KE = (3/2)kT, depends only on absolute temperature."),
("11.4", "medium", "The efficiency of a Carnot engine working between 300 K and 600 K is:", "⟨300 K⟩ اور ⟨600 K⟩ کے درمیان کام کرنے والے کارنو انجن کی کارکردگی ہے:",
 ["50%", "100%", "25%", "75%"], ["⟨50%⟩", "⟨100%⟩", "⟨25%⟩", "⟨75%⟩"],
 "η = 1 − T_cold/T_hot = 1 − 300/600 = 0.5 = 50%."),
], SHORT=[
("11.1", "easy", "State the postulates of the kinetic molecular theory of gases.", "گیسوں کے حرکی سالماتی نظریے کے مفروضات بیان کیجیے۔",
 "Gas molecules are very large in number, very small and far apart; they move randomly in straight lines; collisions between them and with the walls are perfectly elastic; the force between them is negligible except during collisions; and the average kinetic energy of the molecules is directly proportional to the absolute temperature of the gas."),
("11.2", "medium", "State the first law of thermodynamics and write its equation.", "تھرموڈائنامکس کا پہلا قانون اور اس کی مساوات لکھیے۔",
 "The first law of thermodynamics states that the heat Q given to a system equals the increase in its internal energy ΔU plus the work W done by the system: Q = ΔU + W. It is a form of the law of conservation of energy."),
("11.4", "medium", "Define the efficiency of a heat engine.", "حرارتی انجن کی کارکردگی کی تعریف کیجیے۔",
 "The efficiency of a heat engine is the ratio of the useful work output to the heat energy input: η = W/Q_in = 1 − Q_out/Q_in. It is always less than 1 (100%) because some heat is always rejected to the cold reservoir."),
], LONGA=[
("11.2", "medium", "State and explain the first law of thermodynamics and apply it to isothermal and adiabatic processes.", "تھرموڈائنامکس کے پہلے قانون کو بیان و وضاحت کیجیے اور اسے ہم حرارتی اور حرارتی علیحدگی کے عوامل پر لاگو کیجیے۔",
 "The first law of thermodynamics states that the heat Q supplied to a system is used to increase its internal energy ΔU and to do external work W: Q = ΔU + W. It is the law of conservation of energy applied to heat. In an isothermal process the temperature stays constant, so ΔU = 0 and all the heat supplied is converted into work (Q = W). In an adiabatic process no heat enters or leaves the system (Q = 0), so any work done is at the expense of internal energy (W = −ΔU); the gas cools when it expands adiabatically and warms when compressed. These applications show how the first law governs the exchange between heat, internal energy and work."),
], LONGB=[
("11.4", "medium", "Describe the Carnot cycle and derive the expression for the efficiency of a Carnot engine.", "کارنو چکر بیان کیجیے اور کارنو انجن کی کارکردگی کا کلیہ اخذ کیجیے۔",
 "A Carnot engine is an ideal engine that works in a reversible cycle between a hot reservoir at temperature T1 and a cold reservoir at temperature T2. The Carnot cycle has four steps: (1) isothermal expansion at T1, absorbing heat Q1; (2) adiabatic expansion, the gas cooling to T2; (3) isothermal compression at T2, rejecting heat Q2; (4) adiabatic compression back to the start. The work done per cycle is W = Q1 − Q2. The efficiency is η = W/Q1 = (Q1 − Q2)/Q1 = 1 − Q2/Q1. For a Carnot engine Q2/Q1 = T2/T1, so η = 1 − T2/T1, where the temperatures are absolute (in kelvin). This is the maximum possible efficiency of any engine working between these two temperatures, and it shows that efficiency can be 100% only if the cold reservoir is at absolute zero, which is impossible."),
])

# ───────────── Chapter 12: Electrostatics ─────────────
U[12] = dict(MCQ=[
("12.1", "easy", "The force between two point charges is directly proportional to the product of the charges and inversely proportional to the square of the distance. This is:", "دو نقطہ چارجوں کے درمیان قوت چارجوں کے حاصل ضرب کے راست اور فاصلے کے مربع کے بالعکس متناسب ہوتی ہے، یہ ہے:",
 ["Coulomb's law", "Gauss's law", "Ohm's law", "Faraday's law"], ["کولمب کا قانون", "گاؤس کا قانون", "اوہم کا قانون", "فیراڈے کا قانون"],
 "Coulomb's law: F = kq₁q₂/r²."),
("12.3", "medium", "The electric potential at a distance r from a point charge q is given by:", "نقطہ چارج ⟨q⟩ سے فاصلے ⟨r⟩ پر برقی پوٹینشل ہے:",
 ["kq/r", "kq/r²", "kq²/r", "kqr"], ["⟨kq/r⟩", "⟨kq/r²⟩", "⟨kq²/r⟩", "⟨kqr⟩"],
 "V = kq/r; the field is kq/r²."),
("12.4", "medium", "The capacitance of a parallel-plate capacitor increases when:", "متوازی پلیٹ کپیسیٹر کی گنجائش بڑھتی ہے جب:",
 ["the plate area increases", "the plate separation increases", "the charge decreases", "the voltage increases"], ["پلیٹ کا رقبہ بڑھے", "پلیٹوں کا فاصلہ بڑھے", "چارج کم ہو", "وولٹیج بڑھے"],
 "C = ε₀A/d; C rises with area A, falls with separation d."),
("12.1", "medium", "The unit of electric charge is the:", "برقی چارج کا یونٹ ہے:",
 ["coulomb", "ampere", "volt", "farad"], ["کولمب", "ایمپیئر", "وولٹ", "فیراڈ"],
 "Charge is measured in coulombs (C)."),
], SHORT=[
("12.1", "easy", "State Coulomb's law and write its mathematical form.", "کولمب کا قانون بیان کیجیے اور اس کی ریاضیاتی صورت لکھیے۔",
 "Coulomb's law states that the electrostatic force between two point charges is directly proportional to the product of the charges and inversely proportional to the square of the distance between them, acting along the line joining them. Mathematically, F = k q₁q₂/r², where k = 9 × 10⁹ N m² C⁻²."),
("12.2", "medium", "Define electric field intensity and give its unit.", "برقی میدان کی شدت کی تعریف اور اس کا یونٹ لکھیے۔",
 "Electric field intensity at a point is the force experienced by a unit positive test charge placed at that point: E = F/q. It is a vector directed along the force on a positive charge, and its SI unit is the newton per coulomb (N/C) or volt per metre (V/m)."),
("12.4", "medium", "A 5 µF capacitor is charged to 200 V. Find the charge stored and the energy stored.", "ایک ⟨5 µF⟩ کپیسیٹر کو ⟨200 V⟩ تک چارج کیا جاتا ہے۔ ذخیرہ شدہ چارج اور توانائی معلوم کیجیے۔",
 "Charge Q = CV = 5 × 10⁻⁶ × 200 = 1 × 10⁻³ C = 1 mC. Energy E = ½CV² = ½ × 5 × 10⁻⁶ × (200)² = ½ × 5 × 10⁻⁶ × 40000 = 0.1 J."),
], LONGA=[
("12.2", "medium", "State Gauss's law and use it to find the electric field due to an infinite sheet of charge.", "گاؤس کا قانون بیان کیجیے اور اس سے چارج کی لامحدود چادر کی وجہ سے برقی میدان معلوم کیجیے۔",
 "Gauss's law states that the total electric flux through any closed surface is equal to 1/ε₀ times the total charge enclosed by the surface: Φ = Q_enclosed/ε₀. To find the field of an infinite sheet of charge with surface charge density σ, we take a cylindrical Gaussian surface piercing the sheet, with its two flat ends of area A parallel to the sheet. By symmetry the field E is perpendicular to the sheet and comes out of both ends, so the flux is Φ = E·A + E·A = 2EA. The charge enclosed is σA. By Gauss's law, 2EA = σA/ε₀, which gives E = σ/(2ε₀). The field of an infinite charged sheet is therefore uniform and independent of the distance from the sheet."),
], LONGB=[
("12.4", "medium", "Define capacitance and derive the expression for the capacitance of a parallel-plate capacitor, and the energy it stores.", "گنجائش کی تعریف کیجیے اور متوازی پلیٹ کپیسیٹر کی گنجائش اور اس میں ذخیرہ توانائی کا کلیہ اخذ کیجیے۔",
 "Capacitance is the ability of a conductor to store charge, defined as the charge stored per unit potential difference: C = Q/V. Its unit is the farad (F). For a parallel-plate capacitor with plate area A and separation d, the uniform field between the plates is E = σ/ε₀ = Q/(ε₀A), and the potential difference is V = Ed = Qd/(ε₀A). Therefore the capacitance is C = Q/V = ε₀A/d. If a dielectric of relative permittivity εr fills the gap, C = εrε₀A/d. The energy stored in a charged capacitor is the work done to charge it: E = ½QV = ½CV² = ½Q²/C. Thus the capacitance depends only on the geometry and the dielectric, and the stored energy increases with the square of the voltage."),
])

# ───────────── Chapter 13: Current Electricity ─────────────
U[13] = dict(MCQ=[
("13.1", "easy", "Electric current is defined as the rate of flow of:", "برقی رو کی تعریف ہے کس کے بہاؤ کی شرح:",
 ["charge", "energy", "mass", "voltage"], ["چارج", "توانائی", "کمیت", "وولٹیج"],
 "I = Q/t, the rate of flow of charge."),
("13.2", "easy", "According to Ohm's law, V is equal to:", "اوہم کے قانون کے مطابق ⟨V⟩ برابر ہے:",
 ["IR", "I/R", "R/I", "I²R"], ["⟨IR⟩", "⟨I/R⟩", "⟨R/I⟩", "⟨I²R⟩"],
 "Ohm's law: V = IR."),
("13.4", "medium", "The power dissipated in a resistor R carrying current I is:", "رو ⟨I⟩ لے جانے والے مزاحم ⟨R⟩ میں خرچ ہونے والی طاقت ہے:",
 ["I²R", "IR", "I/R", "IR²"], ["⟨I²R⟩", "⟨IR⟩", "⟨I/R⟩", "⟨IR²⟩"],
 "P = I²R = VI = V²/R."),
("13.2", "medium", "Three 6 Ω resistors connected in parallel give a combined resistance of:", "تین ⟨6 Ω⟩ مزاحم متوازی میں جوڑنے سے مجموعی مزاحمت ہے:",
 ["2 Ω", "18 Ω", "6 Ω", "3 Ω"], ["⟨2 Ω⟩", "⟨18 Ω⟩", "⟨6 Ω⟩", "⟨3 Ω⟩"],
 "1/R = 1/6 + 1/6 + 1/6 = 3/6, so R = 2 Ω."),
], SHORT=[
("13.1", "easy", "Define electric current and give its unit.", "برقی رو کی تعریف اور یونٹ لکھیے۔",
 "Electric current is the rate of flow of electric charge through a conductor: I = Q/t. Its SI unit is the ampere (A); one ampere is one coulomb of charge flowing per second."),
("13.3", "medium", "Differentiate between EMF and potential difference.", "برقی محرک قوت (⟨EMF⟩) اور پوٹینشل فرق میں فرق کیجیے۔",
 "EMF (electromotive force) is the total energy given by a source (such as a cell) to each coulomb of charge, measured when no current flows. Potential difference is the energy used by each coulomb of charge across a part of the circuit. The EMF is always a little greater than the terminal potential difference because some energy is lost in the internal resistance of the source."),
("13.4", "medium", "A heater draws 5 A from a 220 V supply. Find its power and resistance.", "ایک ہیٹر ⟨220 V⟩ سپلائی سے ⟨5 A⟩ رو لیتا ہے۔ اس کی طاقت اور مزاحمت معلوم کیجیے۔",
 "Power P = VI = 220 × 5 = 1100 W. Resistance R = V/I = 220/5 = 44 Ω."),
], LONGA=[
("13.4", "medium", "State Kirchhoff's two laws and explain their basis.", "کرش ہوف کے دونوں قوانین بیان کیجیے اور ان کی بنیاد کی وضاحت کیجیے۔",
 "Kirchhoff's two laws help analyse complex circuits. (1) Kirchhoff's current law (junction rule): the sum of currents entering a junction equals the sum of currents leaving it (ΣI_in = ΣI_out). It is based on the conservation of charge, since charge cannot pile up at a point. (2) Kirchhoff's voltage law (loop rule): around any closed loop, the algebraic sum of all the EMFs equals the algebraic sum of all the potential drops (ΣEMF = ΣIR). It is based on the conservation of energy, since a charge taken round a loop returns to its starting potential. Using these laws with proper sign conventions, the currents and voltages in a network of resistors and cells can be found."),
], LONGB=[
("13.2", "medium", "Define resistivity. Derive how resistances combine in series and in parallel.", "مزاحمیت کی تعریف کیجیے۔ سلسلہ وار اور متوازی میں مزاحمتوں کے جمع ہونے کا کلیہ اخذ کیجیے۔",
 "The resistance of a wire is R = ρL/A, where ρ is the resistivity, a property of the material equal to the resistance of a unit cube of it (unit: ohm-metre). In a series combination the same current I flows through each resistor and the total voltage is the sum of the voltages: V = V1 + V2 + V3 = I(R1 + R2 + R3), so the equivalent resistance is Rs = R1 + R2 + R3. In a parallel combination the voltage V is the same across each resistor and the total current is the sum of the branch currents: I = V/R1 + V/R2 + V/R3, so 1/Rp = 1/R1 + 1/R2 + 1/R3. Thus series resistances add directly, while for parallel resistances the reciprocals add, giving an equivalent resistance smaller than the smallest resistor."),
])

# ───────────── Chapter 14: Electromagnetism ─────────────
U[14] = dict(MCQ=[
("14.1", "easy", "A magnetic field is produced around a wire when it carries:", "تار کے گرد مقناطیسی میدان بنتا ہے جب اس میں بہتی ہے:",
 ["an electric current", "static charge", "heat", "sound"], ["برقی رو", "ساکن چارج", "حرارت", "آواز"],
 "A moving charge (current) produces a magnetic field."),
("14.2", "medium", "The force on a current-carrying conductor of length L in a magnetic field B is maximum when the conductor is:", "مقناطیسی میدان ⟨B⟩ میں رو بردار موصل ⟨L⟩ پر قوت زیادہ سے زیادہ ہوتی ہے جب موصل ہو:",
 ["perpendicular to B", "parallel to B", "anti-parallel to B", "at 45° to B"], ["⟨B⟩ کے عمودی", "⟨B⟩ کے متوازی", "⟨B⟩ کے مخالف متوازی", "⟨B⟩ سے ⟨45°⟩ پر"],
 "F = BIL sinθ is maximum when θ = 90°."),
("14.2", "medium", "The direction of the force on a current-carrying conductor in a magnetic field is given by:", "مقناطیسی میدان میں رو بردار موصل پر قوت کی سمت معلوم کرنے کا طریقہ ہے:",
 ["Fleming's left-hand rule", "Fleming's right-hand rule", "Lenz's law", "Ohm's law"], ["فلیمنگ کا بایاں ہاتھ قاعدہ", "فلیمنگ کا دایاں ہاتھ قاعدہ", "لینز کا قانون", "اوہم کا قانون"],
 "Fleming's left-hand rule gives the force (motor) direction."),
("14.1", "easy", "The SI unit of magnetic flux density is the:", "مقناطیسی فلکس کثافت کا ⟨SI⟩ یونٹ ہے:",
 ["tesla", "weber", "henry", "ampere"], ["ٹیسلا", "ویبر", "ہینری", "ایمپیئر"],
 "Magnetic flux density B is measured in tesla (T)."),
], SHORT=[
("14.2", "easy", "Write the formula for the force on a current-carrying conductor in a magnetic field and name the quantities.", "مقناطیسی میدان میں رو بردار موصل پر قوت کا کلیہ اور مقداروں کے نام لکھیے۔",
 "The force is F = BIL sinθ, where B is the magnetic flux density, I is the current, L is the length of the conductor in the field, and θ is the angle between the conductor and the field. The force is maximum (BIL) when θ = 90° and zero when the conductor is parallel to the field."),
("14.3", "medium", "On what factors does the torque on a current-carrying coil in a magnetic field depend?", "مقناطیسی میدان میں رو بردار کوائل پر ٹارک کن عوامل پر منحصر ہے؟",
 "The torque on a current-carrying coil is τ = BINA cosα (or BINA when the plane of the coil is parallel to the field), so it depends on the magnetic flux density B, the current I, the number of turns N, the area A of the coil, and the orientation of the coil in the field. This torque is the principle of the galvanometer and the electric motor."),
("14.4", "medium", "Write two practical applications of electromagnetism.", "برقی مقناطیسیت کے دو عملی استعمال لکھیے۔",
 "Electromagnetism is used in the electric motor, which turns electrical energy into mechanical energy using the force on a current-carrying coil; in the moving-coil galvanometer and analogue meters; in loudspeakers; in electromagnets used in cranes and relays; and in the working of many machines and measuring instruments."),
], LONGA=[
("14.2", "medium", "Describe the force experienced by a current-carrying conductor in a magnetic field and explain the working of a D.C. motor.", "مقناطیسی میدان میں رو بردار موصل پر قوت بیان کیجیے اور ڈی سی موٹر کا عمل سمجھائیے۔",
 "When a conductor carrying current I is placed in a magnetic field B at an angle θ, it experiences a force F = BIL sinθ, perpendicular to both the current and the field, whose direction is given by Fleming's left-hand rule. A D.C. motor uses this force. It has a rectangular coil placed between the poles of a magnet; current is supplied to the coil through a split-ring commutator and brushes. The two sides of the coil carry current in opposite directions, so they experience equal and opposite forces, producing a torque that rotates the coil. When the coil passes the vertical position, the commutator reverses the current direction in the coil, so the torque keeps acting in the same sense and the coil continues to rotate. In this way electrical energy is converted into continuous mechanical (rotational) energy."),
], LONGB=[
("14.1", "medium", "Explain the magnetic field produced by a current and state the rules used to find its direction.", "رو کی وجہ سے پیدا ہونے والے مقناطیسی میدان کی وضاحت کیجیے اور اس کی سمت معلوم کرنے کے قواعد بیان کیجیے۔",
 "An electric current produces a magnetic field around it. For a long straight conductor, the magnetic field lines are concentric circles around the wire, and their direction is found by the right-hand grip rule: if the thumb of the right hand points along the current, the curled fingers give the direction of the field. The field is stronger near the wire and weaker farther away. For a circular loop or a solenoid (a coil of many turns), the fields of all the turns add up to give a strong, nearly uniform field inside, resembling that of a bar magnet; the right-hand rule gives its north pole. The strength of the field increases with the current, the number of turns and the use of a soft-iron core. These current-produced fields are the basis of electromagnets, motors and many devices."),
])

# ───────────── Chapter 15: Electromagnetic Induction and Alternating Current ─────────────
U[15] = dict(MCQ=[
("15.1", "easy", "An EMF is induced in a coil whenever the magnetic flux through it:", "کوائل میں برقی محرک قوت پیدا ہوتی ہے جب اس سے گزرنے والا مقناطیسی فلکس:",
 ["changes", "stays constant", "becomes zero only", "is maximum"], ["تبدیل ہو", "مستقل رہے", "صرف صفر ہو", "زیادہ سے زیادہ ہو"],
 "Faraday: induced EMF ∝ rate of change of flux."),
("15.2", "medium", "The direction of an induced current always opposes the change producing it. This is:", "القا شدہ رو کی سمت ہمیشہ اس تبدیلی کی مخالفت کرتی ہے جو اسے پیدا کرتی ہے، یہ ہے:",
 ["Lenz's law", "Ohm's law", "Coulomb's law", "Ampere's law"], ["لینز کا قانون", "اوہم کا قانون", "کولمب کا قانون", "ایمپیئر کا قانون"],
 "Lenz's law expresses conservation of energy in induction."),
("15.3", "medium", "A step-up transformer has more turns in its:", "اسٹیپ اپ ٹرانسفارمر میں زیادہ لپیٹ ہوتی ہیں:",
 ["secondary coil", "primary coil", "iron core", "both coils equally"], ["ثانوی کوائل میں", "ابتدائی کوائل میں", "لوہے کے کور میں", "دونوں میں برابر"],
 "Step-up: Ns > Np, so output voltage is higher."),
("15.4", "medium", "The rms value of an alternating current of peak value I₀ is:", "عروجی قدر ⟨I₀⟩ والی متبادل رو کی ⟨rms⟩ قدر ہے:",
 ["I₀/√2", "I₀√2", "2I₀", "I₀/2"], ["⟨I₀/√2⟩", "⟨I₀√2⟩", "⟨2I₀⟩", "⟨I₀/2⟩"],
 "I_rms = I₀/√2 ≈ 0.707 I₀."),
], SHORT=[
("15.2", "easy", "State Faraday's law and Lenz's law of electromagnetic induction.", "برقی مقناطیسی القا کے فیراڈے اور لینز کے قوانین بیان کیجیے۔",
 "Faraday's law states that the induced EMF in a circuit is directly proportional to the rate of change of magnetic flux through it: EMF = −N(ΔΦ/Δt). Lenz's law states that the direction of the induced current is always such that it opposes the change in flux that produces it; the minus sign in Faraday's law represents Lenz's law, and it follows from the conservation of energy."),
("15.3", "medium", "A transformer has 100 turns in the primary and 500 in the secondary. If the primary voltage is 220 V, find the secondary voltage.", "ایک ٹرانسفارمر کی ابتدائی کوائل میں ⟨100⟩ اور ثانوی میں ⟨500⟩ لپیٹ ہیں۔ اگر ابتدائی وولٹیج ⟨220 V⟩ ہو تو ثانوی وولٹیج معلوم کیجیے۔",
 "For an ideal transformer, Vs/Vp = Ns/Np, so Vs = Vp × (Ns/Np) = 220 × (500/100) = 220 × 5 = 1100 V. It is a step-up transformer."),
("15.4", "medium", "What is meant by the rms value of an alternating current?", "متبادل رو کی ⟨rms⟩ قدر سے کیا مراد ہے؟",
 "The rms (root-mean-square) value of an alternating current is the value of a steady direct current that would produce the same heating effect in a given resistor in the same time. For a sinusoidal current, I_rms = I₀/√2, where I₀ is the peak value. Household AC voltages are quoted as rms values."),
], LONGA=[
("15.3", "medium", "Describe the construction and working of a transformer and write its relations.", "ٹرانسفارمر کی ساخت اور عمل بیان کیجیے اور اس کے تعلقات لکھیے۔",
 "A transformer changes the voltage of an alternating current. It has two coils, a primary and a secondary, wound on a common soft-iron core. When alternating current flows in the primary, it sets up a changing magnetic flux in the core, which links the secondary and induces an alternating EMF in it (mutual induction). For an ideal transformer, Vs/Vp = Ns/Np, where N is the number of turns. If Ns > Np it is a step-up transformer (higher output voltage), and if Ns < Np it is a step-down transformer. For an ideal (100% efficient) transformer the input power equals the output power, so VpIp = VsIs, which means the current changes in the opposite ratio to the voltage. Transformers work only on AC and are used to raise voltage for long-distance transmission and lower it for domestic use; energy losses are reduced by using a laminated core and thick low-resistance windings."),
], LONGB=[
("15.1", "medium", "Explain electromagnetic induction and the factors on which the induced EMF depends, with everyday applications.", "برقی مقناطیسی القا اور القا شدہ ⟨EMF⟩ کے انحصار کے عوامل روزمرہ استعمالات کے ساتھ بیان کیجیے۔",
 "Electromagnetic induction is the production of an EMF (and current) in a conductor when the magnetic flux through it changes. It can be caused by moving a magnet near a coil, moving the coil in a field, or changing the current in a nearby coil. By Faraday's law the induced EMF, EMF = −N(ΔΦ/Δt), is larger when the number of turns N is greater, when the magnetic field is stronger, when the area of the coil is larger, and when the flux changes more rapidly (faster motion). Lenz's law gives its direction, opposing the change. Everyday applications include the A.C. and D.C. generators that produce almost all our electricity, transformers, induction cookers, microphones and the magnetic braking used in some vehicles. Electromagnetic induction is thus the basis of modern electrical power generation."),
])

# ───────────── Chapter 16: Physics of Solids and Electronics ─────────────
U[16] = dict(MCQ=[
("16.2", "easy", "A material whose conductivity lies between that of a conductor and an insulator is a:", "جس مادے کی موصلیت موصل اور عازل کے درمیان ہو وہ ہے:",
 ["semiconductor", "superconductor", "dielectric", "metal"], ["نیم موصل (سیمی کنڈکٹر)", "فوق موصل", "عازل", "دھات"],
 "Semiconductors (e.g. silicon) lie between conductors and insulators."),
("16.2", "medium", "Adding a small amount of impurity to a pure semiconductor is called:", "خالص نیم موصل میں تھوڑی مقدار میں ملاوٹ شامل کرنا کہلاتا ہے:",
 ["doping", "etching", "rectification", "amplification"], ["ڈوپنگ", "ایچنگ", "ریکٹیفیکیشن", "ایمپلیفیکیشن"],
 "Doping adds donor or acceptor atoms to make n- or p-type."),
("16.3", "medium", "A p-n junction diode allows current to flow mainly in:", "⟨p-n⟩ جنکشن ڈایوڈ رو کو بنیادی طور پر کس سمت گزرنے دیتا ہے:",
 ["one direction", "both directions", "no direction", "a circular path"], ["ایک سمت", "دونوں سمتوں", "کسی سمت نہیں", "دائروی راہ"],
 "A diode conducts in forward bias, blocks in reverse bias."),
("16.4", "easy", "The logic gate whose output is 1 only when both inputs are 1 is the:", "وہ لاجک گیٹ جس کا آؤٹ پٹ صرف اس وقت ⟨1⟩ ہو جب دونوں ان پٹ ⟨1⟩ ہوں:",
 ["AND gate", "OR gate", "NOT gate", "NOR gate"], ["⟨AND⟩ گیٹ", "⟨OR⟩ گیٹ", "⟨NOT⟩ گیٹ", "⟨NOR⟩ گیٹ"],
 "AND gives 1 only for all-1 inputs."),
], SHORT=[
("16.2", "easy", "Differentiate between n-type and p-type semiconductors.", "⟨n-type⟩ اور ⟨p-type⟩ نیم موصلوں میں فرق کیجیے۔",
 "An n-type semiconductor is made by doping with a pentavalent impurity (e.g. phosphorus), giving extra free electrons as the majority charge carriers. A p-type semiconductor is made by doping with a trivalent impurity (e.g. boron), creating 'holes' (missing electrons) as the majority charge carriers. Electrons carry current in n-type, holes in p-type."),
("16.3", "medium", "What is meant by forward and reverse biasing of a diode?", "ڈایوڈ کی فارورڈ اور ریورس بائیسنگ سے کیا مراد ہے؟",
 "In forward bias the p-side is connected to the positive terminal and the n-side to the negative terminal of the supply; this lowers the barrier and a large current flows. In reverse bias the connections are reversed, the barrier widens, and only a very small current flows. Thus a diode conducts in forward bias and blocks in reverse bias."),
("16.4", "medium", "State the function of a diode as a rectifier.", "ریکٹیفائر کے طور پر ڈایوڈ کا کام بیان کیجیے۔",
 "Because a diode conducts only in one direction, it can convert alternating current (AC) into direct current (DC); this is called rectification. A single diode gives half-wave rectification (only one half of each cycle passes), while a bridge of four diodes gives full-wave rectification (both halves are used)."),
], LONGA=[
("16.3", "medium", "Explain the formation of a p-n junction and its action as a half-wave and full-wave rectifier.", "⟨p-n⟩ جنکشن کی تشکیل اور اس کے نصف موجی اور مکمل موجی ریکٹیفائر کے طور پر عمل کی وضاحت کیجیے۔",
 "When a p-type and an n-type semiconductor are joined, electrons from the n-side and holes from the p-side combine near the junction, leaving a region without free charges called the depletion region, which sets up a potential barrier. In forward bias the barrier is reduced and current flows easily; in reverse bias it is increased and almost no current flows. This one-way property makes the junction a diode used for rectification. In a half-wave rectifier, a single diode passes current only during the half of the AC cycle when it is forward biased, so the output is a pulsing DC using one half of each cycle. In a full-wave (bridge) rectifier, four diodes are arranged so that current passes through the load in the same direction during both halves of the cycle, giving a smoother DC output that uses the whole input. A capacitor across the load smooths the output further."),
], LONGB=[
("16.4", "medium", "Describe the basic logic gates (AND, OR, NOT) with their truth tables and uses.", "بنیادی لاجک گیٹس (⟨AND، OR، NOT⟩) کو ان کے ٹروتھ ٹیبلز اور استعمال کے ساتھ بیان کیجیے۔",
 "A logic gate is a digital circuit that works on binary inputs (0 and 1) to give a single binary output. (1) AND gate: output is 1 only when all inputs are 1 (0,0→0; 0,1→0; 1,0→0; 1,1→1). (2) OR gate: output is 1 when at least one input is 1 (0,0→0; 0,1→1; 1,0→1; 1,1→1). (3) NOT gate (inverter): has one input and gives the opposite output (0→1; 1→0). From these, combined gates such as NAND, NOR and XOR are built. Logic gates are the building blocks of all digital electronics — computers, calculators, mobile phones and control systems — where they carry out logical decisions and arithmetic in binary form."),
])

# ───────────── Chapter 17: Dawn of Modern Physics ─────────────
U[17] = dict(MCQ=[
("17.1", "easy", "According to Einstein's special theory of relativity, the speed that no material object can reach is the speed of:", "آئن سٹائن کے خصوصی نظریۂ اضافیت کے مطابق جس رفتار تک کوئی مادی جسم نہیں پہنچ سکتا وہ ہے:",
 ["light in vacuum", "sound in air", "sound in water", "an electron in a wire"], ["خلا میں روشنی", "ہوا میں آواز", "پانی میں آواز", "تار میں الیکٹرون"],
 "Nothing with mass can reach or exceed the speed of light c."),
("17.3", "medium", "In the photoelectric effect, electrons are emitted from a metal surface when it is struck by:", "ضیائی برقی اثر میں دھات کی سطح سے الیکٹرون خارج ہوتے ہیں جب اس پر پڑے:",
 ["light of high enough frequency", "any light however dim", "sound waves", "a magnetic field"], ["کافی بلند تعدد کی روشنی", "کوئی بھی مدھم روشنی", "صوتی لہریں", "مقناطیسی میدان"],
 "Emission needs light above the threshold frequency."),
("17.2", "medium", "The energy of a photon of frequency f is given by:", "تعدد ⟨f⟩ والے فوٹون کی توانائی ہے:",
 ["hf", "h/f", "hf²", "f/h"], ["⟨hf⟩", "⟨h/f⟩", "⟨hf²⟩", "⟨f/h⟩"],
 "E = hf, where h is Planck's constant."),
("17.4", "medium", "The idea that moving particles such as electrons also behave like waves is called:", "یہ تصور کہ الیکٹرون جیسے حرکت پذیر ذرات لہروں کی طرح بھی عمل کرتے ہیں کہلاتا ہے:",
 ["wave-particle duality", "the photoelectric effect", "radioactivity", "diffraction only"], ["موج-ذرہ دوہرا پن", "ضیائی برقی اثر", "تابکاری", "صرف انحراف"],
 "De Broglie: particles have an associated wavelength."),
], SHORT=[
("17.3", "easy", "What is the photoelectric effect?", "ضیائی برقی اثر کیا ہے؟",
 "The photoelectric effect is the emission of electrons from the surface of a metal when light of a high enough frequency falls on it. Electrons are emitted only if the frequency of the light is above a certain threshold value, no matter how bright the light is below that frequency. It shows that light behaves as particles (photons)."),
("17.2", "medium", "State Planck's quantum theory.", "پلانک کا کوانٹم نظریہ بیان کیجیے۔",
 "Planck's quantum theory states that energy is not emitted or absorbed continuously but in small discrete packets called quanta (or photons for light). The energy of each quantum is proportional to the frequency of the radiation: E = hf, where h is Planck's constant (6.63 × 10⁻³⁴ J s). This explained black-body radiation and began quantum physics."),
("17.4", "medium", "Write the de Broglie relation and state what it means.", "ڈی بروگلی کا تعلق لکھیے اور اس کا مطلب بیان کیجیے۔",
 "The de Broglie relation is λ = h/p = h/(mv), where λ is the wavelength associated with a moving particle of momentum p, and h is Planck's constant. It means that every moving particle has a wave associated with it; the wave nature is significant only for very small particles such as electrons, and it is the basis of wave-particle duality and the electron microscope."),
], LONGA=[
("17.3", "medium", "Describe the photoelectric effect and explain how Einstein's equation accounts for its laws.", "ضیائی برقی اثر بیان کیجیے اور وضاحت کیجیے کہ آئن سٹائن کی مساوات اس کے قوانین کی وضاحت کیسے کرتی ہے۔",
 "The photoelectric effect is the emission of electrons from a metal surface when light shines on it. Experiments show that: emission occurs only above a threshold frequency; the number of electrons (the current) depends on the intensity, not the frequency; and the maximum kinetic energy of the electrons depends on the frequency, not the intensity; emission is instantaneous. The wave theory of light could not explain these facts. Einstein explained them by treating light as photons, each of energy hf. When a photon strikes an electron, it gives up all its energy; part of it (the work function φ) is used to free the electron, and the rest becomes its kinetic energy: hf = φ + ½mv²max (Einstein's photoelectric equation). This shows why a minimum (threshold) frequency is needed (hf must exceed φ), why the kinetic energy rises with frequency, and why brighter light (more photons) gives more electrons but not more energy per electron. This work confirmed the particle nature of light."),
], LONGB=[
("17.1", "medium", "State the postulates of the special theory of relativity and describe its main consequences.", "خصوصی نظریۂ اضافیت کے مفروضات بیان کیجیے اور اس کے بنیادی نتائج بیان کیجیے۔",
 "Einstein's special theory of relativity rests on two postulates: (1) the laws of physics are the same in all inertial (non-accelerating) frames of reference; and (2) the speed of light in a vacuum is the same (c) for all observers, whatever the motion of the source or observer. From these follow surprising consequences at speeds near that of light: time dilation — a moving clock runs slow compared with a stationary one; length contraction — a moving object is shortened in its direction of motion; relativity of mass — the mass of a body increases with its speed; and the mass-energy relation E = mc², which shows that mass and energy are interchangeable. These effects are negligible at everyday speeds but become important for particles moving close to the speed of light, and E = mc² explains the energy released in nuclear reactions."),
])

# ───────────── Chapter 18: Atomic Spectra ─────────────
U[18] = dict(MCQ=[
("18.1", "easy", "In Bohr's model of the hydrogen atom, electrons revolve around the nucleus in fixed:", "ہائیڈروجن ایٹم کے بوہر ماڈل میں الیکٹرون مرکزے کے گرد گردش کرتے ہیں مقررہ:",
 ["energy orbits", "straight lines", "random paths", "square paths"], ["توانائی مداروں میں", "سیدھی لکیروں میں", "بے ترتیب راہوں میں", "مربع راہوں میں"],
 "Bohr: electrons occupy fixed, quantised energy orbits."),
("18.2", "medium", "A line emission spectrum is produced when an electron:", "خطی اخراجی طیف بنتا ہے جب الیکٹرون:",
 ["jumps from a higher to a lower orbit", "stays in its orbit", "leaves the atom only", "is at rest"], ["بلند مدار سے نچلے مدار میں چھلانگ لگائے", "اپنے مدار میں رہے", "صرف ایٹم چھوڑے", "ساکن ہو"],
 "Energy is emitted as a photon when an electron falls to a lower orbit."),
("18.3", "medium", "X-rays are produced when fast-moving electrons strike a:", "⟨X-rays⟩ اس وقت پیدا ہوتی ہیں جب تیز رفتار الیکٹرون ٹکرائیں کسی:",
 ["metal target", "glass sheet", "water surface", "wooden block"], ["دھاتی ہدف سے", "شیشے کی چادر سے", "پانی کی سطح سے", "لکڑی کے بلاک سے"],
 "X-rays form when high-energy electrons hit a heavy metal target."),
("18.4", "easy", "A device that produces an intense, coherent beam of light is a:", "ایک شدید اور ہم طور (coherent) روشنی کی شعاع پیدا کرنے والا آلہ ہے:",
 ["laser", "transformer", "transistor", "capacitor"], ["لیزر", "ٹرانسفارمر", "ٹرانزسٹر", "کپیسیٹر"],
 "A laser gives a coherent, monochromatic, intense beam."),
], SHORT=[
("18.1", "easy", "Write the main postulates of Bohr's atomic model.", "بوہر کے ایٹمی ماڈل کے بنیادی مفروضات لکھیے۔",
 "Bohr proposed that: electrons revolve around the nucleus only in certain fixed circular orbits of definite energy without radiating energy; each orbit has a fixed angular momentum that is a whole-number multiple of h/2π; and an electron emits or absorbs energy only when it jumps from one orbit to another, the energy of the photon being equal to the difference of the two energy levels (hf = E2 − E1)."),
("18.2", "medium", "How are emission and absorption spectra formed?", "اخراجی اور جذبی طیف کیسے بنتے ہیں؟",
 "An emission spectrum is formed when an atom's electrons, excited to higher energy levels, fall back to lower levels and emit photons of definite energies, giving bright lines. An absorption spectrum is formed when white light passes through a cool gas and the atoms absorb photons of exactly those energies, leaving dark lines at the same positions. Both are line spectra characteristic of the element."),
("18.3", "medium", "Write two properties and one use of X-rays.", "⟨X-rays⟩ کی دو خصوصیات اور ایک استعمال لکھیے۔",
 "X-rays are high-energy electromagnetic waves of very short wavelength; they travel in straight lines, are not deflected by electric or magnetic fields, can penetrate flesh and thin metals, and affect photographic plates. They are used in medicine to photograph bones and detect fractures and disease, in industry to detect cracks in metals, and in airport security scanning."),
], LONGA=[
("18.1", "medium", "Describe Bohr's model of the hydrogen atom and explain how it accounts for the hydrogen spectrum.", "ہائیڈروجن ایٹم کے بوہر ماڈل کو بیان کیجیے اور وضاحت کیجیے کہ یہ ہائیڈروجن کے طیف کی وضاحت کیسے کرتا ہے۔",
 "Bohr's model of the hydrogen atom states that the single electron revolves around the nucleus only in certain allowed circular orbits of fixed radius and energy, in which it does not radiate energy (stationary states). The angular momentum in these orbits is quantised (mvr = nh/2π). Each orbit has a definite energy; the lowest (ground state) is nearest the nucleus. When the electron absorbs energy it jumps to a higher orbit, and when it falls back to a lower orbit it emits a photon whose energy equals the difference of the two levels: hf = E2 − E1. Because only certain energy levels exist, only photons of certain definite frequencies are emitted, which appear as sharp bright lines — the line spectrum of hydrogen. The various series (Lyman, Balmer, Paschen) correspond to electrons falling to the n = 1, 2, 3 levels respectively, and Bohr's model correctly predicts their wavelengths."),
], LONGB=[
("18.4", "medium", "Explain the principle and working of a laser and give its uses.", "لیزر کا اصول اور عمل بیان کیجیے اور اس کے استعمال لکھیے۔",
 "The word LASER stands for Light Amplification by Stimulated Emission of Radiation. Its working depends on three ideas: (1) stimulated emission — an excited atom, struck by a photon of the right energy, emits a second photon identical in frequency, phase and direction; (2) population inversion — by 'pumping' energy into the medium, more atoms are kept in the excited state than in the ground state, so stimulated emission dominates; (3) an optical cavity — two mirrors at the ends of the medium reflect the photons back and forth so that the light builds up, one mirror being partly transparent to let the beam out. The result is an intense, highly directional, coherent and monochromatic beam of light. Lasers are used in surgery and eye treatment, in CD/DVD players and barcode scanners, in fibre-optic communication, in cutting and welding metals, in printing, and in measuring distances very accurately."),
])

# ───────────── Chapter 19: Nuclear Physics ─────────────
U[19] = dict(MCQ=[
("19.1", "easy", "The nucleus of an atom contains:", "ایٹم کے مرکزے میں ہوتے ہیں:",
 ["protons and neutrons", "electrons only", "protons only", "neutrons only"], ["پروٹون اور نیوٹرون", "صرف الیکٹرون", "صرف پروٹون", "صرف نیوٹرون"],
 "The nucleus holds protons and neutrons (nucleons)."),
("19.2", "easy", "The radiation from a radioactive source that has the greatest penetrating power is:", "تابکار ماخذ سے نکلنے والی وہ شعاع جس کی نفوذ کی طاقت سب سے زیادہ ہے:",
 ["gamma rays", "alpha particles", "beta particles", "cathode rays"], ["گیما شعاعیں", "الفا ذرات", "بیٹا ذرات", "کیتھوڈ شعاعیں"],
 "Gamma > beta > alpha in penetrating power."),
("19.2", "medium", "The time in which half of the atoms of a radioactive sample decay is called its:", "جس وقت میں تابکار نمونے کے نصف ایٹم تحلیل ہو جائیں وہ کہلاتا ہے:",
 ["half-life", "mean life", "decay constant", "period"], ["نصف زندگی (ہاف لائف)", "اوسط زندگی", "تحلیلی مستقل", "دورانیہ"],
 "Half-life is the time for half the nuclei to decay."),
("19.4", "medium", "The process of splitting a heavy nucleus into lighter nuclei with the release of energy is called:", "بھاری مرکزے کو ہلکے مرکزوں میں توڑ کر توانائی خارج کرنے کا عمل کہلاتا ہے:",
 ["nuclear fission", "nuclear fusion", "ionization", "radioactive decay"], ["نیوکلیائی فشن", "نیوکلیائی فیوژن", "آئنائزیشن", "تابکار تحلیل"],
 "Fission splits a heavy nucleus; fusion joins light nuclei."),
], SHORT=[
("19.2", "easy", "Define radioactivity and name the three types of radiation.", "تابکاری کی تعریف اور تین اقسام کی شعاعوں کے نام لکھیے۔",
 "Radioactivity is the spontaneous emission of radiation from the unstable nuclei of certain elements as they decay to become more stable. The three types of radiation are alpha (α) particles (helium nuclei), beta (β) particles (fast electrons), and gamma (γ) rays (high-energy electromagnetic waves)."),
("19.3", "medium", "What is meant by mass defect and binding energy?", "کمیت کی کمی (mass defect) اور بائنڈنگ انرجی سے کیا مراد ہے؟",
 "The mass of a nucleus is always a little less than the total mass of its separate protons and neutrons; this difference is called the mass defect. According to E = mc², this missing mass has been converted into energy, called the binding energy, which is the energy that holds the nucleons together (or the energy needed to break the nucleus apart). A greater binding energy per nucleon means a more stable nucleus."),
("19.4", "medium", "Differentiate between nuclear fission and nuclear fusion.", "نیوکلیائی فشن اور فیوژن میں فرق کیجیے۔",
 "In nuclear fission a heavy nucleus (such as uranium-235) splits into two lighter nuclei, releasing energy and neutrons; it is used in nuclear reactors and atom bombs. In nuclear fusion two light nuclei (such as hydrogen) join to form a heavier nucleus, releasing even more energy; it powers the Sun and stars but needs extremely high temperatures. Both release energy because of the increase in binding energy per nucleon."),
], LONGA=[
("19.2", "medium", "Describe the properties of alpha, beta and gamma radiations and define half-life.", "الفا، بیٹا اور گیما شعاعوں کی خصوصیات بیان کیجیے اور نصف زندگی کی تعریف کیجیے۔",
 "Radioactive nuclei emit three kinds of radiation. Alpha (α) particles are helium nuclei (2 protons + 2 neutrons); they carry a +2 charge, are the heaviest, have the least penetrating power (stopped by paper) but the greatest ionising power. Beta (β) particles are fast-moving electrons; they carry a −1 charge, are lighter, more penetrating (stopped by a few mm of aluminium) and less ionising than alpha. Gamma (γ) rays are high-energy electromagnetic waves with no charge or mass; they are the most penetrating (need thick lead or concrete to stop) and the least ionising. In electric and magnetic fields, alpha and beta are deflected in opposite directions while gamma is undeflected. The half-life of a radioactive element is the time in which half the nuclei present in a sample decay; it is constant for a given isotope and ranges from fractions of a second to billions of years. After each half-life the activity falls to half its previous value."),
], LONGB=[
("19.4", "medium", "Explain nuclear fission, the chain reaction, and the working of a nuclear reactor.", "نیوکلیائی فشن، سلسلہ وار تعامل اور نیوکلیائی ری ایکٹر کے عمل کی وضاحت کیجیے۔",
 "Nuclear fission is the splitting of a heavy nucleus, such as uranium-235, into two lighter nuclei when it absorbs a slow neutron; the reaction releases a large amount of energy (from the mass defect, E = mc²) together with two or three fresh neutrons. These neutrons can split more uranium nuclei, which release more neutrons, and so on — a self-sustaining chain reaction. If uncontrolled, the chain reaction releases energy explosively (atom bomb). In a nuclear reactor the chain reaction is controlled to release energy steadily: the fuel (enriched uranium) is held in rods; a moderator (such as graphite or heavy water) slows the neutrons so they cause more fission; control rods (of boron or cadmium) absorb surplus neutrons to keep the reaction just critical; and a coolant carries away the heat, which is used to boil water into steam that drives turbines and generators to produce electricity. Thick shielding protects workers from radiation. Thus a reactor turns nuclear energy safely into electrical energy."),
])
