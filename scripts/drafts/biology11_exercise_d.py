# -*- coding: utf-8 -*-
"""Class 11 Biology (Punjab) - the book's END-OF-CHAPTER EXERCISE, chapters 10-12. See biology11_exercise_helpers.py.
Exercise pages (printed): ch10 229-230 (PDF 232-233), ch11 252-254 (PDF 255-257), ch12 277-279 (PDF 280-282).
Chapter 11 prints no "SECTION" numbers (MULTIPLE CHOICE / SHORT / LONG / INQUISITIVE QUESTIONS); numbering is the book's.
Short 12.15 ("Differentiate between:" with ten unlettered bullets) is split into parts (i)-(x) in book order:
(i) compact/spongy bone, (ii) axial/appendicular skeleton, (iii) true/false/floating ribs, (iv) rheumatoid arthritis and
osteoarthritis, (v) fibrous/cartilaginous joints, (vi) cartilaginous/synovial joint, (vii) osteoblasts/osteocytes,
(viii) tropomyosin/troponin, (ix) ligament/tendon, (x) tetany and tetanus. The ALP removes only (iv) and (x); until they are
listed in the exclusions file they are live, so (iv) sits on 12.1 (joints/bones) and (x) on 12.3 (muscles).
Misprints fixed: Short 10.6 "What the three ways" -> "What are the three ways"; Inquisitive 10.4 "the transport of like oxygen"
-> "the transport of gases like oxygen"; MCQ 12.1 "Lumber vertebrae" -> "Lumbar vertebrae"; Short 12.9 "affected from the
osteoarthritis" -> "affected by osteoarthritis"; Inquisitive 12.4 "weakening??" -> "weakening?"; stray ";" ending MCQ stems -> ":".
Duplicates (bank question marked with X): Short 10.2-10.5, 10.7; Long 10.1, 10.4-10.7; Short 11.2-11.4, 11.6, 11.9;
Long 11.1-11.3, 11.6, 11.7, 11.14; Short 12.1-12.7, 12.10-12.14, 12.15(i)-(iii), (vi), (viii), (ix); Long 12.1, 12.2, 12.5-12.10.
Not duplicates although close: Short 10.8 (four differentiations in one question; the bank has them as four separate shorts);
Long 11.8 (bank long also asks for the regulation); Inquisitive 11.5 (bank has it only as a short); MCQs whose option sets differ
from the bank's (e.g. MCQ 10.1, 10.3, 10.5, 11.5, 12.7).
Answer notes: MCQ 11.1 as printed option (c) "carries blood away from an organ" describes a vein, so (d) "has no internal valves"
is the one correct option. MCQ 11.6 taken as (c): the SA-node impulse spreads over both atria, which contract together.
MCQ 11.3: the first heart sound is the closure of both AV valves, so at its end both are closed. MCQ 10.8: TB is treated with a
long course of antibiotics (option d "chemotherapy" is not the usual wording for TB drugs in the book).
Nothing left out."""
exec(open("scripts/drafts/biology11_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 10: Human Respiratory System (exercise p. 229-230)
 M(10, 1, 229, "10.1", "During inhalation, diaphragm:",
   ["Contracts and moves upward", "Contracts and moves downward", "Relaxes and moves upward", "Relaxes and moves downward"], 1,
   "The diaphragm contracts and flattens (moves down), enlarging the thoracic cavity."),
 M(10, 2, 229, "10.1", "Which part of the respiratory system acts as the respiratory surface?",
   ["Larynx", "Trachea", "Bronchi", "Alveoli"], 3,
   "Gas exchange takes place across the thin, moist, richly vascular walls of the alveoli."),
 M(10, 3, 229, "10.3", "How many oxygen molecules can attach with a haemoglobin molecule?",
   ["1", "2", "3", "4"], 3,
   "Haemoglobin has four haem groups, each binding one O₂ molecule."),
 M(10, 4, 229, "10.3", "What is TRUE about respiratory pigments?",
   ["Transport oxygen from lungs to tissues", "Transport oxygen and carbon dioxide in equal amounts",
    "Transport less oxygen and more carbon dioxide", "Regulate the pH of blood"], 0,
   "Respiratory pigments such as haemoglobin pick up O₂ in the lungs and release it in the tissues."),
 M(10, 5, 229, "10.3", "Which respiratory pigment is found in muscle tissue?",
   ["Haemoglobin", "Melanin", "Myoglobin", "Chlorophyll"], 2,
   "Myoglobin stores oxygen in skeletal and cardiac muscle."),
 M(10, 6, 229, "10.1", "What is the maximum amount of air that can be inhaled or exhaled during a respiratory cycle?",
   ["Tidal volume", "Vital capacity", "Inspiratory reserve volume", "Expiratory reserve volume"], 1,
   "Vital capacity is the maximum air exhaled after a maximum inhalation (TV + IRV + ERV)."),
 M(10, 7, 229, "10.2", "In what form is carbon dioxide primarily transported in the bloodstream?",
   ["Dissolved in plasma", "Bound to haemoglobin", "Converted to bicarbonate ions", "None of the above"], 2,
   "About 70% of CO₂ travels in plasma as bicarbonate ions (HCO₃⁻)."),
 M(10, 8, 229, "10.4", "Which of the following treatments is commonly used to manage pulmonary TB?",
   ["Antibiotics", "Cough syrup", "Surgery", "Chemotherapy"], 0,
   "TB is caused by Mycobacterium tuberculosis and is treated with a long course of antibiotics."),
 M(10, 9, 229, "10.4", "Which of the following is a common cause of pneumonia?",
   ["Bacterial infection", "Viral infection", "Fungal infection", "All of these"], 3,
   "Pneumonia can be caused by bacteria, viruses or fungi."),
 M(10, 10, 230, "10.4", "Emphysema is characterized by:",
   ["Inflammation of airways", "Narrowing of airways", "Destruction of the alveoli in lungs", "Fluid build-up in lungs"], 2,
   "In emphysema alveolar walls break down, forming fewer, larger air spaces."),
 S(10, 1, 230, "10.1", "Define respiratory surface and list its properties.",
   "A respiratory surface is the site where gases are exchanged between the body and the environment (alveoli in man). Properties: "
   "large surface area, very thin walls, always moist, richly supplied with blood capillaries, and permeable to gases."),
 X("Short", 10, 2, "10.1", "How does the nasal cavity filter the inhaled air?"),
 X("Short", 10, 3, "10.1", "Trace the path of air through the respiratory system."),
 X("Short", 10, 4, "10.1", "Describe the structure and function of alveoli."),
 X("Short", 10, 5, "10.1", "What is the role of the diaphragm during inhalation and exhalation?"),
 S(10, 6, 230, "10.2", "What are the three ways of the transport of carbon dioxide in blood?",
   "(1) About 7% dissolved in plasma; (2) about 23% as carbamino-haemoglobin (bound to the amino groups of haemoglobin); "
   "(3) about 70% as bicarbonate ions (HCO₃⁻) in plasma, formed in RBCs by carbonic anhydrase."),
 X("Short", 10, 7, "10.1", "What are the advantages of having millions of alveoli rather than a pair of simple balloon-like lungs?"),
 S(10, 8, 230, "10.1", "Differentiate between: (i) internal and external respiration (ii) upper and lower respiratory tract "
   "(iii) bronchi and bronchioles (iv) haemoglobin and myoglobin",
   "(i) External respiration is gas exchange between alveolar air and blood in the lungs; internal respiration is gas exchange "
   "between blood and body cells (tissues). (ii) Upper tract: nose, nasal cavity, pharynx and larynx; lower tract: trachea, bronchi, "
   "bronchioles and alveoli (lungs). (iii) Bronchi are the larger tubes with cartilage in their walls; bronchioles are their fine "
   "branches without cartilage, ending in alveoli. (iv) Haemoglobin is in RBCs, has 4 chains and 4 haem groups and carries 4 O₂; "
   "myoglobin is in muscle, has 1 chain and 1 haem group, carries 1 O₂ and has a higher affinity for oxygen (stores it).",
   "medium"),
 X("Long", 10, 1, "10.1", "Describe the mechanism of inhalation and exhalation."),
 L(10, 2, 230, "10.2", "Describe the transport of oxygen through blood.",
   "About 98.5% of O₂ is carried by haemoglobin in RBCs and only about 1.5% dissolves in plasma.\n"
   "- In the lungs (high pO₂, about 100 mm Hg) O₂ binds the iron of the four haem groups: Hb + 4O₂ → Hb(O₂)₄ (oxyhaemoglobin); "
   "blood becomes about 97% saturated.\n"
   "- In the tissues (low pO₂, about 40 mm Hg) oxyhaemoglobin dissociates and releases O₂, which diffuses into the cells.\n"
   "- Release is increased by higher CO₂, higher temperature and lower pH (Bohr effect), as in active muscles.\n"
   "- The oxygen dissociation curve of haemoglobin is S-shaped (sigmoid), so a small fall in pO₂ in the tissues releases a lot of O₂.\n"
   "- Myoglobin in muscles takes O₂ from haemoglobin and stores it."),
 L(10, 3, 230, "10.2", "Describe the transport of carbon dioxide through blood.",
   "CO₂ produced in tissues diffuses into blood and is carried in three ways:\n"
   "1. Dissolved in plasma - about 7%.\n"
   "2. As carbamino-haemoglobin - about 23%: CO₂ binds the amino groups of globin (not the haem iron).\n"
   "3. As bicarbonate ions - about 70%: in RBCs carbonic anhydrase speeds CO₂ + H₂O → H₂CO₃ → H⁺ + HCO₃⁻. HCO₃⁻ moves into "
   "plasma and Cl⁻ moves into RBCs (chloride shift); H⁺ is buffered by haemoglobin.\n"
   "In the lungs the reactions reverse: HCO₃⁻ re-enters RBCs, forms H₂CO₃, which gives CO₂ and water; CO₂ diffuses into the "
   "alveoli and is exhaled."),
 X("Long", 10, 4, "10.3", "Describe the structure and function of haemoglobin."),
 X("Long", 10, 5, "10.4", "Describe the causes, symptoms and treatment of sinusitis."),
 X("Long", 10, 6, "10.4", "Describe the causes, symptoms and treatment of pneumonia and pulmonary tuberculosis."),
 X("Long", 10, 7, "10.4", "Describe the causes, symptoms and treatment of emphysema."),
 I(10, 1, 230, "10.1", "How does the structure of the alveoli optimize the exchange of gases like oxygen and carbon dioxide?",
   "Millions of alveoli give a huge surface area (about 70-100 m²). Each alveolar wall is one layer of thin squamous cells, and the "
   "capillary wall is also one cell thick, so the diffusion distance is very short. The inner surface is moist, so gases dissolve "
   "before diffusing, and surfactant stops the alveoli collapsing. A dense capillary network and continuous blood flow keep a steep "
   "concentration gradient of O₂ into and CO₂ out of the blood."),
 I(10, 2, 230, "10.4", "How do diseases like chronic obstructive pulmonary disease (COPD) affect gaseous exchange efficiency?",
   "COPD (chronic bronchitis and emphysema) narrows and inflames the airways and fills them with mucus, so less air reaches the "
   "alveoli. In emphysema alveolar walls are destroyed, forming a few large spaces; this greatly reduces the surface area and the "
   "capillary bed. Damaged lungs lose elasticity, so air is trapped and fresh air mixes poorly. As a result less O₂ enters and less "
   "CO₂ leaves the blood, causing breathlessness and fatigue."),
 I(10, 3, 230, "10.1", "Can you explain the process of external respiration versus internal respiration in the context of gaseous exchange?",
   "External respiration is exchange between alveolar air and blood in the lungs: O₂ diffuses from alveoli (high pO₂) into blood, "
   "and CO₂ diffuses from blood (high pCO₂) into alveoli. Internal respiration is exchange between blood and tissue cells: O₂ "
   "diffuses from blood into cells, where it is used, and CO₂ made by the cells diffuses into blood. Both happen by simple diffusion "
   "down partial-pressure gradients; blood carries the gases between the two sites."),
 I(10, 4, 230, "10.2", "How does the transport of gases like oxygen in the bloodstream support cellular respiration?",
   "Cellular respiration needs a steady supply of O₂ as the final electron acceptor in the electron transport chain; without it, little "
   "ATP is made. Haemoglobin loads O₂ in the lungs and unloads it in tissues, and unloading rises where CO₂, acidity and temperature "
   "are high (Bohr effect), i.e. in the most active cells. Blood also removes the CO₂ made by respiration, mostly as bicarbonate, "
   "which keeps the tissue pH stable so respiration can continue."),
 I(10, 5, 230, "10.1", "What are the environmental factors that can influence gaseous exchange in humans?",
   "Altitude: at high altitude the air has a lower pO₂, so less O₂ diffuses into blood. Air pollution and smoke (dust, SO₂, CO, "
   "tobacco smoke) damage the airways and alveoli, and CO binds haemoglobin more strongly than O₂. Temperature and humidity: very "
   "cold or dry air irritates the airways. Allergens and infections (pollen, microbes) cause asthma, bronchitis or pneumonia, which "
   "narrow airways or fill alveoli with fluid."),

 # ---- Chapter 11: Human Circulatory System (exercise p. 252-254)
 M(11, 1, 252, "11.2R", "Compared to vein, an artery:",
   ["Has thinner walls", "Is located more superficially", "Carries blood away from an organ", "Has no internal valves"], 3,
   "Arteries have thick walls, lie deep and carry blood away from the heart; unlike veins they have no internal valves."),
 M(11, 2, 252, "11.1", "Bicuspid valve guards the opening between:",
   ["Stomach and intestine", "Pulmonary vein and left atrium", "Right atrium and right ventricle", "Left atrium and left ventricle"], 3,
   "The bicuspid (mitral) valve lies between the left atrium and the left ventricle."),
 M(11, 3, 252, "11.1", "What is the state of bicuspid and tricuspid valves at the end of the first heart sound?",
   ["Bicuspid is closed, tricuspid is open", "Bicuspid is open, tricuspid is closed", "Both are open", "Both are closed"], 3,
   "The first sound (lubb) is made by the closure of both AV valves at the start of ventricular systole."),
 M(11, 4, 252, "11.1", "By beating at normal speed, our heart pumps how much blood per minute?",
   ["2 litres", "3 litres", "5 litres", "8 litres"], 2,
   "Cardiac output at rest is about 70 mL × 72 beats ≈ 5 litres per minute."),
 M(11, 5, 252, "11.1", "Closure of tricuspid and bicuspid valves produces sound:",
   ["\"Lubb\"", "\"Dubb\"", "First \"Lubb\" then \"Dubb\"", "None of these but \"murmurs\""], 0,
   "Closure of the AV (tricuspid and bicuspid) valves makes the first sound, lubb."),
 M(11, 6, 253, "11.1", "SA-node initiates heartbeat in:",
   ["Right atrium only", "Right atrium and partially left also", "Right and left both", "Left atrium and partially right also"], 2,
   "The SA node lies in the right atrium, but its impulse spreads over both atria, which contract together."),
 M(11, 7, 253, "11.3", "Systolic pressure in young man is:",
   ["60 mm of Hg", "80 mm of Hg", "100 mm of Hg", "120 mm of Hg"], 3,
   "Normal blood pressure of a young adult is 120/80 mm Hg; 120 is the systolic value."),
 M(11, 8, 253, "11.3", "Blood pressure is highest in ____ and blood moves most slowly in:",
   ["Veins, capillaries", "Arteries, capillaries", "Capillaries, arteries", "Veins, arteries"], 1,
   "Pressure is highest in arteries; flow is slowest in capillaries because their total cross-section is largest."),
 M(11, 9, 253, "11.1", "Instead of normal \"lub-dubb\" sound, a \"lub-hiss, lub-hiss\" sound indicates:",
   ["Blocked coronary artery", "Damaged pacemaker", "Defective semilunar valve", "High blood pressure"], 2,
   "The dubb is the closure of the semilunar valves; a hiss (murmur) in its place means a leaky, defective semilunar valve."),
 M(11, 10, 253, "11.5", "In humans which one is the other system for the transport of materials, than blood circulatory system?",
   ["Lymphatic system", "Digestive system", "Nervous system", "Respiratory system"], 0,
   "The lymphatic system carries lymph (tissue fluid, fats, lymphocytes) back to the blood."),
 S(11, 1, 253, "11.2R", "What is the main difference between the walls of an artery and a vein?",
   "An artery has a thick, elastic wall with a thick muscular middle layer (tunica media) and a narrow lumen, to withstand high "
   "pressure. A vein has a thin wall with little muscle and elastic tissue, a wide lumen and valves to stop backflow."),
 X("Short", 11, 2, "11.1", "Enlist the four valves of the heart and their locations."),
 X("Short", 11, 3, "11.1", "State the phases of the heartbeat."),
 X("Short", 11, 4, "11.1", "List the principles and uses of an electrocardiogram."),
 S(11, 5, 253, "11.4", "Define angiography and angioplasty.",
   "Angiography is an X-ray imaging of blood vessels after injecting a contrast dye, used to find blockages or narrowing. "
   "Angioplasty is a procedure that opens a narrowed or blocked artery, usually by inflating a small balloon on a catheter and "
   "often leaving a stent in place."),
 X("Short", 11, 6, "11.1", "What are Purkinje fibres?"),
 S(11, 7, 253, "11.2R", "What do you mean by vasoconstriction and vasodilation?",
   "Vasoconstriction is narrowing of blood vessels (arterioles) by contraction of the smooth muscle in their walls; it reduces blood "
   "flow and raises blood pressure. Vasodilation is widening of the vessels by relaxation of that muscle; it increases blood flow "
   "and lowers blood pressure."),
 S(11, 8, 253, "11.2R", "What is the rate of blood flow in different types of blood vessels?",
   "Blood flows fastest in the aorta and large arteries (about 30-40 cm/s), slows in arterioles, is slowest in capillaries (about "
   "0.03-0.1 cm/s, because their total cross-sectional area is largest) and speeds up again in venules and veins (up to about "
   "15-20 cm/s in the venae cavae)."),
 X("Short", 11, 9, "11.3", "State the role of baroreceptors and volume receptors in regulating blood pressure."),
 S(11, 10, 253, "11.4", "Differentiate between thrombus and embolus.",
   "A thrombus is a blood clot that forms and stays attached inside a blood vessel or the heart. An embolus is a clot (or other "
   "mass, e.g. fat or air) that breaks loose and travels in the blood until it blocks a smaller vessel (embolism)."),
 X("Long", 11, 1, "11.1", "Describe the structure of the heart wall and rationalize the thickness of the walls of each chamber."),
 X("Long", 11, 2, "11.1", "Describe the flow of blood through the heart as regulated by the valves."),
 X("Long", 11, 3, "11.1", "Explain how a heartbeat is initiated and controlled."),
 L(11, 4, 253, "11.2R", "Describe the detailed structure of arteries, veins and capillaries.",
   "Arteries: wall of three layers - tunica externa (connective tissue), a thick tunica media of smooth muscle and elastic fibres, "
   "and tunica intima (endothelium); narrow lumen; no valves; carry blood under high pressure away from the heart.\n"
   "Veins: same three layers but a thin tunica media with little muscle and elastic tissue; wide lumen; valves (folds of the intima) "
   "prevent backflow; carry blood at low pressure towards the heart.\n"
   "Capillaries: wall of a single layer of endothelium on a basement membrane; diameter about 8-10 µm, just enough for RBCs in "
   "single file; form networks (capillary beds) between arterioles and venules; site of exchange of gases, nutrients and wastes "
   "with tissue fluid."),
 L(11, 5, 253, "11.2R", "Describe the role of precapillary sphincters in regulating the flow of blood through capillaries.",
   "- Precapillary sphincters are rings of smooth muscle at the point where a capillary branches from a metarteriole (arteriole end "
   "of a capillary bed).\n"
   "- When they contract, blood is diverted through the metarteriole/thoroughfare channel to the venule, bypassing that capillary bed.\n"
   "- When they relax, blood flows through the capillaries of the bed.\n"
   "- They are controlled by local chemicals (low O₂, high CO₂, lactic acid cause relaxation), hormones and nerves.\n"
   "- In this way blood goes to the tissues that need it most, e.g. to skeletal muscles during exercise and to the gut after a "
   "meal, and skin capillaries open or close to regulate heat loss."),
 X("Long", 11, 6, "11.2", "Write the components of pulmonary circulation."),
 X("Long", 11, 7, "11.2", "What are the main components of coronary, hepatic portal and renal circulation?"),
 L(11, 8, 253, "11.3", "Define blood pressure and explain systolic and diastolic pressure.",
   "Blood pressure is the force exerted by blood on the walls of blood vessels, highest in the arteries; it is measured with a "
   "sphygmomanometer in mm Hg, usually in the brachial artery.\n"
   "Systolic pressure: the maximum pressure in the arteries during ventricular contraction (systole), when blood is forced into "
   "the aorta; about 120 mm Hg in a young adult.\n"
   "Diastolic pressure: the minimum pressure in the arteries during ventricular relaxation (diastole), kept up by the elastic "
   "recoil of the arteries; about 80 mm Hg.\n"
   "It is written systolic/diastolic, e.g. 120/80 mm Hg; the difference (about 40 mm Hg) is the pulse pressure. Pressure falls "
   "along arterioles and capillaries and is lowest in the veins."),
 L(11, 9, 254, "11.4", "Identify the factors causing atherosclerosis and arteriosclerosis.",
   "Atherosclerosis: fatty plaques (cholesterol, fats, calcium, fibrous tissue) build up under the inner lining of arteries and "
   "narrow them. Causes: high blood LDL cholesterol and fatty diet, smoking, high blood pressure, diabetes, obesity, lack of "
   "exercise, stress, family history and age.\n"
   "Arteriosclerosis: hardening and loss of elasticity of artery walls, often by calcium deposits in the wall. Causes: ageing, "
   "long-standing hypertension, atherosclerosis, diabetes, smoking and high cholesterol.\n"
   "Both reduce blood flow and can lead to angina, heart attack and stroke."),
 L(11, 10, 254, "11.4", "Write notes on Angina pectoris, heart attack, and heart failure.",
   "Angina pectoris: chest pain (often spreading to the left arm or jaw) due to too little blood to the heart muscle because "
   "coronary arteries are narrowed; brought on by exertion or stress, relieved by rest and nitroglycerine.\n"
   "Heart attack (myocardial infarction): a coronary artery is completely blocked (usually by a clot on a plaque), so part of the "
   "heart muscle dies; severe chest pain, sweating, breathlessness; needs emergency treatment.\n"
   "Heart failure: the heart cannot pump enough blood for the body's needs, e.g. after heart attacks, hypertension or valve "
   "disease; causes breathlessness, fatigue and fluid build-up (oedema) in lungs and legs."),
 L(11, 11, 254, "11.4", "Outline the main principles of coronary bypass and angioplasty.",
   "Coronary bypass surgery: a healthy blood vessel (a vein from the leg or an artery from the chest wall) is grafted from the "
   "aorta to a point on the coronary artery beyond the blockage, so blood bypasses the blocked part and reaches the heart muscle.\n"
   "Angioplasty: a thin catheter with a deflated balloon is passed through an artery (groin or wrist) to the narrowed coronary "
   "artery under X-ray guidance; the balloon is inflated to press the plaque against the wall and widen the lumen; usually a "
   "metal mesh stent is left to keep the artery open.\n"
   "Both restore blood flow to the myocardium and relieve angina."),
 L(11, 12, 254, "11.4", "Define hypertension and describe the factors that regulate blood pressure and can lead to hypertension and hypotension.",
   "Hypertension is a persistently high blood pressure, about 140/90 mm Hg or more; hypotension is abnormally low pressure, "
   "below about 90/60 mm Hg.\n"
   "Factors regulating BP: cardiac output (heart rate and stroke volume), peripheral resistance (diameter of arterioles), blood "
   "volume, blood viscosity and elasticity of arteries; controlled by baroreceptors and the cardiovascular centre, volume "
   "receptors, and hormones (adrenaline, ADH, aldosterone, renin-angiotensin).\n"
   "Causes of hypertension: narrowed/hardened arteries, high salt intake, obesity, smoking, stress, kidney disease, age, heredity.\n"
   "Causes of hypotension: blood loss, dehydration, heart weakness, severe infection or allergy (shock), some drugs."),
 L(11, 13, 254, "11.4", "List the changes in life styles that can protect man from hypertension and cardiac problems.",
   "- Eat a balanced diet low in salt, saturated fats and cholesterol, rich in fruits, vegetables and fibre.\n"
   "- Keep a healthy body weight.\n"
   "- Exercise regularly (e.g. 30 minutes of brisk walking most days).\n"
   "- Do not smoke and avoid alcohol.\n"
   "- Reduce stress and get enough sleep.\n"
   "- Control diabetes and blood cholesterol.\n"
   "- Have regular check-ups of blood pressure, and take prescribed medicines."),
 X("Long", 11, 14, "11.5", "Describe the structure and role of lymph capillaries, lymph vessels and lymph ducts."),
 I(11, 1, 254, "11.2", "Why is the pressure in the pulmonary circulation lower than in the systemic circulation?",
   "The lungs are close to the heart and their vessels are short, wide and offer little resistance, so the thin-walled right "
   "ventricle pumps with low pressure (about 25/8 mm Hg). Low pressure also protects the delicate alveolar capillaries and "
   "prevents fluid leaking into the alveoli, which would hinder gas exchange. The systemic circuit must push blood to the whole "
   "body, against much more resistance, so the thick left ventricle makes about 120/80 mm Hg."),
 I(11, 2, 254, "11.1", "Why is it so important for the human heart to develop early and begin functioning within the developing embryo?",
   "An embryo soon grows too large for diffusion alone to supply its cells. The heart (beating from about the fourth week) pumps "
   "blood that brings O₂ and nutrients from the placenta and removes CO₂ and wastes. Without this circulation, tissues and organs "
   "could not grow and differentiate. So the circulatory system is the first functional organ system."),
 I(11, 3, 254, "11.2R", "Justify how vasoconstriction or vasodilation is reflective of emotions.",
   "Emotions act through the autonomic nervous system and adrenaline on the smooth muscle of arterioles. In embarrassment or anger, "
   "vasodilation of skin vessels of the face causes blushing or redness. In fear or shock, sympathetic stimulation causes "
   "vasoconstriction in the skin, so a person turns pale, while blood is sent to the muscles. So changes in skin colour and blood "
   "pressure show the emotional state."),
 I(11, 4, 254, "11.5", "Justify in what way the blood circulatory system is dependent on the lymphatic system.",
   "About three litres of fluid leave the blood capillaries daily and are not all reabsorbed; lymph vessels return this fluid and "
   "leaked proteins to the blood, keeping blood volume and pressure normal and preventing oedema. Lacteals absorb fats and send "
   "them to the blood. Lymph nodes make lymphocytes and filter microbes, protecting the blood from infection. Without the "
   "lymphatic system, blood would lose volume and tissues would swell."),
 I(11, 5, 254, "11.5", "Interpret why the swelling of the lymph nodes is a cause of concern.",
   "Lymph nodes filter lymph and contain lymphocytes and macrophages. They swell when they are fighting an infection, because "
   "lymphocytes multiply. Persistent, painless or hard swelling may mean a serious infection (e.g. TB) or cancer - either cancer of "
   "lymphocytes (lymphoma) or cancer cells spreading through lymph (metastasis). So swollen nodes should be checked by a doctor."),
 I(11, 6, 254, "11.5", "Trace the path of lymph from a lymph capillary until it is returned to the blood.",
   "Tissue fluid enters blind-ended lymph capillaries and becomes lymph. Lymph capillaries join to form larger lymph vessels (with "
   "valves), which pass through lymph nodes where lymph is filtered. Vessels join into lymph trunks and then two ducts: the right "
   "lymphatic duct (right side of head, neck, chest and right arm) and the thoracic duct (rest of the body). These empty into the "
   "right and left subclavian veins, returning lymph to the blood."),

 # ---- Chapter 12: Human Skeletal and Muscular Systems (exercise p. 277-279)
 M(12, 1, 277, "12.1", "Which structures are part of the appendicular skeleton?",
   ["Ethmoid bone", "Floating ribs", "Lumbar vertebrae", "Humerus bone"], 3,
   "The humerus is a limb bone; skull, ribs and vertebrae belong to the axial skeleton."),
 M(12, 2, 277, "12.3", "The term muscle fibre or myofibre refers to:",
   ["A cellular organelle", "A cell", "A tissue", "An organ"], 1,
   "A muscle fibre is a single long, multinucleate muscle cell."),
 M(12, 3, 277, "12.3", "Which of these extends the entire length of a muscle fibre?",
   ["Sarcomere", "Myofibril", "Myosin filament", "Actin filament"], 1,
   "Myofibrils run the whole length of the fibre; each is a chain of many sarcomeres."),
 M(12, 4, 277, "12.3", "Actin filaments are made of proteins:",
   ["Myosin and troponin", "Actin and troponin", "Actin and myosin", "Actin, tropomyosin and troponin"], 3,
   "A thin filament is a double chain of actin with tropomyosin and troponin on it."),
 M(12, 5, 277, "12.3", "In a muscle, the Z-line are the proteins for the attachment of the ends of:",
   ["Actin filaments", "Myosin filaments", "Both actin and myosin filaments", "Sarcomeres"], 0,
   "The thin (actin) filaments are anchored at the Z-lines; myosin is held at the M-line."),
 M(12, 6, 278, "12.3", "Sarcomere is a part between:",
   ["Two H-lines", "Two A-bands", "Two Z-lines", "Two I-bands"], 2,
   "A sarcomere is the segment of a myofibril from one Z-line to the next."),
 M(12, 7, 278, "12.3", "Which part of muscle fibre releases calcium ions which trigger contraction?",
   ["Sarcolemma", "Sarcoplasm", "T-tubules", "Sarcoplasmic reticulum"], 3,
   "The sarcoplasmic reticulum stores Ca²⁺ and releases it when the impulse arrives via the T-tubules."),
 M(12, 8, 278, "12.3", "Which statement is correct to describe sliding filament model of muscle contraction?",
   ["Myosin filaments pull on the sarcomere so that actin filaments are shortened.",
    "Myosin filaments pull on actin filaments so that sarcomere is shortened.",
    "Actin filaments pull on myosin filaments so that sarcomere is shortened.",
    "Actin filaments pull on sarcomere so that myosin filaments are shortened."], 1,
   "Myosin heads pull the actin filaments towards the centre; filaments keep their length, the sarcomere shortens."),
 M(12, 9, 278, "12.3", "When a muscle fibre shortens, which of the following also shortens?",
   ["Actin filament", "Myosin filament", "Sarcomere", "Z-line"], 2,
   "Filaments slide past each other without shortening; the sarcomere (Z to Z) shortens."),
 M(12, 10, 278, "12.3", "Which statement correctly describes an event of muscle contraction?",
   ["Myosin heads bind to troponin.", "ATP binds to the actin binding site.",
    "ATP is used to detach the myosin head from actin.", "Troponin blocks the binding sites."], 2,
   "A new ATP binding to the myosin head releases it from actin; without ATP the head stays attached (rigor)."),
 M(12, 11, 278, "12.3", "Tendons connect bone and:",
   ["Bone", "Ligaments", "Muscle", "Cartilage"], 2,
   "Tendons attach muscles to bones; ligaments join bone to bone."),
 M(12, 12, 278, "12.3", "What is true about antagonistic pair of muscles?",
   ["It provides a backup if one of the muscles is injured", "One muscle pushes while other pulls",
    "It allows muscles to produce opposing movements", "It doubles the strength of contraction"], 2,
   "Muscles can only pull, so a pair (e.g. biceps and triceps) produces opposite movements at a joint."),
 X("Short", 12, 1, "12.1", "Name three types of bone cells and write their functions."),
 X("Short", 12, 2, "12.1", "Name the bones of the cranium."),
 X("Short", 12, 3, "12.1", "Enlist the bones in the five groups of vertebrae."),
 X("Short", 12, 4, "12.1", "What bones make the rib cage?"),
 X("Short", 12, 5, "12.1", "Name the bones of the pectoral and pelvic girdles."),
 X("Short", 12, 6, "12.1", "Name the bones of the forelimb and hindlimb."),
 X("Short", 12, 7, "12.1", "What is a fibrous joint? Give examples."),
 S(12, 8, 278, "12.2", "Name the steps involved in bone repair.",
   "(1) Haematoma (blood clot) formation at the fracture; (2) formation of a soft callus of fibrocartilage by fibroblasts and "
   "chondroblasts; (3) a hard (bony) callus of spongy bone laid down by osteoblasts; (4) remodelling, in which osteoclasts remove "
   "extra bone and compact bone is restored."),
 S(12, 9, 278, "12.2", "What skeletal structures are affected by osteoarthritis?",
   "Osteoarthritis affects the articular (hyaline) cartilage covering the ends of bones in synovial joints, and then the underlying "
   "bone (bony spurs form); mostly weight-bearing joints such as knees, hips and spine, and the finger joints."),
 X("Short", 12, 10, "12.3", "List the major parts of a skeletal muscle fibre."),
 X("Short", 12, 11, "12.3", "What do you mean by I-band, A-band and H-zone?"),
 X("Short", 12, 12, "12.3", "Describe the antagonistic arrangement of skeletal muscles."),
 X("Short", 12, 13, "12.1", "Ligaments are elastic while tendons are hard. Justify."),
 X("Short", 12, 14, "12.3", "Draw a sarcomere and label its parts."),
 X("Short", 12, 15, "12.1", "Differentiate between compact and spongy bone.", sub="(i)"),
 X("Short", 12, 15, "12.1", "Differentiate between axial and appendicular skeleton.", sub="(ii)"),
 X("Short", 12, 15, "12.1", "Differentiate among true ribs, false ribs and floating ribs.", sub="(iii)"),
 S(12, 15, 279, "12.1", "Differentiate between rheumatoid arthritis and osteoarthritis.",
   "Rheumatoid arthritis is an autoimmune disease: the immune system attacks the synovial membrane, which becomes inflamed and "
   "then damages cartilage; it usually affects small joints on both sides of the body, at any age. Osteoarthritis is a "
   "degenerative (wear-and-tear) disease in which articular cartilage wears away; it mostly affects weight-bearing joints in "
   "older people.", "medium", sub="(iv)"),
 S(12, 15, 279, "12.1", "Differentiate between fibrous and cartilaginous joints.",
   "Fibrous joints: bones are joined by dense fibrous connective tissue and allow no movement, e.g. sutures of the skull. "
   "Cartilaginous joints: bones are joined by cartilage and allow slight movement, e.g. intervertebral discs and the pubic "
   "symphysis.", sub="(v)"),
 X("Short", 12, 15, "12.1", "Differentiate between cartilaginous and synovial joints.", sub="(vi)"),
 S(12, 15, 279, "12.1", "Differentiate between osteoblasts and osteocytes.",
   "Osteoblasts are young bone-forming cells that secrete the organic matrix (collagen) and help its calcification; they lie on "
   "bone surfaces and can divide. Osteocytes are mature bone cells formed when osteoblasts become trapped in the matrix; they lie "
   "in lacunae, do not divide and maintain the bone tissue.", sub="(vii)"),
 X("Short", 12, 15, "12.3", "Differentiate between tropomyosin and troponin.", sub="(viii)"),
 X("Short", 12, 15, "12.1", "Differentiate between ligament and tendon.", sub="(ix)"),
 S(12, 15, 279, "12.3", "Differentiate between tetany and tetanus.",
   "Tetany is involuntary muscle spasm due to increased nerve excitability, mainly caused by low blood calcium (hypocalcaemia) or "
   "other salt imbalances; it is treated with calcium or magnesium. Tetanus is a serious bacterial infection by Clostridium tetani "
   "whose toxin affects the nervous system, causing stiffness and spasms mostly of the jaw (lockjaw) and neck; it is prevented by "
   "vaccination.", "medium", sub="(x)"),
 X("Long", 12, 1, "12.1", "Explain the structure of bone."),
 X("Long", 12, 2, "12.1", "Describe the structure of the three types of cartilage."),
 L(12, 3, 279, "12.2", "Write the cause and symptoms of joint dislocation, spondylosis, and sciatica.",
   "Joint dislocation: the bones of a joint are forced out of their normal position. Cause: a fall, sports injury or accident "
   "(often shoulder, finger, hip). Symptoms: severe pain, swelling, visible deformity and inability to move the joint.\n"
   "Spondylosis: degeneration of the vertebrae and intervertebral discs of the spine. Cause: ageing (wear and tear), poor posture, "
   "injury. Symptoms: stiffness and pain in the neck (cervical) or lower back (lumbar), and numbness or weakness if nerves are "
   "pressed.\n"
   "Sciatica: pain along the sciatic nerve. Cause: compression of the nerve roots in the lower back, usually by a slipped "
   "(herniated) disc or bony spurs. Symptoms: sharp pain from the lower back through the buttock down the back of the leg, with "
   "tingling, numbness or weakness of the leg."),
 L(12, 4, 279, "12.2", "Describe the types of arthritis, with their causes, symptoms and treatments.",
   "Arthritis is inflammation of joints. Main types:\n"
   "1. Osteoarthritis: wear and tear of articular cartilage with age, obesity or injury; symptoms: pain, stiffness and reduced "
   "movement, mostly of knees, hips and spine; treatment: painkillers, exercise, weight loss, physiotherapy, joint replacement.\n"
   "2. Rheumatoid arthritis: autoimmune attack on the synovial membrane; symptoms: painful, swollen, warm joints (often small joints "
   "on both sides), morning stiffness, deformity; treatment: anti-inflammatory drugs, immune-suppressing drugs, physiotherapy.\n"
   "3. Gout: deposits of uric acid crystals in joints (high blood uric acid); symptoms: sudden severe pain, redness and swelling, "
   "often of the big toe; treatment: anti-inflammatory drugs, drugs that lower uric acid, low-purine diet and plenty of water."),
 X("Long", 12, 5, "12.3", "Describe the three types of muscles."),
 X("Long", 12, 6, "12.3", "Explain the ultrastructure of skeletal muscle."),
 X("Long", 12, 7, "12.3", "Write a detailed note on the sliding filament model of muscle contraction."),
 X("Long", 12, 8, "12.3", "Explain the action of antagonistic muscles in the movement of the knee joint."),
 X("Long", 12, 9, "12.3", "Draw a diagram of a sarcomere and label its parts."),
 X("Long", 12, 10, "12.3", "Describe the causes and symptoms of muscle fatigue, cramps and tetany."),
 L(12, 11, 279, "12.1", "Justify how the main functions of the skeleton are to act as a system of rods and levers.",
   "- Bones are rigid rods that give the body its shape and support and protect organs.\n"
   "- Joints act as fulcrums (pivots) about which the bones turn.\n"
   "- Muscles attached to bones by tendons provide the effort by contracting (pulling).\n"
   "- The weight of the body part or object moved is the load.\n"
   "- Example: lifting a weight in the hand - the elbow joint is the fulcrum, the biceps provides the effort and the weight is the "
   "load (a third-order lever); standing on tiptoe and nodding the head use other lever types.\n"
   "- Levers let small muscle contractions produce large, fast movements of the limbs, which is how the skeleton allows locomotion."),
 L(12, 12, 279, "12.3", "Justify why do the muscles pull but do not push.",
   "- A muscle fibre can only contract (shorten) actively: myosin heads pull actin filaments towards the centre of the sarcomere.\n"
   "- Filaments cannot push each other apart, so a muscle cannot lengthen by itself; it relaxes and is stretched back by another "
   "force.\n"
   "- A muscle is usually attached to a fixed bone at the origin and a movable bone at the insertion, across a joint; when it "
   "contracts it pulls the insertion towards the origin through the tendon.\n"
   "- To push, it would have to be attached at both ends and move them apart, which is not possible.\n"
   "- Therefore muscles work in antagonistic pairs: e.g. the biceps pulls to bend (flex) the elbow and the triceps pulls to "
   "straighten (extend) it; at the knee the hamstrings flex and the quadriceps extend."),
 I(12, 1, 279, "12.3", "Why is calcium essential for both the structural integrity of bones and the process of muscle contraction?",
   "Bone matrix is hardened by calcium phosphate (hydroxyapatite) crystals, which give bones strength and rigidity; bones also act "
   "as the body's calcium store. In muscle, Ca²⁺ released from the sarcoplasmic reticulum binds troponin, which moves tropomyosin "
   "off the binding sites on actin so myosin heads can form cross-bridges. Low calcium therefore weakens bones (rickets, "
   "osteoporosis) and disturbs nerves and muscles (tetany)."),
 I(12, 2, 279, "12.1", "Why is the human skeleton designed with both rigid bones and flexible joints instead of being made of a single solid structure?",
   "Rigid bones give support, keep body shape, protect organs and act as levers. A single solid skeleton could not move at all, so "
   "there could be no walking, breathing movements of the ribs or use of the hands. Joints let bones move in different ways (hinge, "
   "ball and socket, pivot) and cartilage in them absorbs shocks. Many separate bones also make the skeleton lighter and less "
   "likely to break as a whole."),
 I(12, 3, 279, "12.3", "Why do muscles always work in pairs (antagonistic muscles) rather than alone?",
   "A muscle can only contract and pull; it cannot push itself back to its original length. So a second muscle on the opposite side "
   "of the joint is needed to pull the bone back. For example, the biceps bends the elbow and the triceps straightens it; the "
   "hamstrings bend the knee and the quadriceps straighten it. Working in pairs also gives controlled, smooth movements and "
   "steady posture."),
 I(12, 4, 279, "12.3", "Why does prolonged inactivity or space travel lead to muscle atrophy and bone weakening?",
   "Muscles and bones stay strong only when they are used against a load. In bed rest or in weightlessness, muscles do little work, "
   "so muscle proteins are broken down and fibres shrink (atrophy). Bones are not stressed, so osteoclasts remove more bone than "
   "osteoblasts make, and calcium is lost in urine, making bones thin and weak. Astronauts therefore exercise daily to reduce "
   "these effects."),
]

globals().update(split(ITEMS))
