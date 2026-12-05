"""Sindh boards Mathematics 9, units 9-15 (geometry). Format as in sd_m9_a.py."""

U = {}

U[9] = dict(MCQ=[
("9.1", "easy", "In a right-angled triangle, the side opposite the right angle is called the:", "قائمۃ الزاویہ مثلث میں قائمہ زاویے کے مقابل ضلع کہلاتا ہے:",
 ["Hypotenuse", "Base", "Perpendicular", "Median"], ["وتر", "قاعدہ", "عمود", "وسطانیہ"], "Longest side."),
("9.1", "medium", "If the two legs of a right triangle are 6 cm and 8 cm, the hypotenuse is:", "اگر قائمۃ الزاویہ مثلث کے دو اضلاع ⟨6 cm⟩ اور ⟨8 cm⟩ ہوں تو وتر ہے:",
 ["10 cm", "14 cm", "12 cm", "7 cm"], ["⟨10 cm⟩", "⟨14 cm⟩", "⟨12 cm⟩", "⟨7 cm⟩"], "√(36 + 64)."),
("9.1", "medium", "Which set of lengths forms a right-angled triangle?", "کن لمبائیوں سے قائمۃ الزاویہ مثلث بنتی ہے؟",
 ["5, 12, 13", "4, 5, 6", "2, 3, 4", "6, 7, 8"], ["⟨5, 12, 13⟩", "⟨4, 5, 6⟩", "⟨2, 3, 4⟩", "⟨6, 7, 8⟩"], "25 + 144 = 169 (converse)."),
], SHORT=[
("9.1", "medium", "State Pythagoras' theorem. A ladder 13 m long reaches a window 12 m high. How far is the foot of the ladder from the wall?", "مسئلہ فیثاغورث بیان کیجیے۔ ⟨13 m⟩ لمبی سیڑھی ⟨12 m⟩ اونچی کھڑکی تک پہنچتی ہے۔ سیڑھی کا نچلا سرا دیوار سے کتنے فاصلے پر ہے؟",
 "In a right-angled triangle, the square of the hypotenuse equals the sum of the squares of the other two sides: c² = a² + b². Distance = √(13² − 12²) = √(169 − 144) = √25 = 5 m."),
("9.1", "hard", "Prove Pythagoras' theorem (using similar triangles).", "مسئلہ فیثاغورث ثابت کیجیے (متشابہ مثلثوں کی مدد سے)۔",
 "Given ΔABC with ∠C = 90°; draw CD ⊥ AB. ΔACD ~ ΔABC (common ∠A, right angles), so AC/AB = AD/AC, giving AC² = AB·AD. ΔBCD ~ ΔBAC, so BC/AB = BD/BC, giving BC² = AB·BD. Adding: AC² + BC² = AB(AD + BD) = AB·AB = AB². Hence the square on the hypotenuse equals the sum of squares on the other two sides."),
], LONG=[])

U[10] = dict(MCQ=[
("10.1", "easy", "Two triangles are congruent if three sides of one are equal to three sides of the other. This is the:", "دو مثلثیں متماثل ہوتی ہیں اگر ایک کے تینوں اضلاع دوسری کے تینوں اضلاع کے برابر ہوں۔ یہ ہے:",
 ["S.S.S. postulate", "S.A.S. postulate", "A.S.A. postulate", "R.H.S. postulate"], ["⟨S.S.S.⟩ اصول", "⟨S.A.S.⟩ اصول", "⟨A.S.A.⟩ اصول", "⟨R.H.S.⟩ اصول"], "Side-side-side."),
("10.1", "medium", "In an isosceles triangle, the angles opposite the equal sides are:", "متساوی الساقین مثلث میں برابر اضلاع کے مقابل زاویے ہوتے ہیں:",
 ["Equal", "Supplementary", "Complementary", "Right angles"], ["برابر", "سپلیمنٹری", "کمپلیمنٹری", "قائمہ زاویے"], "Base angles."),
("10.1", "medium", "The symbol ≅ means:", "علامت ⟨≅⟩ کا مطلب ہے:",
 ["Is congruent to", "Is similar to", "Is parallel to", "Is perpendicular to"], ["متماثل ہے", "متشابہ ہے", "متوازی ہے", "عمود ہے"], "Congruence."),
], SHORT=[
("10.1", "medium", "Prove that if two sides of a triangle are equal, the angles opposite to them are also equal.", "ثابت کیجیے کہ اگر مثلث کے دو اضلاع برابر ہوں تو ان کے مقابل زاویے بھی برابر ہوتے ہیں۔",
 "Given ΔABC with AB = AC. Draw AD bisecting ∠A to meet BC at D. In ΔABD and ΔACD: AB = AC (given), ∠BAD = ∠CAD (construction), AD = AD (common). So ΔABD ≅ ΔACD (S.A.S.), hence ∠B = ∠C (corresponding angles of congruent triangles)."),
], LONG=[])

U[11] = dict(MCQ=[
("11.1", "easy", "The diagonals of a parallelogram:", "متوازی الاضلاع کے وتر:",
 ["Bisect each other", "Are always equal", "Are perpendicular always", "Do not intersect"], ["ایک دوسرے کی تنصیف کرتے ہیں", "ہمیشہ برابر ہوتے ہیں", "ہمیشہ عمود ہوتے ہیں", "ایک دوسرے کو نہیں کاٹتے"], "Basic property."),
("11.1", "medium", "The line segment joining the midpoints of two sides of a triangle is parallel to the third side and equal to:", "مثلث کے دو اضلاع کے وسطی نقاط کو ملانے والا قطعہ خط تیسرے ضلع کے متوازی اور برابر ہوتا ہے:",
 ["Half of it", "Twice it", "It", "One-third of it"], ["اس کے نصف کے", "اس کے دوگنا کے", "اسی کے", "اس کے ایک تہائی کے"], "Midpoint theorem."),
("11.1", "medium", "Opposite angles of a parallelogram are:", "متوازی الاضلاع کے مقابل زاویے ہوتے ہیں:",
 ["Equal", "Supplementary", "Complementary", "Right angles"], ["برابر", "سپلیمنٹری", "کمپلیمنٹری", "قائمہ زاویے"], "Property."),
], SHORT=[
("11.1", "medium", "Prove that the diagonals of a parallelogram bisect each other.", "ثابت کیجیے کہ متوازی الاضلاع کے وتر ایک دوسرے کی تنصیف کرتے ہیں۔",
 "Let ABCD be a parallelogram with diagonals AC and BD meeting at O. In ΔAOB and ΔCOD: AB = CD (opposite sides), ∠OAB = ∠OCD and ∠OBA = ∠ODC (alternate angles, AB ∥ CD). So ΔAOB ≅ ΔCOD (A.S.A.). Hence OA = OC and OB = OD, i.e. the diagonals bisect each other."),
("11.1", "medium", "Prove that the line segment joining the midpoints of two sides of a triangle is parallel to the third side and half of it.", "ثابت کیجیے کہ مثلث کے دو اضلاع کے وسطی نقاط کو ملانے والا قطعہ خط تیسرے ضلع کے متوازی اور اس کا نصف ہوتا ہے۔",
 "In ΔABC let D, E be midpoints of AB, AC. Extend DE to F so that EF = DE; join CF. ΔADE ≅ ΔCFE (AE = CE, DE = FE, vertical angles equal; S.A.S.), so AD = CF and ∠ADE = ∠CFE, giving AB ∥ CF. Thus BD = AD = CF and BD ∥ CF, so BCFD is a parallelogram: DF ∥ BC and DF = BC. Since DE = ½DF, DE ∥ BC and DE = ½BC."),
], LONG=[])

U[12] = dict(MCQ=[
("12.1", "easy", "Any point on the right bisector of a line segment is:", "کسی قطعہ خط کے عمودی ناصف پر ہر نقطہ:",
 ["Equidistant from its end points", "Closer to one end point", "On the segment only", "The midpoint only"], ["اس کے سروں سے برابر فاصلے پر ہوتا ہے", "ایک سرے کے زیادہ قریب ہوتا ہے", "صرف قطعہ پر ہوتا ہے", "صرف وسطی نقطہ ہوتا ہے"], "Theorem."),
("12.1", "medium", "Any point on the bisector of an angle is equidistant from:", "کسی زاویے کے ناصف پر ہر نقطہ برابر فاصلے پر ہوتا ہے:",
 ["The arms of the angle", "The vertex and one arm", "The vertex only", "No line"], ["زاویے کے بازوؤں سے", "راس اور ایک بازو سے", "صرف راس سے", "کسی خط سے نہیں"], "Theorem."),
("12.1", "medium", "The right bisectors of the sides of a triangle are:", "مثلث کے اضلاع کے عمودی ناصف ہوتے ہیں:",
 ["Concurrent", "Parallel", "Collinear", "Never meeting"], ["ہم نقطہ (کنکرنٹ)", "متوازی", "ہم خط", "کبھی نہ ملنے والے"], "Meet at the circumcentre."),
], SHORT=[
("12.1", "medium", "Prove that any point on the right bisector of a line segment is equidistant from its end points.", "ثابت کیجیے کہ کسی قطعہ خط کے عمودی ناصف پر ہر نقطہ اس کے سروں سے برابر فاصلے پر ہوتا ہے۔",
 "Let line LM be the right bisector of AB, meeting it at C, and P any point on LM. In ΔPCA and ΔPCB: AC = BC (C midpoint), ∠PCA = ∠PCB = 90°, PC = PC (common). So ΔPCA ≅ ΔPCB (S.A.S.), hence PA = PB."),
], LONG=[])

U[13] = dict(MCQ=[
("13.1", "medium", "In any triangle, the sum of the lengths of any two sides is:", "کسی بھی مثلث میں دو اضلاع کی لمبائیوں کا مجموعہ:",
 ["Greater than the third side", "Equal to the third side", "Less than the third side", "Half of the third side"], ["تیسرے ضلع سے بڑا ہوتا ہے", "تیسرے ضلع کے برابر ہوتا ہے", "تیسرے ضلع سے چھوٹا ہوتا ہے", "تیسرے ضلع کا نصف ہوتا ہے"], "Triangle inequality."),
("13.1", "medium", "In a triangle, the angle opposite the greater side is:", "مثلث میں بڑے ضلع کے مقابل زاویہ ہوتا ہے:",
 ["Greater", "Smaller", "Always 90°", "Equal to each other angle"], ["بڑا", "چھوٹا", "ہمیشہ ⟨90°⟩", "باقی ہر زاویے کے برابر"], "Theorem."),
("13.1", "medium", "Which lengths cannot form a triangle?", "کن لمبائیوں سے مثلث نہیں بن سکتی؟",
 ["2 cm, 3 cm, 6 cm", "3 cm, 4 cm, 5 cm", "4 cm, 4 cm, 4 cm", "5 cm, 6 cm, 7 cm"], ["⟨2 cm, 3 cm, 6 cm⟩", "⟨3 cm, 4 cm, 5 cm⟩", "⟨4 cm, 4 cm, 4 cm⟩", "⟨5 cm, 6 cm, 7 cm⟩"], "2 + 3 < 6."),
], SHORT=[
("13.1", "medium", "Prove that the sum of the lengths of any two sides of a triangle is greater than the length of the third side.", "ثابت کیجیے کہ مثلث کے کسی دو اضلاع کی لمبائیوں کا مجموعہ تیسرے ضلع کی لمبائی سے زیادہ ہوتا ہے۔",
 "In ΔABC, extend BA to D so that AD = AC; join CD. In ΔACD, AD = AC so ∠ACD = ∠ADC. ∠BCD = ∠BCA + ∠ACD > ∠ACD = ∠BDC. In ΔBCD the side opposite the greater angle is greater: BD > BC. But BD = BA + AD = BA + AC. Hence AB + AC > BC; similarly for the other pairs."),
], LONG=[])

U[14] = dict(MCQ=[
("14.1", "medium", "In an obtuse-angled triangle, the square of the side opposite the obtuse angle is:", "منفرجہ الزاویہ مثلث میں منفرجہ زاویے کے مقابل ضلع کا مربع:",
 ["Greater than the sum of squares of the other two sides", "Equal to the sum of squares of the other two sides", "Less than the sum of squares of the other two sides", "Equal to their product"], ["باقی دو اضلاع کے مربعوں کے مجموعے سے زیادہ ہوتا ہے", "باقی دو اضلاع کے مربعوں کے مجموعے کے برابر ہوتا ہے", "باقی دو اضلاع کے مربعوں کے مجموعے سے کم ہوتا ہے", "ان کے حاصل ضرب کے برابر ہوتا ہے"], "a² = b² + c² + 2c·projection."),
("14.1", "medium", "The projection of a point on a line is the:", "کسی نقطے کا خط پر ظل (پروجیکشن) ہے:",
 ["Foot of the perpendicular from the point to the line", "Point itself", "Midpoint of the line", "Any point on the line"], ["نقطے سے خط پر گرائے گئے عمود کا پایہ", "خود وہ نقطہ", "خط کا وسطی نقطہ", "خط پر کوئی بھی نقطہ"], "Definition."),
("14.1", "medium", "In ΔABC with ∠C acute, c² = a² + b² − 2a·x, where x is:", "⟨ΔABC⟩ میں جہاں ⟨∠C⟩ حادہ ہو، ⟨c² = a² + b² − 2a·x⟩، جہاں ⟨x⟩ ہے:",
 ["The projection of b on a", "The altitude", "The median", "Half of a"], ["⟨b⟩ کا ⟨a⟩ پر ظل", "ارتفاع", "وسطانیہ", "⟨a⟩ کا نصف"], "Acute-angle theorem."),
], SHORT=[
("14.1", "hard", "In ΔABC, a = 7 cm, b = 5 cm, c = 4 cm. Show whether ∠A is acute, right or obtuse, and find the projection of AC on AB.", "⟨ΔABC⟩ میں ⟨a = 7 cm⟩، ⟨b = 5 cm⟩، ⟨c = 4 cm⟩ ہیں۔ بتائیے کہ ⟨∠A⟩ حادہ، قائمہ یا منفرجہ ہے اور ⟨AC⟩ کا ⟨AB⟩ پر ظل معلوم کیجیے۔",
 "a² = 49, b² + c² = 25 + 16 = 41; since a² > b² + c², ∠A is obtuse. For obtuse ∠A: a² = b² + c² + 2c·x, so 49 = 41 + 2(4)x, x = 1 cm (projection of AC on BA produced)."),
], LONG=[])

U[15] = dict(MCQ=[
("15.1", "easy", "To construct a triangle we need at least:", "مثلث بنانے کے لیے کم از کم ضرورت ہوتی ہے:",
 ["Three independent measurements", "Two measurements", "One side only", "Four angles"], ["تین آزاد پیمائشوں کی", "دو پیمائشوں کی", "صرف ایک ضلع کی", "چار زاویوں کی"], "SSS, SAS, ASA, RHS."),
("15.1", "medium", "The point where the three medians of a triangle meet is the:", "وہ نقطہ جہاں مثلث کے تینوں وسطانیے ملتے ہیں، کہلاتا ہے:",
 ["Centroid", "Circumcentre", "Incentre", "Orthocentre"], ["مرکزِ ثقل (سنٹرائیڈ)", "محیطی مرکز", "داخلی مرکز", "عمودی مرکز"], "Divides each median 2 : 1."),
("15.1", "medium", "The point of concurrency of the angle bisectors of a triangle is the:", "مثلث کے زاویوں کے ناصفوں کا نقطۂ اتصال کہلاتا ہے:",
 ["Incentre", "Circumcentre", "Centroid", "Orthocentre"], ["داخلی مرکز", "محیطی مرکز", "مرکزِ ثقل", "عمودی مرکز"], "Centre of incircle."),
("15.2", "medium", "Triangles on the same base and between the same parallels are:", "ایک ہی قاعدے اور ایک ہی متوازی خطوط کے درمیان واقع مثلثیں ہوتی ہیں:",
 ["Equal in area", "Congruent", "Similar", "Right-angled"], ["رقبے میں برابر", "متماثل", "متشابہ", "قائمۃ الزاویہ"], "Same base and height."),
], SHORT=[
("15.1", "medium", "Construct ΔABC with AB = 5 cm, BC = 6 cm and ∠B = 60°. Draw the bisectors of its angles and show that they are concurrent.", "⟨ΔABC⟩ بنائیے جس میں ⟨AB = 5 cm⟩، ⟨BC = 6 cm⟩ اور ⟨∠B = 60°⟩ ہو۔ اس کے زاویوں کے ناصف کھینچیے اور ظاہر کیجیے کہ وہ ہم نقطہ ہیں۔",
 "Draw BC = 6 cm; at B construct 60° with compasses; cut BA = 5 cm on its arm; join AC. With compasses bisect ∠A, ∠B and ∠C. The three bisectors meet at one point I (the incentre), showing they are concurrent; a circle with centre I touches all three sides."),
("15.1", "medium", "Construct a triangle with sides 4 cm, 5 cm and 6 cm and draw its medians. Name their point of concurrency.", "⟨4 cm⟩، ⟨5 cm⟩ اور ⟨6 cm⟩ اضلاع والی مثلث بنائیے اور اس کے وسطانیے کھینچیے۔ ان کے نقطۂ اتصال کا نام لکھیے۔",
 "Draw BC = 6 cm; with centre B radius 4 cm and centre C radius 5 cm draw arcs meeting at A; join AB, AC. Find midpoints of the sides by right bisectors; join each vertex to the midpoint of the opposite side. The medians meet at the centroid G, which divides each median in the ratio 2 : 1."),
("15.2", "medium", "Construct a triangle equal in area to a given quadrilateral ABCD.", "دیے گئے چوکور ⟨ABCD⟩ کے رقبے کے برابر مثلث بنائیے۔",
 "Draw diagonal AC. Through D draw a line parallel to AC meeting BC produced at E. Join AE. ΔACD and ΔACE are on the same base AC and between the same parallels, so equal in area. Hence area ΔABE = area ΔABC + area ΔACE = area ABCD."),
], LONG=[])
