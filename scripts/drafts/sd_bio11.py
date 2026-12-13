# -*- coding: utf-8 -*-
"""Sindh boards Biology XI (HSSC-I) — STBB Biology for Class XI, Sindh revised curriculum.
Chapters follow the standard FSc Part-1 (Grade XI) Biology structure (to be verified against the ZUEB Grade XI
Biology exam syllabus 2025). Written in our own words from the standard HSSC-I Biology curriculum; every item
carries English and Urdu (⟨ ⟩ = text that reads LTR).
MCQ:   (sec, diff, q, q_ur, [correct, w, w, w], [ur: correct, w, w, w], why)
SHORT (4 marks): (sec, diff, q, q_ur, ans)
LONGA / LONGB (8 marks each — the two parts of an extended-response question): (sec, diff, q, q_ur, ans)"""

U = {}

# ───────────── Chapter 1: Introduction to Biology ─────────────
U[1] = dict(MCQ=[
("1.1", "easy", "The branch of biology that deals with the study of fungi is called:", "حیاتیات کی وہ شاخ جو پھپھوندی کے مطالعے سے متعلق ہے کہلاتی ہے:",
 ["Mycology", "Virology", "Entomology", "Herpetology"], ["مائیکولوجی", "وائرولوجی", "اینٹومولوجی", "ہرپیٹولوجی"],
 "Mycology is the study of fungi (Greek 'mykes' = fungus)."),
("1.2", "easy", "The lowest level of biological organization among the following is the:", "درج ذیل میں سے حیاتیاتی تنظیم کا سب سے نچلا درجہ ہے:",
 ["cell", "tissue", "organ", "organ system"], ["خلیہ", "نسیج", "عضو", "نظامِ اعضا"],
 "The cell is the smallest living unit; tissues, organs and systems are built from cells."),
("1.3", "medium", "In the biological method, a tentative explanation proposed to answer a question is called a:", "حیاتیاتی طریقے میں کسی سوال کے جواب کے لیے پیش کی گئی عارضی وضاحت کہلاتی ہے:",
 ["hypothesis", "theory", "law", "observation"], ["مفروضہ", "نظریہ", "قانون", "مشاہدہ"],
 "A hypothesis is a testable, tentative explanation; a theory is a well-supported explanation."),
("1.1", "medium", "The study of the interactions of organisms with one another and with their environment is called:", "جانداروں کے آپس میں اور ماحول کے ساتھ تعاملات کے مطالعے کو کہتے ہیں:",
 ["Ecology", "Physiology", "Anatomy", "Genetics"], ["ایکولوجی", "فزیولوجی", "اناٹومی", "جینیات"],
 "Ecology studies relationships between organisms and their environment."),
], SHORT=[
("1.1", "easy", "Define biology and name any two of its major branches.", "حیاتیات کی تعریف کیجیے اور اس کی کوئی دو بڑی شاخوں کے نام لکھیے۔",
 "Biology is the scientific study of living things — their structure, function, growth, origin and distribution. Major branches include morphology (study of form), physiology (study of function), genetics, ecology and taxonomy."),
("1.2", "medium", "Arrange the levels of biological organization from the cell to the biosphere.", "خلیے سے حیاتی کرہ تک حیاتیاتی تنظیم کے درجات کو ترتیب دیجیے۔",
 "Cell → tissue → organ → organ system → organism → population → community → ecosystem → biosphere. Each level is built from, and includes, the levels below it."),
("1.3", "medium", "What is meant by the biological method?", "حیاتیاتی طریقے سے کیا مراد ہے؟",
 "The biological method is the scientific process biologists use to solve problems. It involves observation, formulating a biological problem (question), proposing a hypothesis, making deductions, testing by experiment and reaching a conclusion that may form a theory or law."),
], LONGA=[
("1.3", "medium", "Describe the main steps of the biological method with an example.", "حیاتیاتی طریقے کے بنیادی مراحل ایک مثال کے ساتھ بیان کیجیے۔",
 "The biological method has these steps: (1) Observation — noticing a fact, e.g. that malaria is common near stagnant water; (2) Biological problem — framing a question, e.g. 'does something in the water cause malaria?'; (3) Hypothesis — a testable statement, e.g. 'the Plasmodium parasite carried by mosquitoes causes malaria'; (4) Deductions — logical predictions, e.g. 'if true, people bitten by infected mosquitoes should develop malaria'; (5) Experiment — a controlled test of the deductions; (6) Summarising results and drawing a conclusion. A hypothesis supported by repeated testing becomes a theory, and a theory proven universally true becomes a law. Ronald Ross's work on malaria is a classic example of this method."),
], LONGB=[
("1.1", "medium", "Explain the importance of biology in the fields of medicine, agriculture and the environment.", "طب، زراعت اور ماحول کے شعبوں میں حیاتیات کی اہمیت بیان کیجیے۔",
 "In medicine, biology underpins the understanding of diseases, the development of vaccines, antibiotics and drugs, and techniques such as organ transplantation and genetic engineering of insulin. In agriculture, biology improves crop yields through better varieties, biological pest control, tissue culture and understanding of soil and plant nutrition, helping to meet food needs. For the environment, biology helps us understand ecosystems, conserve biodiversity, manage pollution and sewage through microorganisms (bioremediation), and protect endangered species. Thus biology is essential for human welfare in health, food security and a sustainable environment."),
])

# ───────────── Chapter 2: Biological Molecules ─────────────
U[2] = dict(MCQ=[
("2.1", "easy", "The most abundant organic compound in living cells is:", "زندہ خلیوں میں سب سے زیادہ پائی جانے والی عضوی ترکیب ہے:",
 ["carbohydrate", "lipid", "protein", "nucleic acid"], ["کاربوہائیڈریٹ", "لپڈ", "پروٹین", "نیوکلیک ایسڈ"],
 "Carbohydrates (such as cellulose) are the most abundant organic molecules in living organisms."),
("2.3", "easy", "The building blocks (monomers) of proteins are:", "پروٹینوں کی بنیادی اکائیاں (مونومر) ہیں:",
 ["amino acids", "monosaccharides", "fatty acids", "nucleotides"], ["امائنو ایسڈز", "مونوسیکرائیڈز", "فیٹی ایسڈز", "نیوکلیوٹائیڈز"],
 "Proteins are polymers of amino acids joined by peptide bonds."),
("2.1", "medium", "Glucose and fructose are examples of:", "گلوکوز اور فرکٹوز مثالیں ہیں:",
 ["monosaccharides", "disaccharides", "polysaccharides", "proteins"], ["مونوسیکرائیڈز کی", "ڈائی سیکرائیڈز کی", "پولی سیکرائیڈز کی", "پروٹینوں کی"],
 "Both are simple single-sugar units (C₆H₁₂O₆), i.e. monosaccharides."),
("2.2", "medium", "Fats and oils are chemically classified as:", "چکنائیاں اور تیل کیمیائی طور پر کہلاتے ہیں:",
 ["triglycerides", "polysaccharides", "polypeptides", "nucleotides"], ["ٹرائی گلیسرائیڈز", "پولی سیکرائیڈز", "پولی پیپٹائیڈز", "نیوکلیوٹائیڈز"],
 "A triglyceride is one glycerol joined to three fatty acids."),
], SHORT=[
("2.1", "easy", "Differentiate between monosaccharides and polysaccharides with examples.", "مونوسیکرائیڈز اور پولی سیکرائیڈز میں مثالوں سے فرق کیجیے۔",
 "Monosaccharides are simple single sugar units such as glucose, fructose and galactose. Polysaccharides are long chains of many monosaccharide units, such as starch, glycogen and cellulose. Monosaccharides are sweet and soluble, whereas polysaccharides are generally not sweet and are less soluble."),
("2.3", "medium", "What is a peptide bond? How is it formed?", "پیپٹائیڈ بانڈ کیا ہے؟ یہ کیسے بنتا ہے؟",
 "A peptide bond is the covalent bond that joins the amino group of one amino acid to the carboxyl group of another. It forms by a condensation (dehydration) reaction in which a molecule of water is removed. Many amino acids joined by peptide bonds form a polypeptide chain."),
("2.4", "medium", "Name the components of a nucleotide.", "نیوکلیوٹائیڈ کے اجزا کے نام لکھیے۔",
 "A nucleotide has three parts: a pentose sugar (ribose or deoxyribose), a nitrogenous base (adenine, guanine, cytosine, thymine or uracil) and a phosphate group. Nucleotides are the monomers of nucleic acids DNA and RNA."),
], LONGA=[
("2.3", "medium", "Describe the four levels of protein structure.", "پروٹین کی ساخت کے چار درجات بیان کیجیے۔",
 "Proteins show four structural levels. (1) Primary structure is the linear sequence of amino acids joined by peptide bonds. (2) Secondary structure is the local folding of the chain into an alpha-helix or beta-pleated sheet, held by hydrogen bonds. (3) Tertiary structure is the overall three-dimensional folding of a polypeptide, stabilised by hydrogen bonds, disulphide bridges, ionic and hydrophobic interactions, giving the protein its functional shape. (4) Quaternary structure is present when two or more polypeptide chains join to form a functional protein, e.g. haemoglobin with four chains. The precise shape determines the protein's function."),
], LONGB=[
("2.2", "medium", "Write a note on lipids: their types and biological importance.", "لپڈز پر نوٹ لکھیے: ان کی اقسام اور حیاتیاتی اہمیت۔",
 "Lipids are organic molecules that are insoluble in water but soluble in organic solvents. Main types include: acylglycerols (fats and oils, i.e. triglycerides of glycerol and fatty acids) used as energy stores; phospholipids, which form cell membranes; waxes, which give waterproof coverings; and steroids such as cholesterol and hormones. Their biological importance: they are a concentrated source of energy (give about twice the energy of carbohydrates per gram), form the bilayer of cell membranes, provide insulation and protection to organs, store fat-soluble vitamins, and act as hormones and signalling molecules."),
])

# ───────────── Chapter 3: Enzymes ─────────────
U[3] = dict(MCQ=[
("3.1", "easy", "Enzymes are chemically mostly:", "انزائمز کیمیائی طور پر زیادہ تر ہوتے ہیں:",
 ["proteins", "lipids", "carbohydrates", "nucleic acids"], ["پروٹین", "لپڈ", "کاربوہائیڈریٹ", "نیوکلیک ایسڈ"],
 "Almost all enzymes are globular proteins (a few are RNA, called ribozymes)."),
("3.1", "easy", "A non-protein substance required by some enzymes for their activity is called a:", "بعض انزائمز کو اپنی سرگرمی کے لیے درکار غیر پروٹینی مادہ کہلاتا ہے:",
 ["cofactor", "substrate", "product", "inhibitor"], ["کوفیکٹر", "سبسٹریٹ", "پیداوار", "روکنے والا"],
 "Cofactors (metal ions or organic coenzymes) help enzymes work."),
("3.3", "medium", "The temperature at which an enzyme works fastest is called its:", "وہ درجہ حرارت جس پر انزائم سب سے تیز کام کرتا ہے کہلاتا ہے:",
 ["optimum temperature", "maximum temperature", "minimum temperature", "denaturing temperature"], ["بہترین درجہ حرارت", "زیادہ سے زیادہ درجہ حرارت", "کم سے کم درجہ حرارت", "تحلیلی درجہ حرارت"],
 "At the optimum temperature enzyme activity is highest; above it the enzyme denatures."),
("3.4", "medium", "An inhibitor that binds to the active site and resembles the substrate shows:", "جو روکنے والا فعال مقام سے جڑ جائے اور سبسٹریٹ سے مشابہ ہو وہ ظاہر کرتا ہے:",
 ["competitive inhibition", "non-competitive inhibition", "feedback inhibition", "activation"], ["مسابقتی روک", "غیر مسابقتی روک", "فیڈ بیک روک", "تحریک"],
 "A competitive inhibitor competes with the substrate for the active site."),
], SHORT=[
("3.1", "easy", "Define enzyme and active site.", "انزائم اور فعال مقام کی تعریف کیجیے۔",
 "An enzyme is a biological catalyst, usually a protein, that speeds up a chemical reaction without being used up. The active site is the specific region of an enzyme where the substrate binds and the reaction takes place."),
("3.2", "medium", "Explain the lock-and-key model of enzyme action.", "انزائم عمل کے تالا اور چابی ماڈل کی وضاحت کیجیے۔",
 "According to the lock-and-key model, the substrate (key) has a shape exactly complementary to the enzyme's active site (lock). The substrate fits precisely into the active site to form an enzyme-substrate complex, the reaction occurs, and products are released while the enzyme remains unchanged. This explains the specificity of enzymes."),
("3.3", "medium", "How does pH affect enzyme activity?", "پی ایچ انزائم کی سرگرمی کو کیسے متاثر کرتا ہے؟",
 "Each enzyme works best at a particular optimum pH. Away from this value, changes in pH alter the charges and bonds in the enzyme, changing the shape of the active site and lowering activity. Extreme pH denatures the enzyme. For example, pepsin works best in acidic conditions (about pH 2) while most cellular enzymes prefer near-neutral pH."),
], LONGA=[
("3.3", "medium", "Describe the factors that affect the rate of an enzyme-controlled reaction.", "انزائم کے زیرِ اثر تعامل کی رفتار کو متاثر کرنے والے عوامل بیان کیجیے۔",
 "Several factors affect enzyme activity. (1) Temperature: activity rises with temperature up to an optimum; beyond it the enzyme denatures and activity falls sharply. (2) pH: activity is highest at the optimum pH and falls on either side; extreme pH denatures the enzyme. (3) Substrate concentration: rate increases with substrate concentration until all active sites are occupied, after which it levels off. (4) Enzyme concentration: with excess substrate, rate increases with more enzyme. (5) Inhibitors: competitive and non-competitive inhibitors reduce the rate. (6) Cofactors and coenzymes: some enzymes need these to be active."),
], LONGB=[
("3.4", "medium", "Distinguish between competitive and non-competitive inhibition.", "مسابقتی اور غیر مسابقتی روک میں فرق کیجیے۔",
 "In competitive inhibition, the inhibitor is similar in shape to the substrate and binds to the active site, blocking the substrate; its effect can be reduced by increasing the substrate concentration. In non-competitive inhibition, the inhibitor binds to a site other than the active site (an allosteric site), changing the enzyme's shape so that the substrate can no longer fit or react; increasing substrate concentration does not reverse this effect. Both reduce the rate of reaction but by different mechanisms. Feedback inhibition is a controlled form in which the end product of a pathway inhibits an earlier enzyme."),
])

# ───────────── Chapter 4: The Cell ─────────────
U[4] = dict(MCQ=[
("4.1", "easy", "The cell was first discovered by:", "خلیہ سب سے پہلے دریافت کیا گیا:",
 ["Robert Hooke", "Robert Brown", "Rudolf Virchow", "Theodor Schwann"], ["رابرٹ ہُک نے", "رابرٹ براؤن نے", "روڈولف ورکو نے", "تھیوڈور شوان نے"],
 "Robert Hooke (1665) observed cells in cork and coined the word 'cell'."),
("4.3", "easy", "The organelle known as the 'powerhouse' of the cell is the:", "خلیے کا 'پاور ہاؤس' کہلانے والا عضیہ ہے:",
 ["mitochondrion", "ribosome", "lysosome", "Golgi apparatus"], ["مائٹوکونڈریا", "رائبوسوم", "لائسوسوم", "گالجی عضیہ"],
 "Mitochondria produce most of the cell's ATP through aerobic respiration."),
("4.2", "medium", "A cell that lacks a true membrane-bound nucleus is called:", "جس خلیے میں جھلی دار حقیقی مرکزہ نہ ہو وہ کہلاتا ہے:",
 ["prokaryotic", "eukaryotic", "somatic", "gamete"], ["پروکیریوٹک", "یوکیریوٹک", "جسمی", "تولیدی"],
 "Prokaryotes (bacteria) have no nuclear membrane; their DNA lies free in the cytoplasm."),
("4.3", "medium", "The site of protein synthesis in the cell is the:", "خلیے میں پروٹین کی تیاری کا مقام ہے:",
 ["ribosome", "nucleus", "vacuole", "centriole"], ["رائبوسوم", "مرکزہ", "ویکیول", "سینٹریول"],
 "Ribosomes read mRNA and assemble amino acids into proteins."),
], SHORT=[
("4.1", "easy", "State the main points of the cell theory.", "خلیاتی نظریے کے اہم نکات بیان کیجیے۔",
 "The cell theory states that: (1) all living organisms are made of one or more cells; (2) the cell is the basic structural and functional unit of life; and (3) all cells arise from pre-existing cells by division. It was proposed by Schleiden and Schwann and extended by Virchow."),
("4.3", "medium", "Write two functions of the Golgi apparatus.", "گالجی عضیے کے دو افعال لکھیے۔",
 "The Golgi apparatus modifies, packages and sorts proteins and lipids received from the endoplasmic reticulum, and dispatches them in vesicles to their destinations. It also forms lysosomes and secretory vesicles and helps make cell wall materials in plants."),
("4.2", "medium", "Give two differences between prokaryotic and eukaryotic cells.", "پروکیریوٹک اور یوکیریوٹک خلیوں میں دو فرق لکھیے۔",
 "Prokaryotic cells have no true membrane-bound nucleus and no membrane-bound organelles, and their DNA is circular and free in the cytoplasm. Eukaryotic cells have a true nucleus enclosed by a nuclear membrane and possess membrane-bound organelles such as mitochondria and the endoplasmic reticulum; their DNA is linear and associated with proteins."),
], LONGA=[
("4.3", "medium", "Describe the structure and functions of the mitochondrion.", "مائٹوکونڈریا کی ساخت اور افعال بیان کیجیے۔",
 "The mitochondrion is a double-membrane organelle. The outer membrane is smooth, while the inner membrane is folded inward into finger-like projections called cristae, which increase the surface area for reactions. The space enclosed by the inner membrane is filled with a semi-fluid matrix containing enzymes, ribosomes and its own circular DNA. Functions: the mitochondrion is the site of aerobic respiration, where the Krebs cycle (in the matrix) and the electron transport chain (on the cristae) produce large amounts of ATP. Because it supplies most of the cell's energy, it is called the powerhouse of the cell. Having its own DNA and ribosomes, it can make some of its own proteins."),
], LONGB=[
("4.4", "medium", "Explain diffusion, osmosis and active transport across the cell membrane.", "خلیاتی جھلی کے آر پار انتشار، اوسموسس اور فعال نقل و حمل کی وضاحت کیجیے۔",
 "The cell membrane is selectively permeable and controls movement of materials. Diffusion is the net movement of molecules from a region of higher concentration to a region of lower concentration, down the concentration gradient, without using energy (e.g. gases). Osmosis is the diffusion of water molecules across a selectively permeable membrane from a dilute (high water) solution to a concentrated (low water) solution. Both are passive processes. Active transport is the movement of substances against the concentration gradient, from low to high concentration, using energy in the form of ATP and carrier proteins (e.g. the sodium-potassium pump). Thus passive methods need no energy, whereas active transport does."),
])

# ───────────── Chapter 5: Variety of Life (Acellular Life) ─────────────
U[5] = dict(MCQ=[
("5.1", "easy", "The five-kingdom classification system was proposed by:", "پانچ مملکتی درجہ بندی کا نظام پیش کیا:",
 ["R. H. Whittaker", "Carolus Linnaeus", "Ernst Haeckel", "Robert Hooke"], ["آر ایچ وٹیکر نے", "کیرولس لینیئس نے", "ارنسٹ ہیکل نے", "رابرٹ ہُک نے"],
 "Whittaker (1969) proposed the five kingdoms: Monera, Protista, Fungi, Plantae, Animalia."),
("5.2", "easy", "Viruses are considered on the border of living and non-living because they:", "وائرس کو زندہ اور غیر زندہ کی سرحد پر سمجھا جاتا ہے کیونکہ وہ:",
 ["reproduce only inside a host cell", "have a cell wall", "carry out respiration", "make their own food"], ["صرف میزبان خلیے کے اندر تولید کرتے ہیں", "خلیاتی دیوار رکھتے ہیں", "تنفس کرتے ہیں", "اپنی خوراک خود بناتے ہیں"],
 "Outside a host they are inert; they can only multiply inside a living cell."),
("5.2", "medium", "The genetic material of a virus is:", "وائرس کا جینیاتی مادہ ہوتا ہے:",
 ["DNA or RNA", "DNA only", "RNA only", "protein only"], ["⟨DNA⟩ یا ⟨RNA⟩", "صرف ⟨DNA⟩", "صرف ⟨RNA⟩", "صرف پروٹین"],
 "A virus contains either DNA or RNA (never both) enclosed in a protein coat."),
("5.3", "medium", "A virus that infects bacteria is called a:", "جو وائرس بیکٹیریا کو متاثر کرے وہ کہلاتا ہے:",
 ["bacteriophage", "retrovirus", "provirus", "prion"], ["بیکٹیریوفیج", "ریٹرو وائرس", "پرو وائرس", "پرائن"],
 "Bacteriophages ('phages') specifically infect bacterial cells."),
], SHORT=[
("5.1", "easy", "Name the five kingdoms of Whittaker's classification.", "وٹیکر کی درجہ بندی کی پانچ مملکتوں کے نام لکھیے۔",
 "The five kingdoms are: Monera (prokaryotes such as bacteria), Protista (single-celled eukaryotes), Fungi, Plantae (plants) and Animalia (animals). The system is based on cell type, level of organisation and mode of nutrition."),
("5.2", "medium", "Describe the general structure of a virus.", "وائرس کی عمومی ساخت بیان کیجیے۔",
 "A virus is an acellular particle made of a nucleic acid core (either DNA or RNA) surrounded by a protein coat called the capsid, built from protein subunits (capsomeres). Some viruses also have an outer lipid envelope. They have no cytoplasm, organelles or metabolism of their own."),
("5.4", "medium", "Name any four viral diseases of humans.", "انسانوں کی کوئی چار وائرسی بیماریوں کے نام لکھیے۔",
 "Four viral diseases of humans are: influenza (flu), measles, hepatitis, poliomyelitis (polio), AIDS (caused by HIV) and the common cold. These are caused by viruses and many can be prevented by vaccination."),
], LONGA=[
("5.3", "medium", "Describe the lytic cycle of a bacteriophage.", "بیکٹیریوفیج کے لائٹک چکر کی وضاحت کیجیے۔",
 "The lytic cycle is how a bacteriophage multiplies and destroys its host bacterium. Its steps are: (1) Attachment (adsorption) — the phage attaches by its tail fibres to the bacterial cell wall; (2) Penetration — the phage injects its nucleic acid (DNA) into the bacterium while the protein coat stays outside; (3) Replication (biosynthesis) — the viral DNA takes over the host machinery and makes many copies of viral nucleic acid and proteins; (4) Assembly (maturation) — new phage particles are assembled; (5) Release (lysis) — the bacterial cell bursts, releasing many new phages that infect other cells. In contrast, in the lysogenic cycle the viral DNA integrates into the host DNA and is copied with it without immediately destroying the cell."),
], LONGB=[
("5.1", "medium", "Give the basis and advantages of the five-kingdom classification system.", "پانچ مملکتی درجہ بندی کی بنیاد اور فوائد بیان کیجیے۔",
 "Whittaker's five-kingdom system classifies organisms on the basis of three criteria: cell type (prokaryotic or eukaryotic), level of cellular organisation (unicellular or multicellular) and mode of nutrition (autotrophic or heterotrophic by absorption or ingestion). On this basis organisms are placed in Monera, Protista, Fungi, Plantae and Animalia. Its advantages are that it separates prokaryotes (Monera) from eukaryotes, places simple single-celled eukaryotes in Protista rather than forcing them into plants or animals, gives fungi their own kingdom because of their absorptive nutrition, and reflects evolutionary relationships more naturally than the older two-kingdom system."),
])

# ───────────── Chapter 6: Kingdom Prokaryotae (Monera) ─────────────
U[6] = dict(MCQ=[
("6.1", "easy", "Bacteria belong to the kingdom:", "بیکٹیریا کا تعلق مملکت سے ہے:",
 ["Prokaryotae (Monera)", "Protista", "Fungi", "Plantae"], ["پروکیریوٹی (مونیرا)", "پروٹسٹا", "فنجائی", "پلانٹی"],
 "Bacteria are prokaryotes and are placed in kingdom Monera (Prokaryotae)."),
("6.1", "easy", "A spherical bacterium is called a:", "کروی شکل کا بیکٹیریم کہلاتا ہے:",
 ["coccus", "bacillus", "spirillum", "vibrio"], ["کوکس", "بیسیلس", "اسپرلم", "وبریو"],
 "Cocci are spherical, bacilli are rod-shaped and spirilla are spiral."),
("6.3", "medium", "Bacteria usually reproduce asexually by:", "بیکٹیریا عموماً غیر جنسی طور پر تولید کرتے ہیں:",
 ["binary fission", "budding", "spore formation only", "mitosis"], ["بائنری فشن سے", "بڈنگ سے", "صرف اسپور بندی سے", "مائٹوسس سے"],
 "In binary fission one cell divides into two identical daughter cells."),
("6.2", "medium", "Bacteria that make their own food using light energy are called:", "روشنی کی توانائی سے اپنی خوراک خود بنانے والے بیکٹیریا کہلاتے ہیں:",
 ["photosynthetic (autotrophic)", "saprophytic", "parasitic", "symbiotic"], ["ضیائی تالیفی (خود غذائی)", "گلن خور", "طفیلی", "ہم زیست"],
 "Photosynthetic (photoautotrophic) bacteria use light to make food, e.g. cyanobacteria."),
], SHORT=[
("6.1", "easy", "Describe the basic shapes of bacteria.", "بیکٹیریا کی بنیادی اشکال بیان کیجیے۔",
 "Bacteria occur in three main shapes: cocci (spherical), bacilli (rod-shaped) and spirilla (spiral or helical). A comma-shaped form is called a vibrio. They may occur singly or in pairs, chains or clusters, e.g. diplococci, streptococci and staphylococci."),
("6.4", "medium", "Write two beneficial roles of bacteria.", "بیکٹیریا کے دو مفید کردار لکھیے۔",
 "Bacteria are useful in many ways: they act as decomposers that recycle nutrients in ecosystems; nitrogen-fixing bacteria enrich the soil; they are used to make curd, yoghurt, cheese and vinegar; they produce antibiotics, vitamins and insulin through biotechnology; and they help treat sewage. Some also live in the gut and aid digestion."),
("6.2", "medium", "Differentiate between autotrophic and heterotrophic bacteria.", "خود غذائی اور دیگر غذائی بیکٹیریا میں فرق کیجیے۔",
 "Autotrophic bacteria make their own food, either by photosynthesis (using light, e.g. cyanobacteria) or chemosynthesis (using chemical energy). Heterotrophic bacteria obtain food from other sources: saprophytic bacteria feed on dead organic matter, while parasitic bacteria live in or on a host and may cause disease."),
], LONGA=[
("6.1", "medium", "Describe the structure of a typical bacterial cell.", "ایک عام بیکٹیریائی خلیے کی ساخت بیان کیجیے۔",
 "A bacterial cell is prokaryotic. On the outside it has a rigid cell wall made of peptidoglycan (murein) that gives shape and protection; many bacteria also have a slimy capsule outside the wall for extra protection. Inside the wall is the cell (plasma) membrane, which controls transport and carries respiratory enzymes. The cytoplasm contains ribosomes (70S) for protein synthesis and a single circular DNA molecule lying free in a region called the nucleoid; there is no true nucleus or membrane-bound organelles. Small extra rings of DNA called plasmids may be present. Many bacteria have one or more flagella for movement and hair-like pili for attachment and the transfer of genetic material."),
], LONGB=[
("6.4", "medium", "Discuss the harmful and beneficial roles of bacteria.", "بیکٹیریا کے نقصان دہ اور مفید کرداروں پر بحث کیجیے۔",
 "Beneficial roles: bacteria act as decomposers that break down dead matter and recycle carbon and nitrogen in nature; nitrogen-fixing bacteria such as Rhizobium enrich the soil; bacteria are used to make dairy products (curd, yoghurt, cheese), vinegar and many antibiotics, vitamins and insulin through biotechnology; they are used in sewage treatment; and gut bacteria help digestion and make some vitamins. Harmful roles: some bacteria are pathogens that cause diseases such as tuberculosis, cholera, typhoid, tetanus and pneumonia in humans, and diseases in crops and animals; some spoil food and others cause decay of stored goods. Overall the beneficial effects of bacteria far outweigh the harmful ones."),
])

# ───────────── Chapter 7: Kingdom Protista ─────────────
U[7] = dict(MCQ=[
("7.1", "easy", "Members of kingdom Protista are mostly:", "مملکت پروٹسٹا کے ارکان زیادہ تر ہوتے ہیں:",
 ["eukaryotic", "prokaryotic", "acellular", "multicellular only"], ["یوکیریوٹک", "پروکیریوٹک", "غیر خلیاتی", "صرف کثیر خلوی"],
 "Protists are eukaryotes, mostly unicellular or simple multicellular."),
("7.3", "easy", "Amoeba moves and feeds with the help of:", "اَمیبا حرکت اور غذا کے لیے استعمال کرتا ہے:",
 ["pseudopodia", "cilia", "flagella", "setae"], ["کاذب پاؤں (سوڈوپوڈیا)", "سیلیا", "فلیجیلا", "سیٹی"],
 "Pseudopodia ('false feet') are used for locomotion and engulfing food."),
("7.2", "medium", "Algae are placed in Protista mainly because they are:", "طحالب (algae) کو پروٹسٹا میں رکھا جاتا ہے کیونکہ وہ:",
 ["simple photosynthetic eukaryotes", "prokaryotes", "heterotrophs", "fungi"], ["سادہ ضیائی تالیفی یوکیریوٹس ہیں", "پروکیریوٹس ہیں", "دیگر غذائی ہیں", "پھپھوندی ہیں"],
 "Algae are simple eukaryotic autotrophs without true roots, stems or leaves."),
("7.3", "medium", "The malarial parasite Plasmodium belongs to the protist group:", "ملیریا کا طفیلی پلازموڈیم پروٹسٹ گروہ سے تعلق رکھتا ہے:",
 ["protozoa", "algae", "slime moulds", "fungi"], ["پروٹوزوا", "طحالب", "سلائم مولڈ", "پھپھوندی"],
 "Plasmodium is a protozoan (sporozoan) that causes malaria."),
], SHORT=[
("7.1", "easy", "Write two general characteristics of kingdom Protista.", "مملکت پروٹسٹا کی دو عمومی خصوصیات لکھیے۔",
 "Protists are eukaryotic organisms, mostly unicellular though some are simple multicellular or colonial. They live in moist or aquatic habitats, may be autotrophic (algae) or heterotrophic (protozoa), and move by pseudopodia, cilia or flagella. They reproduce both asexually and sexually."),
("7.2", "medium", "What are algae? Give their importance.", "طحالب کیا ہیں؟ ان کی اہمیت بیان کیجیے۔",
 "Algae are simple photosynthetic protists that lack true roots, stems and leaves. They are important because they are the main producers in aquatic ecosystems, release large amounts of oxygen, form the base of aquatic food chains, and some are used as food, fertiliser and a source of agar and iodine."),
("7.3", "medium", "Give two differences between algae and protozoa.", "طحالب اور پروٹوزوا میں دو فرق لکھیے۔",
 "Algae are autotrophic (they make their own food by photosynthesis and contain chlorophyll), while protozoa are heterotrophic and ingest or absorb food. Algae are generally plant-like and non-motile or slow-moving, whereas protozoa are animal-like and move actively using pseudopodia, cilia or flagella."),
], LONGA=[
("7.3", "medium", "Describe the structure and feeding of Amoeba.", "اَمیبا کی ساخت اور طریقۂ تغذیہ بیان کیجیے۔",
 "Amoeba is a unicellular protozoan found in fresh water. Its body has no fixed shape; it is bounded by a thin plasma membrane and contains cytoplasm differentiated into an outer clear ectoplasm and an inner granular endoplasm with a nucleus and a contractile vacuole. It forms temporary projections called pseudopodia for movement and feeding. Amoeba feeds by phagocytosis: pseudopodia surround a food particle and enclose it in a food vacuole, where enzymes digest it; soluble products are absorbed and the undigested matter is thrown out. The contractile vacuole removes excess water (osmoregulation), and gaseous exchange occurs by diffusion through the membrane."),
], LONGB=[
("7.4", "medium", "Discuss the importance of protists to humans and the environment.", "انسانوں اور ماحول کے لیے پروٹسٹوں کی اہمیت پر بحث کیجیے۔",
 "Protists are important in both beneficial and harmful ways. Beneficial roles: photosynthetic protists (algae and phytoplankton) are major producers of oxygen and form the base of aquatic food chains; algae provide food (e.g. seaweeds), agar and fertiliser; diatoms give diatomite used in filters and polishes; and some protists help recycle nutrients. Harmful roles: many protozoa are parasites causing serious human diseases such as malaria (Plasmodium), amoebic dysentery (Entamoeba) and sleeping sickness (Trypanosoma); harmful algal blooms ('red tides') release toxins that kill fish and can poison people. Thus protists greatly affect human health, food and the environment."),
])

# ───────────── Chapter 8: Kingdom Fungi ─────────────
U[8] = dict(MCQ=[
("8.1", "easy", "The cell wall of most fungi is made of:", "زیادہ تر پھپھوندیوں کی خلیاتی دیوار بنی ہوتی ہے:",
 ["chitin", "cellulose", "peptidoglycan", "lignin"], ["کائیٹن سے", "سیلولوز سے", "پیپٹائیڈوگلائی کین سے", "لگنن سے"],
 "Fungal cell walls are mainly chitin, unlike the cellulose walls of plants."),
("8.2", "easy", "Fungi obtain their food by:", "پھپھوندیاں اپنی خوراک حاصل کرتی ہیں:",
 ["absorption", "ingestion", "photosynthesis", "chemosynthesis"], ["جذب کے ذریعے", "نگلنے کے ذریعے", "ضیائی تالیف سے", "کیمیائی تالیف سے"],
 "Fungi are heterotrophs that digest food externally and absorb the products."),
("8.1", "medium", "The thread-like filaments making up the body of a fungus are called:", "پھپھوندی کے جسم کو بنانے والے دھاگہ نما تنتے کہلاتے ہیں:",
 ["hyphae", "rhizoids", "spores", "cilia"], ["ہائیفی", "رائزوئڈز", "اسپورز", "سیلیا"],
 "Hyphae form a network called a mycelium; the hypha is the structural unit."),
("8.2", "medium", "A fungus that feeds on dead organic matter is called:", "مردہ عضوی مادے پر غذا حاصل کرنے والی پھپھوندی کہلاتی ہے:",
 ["saprophytic", "parasitic", "autotrophic", "symbiotic"], ["گلن خور (ساپروفائٹک)", "طفیلی", "خود غذائی", "ہم زیست"],
 "Saprophytic fungi are decomposers of dead matter."),
], SHORT=[
("8.1", "easy", "Write any three general characteristics of fungi.", "پھپھوندیوں کی کوئی تین عمومی خصوصیات لکھیے۔",
 "Fungi are eukaryotic, mostly multicellular organisms (yeasts are unicellular). Their bodies are made of thread-like hyphae forming a mycelium, their cell walls contain chitin, they are heterotrophic (absorptive) and store food as glycogen, and they reproduce by spores."),
("8.3", "medium", "How do fungi reproduce?", "پھپھوندیاں کیسے تولید کرتی ہیں؟",
 "Fungi reproduce both asexually and sexually, mainly by spores. Asexual reproduction occurs by budding (in yeast), fragmentation of hyphae, or the production of asexual spores such as conidia and sporangiospores. Sexual reproduction involves the fusion of two compatible nuclei to form sexual spores (e.g. zygospores, ascospores, basidiospores)."),
("8.4", "medium", "Write two beneficial and one harmful role of fungi.", "پھپھوندیوں کے دو مفید اور ایک نقصان دہ کردار لکھیے۔",
 "Beneficial: yeast is used in baking and brewing; fungi such as Penicillium give the antibiotic penicillin; and fungi act as decomposers that recycle nutrients and are used to make cheese and organic acids. Harmful: many fungi cause diseases in plants (rusts, smuts), spoil food, and cause human infections such as ringworm and athlete's foot."),
], LONGA=[
("8.4", "medium", "Describe the economic and ecological importance of fungi.", "پھپھوندیوں کی معاشی اور ماحولیاتی اہمیت بیان کیجیے۔",
 "Fungi are very important. Ecologically they are major decomposers that break down dead organic matter and recycle carbon, nitrogen and minerals, keeping ecosystems functioning; they also form helpful partnerships such as mycorrhizae with plant roots and lichens with algae. Economically, yeast (Saccharomyces) is used in baking bread and in brewing and the production of alcohol; fungi such as Penicillium produce the antibiotic penicillin and are used in making cheese; Aspergillus yields citric acid; and mushrooms are eaten as food. On the harmful side, parasitic fungi cause plant diseases (rusts, smuts, blights) that reduce crop yields, spoil stored food, and cause human skin and lung infections. Overall fungi are essential to nutrient cycling and to industry."),
], LONGB=[
("8.2", "medium", "Explain the different modes of nutrition found in fungi.", "پھپھوندیوں میں پائے جانے والے مختلف طریقۂ تغذیہ کی وضاحت کیجیے۔",
 "All fungi are heterotrophic and feed by absorption: they release digestive enzymes onto their food, which break it down outside the body (extracellular digestion), and then absorb the soluble products through their hyphae. There are three main modes. Saprophytic fungi feed on dead organic matter and act as decomposers, e.g. Mucor and mushrooms. Parasitic fungi obtain food from a living host and may harm it, causing diseases in plants, animals and humans, e.g. rusts and the ringworm fungus. Symbiotic (mutualistic) fungi live in a partnership that benefits both partners, e.g. mycorrhizae (fungus with plant roots) and lichens (fungus with an alga). This absorptive heterotrophic nutrition is why fungi are placed in a separate kingdom."),
])

# ───────────── Chapter 9: Kingdom Plantae ─────────────
U[9] = dict(MCQ=[
("9.1", "easy", "Mosses and liverworts belong to the division:", "ماسز اور لیورورٹس کا تعلق ڈویژن سے ہے:",
 ["Bryophyta", "Tracheophyta", "Pteropsida", "Angiosperms"], ["برایوفائٹا", "ٹریکیوفائٹا", "ٹیروپسڈا", "اینجیوسپرمز"],
 "Bryophytes (mosses, liverworts) are simple non-vascular land plants."),
("9.2", "easy", "The vascular tissue that carries water in plants is the:", "پودوں میں پانی لے جانے والا نسیج ہے:",
 ["xylem", "phloem", "cambium", "cortex"], ["زائلم", "فلوئم", "کیمبیم", "کورٹیکس"],
 "Xylem conducts water and minerals; phloem carries food."),
("9.2", "medium", "Plants that produce seeds enclosed in a fruit are called:", "جو پودے پھل میں بند بیج پیدا کرتے ہیں کہلاتے ہیں:",
 ["angiosperms", "gymnosperms", "pteridophytes", "bryophytes"], ["اینجیوسپرمز", "جمنوسپرمز", "ٹیریڈوفائٹس", "برایوفائٹس"],
 "Angiosperms (flowering plants) have seeds enclosed in fruits; gymnosperms have naked seeds."),
("9.3", "medium", "In the life cycle of plants, the alternation is between a gametophyte and a:", "پودوں کے دورِ حیات میں باری باری آتی ہے گیمیٹوفائٹ اور:",
 ["sporophyte", "zygote", "gamete", "spore"], ["اسپوروفائٹ", "زائی گوٹ", "گیمیٹ", "اسپور"],
 "Plants show alternation of generations between a haploid gametophyte and a diploid sporophyte."),
], SHORT=[
("9.1", "easy", "Write two characteristics of bryophytes.", "برایوفائٹس کی دو خصوصیات لکھیے۔",
 "Bryophytes (mosses and liverworts) are small, non-vascular land plants that lack true roots, stems and leaves and have rhizoids instead of roots. They need water for sexual reproduction (sperms swim to the egg), and the gametophyte is the dominant, green, independent generation while the sporophyte depends on it."),
("9.2", "medium", "Differentiate between xylem and phloem.", "زائلم اور فلوئم میں فرق کیجیے۔",
 "Xylem is the vascular tissue that conducts water and dissolved minerals upward from the roots to the leaves and also gives mechanical support; its main cells are tracheids and vessels. Phloem conducts food (mainly sucrose) made in the leaves to the rest of the plant in both directions; its main cells are sieve tubes and companion cells."),
("9.3", "medium", "What is meant by alternation of generations?", "نسلوں کے بدل بدل کر آنے سے کیا مراد ہے؟",
 "Alternation of generations is the life cycle in plants in which a haploid gametophyte generation (which produces gametes by mitosis) alternates with a diploid sporophyte generation (which produces spores by meiosis). The gametes fuse to form the sporophyte, and the spores grow into the gametophyte, so the two phases alternate."),
], LONGA=[
("9.2", "medium", "Describe the main features and importance of angiosperms.", "اینجیوسپرمز کی اہم خصوصیات اور اہمیت بیان کیجیے۔",
 "Angiosperms are the flowering plants, the largest and most successful group of plants. Their main features are: they bear flowers as reproductive organs; their seeds are enclosed within a fruit that develops from the ovary; they have well-developed vascular tissue (xylem and phloem); and they show double fertilisation, which forms the embryo and the nutritive endosperm. They are divided into monocots (one cotyledon) and dicots (two cotyledons). Their importance is enormous: they provide almost all our food crops (wheat, rice, maize, pulses, fruits and vegetables), timber, fibres such as cotton, medicines, oils and ornamentals, and they release oxygen and form the base of most land food chains."),
], LONGB=[
("9.3", "medium", "Explain the adaptations that allowed plants to live successfully on land.", "ان موافقتوں کی وضاحت کیجیے جن کی بدولت پودے خشکی پر کامیابی سے رہنے لگے۔",
 "Moving from water to land required plants to solve problems of water loss, support and reproduction. Key adaptations are: a waxy cuticle on the aerial surfaces to reduce water loss; stomata for gaseous exchange that can open and close to control water loss; vascular tissue (xylem and phloem) to transport water and food and to give support; true roots to anchor the plant and absorb water and minerals; lignified tissues for mechanical strength so plants can grow tall; and reproductive adaptations such as spores and, in seed plants, pollen and seeds that protect the embryo and do not depend on free water. These features let higher plants dominate the land, while bryophytes remain small and tied to moist places."),
])

# ───────────── Chapter 10: Kingdom Animalia ─────────────
U[10] = dict(MCQ=[
("10.2", "easy", "Animals without a backbone are called:", "جن جانوروں میں ریڑھ کی ہڈی نہ ہو وہ کہلاتے ہیں:",
 ["invertebrates", "vertebrates", "chordates", "mammals"], ["غیر فقاری", "فقاری", "کورڈیٹس", "ممالیہ"],
 "Invertebrates lack a vertebral column; vertebrates have one."),
("10.2", "easy", "The animals of phylum Porifera are commonly known as:", "فائلم پوریفیرا کے جانور عام طور پر کہلاتے ہیں:",
 ["sponges", "jellyfish", "worms", "insects"], ["اسفنج", "جیلی فش", "کیڑے", "حشرات"],
 "Poriferans are the sponges, the simplest multicellular animals."),
("10.1", "medium", "An animal whose body can be divided into two equal halves by only one plane shows:", "جس جانور کا جسم صرف ایک تل سے دو برابر حصوں میں تقسیم ہو وہ ظاہر کرتا ہے:",
 ["bilateral symmetry", "radial symmetry", "no symmetry", "spherical symmetry"], ["دو طرفہ توازن", "شعاعی توازن", "بے توازنی", "کروی توازن"],
 "Bilateral symmetry gives mirror-image left and right halves."),
("10.3", "medium", "The phylum to which humans belong is:", "انسان جس فائلم سے تعلق رکھتا ہے:",
 ["Chordata", "Arthropoda", "Mollusca", "Annelida"], ["کورڈیٹا", "آرتھروپوڈا", "مولسکا", "اینیلیڈا"],
 "Humans are chordates (sub-phylum Vertebrata)."),
], SHORT=[
("10.1", "easy", "Define bilateral and radial symmetry with an example of each.", "دو طرفہ اور شعاعی توازن کی تعریف ہر ایک کی مثال سے کیجیے۔",
 "In radial symmetry the body can be divided into similar halves by any plane passing through the central axis, e.g. Hydra and jellyfish. In bilateral symmetry the body can be divided into two mirror-image (left and right) halves by only one plane, e.g. earthworm, insects and humans."),
("10.2", "medium", "Write two characteristics of phylum Arthropoda.", "فائلم آرتھروپوڈا کی دو خصوصیات لکھیے۔",
 "Arthropods have a hard exoskeleton of chitin, a segmented body usually divided into head, thorax and abdomen, and jointed appendages (legs). They have an open circulatory system and are the largest animal phylum, including insects, spiders, crabs and centipedes."),
("10.3", "medium", "List the main characteristics of chordates.", "کورڈیٹس کی اہم خصوصیات لکھیے۔",
 "Chordates show four features at some stage of life: a dorsal hollow nerve cord; a supporting rod called the notochord; pharyngeal gill slits; and a post-anal tail. In vertebrates the notochord is replaced by a backbone (vertebral column). Examples include fish, amphibians, reptiles, birds and mammals."),
], LONGA=[
("10.2", "medium", "Describe the general characteristics of any three invertebrate phyla.", "کسی تین غیر فقاری فائلمز کی عمومی خصوصیات بیان کیجیے۔",
 "Three invertebrate phyla: (1) Porifera (sponges) are the simplest multicellular animals; they have a body with many pores, no true tissues or organs, a cellular grade of organisation, and filter-feed water through a central cavity. (2) Coelenterata (Cnidaria), e.g. Hydra and jellyfish, have radial symmetry, a tissue grade of organisation, a sac-like body with a single opening (mouth), stinging cells (cnidoblasts) and two body forms, polyp and medusa. (3) Arthropoda, e.g. insects and crabs, is the largest phylum; they have bilateral symmetry, a segmented body, a chitinous exoskeleton, jointed appendages, an open circulatory system and great diversity of habitat. Each phylum shows an increasing level of complexity in body plan."),
], LONGB=[
("10.3", "medium", "Describe the classification of phylum Chordata into its main classes of vertebrates.", "فائلم کورڈیٹا کی فقاری جانوروں کی بڑی کلاسز میں درجہ بندی بیان کیجیے۔",
 "Phylum Chordata's sub-phylum Vertebrata is divided into five main classes. (1) Pisces (fish): aquatic, gills for breathing, fins for swimming, cold-blooded, scales, external fertilisation. (2) Amphibia (frogs, toads): live in water and on land, breathe by gills (larva) and lungs/skin (adult), cold-blooded, lay eggs in water. (3) Reptilia (lizards, snakes): land animals with dry scaly skin, breathe by lungs, cold-blooded, lay shelled eggs on land. (4) Aves (birds): bodies covered with feathers, forelimbs modified into wings, warm-blooded, breathe by lungs, lay hard-shelled eggs. (5) Mammalia (humans, cattle): have hair and mammary glands that feed the young on milk, warm-blooded, breathe by lungs and most give birth to live young. From fish to mammals there is increasing adaptation to life on land."),
])

# ───────────── Chapter 11: Bioenergetics ─────────────
U[11] = dict(MCQ=[
("11.1", "easy", "The energy currency of the cell is:", "خلیے کی توانائی کی کرنسی ہے:",
 ["ATP", "DNA", "glucose", "NADP"], ["⟨ATP⟩", "⟨DNA⟩", "گلوکوز", "⟨NADP⟩"],
 "ATP (adenosine triphosphate) stores and releases energy for cell activities."),
("11.2", "easy", "The green pigment that absorbs light for photosynthesis is:", "ضیائی تالیف کے لیے روشنی جذب کرنے والا سبز رنگ دار مادہ ہے:",
 ["chlorophyll", "haemoglobin", "melanin", "carotene"], ["کلوروفل", "ہیموگلوبن", "میلانن", "کیروٹین"],
 "Chlorophyll in chloroplasts traps light energy."),
("11.2", "medium", "Photosynthesis mainly takes place in the:", "ضیائی تالیف بنیادی طور پر ہوتی ہے:",
 ["chloroplast", "mitochondrion", "ribosome", "nucleus"], ["کلوروپلاسٹ میں", "مائٹوکونڈریا میں", "رائبوسوم میں", "مرکزہ میں"],
 "Chloroplasts contain chlorophyll and the enzymes for photosynthesis."),
("11.3", "medium", "The complete breakdown of glucose in the presence of oxygen is called:", "آکسیجن کی موجودگی میں گلوکوز کا مکمل انحطاط کہلاتا ہے:",
 ["aerobic respiration", "anaerobic respiration", "fermentation", "photosynthesis"], ["ہوائی تنفس", "بے ہوا تنفس", "تخمیر", "ضیائی تالیف"],
 "Aerobic respiration fully oxidises glucose to CO₂ and water, releasing much ATP."),
], SHORT=[
("11.1", "easy", "What is ATP? Why is it called the energy currency of the cell?", "⟨ATP⟩ کیا ہے؟ اسے خلیے کی توانائی کی کرنسی کیوں کہتے ہیں؟",
 "ATP (adenosine triphosphate) is a nucleotide made of adenine, ribose and three phosphate groups. Energy is stored in the bonds between its phosphate groups; when the terminal bond breaks, ATP becomes ADP and releases energy for cell work. Because it stores and supplies energy for almost all cellular activities, it is called the energy currency of the cell."),
("11.2", "medium", "Write the overall equation of photosynthesis.", "ضیائی تالیف کی مجموعی مساوات لکھیے۔",
 "The overall equation of photosynthesis is: 6CO₂ + 12H₂O → (in the presence of light and chlorophyll) → C₆H₁₂O₆ + 6O₂ + 6H₂O. Carbon dioxide and water are converted, using light energy trapped by chlorophyll, into glucose and oxygen."),
("11.3", "medium", "Differentiate between aerobic and anaerobic respiration.", "ہوائی اور بے ہوا تنفس میں فرق کیجیے۔",
 "Aerobic respiration occurs in the presence of oxygen, completely breaks glucose down into carbon dioxide and water, and releases a large amount of energy (about 38 ATP per glucose). Anaerobic respiration occurs without oxygen, breaks glucose down incompletely into lactic acid (in muscles) or alcohol and CO₂ (in yeast), and releases only a small amount of energy (2 ATP)."),
], LONGA=[
("11.2", "medium", "Describe the light-dependent and light-independent reactions of photosynthesis.", "ضیائی تالیف کے روشنی پر منحصر اور روشنی سے آزاد تعاملات بیان کیجیے۔",
 "Photosynthesis occurs in two stages. (1) The light-dependent reactions take place on the thylakoid membranes of the chloroplast. Here chlorophyll absorbs light, which splits water (photolysis) into hydrogen ions, electrons and oxygen (released as a by-product). The light energy is used to make ATP and to reduce NADP to NADPH. (2) The light-independent reactions (Calvin cycle) take place in the stroma and do not need light directly. They use the ATP and NADPH from the first stage to fix carbon dioxide and convert it, step by step, into glucose. Thus the first stage traps energy and the second stage uses that energy to build sugar."),
], LONGB=[
("11.3", "medium", "Describe the main steps of aerobic respiration and state where each occurs.", "ہوائی تنفس کے بنیادی مراحل اور ہر مرحلے کا مقام بیان کیجیے۔",
 "Aerobic respiration breaks glucose down completely to release energy and occurs in stages. (1) Glycolysis takes place in the cytoplasm: one glucose (6C) is split into two molecules of pyruvate (3C), producing a small amount of ATP and NADH; it does not need oxygen. (2) The Krebs cycle (citric acid cycle) takes place in the mitochondrial matrix: pyruvate is fully oxidised, releasing carbon dioxide and producing NADH, FADH₂ and some ATP. (3) The electron transport chain takes place on the inner mitochondrial membrane (cristae): electrons from NADH and FADH₂ pass along carriers, oxygen acts as the final electron acceptor and combines with hydrogen to form water, and most of the ATP is made. In all, aerobic respiration yields about 38 ATP per glucose molecule."),
])

# ───────────── Chapter 12: Nutrition ─────────────
U[12] = dict(MCQ=[
("12.1", "easy", "Organisms that make their own food are called:", "جو جاندار اپنی خوراک خود بناتے ہیں کہلاتے ہیں:",
 ["autotrophs", "heterotrophs", "saprotrophs", "parasites"], ["خود غذائی", "دیگر غذائی", "گلن خور", "طفیلی"],
 "Autotrophs (e.g. green plants) synthesise their own organic food."),
("12.3", "easy", "The chemical digestion of starch begins in the:", "نشاستے کا کیمیائی ہضم شروع ہوتا ہے:",
 ["mouth", "stomach", "small intestine", "large intestine"], ["منہ میں", "معدے میں", "چھوٹی آنت میں", "بڑی آنت میں"],
 "Salivary amylase in the mouth starts breaking starch into maltose."),
("12.3", "medium", "Most absorption of digested food in humans takes place in the:", "انسانوں میں ہضم شدہ غذا کا زیادہ تر جذب ہوتا ہے:",
 ["small intestine", "stomach", "large intestine", "oesophagus"], ["چھوٹی آنت میں", "معدے میں", "بڑی آنت میں", "مری میں"],
 "The small intestine's villi greatly increase the surface area for absorption."),
("12.1", "medium", "Plants that trap and digest insects to obtain nitrogen are called:", "نائٹروجن حاصل کرنے کے لیے کیڑوں کو پکڑ کر ہضم کرنے والے پودے کہلاتے ہیں:",
 ["insectivorous plants", "parasitic plants", "saprophytic plants", "epiphytes"], ["حشرہ خور پودے", "طفیلی پودے", "گلن خور پودے", "ایپی فائٹس"],
 "Insectivorous plants (e.g. Venus flytrap, pitcher plant) digest insects for nitrogen."),
], SHORT=[
("12.1", "easy", "Differentiate between autotrophic and heterotrophic nutrition.", "خود غذائی اور دیگر غذائی تغذیہ میں فرق کیجیے۔",
 "In autotrophic nutrition the organism makes its own organic food from simple inorganic substances, usually by photosynthesis, e.g. green plants. In heterotrophic nutrition the organism cannot make its own food and obtains ready-made organic food from other organisms, e.g. animals, fungi and most bacteria."),
("12.3", "medium", "Name the parts of the human alimentary canal in order.", "انسانی غذائی نالی کے حصے ترتیب سے لکھیے۔",
 "The human alimentary canal, in order, is: mouth (buccal cavity) → pharynx → oesophagus → stomach → small intestine (duodenum, jejunum, ileum) → large intestine (colon) → rectum → anus. Associated glands are the salivary glands, liver (and gall bladder) and pancreas."),
("12.3", "medium", "What is the role of bile in digestion?", "ہاضمے میں صفرا (bile) کا کیا کردار ہے؟",
 "Bile is made by the liver and stored in the gall bladder, then released into the small intestine. It is alkaline, so it neutralises the acidic food coming from the stomach, and it emulsifies fats, breaking large fat droplets into tiny ones to increase the surface area for the enzyme lipase to act on."),
], LONGA=[
("12.3", "medium", "Describe the process of digestion of food in the human stomach and small intestine.", "انسانی معدے اور چھوٹی آنت میں غذا کے ہضم کا عمل بیان کیجیے۔",
 "In the stomach, food is mixed with gastric juice containing hydrochloric acid and the enzyme pepsin. The acid kills germs and provides the acidic conditions pepsin needs to begin digesting proteins into smaller peptides; the muscular wall churns the food into a paste called chyme. The chyme then passes into the small intestine, where it meets bile from the liver and pancreatic juice from the pancreas. Bile neutralises the acid and emulsifies fats; pancreatic and intestinal enzymes complete digestion — amylase breaks starch into maltose, proteases break proteins into amino acids, and lipase breaks fats into fatty acids and glycerol. The digested food is finally absorbed through the villi of the small intestine into the blood."),
], LONGB=[
("12.4", "medium", "Write a note on balanced diet and any two deficiency disorders.", "متوازن غذا اور کوئی دو کمی سے پیدا ہونے والی بیماریوں پر نوٹ لکھیے۔",
 "A balanced diet is one that contains all the nutrients — carbohydrates, proteins, fats, vitamins, minerals, water and roughage — in the correct amounts needed for health, growth and energy. If any nutrient is lacking, a deficiency disorder results. For example: lack of vitamin C causes scurvy, with bleeding gums and slow healing; lack of vitamin D or calcium causes rickets in children, with weak and bent bones; lack of iron causes anaemia, with weakness and pale skin; and lack of protein in children causes kwashiorkor and marasmus. A balanced diet, along with clean water, prevents these disorders and keeps the body healthy."),
])

# ───────────── Chapter 13: Gaseous Exchange ─────────────
U[13] = dict(MCQ=[
("13.1", "easy", "In plants, gaseous exchange through the leaf mainly occurs via the:", "پودوں میں پتے کے ذریعے گیسوں کا تبادلہ بنیادی طور پر ہوتا ہے:",
 ["stomata", "cuticle", "xylem", "phloem"], ["اسٹومیٹا کے ذریعے", "کیوٹیکل کے ذریعے", "زائلم کے ذریعے", "فلوئم کے ذریعے"],
 "Stomata are tiny pores in the leaf through which gases diffuse."),
("13.2", "easy", "The main organs of gaseous exchange in humans are the:", "انسانوں میں گیسوں کے تبادلے کے اہم اعضا ہیں:",
 ["lungs", "kidneys", "gills", "spiracles"], ["پھیپھڑے", "گردے", "گلپھڑے", "اسپائریکلز"],
 "Lungs provide a large moist surface for exchange of O₂ and CO₂."),
("13.2", "medium", "The actual exchange of gases in the human lungs takes place in the:", "انسانی پھیپھڑوں میں گیسوں کا اصل تبادلہ ہوتا ہے:",
 ["alveoli", "trachea", "bronchi", "larynx"], ["الویولائی میں", "ٹریکیا میں", "برونکائی میں", "لیرنکس میں"],
 "Alveoli are thin-walled air sacs surrounded by capillaries where gases diffuse."),
("13.3", "medium", "A disease in which the airways narrow and make breathing difficult is:", "جس بیماری میں ہوا کی نالیاں تنگ ہو کر سانس لینا مشکل بنا دیں وہ ہے:",
 ["asthma", "anaemia", "goitre", "scurvy"], ["دمہ", "خون کی کمی", "گلھڑ", "اسکروی"],
 "In asthma the bronchioles narrow, causing wheezing and breathlessness."),
], SHORT=[
("13.1", "easy", "What are stomata? Write their function.", "اسٹومیٹا کیا ہیں؟ ان کا کام لکھیے۔",
 "Stomata are tiny pores found mainly on the lower surface of leaves, each bounded by two guard cells. Their function is to allow the exchange of gases — carbon dioxide in and oxygen out during photosynthesis, and oxygen in and carbon dioxide out during respiration — and to allow water vapour to escape in transpiration. The guard cells open and close the stomata to control these exchanges."),
("13.2", "medium", "Describe gaseous exchange in the alveoli.", "الویولائی میں گیسوں کا تبادلہ بیان کیجیے۔",
 "The alveoli are tiny air sacs in the lungs with very thin, moist walls, surrounded by a dense network of blood capillaries. Oxygen in the inhaled air dissolves and diffuses from the alveoli (high O₂) into the blood (low O₂), where it binds to haemoglobin. At the same time carbon dioxide diffuses from the blood (high CO₂) into the alveoli (low CO₂) to be breathed out. The large surface area and thin walls make this diffusion fast and efficient."),
("13.3", "medium", "Write two effects of smoking on the respiratory system.", "تنفسی نظام پر سگریٹ نوشی کے دو اثرات لکھیے۔",
 "Smoking damages the respiratory system: the tar and chemicals destroy the cilia lining the airways so mucus and germs collect, causing a smoker's cough and chronic bronchitis. Over time it damages the alveoli, causing emphysema and breathlessness, and the carcinogens in smoke greatly increase the risk of lung cancer."),
], LONGA=[
("13.2", "medium", "Describe the human respiratory system and the mechanism of breathing.", "انسانی تنفسی نظام اور سانس لینے کے طریقۂ کار کو بیان کیجیے۔",
 "The human respiratory system consists of the nasal cavity, pharynx, larynx (voice box), trachea (windpipe), two bronchi, bronchioles and the alveoli (air sacs) in the two lungs, together with the diaphragm and rib muscles. Air enters through the nose, where it is filtered, warmed and moistened, and passes down the trachea and bronchi to the alveoli, where gas exchange occurs. Breathing has two phases. In inspiration, the diaphragm contracts and flattens and the external intercostal muscles lift the ribs up and out; this increases the volume of the chest, lowers the pressure inside, and air rushes into the lungs. In expiration, these muscles relax, the diaphragm domes up and the ribs move down and in; the chest volume decreases, pressure rises, and air is pushed out. In this way fresh air is continually brought to the alveoli."),
], LONGB=[
("13.3", "medium", "Write a note on common respiratory disorders.", "عام تنفسی بیماریوں پر نوٹ لکھیے۔",
 "Several disorders affect the respiratory system. Asthma is an allergic condition in which the bronchioles narrow and produce extra mucus, causing wheezing, coughing and difficulty in breathing; it is treated with inhalers that widen the airways. Bronchitis is inflammation of the bronchi, often from infection or smoking, giving a persistent cough with mucus. Emphysema is the breakdown of the walls of the alveoli, usually caused by long-term smoking, which reduces the surface area for gas exchange and causes severe breathlessness. Pneumonia is an infection that fills the alveoli with fluid. Lung cancer, strongly linked to smoking, is the uncontrolled growth of cells in the lung. Tuberculosis (TB) is a bacterial infection of the lungs. Avoiding smoking and air pollution and treating infections early help prevent these disorders."),
])

# ───────────── Chapter 14: Transport ─────────────
U[14] = dict(MCQ=[
("14.3", "easy", "The muscular organ that pumps blood in humans is the:", "انسانوں میں خون پمپ کرنے والا عضلاتی عضو ہے:",
 ["heart", "liver", "kidney", "lung"], ["دل", "جگر", "گردہ", "پھیپھڑا"],
 "The heart pumps blood around the body."),
("14.4", "easy", "The red oxygen-carrying pigment of blood is:", "خون کا سرخ آکسیجن بردار رنگ دار مادہ ہے:",
 ["haemoglobin", "chlorophyll", "melanin", "fibrin"], ["ہیموگلوبن", "کلوروفل", "میلانن", "فائبرن"],
 "Haemoglobin in red blood cells carries oxygen."),
("14.3", "medium", "The blood vessels that carry blood away from the heart are called:", "دل سے خون لے جانے والی نالیاں کہلاتی ہیں:",
 ["arteries", "veins", "capillaries", "venules"], ["شریانیں (آرٹریز)", "وریدیں (وینز)", "کیپلریاں", "وینیولز"],
 "Arteries carry blood away from the heart; veins return it."),
("14.2", "medium", "The loss of water vapour from the aerial parts of a plant is called:", "پودے کے ہوائی حصوں سے آبی بخارات کا اخراج کہلاتا ہے:",
 ["transpiration", "translocation", "transportation", "guttation"], ["ٹرانسپیریشن (نتھ)", "ٹرانسلوکیشن", "ٹرانسپورٹیشن", "گٹیشن"],
 "Transpiration is the evaporation of water from leaves, mainly through stomata."),
], SHORT=[
("14.3", "easy", "Differentiate between arteries and veins.", "شریانوں اور وریدوں میں فرق کیجیے۔",
 "Arteries carry blood away from the heart, usually oxygenated (except the pulmonary artery), have thick muscular elastic walls to withstand high pressure, and have no valves. Veins carry blood towards the heart, usually deoxygenated (except the pulmonary vein), have thinner walls and a wider lumen, and contain valves to prevent the backflow of blood."),
("14.4", "medium", "Name the components of blood and give one function of each.", "خون کے اجزا کے نام اور ہر ایک کا ایک کام لکھیے۔",
 "Blood has four components: plasma, the fluid that transports nutrients, wastes, hormones and heat; red blood cells (erythrocytes), which contain haemoglobin and carry oxygen; white blood cells (leucocytes), which defend the body against disease; and platelets (thrombocytes), which help in the clotting of blood."),
("14.2", "medium", "What is transpiration? Write its importance.", "ٹرانسپیریشن کیا ہے؟ اس کی اہمیت لکھیے۔",
 "Transpiration is the loss of water vapour from the aerial parts of a plant, mainly through the stomata of the leaves. It is important because it creates a transpiration pull that draws water and minerals up from the roots to the leaves (ascent of sap), cools the plant, and keeps cells turgid. However, excessive transpiration can cause wilting."),
], LONGA=[
("14.3", "medium", "Describe the structure of the human heart and the path of blood through it.", "انسانی دل کی ساخت اور اس میں سے خون کے گزرنے کا راستہ بیان کیجیے۔",
 "The human heart is a muscular organ with four chambers: two upper atria (right and left) and two lower ventricles (right and left). The right and left sides are completely separated by a septum, so oxygenated and deoxygenated blood do not mix. Valves between the atria and ventricles (and at the start of the main arteries) keep blood flowing one way. Path of blood: deoxygenated blood from the body enters the right atrium through the venae cavae, passes to the right ventricle, which pumps it through the pulmonary artery to the lungs to pick up oxygen. Oxygenated blood returns through the pulmonary veins to the left atrium, passes to the left ventricle, which has the thickest wall and pumps the blood through the aorta to the whole body. This double circulation keeps the two bloodstreams separate and makes circulation efficient."),
], LONGB=[
("14.1", "medium", "Describe how water and food are transported in a plant.", "پودے میں پانی اور خوراک کی نقل و حمل کس طرح ہوتی ہے بیان کیجیے۔",
 "Plants transport materials through two vascular tissues. Water and dissolved minerals are absorbed by the root hairs and move upward through the xylem from the roots to the leaves. This upward movement (ascent of sap) is driven mainly by transpiration pull: as water evaporates from the leaves through the stomata, it pulls a continuous column of water up the xylem, helped by the cohesion of water molecules and by root pressure. Food (mainly sucrose) made in the leaves by photosynthesis is transported through the phloem to all other parts of the plant — growing points, roots and storage organs — in a process called translocation, which can occur in any direction and uses energy. Thus xylem carries water upward and phloem distributes food throughout the plant."),
])
