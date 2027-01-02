# -*- coding: utf-8 -*-
"""Class 12 Chemistry (Punjab) - the book's END-OF-CHAPTER EXERCISE, chapters 25-29. See chemistry12_exercise_helpers.py.
Exercise pages (printed): ch25 p. 140-141, ch26 p. 154-156, ch27 p. 172-174, ch28 p. 180-182, ch29 p. 196-198.

Left out (no correct option / two correct options / impossible as printed):
- MCQ 27.5 "Which one of the following nitrogenous bases is not common to RNA and DNA?" (cytosine / adenine / thiamine /
  uracil): "thiamine" is a misprint for thymine, and with that fix thymine (DNA only) and uracil (RNA only) are both right.
  The ALP removes it anyway.
- MCQ 29.5 "What is index of hydrogen deficiency of C8H8?" (1 / 2 / 3 / 4): the IHD of C₈H₈ is (2×8 + 2 − 8)/2 = 5, which
  is not an option. The ALP removes it anyway.
- MCQ 29.6 "Which of the following statements about the mass spectrum of CH3Cl is correct?" (one M⁺ peak at 45 / one M⁺ peak
  at 52 / last two peaks in the ratio 1:1 at 50 and 52 / last two peaks of equal size at 50 and 52): the M⁺ and [M+2]⁺ peaks
  at m/e 50 and 52 are in the ratio 3:1 (³⁵Cl : ³⁷Cl), so no option is right. The ALP removes it anyway.
- CRQ 28(b)(b)(ii) "Calculate the % of N in the mixture. Show your working.": N is not defined anywhere, and the stem says
  "three organic compounds" while the chromatogram shows four esters (A-D, peak areas 14, 25, 52, 38). Parts (a) and (b)(i)
  are kept as CRQ 28(b).
- No figure-only item had to be left out.

Book numbering: ch28's three CRQs are printed a), "3.", c); the middle one is taken as CRQ 28(b). ch29 prints only six MCQs
(I-VI), so the ALP's MCQ 7 and 8 for chapter 29 point at nothing.

Wording fixes: MCQ 25.2 "amide functional group (-C≡N)" -> "nitrile functional group (-C≡N)"; MCQ 25.7 option "aldehdye"
-> "aldehyde"; MCQ 25.10 option "antiviral drung" -> "antiviral drug"; MCQ 26.2 "Hcl" -> "HCl"; Short 26(c) "I)" -> "i)";
Short 26(d) "1,4-hexandioic acid acid" -> "hexanedioic acid"; Short 27(b)(iii) "Competetive" -> "Competitive"; Descriptive
27.7 "roll" -> "role"; MCQ 28.2 option "water trap in paper" -> "water trapped in paper"; MCQ 28.8 fourth option misprinted
with the label "c" (taken as d); Short 28(b) "basline" -> "baseline"; Short 29(d) "but-1,4-diene" -> "but-1,3-diene" (the
formula line below it prints but-1,3-diene, C₄H₆) and "Fine out" -> "Find out".
Figures put into words: MCQ 25.8 (reaction sequence); MCQ 26.5 and Short 26(a) (polymer sections); Short 26(c) (monomer
structures); CRQ 28(a) and 28(c) (TLC chromatograms, distances in cm); CRQ 28(b) (GC chromatogram); MCQ 29.1 and Short 29(b)
(IR spectrum: very broad band about 3300-2500 cm⁻¹ labelled X, strong sharp band near 1720 cm⁻¹ labelled Y); Short 29(c)
(cyclopentanone and cyclopent-3-en-1-ol); CRQ 29(b) (the two diene structures).

Duplicates of the site bank are listed with X(...). Two are judgement calls on option wording: MCQ 26.1 (book option d
"Amino-carboxylic acid", bank "amino acid only") and MCQ 28.3 (book option c "It strongly sticks to the water inside
paper", bank "strongly sticks to the paper (stationary phase)"); the question and the right answer are the same.
Not duplicates: the bank's aldehyde -> alcohol MCQ (other options than MCQ 25.4), the bank's "Glucose is a building block"
MCQ (insulin, the book has inulin), the bank's C₂H₄ UV-transition MCQ (σ → π*, the book has σ → σ*).

Topic vs ALP list (sec is the honest topic; rem follows from the sec or the ALP list):
- About a removed topic but not named by the ALP: MCQ 25.8 (paracetamol, 25.3); MCQ 25.10 (Halicin, 25.4); MCQ 26.7, 26.8
  (hydrolysis of polyesters/polyamides, 26.5); Short 26(g) is half nylon (26.2) but kept at 26.1 (PVC); CRQ 27(a) (pepsin,
  27.3); CRQ 27(f) (DNA base pairing, 27.5). Short 27(b) and 27(c) are mixed items kept on their live topic (27.1) although
  one part each is on enzymes (27.3) or nucleic acids (27.5).
- Named by the ALP although their topic is live: MCQ 25.7 (ester formation), Short 25(h) (nitro -> amine), Short 25(j)
  (synthesis from benzene), Descriptive 25.4, 25.5 (retrosynthesis, 25.1); Short 26(h) (repeat unit from monomers, 26.4);
  CRQ 27(d) (triacylglycerols, 27.4)."""
exec(open("scripts/drafts/chemistry12_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 25: Organic Synthesis (exercise p. 140-141)
 M(25, 1, 140, "25.1", "After disconnection the components obtained are called:",
   ["target molecule", "synthons", "synthetic equivalents", "starting material"], 1,
   "Disconnecting a bond in the target gives idealized fragments called synthons; real reagents for them are synthetic equivalents."),
 M(25, 2, 140, "25.1", "How will you convert the nitrile functional group (-C≡N) to the amine group?",
   ["oxidation", "reduction", "acid hydrolysis", "addition"], 1,
   "R–C≡N + 4[H] (LiAlH₄ or H₂/Ni) → R–CH₂NH₂; acid hydrolysis would give a carboxylic acid instead."),
 M(25, 3, 140, "25.1", "What does this arrow (⟹) mean in organic chemistry reactions?",
   ["synthesis", "Retrosynthesis", "reversible reaction", "disconnection"], 1,
   "The open double-shafted arrow is the retrosynthetic arrow, read as \"can be made from\"."),
 M(25, 4, 140, "25.1", "Which reagent you will choose to convert aldehyde group into alcohol?",
   ["KMnO₄/H⁺", "NaBH₄/H₃O⁺", "Zn/HCl", "Na/Liquid NH₃"], 1,
   "NaBH₄ reduces RCHO to RCH₂OH (primary alcohol); KMnO₄/H⁺ would oxidize it to the acid."),
 M(25, 5, 140, "25.1", "Which reagent is commonly used to oxidize primary alcohol into carboxylic acid?",
   ["H₂, Pd/C", "LiAlH₄", "K₂Cr₂O₇, H₂SO₄", "NaBH₄"], 2,
   "Excess acidified dichromate under reflux oxidizes RCH₂OH → RCHO → RCOOH; the other three are reducing agents."),
 M(25, 6, 140, "25.1", "When toluene is treated with KMnO₄/H₂SO₄, we obtain:",
   ["benzyl chloride", "benzene sulphonic acid", "benzoic acid", "acetophenone"], 2,
   "Hot acidified KMnO₄ oxidizes the side-chain –CH₃ of toluene to –COOH, giving benzoic acid."),
 M(25, 7, 140, "25.1", "Which functional group is formed when a carboxylic acid reacts with an alcohol in the presence of an acid as catalyst?",
   ["alkane", "alcohol", "aldehyde", "ester"], 3,
   "RCOOH + R′OH ⇌ RCOOR′ + H₂O (esterification, conc. H₂SO₄ catalyst)."),
 M(25, 8, 140, "25.3", "What is compound A in the given sequence?\nphenol → nitrophenol → aminophenol → (acetylation) A",
   ["Aspirin", "Paracetamol", "Acetophenone", "Halicin"], 1,
   "Acetylation of 4-aminophenol gives N-(4-hydroxyphenyl)ethanamide, i.e. paracetamol.", "medium"),
 M(25, 9, 140, "25.1", "In organic synthesis, what is the primary purpose of a 'Functional Group Interconversion' (FGI)?",
   ["To break the molecule into smaller fragments", "To increase total number of carbon atoms in molecule",
    "To make the molecule more reactive", "To change the functional group into another to enable a specific reaction"], 3,
   "FGI changes one functional group into another (e.g. –OH → –Cl) so that the next planned reaction can take place."),
 M(25, 10, 140, "25.4", "The drug 'Halicin' developed by AI work as an:",
   ["antiviral drug", "antifungal drug", "antibiotic drug", "anticancer drug"], 2,
   "Halicin was identified by a machine-learning model as an antibiotic active against resistant bacteria."),
 X("Short", 25, "a", "25.1", "Differentiate between synthesis and retrosynthesis."),
 S(25, "b", 141, "25.1", "How a carboxylic group is converted to an amide group?",
   "The acid is first changed into its acyl chloride with SOCl₂ (or PCl₅): RCOOH + SOCl₂ → RCOCl + SO₂ + HCl. The acyl chloride "
   "then reacts with ammonia: RCOCl + 2NH₃ → RCONH₂ + NH₄Cl. (Heating the ammonium salt RCOONH₄ also gives RCONH₂ + H₂O.)", "medium"),
 S(25, "c", 141, "25.1", "How synthon and synthetic equivalent are related to each other?",
   "A synthon is the idealized fragment (often an ion) obtained on paper by disconnecting a bond of the target molecule. The "
   "synthetic equivalent is the real reagent used in the laboratory to supply that synthon, e.g. the CH₃⁺ synthon ↔ CH₃I and the "
   "⁻CN synthon ↔ KCN."),
 S(25, "d", 141, "25.1", "Write down the formula of the reagent used for oxidation of organic compounds.",
   "Acidified potassium dichromate, K₂Cr₂O₇/H₂SO₄ (acidified KMnO₄, KMnO₄/H⁺, is also used)."),
 S(25, "e", 141, "25.1", "Show with equations how alcohol can be converted into amines, alkenes and halogenoalkanes.",
   "Halogenoalkane: CH₃CH₂OH + PCl₅ → CH₃CH₂Cl + POCl₃ + HCl (or SOCl₂). Alkene: CH₃CH₂OH → CH₂=CH₂ + H₂O (conc. H₂SO₄, 170 °C, "
   "or Al₂O₃ heat). Amine (via the halogenoalkane): CH₃CH₂Cl + 2NH₃ → CH₃CH₂NH₂ + NH₄Cl (excess ethanolic NH₃, heat in a sealed tube).",
   "medium"),
 S(25, "f", 141, "25.1", "What is a disconnection in retrosynthesis of a molecule?",
   "A disconnection is the imaginary breaking of a bond in the target molecule, the reverse of a known reaction, to give simpler "
   "fragments (synthons). It is shown with the retrosynthetic arrow ⟹ and a wavy line across the bond broken."),
 S(25, "g", 141, "25.1", "Mention one useful application of FGI in organic synthesis?",
   "FGI turns a group that cannot take part in the next step into one that can, e.g. an alcohol is converted into a halogenoalkane "
   "so that KCN can substitute it and lengthen the carbon chain by one carbon (R–OH → R–Br → R–CN)."),
 S(25, "h", 141, "25.1", "Give one method for the reduction of a nitro group (-NO₂) to an amino group (-NH₂).",
   "Heat with tin and concentrated HCl, then add NaOH: C₆H₅NO₂ + 6[H] → C₆H₅NH₂ + 2H₂O (H₂ with a Ni or Pd catalyst also works)."),
 S(25, "i", 141, "25.1", "How a carboxylic group is converted to an alcohol?",
   "By reduction with lithium aluminium hydride in dry ether followed by dilute acid: RCOOH + 4[H] → RCH₂OH + H₂O, giving a primary alcohol."),
 S(25, "j", 141, "25.1", "Design synthesis of 3-chloronitrobenzene and 2-chloronitrobenzene starting from benzene in two steps.",
   "3-Chloronitrobenzene: nitrate benzene first (conc. HNO₃ + conc. H₂SO₄, 55 °C) to nitrobenzene, then chlorinate (Cl₂/FeCl₃); –NO₂ "
   "is meta-directing. 2-Chloronitrobenzene: chlorinate benzene first (Cl₂/FeCl₃) to chlorobenzene, then nitrate; –Cl is "
   "ortho/para-directing, and the 2-isomer is separated from the 4-isomer.", "hard"),
 C(25, "a", 141, "25.1", "Construct the functional group interconversion flow sheet and highlight the important reagents and conversions involved.",
   "Alkene → halogenoalkane (HX); alkene → alcohol (steam, H₃PO₄, 300 °C). Halogenoalkane → alcohol (aq. NaOH), → alkene (ethanolic KOH), "
   "→ amine (excess ethanolic NH₃), → nitrile (ethanolic KCN, +1 C). Nitrile → carboxylic acid (H₃O⁺, heat) or → amine (LiAlH₄). "
   "Primary alcohol → aldehyde (K₂Cr₂O₇/H⁺, distil) → carboxylic acid (reflux); acid → ester (R′OH, conc. H₂SO₄); acid/aldehyde → "
   "alcohol (LiAlH₄ / NaBH₄).", "hard"),
 C(25, "b", 141, "25.3", "Construct the retrosynthetic tree for the paracetamol and then design its synthesis.",
   "Retrosynthesis: paracetamol (4-HOC₆H₄NHCOCH₃) ⟹ 4-aminophenol + (CH₃CO)₂O (amide disconnection); 4-aminophenol ⟹ 4-nitrophenol (FGI); "
   "4-nitrophenol ⟹ phenol (nitration). Synthesis: phenol + dilute HNO₃ at room temperature → 2- and 4-nitrophenol (separate the 4-isomer); "
   "reduce with Sn/conc. HCl (or H₂/Ni) → 4-aminophenol; acetylate with ethanoic anhydride → paracetamol + CH₃COOH.", "hard"),
 L(25, 4, 141, "25.1", "Give a detailed account of importance of retrosynthesis in organic synthesis.",
   "Retrosynthesis is planning a synthesis backwards: the target molecule is broken step by step, by disconnections and functional group "
   "interconversions, into simpler synthons until cheap, available starting materials are reached (⟹ means \"can be made from\").\n"
   "Importance: (1) it turns a complex target into a logical series of known reactions; (2) it shows the key bonds to form and the "
   "reagents (synthetic equivalents) needed; (3) several routes can be drawn and compared for number of steps, yield, cost and safety, "
   "and the best one chosen; (4) it avoids unwanted side reactions by fixing the order of steps (e.g. directing groups on benzene);\n"
   "(5) it is the basis of making drugs such as paracetamol and aspirin, and of computer/AI-aided synthesis planning.\n"
   "Example: propanoic acid ⟹ CH₃CH₂CN ⟹ CH₃CH₂Br + CN⁻; forward: bromoethane + KCN → propanenitrile, then acid hydrolysis → propanoic acid."),
 L(25, 5, 141, "25.1", "Explain the role of halogenoalkanes in retrosynthesis of organic molecules.",
   "Halogenoalkanes are the most useful intermediates in synthesis planning. The C–X bond is polar (Cδ+–Xδ−), so the carbon is attacked "
   "by nucleophiles and X⁻ is a good leaving group; in a disconnection R–Nu ⟹ R⁺ + Nu⁻, R–X is the usual synthetic equivalent of the R⁺ synthon.\n"
   "From R–X one step gives: alcohols (aq. NaOH), nitriles (KCN, chain +1 C) and so acids or amines, amines (excess NH₃), ethers (RO⁻Na⁺) "
   "and alkenes (ethanolic KOH, elimination).\n"
   "R–X is itself easily made from alkanes (X₂, UV), alkenes (HX) or alcohols (PCl₅, SOCl₂), so it links many functional groups.\n"
   "Example: butanoic acid ⟹ CH₃CH₂CH₂CN ⟹ CH₃CH₂CH₂Br ⟹ propan-1-ol; forward: PBr₃, then KCN, then H₃O⁺/heat."),
 L(25, 6, 141, "25.3", "Construct the retrosynthetic tree for the aspirin and then design its synthesis.",
   "Retrosynthesis: aspirin (2-ethanoyloxybenzoic acid) ⟹ 2-hydroxybenzoic acid (salicylic acid) + ethanoic anhydride (ester disconnection);\n"
   "salicylic acid ⟹ sodium phenoxide + CO₂ (C–C disconnection, Kolbe–Schmitt); sodium phenoxide ⟹ phenol + NaOH.\n"
   "Synthesis: (1) C₆H₅OH + NaOH → C₆H₅O⁻Na⁺ + H₂O; (2) sodium phenoxide + CO₂ at about 125 °C and 4-7 atm → sodium salicylate, then dilute "
   "H₂SO₄/HCl → salicylic acid;\n"
   "(3) salicylic acid + (CH₃CO)₂O, warmed with a few drops of conc. H₂SO₄ (or H₃PO₄) → aspirin + CH₃COOH; the crude aspirin is recrystallized.",
   "hard"),
 L(25, 7, 141, "25.1", "Design the synthesis of the following molecules starting from benzene:\na) aniline\nb) toluene\nc) benzoic acid\n"
   "d) benzyl alcohol (C₆H₅CH₂OH)",
   "a) Benzene + conc. HNO₃/conc. H₂SO₄, 55 °C → nitrobenzene; reduce with Sn/conc. HCl, then NaOH → aniline (C₆H₅NH₂).\n"
   "b) Benzene + CH₃Cl with anhydrous AlCl₃ (Friedel-Crafts alkylation) → toluene (C₆H₅CH₃) + HCl.\n"
   "c) Make toluene as in (b), then heat with KMnO₄/H⁺ (or alkaline KMnO₄, then acidify) → benzoic acid (C₆H₅COOH).\n"
   "d) Toluene + Cl₂ in UV light → benzyl chloride (C₆H₅CH₂Cl); warm with aqueous NaOH → benzyl alcohol (or reduce benzoic acid with LiAlH₄).",
   "hard"),
 L(25, 8, 141, "25.1", "How will you carry out the following conversions?\na) CH₃–CH₃ → CH₃–COOH\nb) CH₂=CH₂ → CH₃CH₂OH\n"
   "c) CH₃CH₂CH₂Cl → CH₃CH=CH₂\nd) CH₃COOH → CH₃CH₂OH",
   "a) CH₃CH₃ + Cl₂ (UV) → CH₃CH₂Cl + HCl; CH₃CH₂Cl + aq. NaOH → CH₃CH₂OH + NaCl; CH₃CH₂OH + 2[O] (excess K₂Cr₂O₇/H₂SO₄, reflux) → CH₃COOH + H₂O.\n"
   "b) CH₂=CH₂ + H₂O(g) → CH₃CH₂OH (steam, H₃PO₄ on silica, about 300 °C and 60-70 atm).\n"
   "c) CH₃CH₂CH₂Cl + KOH (ethanolic, heat) → CH₃CH=CH₂ + KCl + H₂O (elimination).\n"
   "d) CH₃COOH + 4[H] → CH₃CH₂OH + H₂O, using LiAlH₄ in dry ether, then dilute acid."),

 # ---- Chapter 26: Polymers (exercise p. 154-156)
 X("MCQ", 26, 1, "26.1", "Which pair of monomers reacts to form a polyester?"),
 M(26, 2, 154, "26.1", "What small molecule is eliminated when a diamine reacts with a dioyl chloride?",
   ["Water (H₂O)", "Hydrogen chloride (HCl)", "Ammonia (NH₃)", "Ethene (C₂H₄)"], 1,
   "–COCl + H₂N– → –CO–NH– + HCl; with an acyl chloride the small molecule lost is HCl, not water."),
 M(26, 3, 154, "26.1", "How do plasticizers affect PVC?",
   ["Make it harder.", "Make it brittle", "Reduce inter-chain forces, make it flexible", "Increase melting point and conductivity"], 2,
   "Plasticizer molecules sit between the PVC chains, weaken the forces between them and let the chains slide, so PVC becomes flexible."),
 M(26, 4, 154, "26.2", "What are the two monomers for Nylon 6,6?",
   ["Vinyl chloride & Adipic acid", "Hexamethylenediamine & Adipic acid", "Ethane-1,2-diol & Adipic acid", "Only Hexamethylenediamine"], 1,
   "Nylon 6,6 is made from hexane-1,6-diamine (6 C) and hexanedioic (adipic) acid (6 C)."),
 M(26, 5, 154, "26.3", "A polymer section is shown:\n[–CH₂–CH(CH₃)–CH₂–CH(CH₃)–]…\nWhat is the monomer, and what type of polymer is it?",
   ["Propene; Addition", "Propene; Condensation", "Ethene; Addition", "Ethene; Condensation"], 0,
   "The repeat unit –CH₂–CH(CH₃)– comes from CH₂=CHCH₃ (propene), and the all-carbon backbone shows addition polymerization.", "medium"),
 M(26, 6, 154, "26.5", "Polyesters and polyamides are considered biodegradable because they:",
   ["are natural polymers.", "break down in sunlight.", "have small monomers.", "are hydrolysable ester/amide links."], 3,
   "Their ester and amide links can be hydrolysed (by acids, alkalis or enzymes), breaking the chain into monomers."),
 M(26, 7, 155, "26.5", "What are the products of alkaline hydrolysis (saponification) of a polyester?",
   ["Carboxylic acid and alcohol", "Carboxylate salt and alcohol", "Carboxylic acid and amine", "Carboxylate salt and amine"], 1,
   "–COO– + OH⁻ → –COO⁻ + HO–; in alkali the acid part ends up as its carboxylate salt, with the diol set free.", "medium"),
 M(26, 8, 155, "26.5", "What are the products of acidic hydrolysis of a polyamide?",
   ["Carboxylate salt and amine", "Carboxylic acid and alcohol", "Carboxylic acid and protonated amine", "Carboxylate salt and protonated amine"], 2,
   "Acid hydrolysis of –CO–NH– gives –COOH and –NH₂, and the amine is protonated to –NH₃⁺ by the excess acid.", "medium"),
 M(26, 9, 155, "26.5", "What is the primary cause of photodegradation in polymers?",
   ["Acidic hydrolysis", "Microorganisms", "Absorption of UV light", "Alkaline hydrolysis"], 2,
   "Photodegradation is bond breaking caused by energy absorbed from ultraviolet light."),
 M(26, 10, 155, "26.5", "Poly(alkenes) are considered \"chemically inert\" because they:",
   ["have weak, easily broken bonds.", "have strong C-C and C-H bonds.", "They react quickly with acids.", "They dissolve in water."], 1,
   "Poly(alkenes) contain only strong, non-polar C–C and C–H bonds, which reagents and microbes do not attack."),
 S(26, "a", 155, "26.3", "Kevlar® is a thermally and mechanically very stable but flexible polymer; a section of this polymer is given below:\n"
   "[–CO–C₆H₄–CO–NH–C₆H₄–NH–]ₙ (benzene rings para-substituted)\n"
   "i) Name the characteristic linkage and type of polymerisation in its structure.\nii) Identify the two functional groups that react to form it.\n"
   "iii) Name the monomers from which it is formed.",
   "i) Amide linkage (–CO–NH–); condensation polymerisation (it is a polyamide). ii) The acyl chloride group –COCl (or carboxylic acid "
   "–COOH) and the amine group –NH₂. iii) Benzene-1,4-dicarbonyl chloride (or benzene-1,4-dicarboxylic acid) and benzene-1,4-diamine.", "medium"),
 S(26, "b", 155, "26.1", "Explain why the reaction between an acyl chloride and ammonia is classified as a condensation reaction. "
   "Identify the small molecule that is eliminated during this reaction.",
   "Two molecules join to form a larger one (an amide) and at the same time a small molecule is lost: RCOCl + NH₃ → RCONH₂ + HCl. "
   "Joining with loss of a small molecule is a condensation; the small molecule eliminated is hydrogen chloride, HCl (it then reacts "
   "with excess NH₃ to form NH₄Cl)."),
 S(26, "c", 155, "26.4", "For the following monomers: ethanedioyl chloride (ClCO–COCl) and ethane-1,2-diol (HOCH₂CH₂OH)\n"
   "i) Predict the type of the polymer formed.\nii) Draw the repeat unit and a section of the expected polymer.\niii) Name this polymer systematically.",
   "i) A condensation polymer, a polyester (HCl is eliminated). ii) Repeat unit –[–CO–CO–O–CH₂–CH₂–O–]–; section: "
   "–CO–CO–O–CH₂CH₂–O–CO–CO–O–CH₂CH₂–O–. iii) Poly(ethane-1,2-diyl ethanedioate) (poly(ethylene oxalate)).", "medium"),
 S(26, "d", 155, "26.2", "For Nylon 6,6 (from 1,6-hexanediamine and hexanedioic acid):\ni) Name the linkage.\nii) Name the small molecule eliminated.\n"
   "iii) Draw the repeating unit.",
   "i) Amide (peptide-type) linkage, –CO–NH–. ii) Water, H₂O (HCl if hexanedioyl chloride is used). iii) –[–NH–(CH₂)₆–NH–CO–(CH₂)₄–CO–]–."),
 S(26, "e", 156, "26.4", "For poly(chloroethene) (PVC)\ni) Name the monomer for PVC.\nii) Why can it undergo addition polymerization?",
   "i) Chloroethene (vinyl chloride), CH₂=CHCl. ii) It has a C=C double bond; the π bond opens and the monomers join to each other "
   "without losing any atoms, which is addition polymerization."),
 S(26, "f", 156, "26.2", "State two properties of nylon that make it suitable for ropes and fishing nets.",
   "Nylon has high tensile strength (hydrogen bonds between amide groups of neighbouring chains) and is elastic and abrasion-resistant; "
   "it also does not rot in water and is light."),
 S(26, "g", 156, "26.1", "Give two industrial applications for PVC and two for Nylon.",
   "PVC: water and drainage pipes, window frames, insulation of electric cables, flooring and raincoats. Nylon: ropes and fishing nets, "
   "textiles and carpets, parachutes, and moulded gears or bearings."),
 S(26, "h", 156, "26.4", "Draw the repeating unit of the polyester from propan-1,3-diol and benzene-1,4-dicarboxylic acid.",
   "HO–CH₂CH₂CH₂–OH + HOOC–C₆H₄–COOH → polyester + H₂O; repeating unit –[–O–CH₂–CH₂–CH₂–O–CO–C₆H₄–CO–]– (ring para-substituted), "
   "joined by ester links.", "medium"),
 S(26, "i", 156, "26.5", "State three distinct environmental problems caused by the disposal of non-degradable polymers.",
   "(1) They persist for hundreds of years and fill landfill sites. (2) Plastic litter blocks drains and kills animals that swallow it or "
   "get entangled; it breaks into microplastics that enter water and food chains. (3) Burning them releases toxic gases (HCl, CO, dioxins) and CO₂."),
 S(26, "j", 156, "26.6", "Name two different polymers used in artificial organs and state the specific application for each.",
   "Silicone rubber (polydimethylsiloxane) is used for heart valves, catheters and implants; PTFE (Teflon) is used for artificial blood "
   "vessels (vascular grafts). (Ultra-high molecular weight polyethene is used in artificial hip and knee joints.)"),
 C(26, "a", 156, "26.1", "Describe the chemical role of plasticizers in polyvinyl chloride (PVC) and explain how this modification "
   "influences the polymer's industrial applications.",
   "Plasticizers (e.g. phthalate esters) are small molecules that fit between PVC chains, push them apart and weaken the dipole-dipole "
   "forces between them, so the chains slide and the PVC becomes soft and flexible. Unplasticized PVC (uPVC) is rigid and is used for "
   "pipes and window frames; plasticized PVC is used for cable insulation, flooring, hoses, raincoats and artificial leather.", "medium"),
 C(26, "b", 156, "26.5", "Explain why poly(alkenes) like poly(ethene) pose a greater environmental challenge than polyesters and polyamides. "
   "Identify the chemical process that allows the latter to degrade.",
   "Poly(alkenes) contain only strong, non-polar C–C and C–H bonds with no reactive group, so acids, alkalis and microorganisms cannot "
   "break them and they persist for centuries. Polyesters and polyamides contain polar ester and amide links, which can be broken by "
   "hydrolysis (acid, alkali or enzymes) into monomers.", "medium"),
 L(26, 4, 156, "26.1", "Compare and contrast addition and condensation polymerization, giving details of the specific structural requirements "
   "for the monomers in each.",
   "Addition: the monomer must be unsaturated, with a C=C double bond; the π bonds open and monomers join with no atoms lost, so the polymer "
   "has the same empirical formula as the monomer; a chain reaction started by an initiator; e.g. nCH₂=CH₂ → –[CH₂–CH₂]ₙ–, chloroethene → PVC.\n"
   "Condensation: each monomer needs two reactive functional groups (bifunctional), e.g. –OH, –COOH, –COCl, –NH₂; monomers join with the loss "
   "of a small molecule (H₂O or HCl), forming ester or amide links; step growth; e.g. diol + diacid → polyester, diamine + diacid → nylon 6,6.\n"
   "Similarities: both make long-chain macromolecules from many monomers.\n"
   "Differences: addition polymers have an all-carbon backbone and are non-biodegradable; condensation polymers have hetero-atoms (O, N) in the "
   "chain and can be hydrolysed."),
 X("Descriptive", 26, 5, "26.1", "Illustrate the formation of two condensation polymers."),
 L(26, 6, 156, "26.5", "Differentiate between the environmental degradation of poly(alkenes) and polyesters.",
   "Poly(alkenes) (poly(ethene), poly(propene)) are saturated and non-polar, with only strong C–C and C–H bonds; they are not hydrolysed and "
   "are not attacked by microorganisms, so they are non-biodegradable.\n"
   "They degrade only very slowly by photodegradation (UV light breaks bonds) into smaller pieces and microplastics, and persist in landfill "
   "for hundreds of years; burning gives CO₂ and toxic gases.\n"
   "Polyesters contain ester links that can be hydrolysed: acid hydrolysis gives the dicarboxylic acid and the diol; alkaline hydrolysis "
   "gives the carboxylate salt and the diol (–COO– + OH⁻ → –COO⁻ + HO–).\n"
   "Enzymes of microorganisms can also hydrolyse ester links, so many polyesters (e.g. poly(lactic acid)) are biodegradable and break down "
   "much faster than poly(alkenes)."),

 # ---- Chapter 27: Biochemistry (exercise p. 172-174)
 M(27, 1, 172, "27.1", "Glucose is a building block for all, except:",
   ["cellulose", "glycogen", "inulin", "starch"], 2,
   "Cellulose, glycogen and starch are glucose polymers; inulin is a polymer of fructose."),
 M(27, 2, 172, "27.1", "Which one of the following is not an aldose?",
   ["glucose", "galactose", "mannose", "fructose"], 3,
   "Fructose has a ketone group at C-2 (a ketose); the other three have an aldehyde group."),
 M(27, 3, 173, "27.2", "Which one of the following element is not present in all proteins?",
   ["carbon", "hydrogen", "nitrogen", "sulphur"], 3,
   "C, H, N and O are in every amino acid; sulphur occurs only where cysteine or methionine is present."),
 M(27, 4, 173, "27.5", "In DNA, the linkages between different nitrogenous bases are:",
   ["phosphate linkage", "hydrogen bonding", "glycosidic linkage", "peptide linkage"], 1,
   "Complementary bases on the two strands pair by hydrogen bonds (A=T two, G≡C three)."),
 M(27, 6, 173, "27.4", "Waxes are the esters of:",
   ["glycerols", "sterols", "ethanol", "long-chain fatty acids and alcohols"], 3,
   "Waxes are simple lipids: esters of long-chain fatty acids with long-chain monohydric alcohols."),
 M(27, 7, 173, "27.4", "A cell membrane is made up of:",
   ["phospholipid bilayer", "lipid", "phospholipid", "only protein"], 0,
   "Phospholipids arrange as a bilayer with polar heads outward and non-polar tails inward, with proteins embedded."),
 M(27, 8, 173, "27.2", "The bonds in protein structure that are not broken on denaturation.",
   ["hydrogen bonds", "peptide bonds", "ionic bond", "disulfide bonds"], 1,
   "Denaturation destroys the secondary/tertiary shape but leaves the primary structure (peptide bonds) intact.", "medium"),
 M(27, 9, 173, "27.5", "The backbone of nucleic acid structure is constructed by:",
   ["peptide bonds", "glycosidic bonds", "phosphodiester bridges", "all of them"], 2,
   "Sugar units of neighbouring nucleotides are linked through phosphate groups by phosphodiester bonds."),
 M(27, 10, 173, "27.6", "Which element prevents the development of tooth decay:",
   ["fluorine", "calcium", "phosphorus", "sodium"], 0,
   "Fluoride converts tooth enamel into harder, acid-resistant fluorapatite."),
 S(27, "a", 173, "27.1", "What role does glycogen play in the human body?",
   "Glycogen is the storage polysaccharide of glucose in animals (\"animal starch\"), kept mainly in the liver and muscles. When blood "
   "glucose falls or muscles need energy, it is broken down to glucose."),
 S(27, "b", 173, "27.1", "Point out the main structural difference between the compounds in each of the following pairs.\n"
   "i) Glucose and fructose\nii) Cellulose and starch\niii) Competitive and non-competitive inhibition\niv) Glycolipids and lipoprotein",
   "i) Glucose is an aldohexose (–CHO at C-1, six-membered ring); fructose is a ketohexose (C=O at C-2, five-membered ring). "
   "ii) Starch is made of α-glucose units joined α(1→4) (and α(1→6) branches); cellulose is made of β-glucose units joined β(1→4) in straight chains. "
   "iii) A competitive inhibitor resembles the substrate and binds the active site; a non-competitive inhibitor binds elsewhere and changes "
   "the enzyme's shape. iv) A glycolipid is a lipid joined to a carbohydrate; a lipoprotein is a lipid combined with a protein.", "medium"),
 S(27, "c", 173, "27.1", "Which class of biomolecule contains each of the following linkages? Describe the function of each linkage.\n"
   "i) Glycosidic\nii) Peptide\niii) Ester\niv) Phosphodiester",
   "i) Glycosidic: carbohydrates; joins monosaccharide units into di- and polysaccharides. ii) Peptide: proteins; joins amino acids into "
   "polypeptide chains. iii) Ester: lipids (fats and oils); joins fatty acids to glycerol. iv) Phosphodiester: nucleic acids; joins "
   "nucleotides into the sugar-phosphate backbone of DNA/RNA.", "medium"),
 X("Short", 27, "d", "27.2", "How is the tertiary structure of a protein formed?"),
 X("Short", 27, "e", "27.4", "In what ways are fats and oils different?"),
 S(27, "f", 173, "27.4", "Describe the structure of steroids. Write a note on the functions of cholesterol.",
   "Steroids have a nucleus of four fused carbon rings, three six-membered and one five-membered (17 carbon atoms). Cholesterol is a part "
   "of cell membranes (controls their fluidity) and is the starting material for steroid hormones (sex hormones, cortisol), bile salts "
   "and vitamin D.", "medium"),
 S(27, "g", 174, "27.3", "Describe the mechanism of enzyme action.",
   "The substrate binds the enzyme's active site (lock-and-key, or induced fit) to form an enzyme-substrate complex, in which the "
   "activation energy is lowered; the products are then released and the enzyme is free again: E + S ⇌ ES → E + P.", "medium"),
 S(27, "h", 174, "27.3", "Why does an enzyme catalyze a reaction of only a specific substrate?",
   "The active site has a definite three-dimensional shape and arrangement of groups that is complementary to one substrate only, "
   "like a lock and its key, so only that substrate can bind and react."),
 S(27, "i", 174, "27.5", "Name different RNAs and discuss their function.",
   "mRNA (messenger) carries the genetic code from DNA to the ribosome; tRNA (transfer) brings specific amino acids to the ribosome "
   "and its anticodon pairs with the mRNA codon; rRNA (ribosomal) with proteins forms the ribosome, where peptide bonds are made.", "medium"),
 S(27, "j", 174, "27.6", "What are some sources of potassium, iron, calcium, magnesium and zinc in our diet?",
   "Potassium: bananas, potatoes, dates, spinach. Iron: red meat, liver, eggs, spinach, pulses. Calcium: milk, cheese, yoghurt, green "
   "leafy vegetables. Magnesium: nuts, whole grains, green vegetables. Zinc: meat, sea food, nuts, whole grains, dairy products."),
 S(27, "k", 174, "27.6", "What is the role of iron in the body?",
   "Iron is a part of haemoglobin, which carries oxygen in the blood, and of myoglobin, which stores oxygen in muscles; it is also in "
   "cytochromes and enzymes of energy release. Its deficiency causes anaemia."),
 S(27, "l", 174, "27.3", "How enzyme inhibitors are important in our body and medicine?",
   "In the body, inhibitors (e.g. feedback inhibition by an end product) control the rate of metabolic pathways. Many drugs are enzyme "
   "inhibitors: penicillin blocks a bacterial cell-wall enzyme, aspirin inhibits cyclooxygenase, and statins inhibit cholesterol synthesis.", "medium"),
 C(27, "a", 174, "27.3", "Why does the digestive enzyme pepsin have an optimum pH of 2?",
   "Pepsin works in the stomach, where HCl keeps the pH at about 1.5-2. At this pH the ionizable groups of its active site have the "
   "charges that give the correct shape for binding the protein substrate, so its activity is highest there."),
 C(27, "b", 174, "27.1", "How condensation of sugars and condensation of amino acid are same?",
   "In both, two monomers join and a molecule of water is eliminated: sugars form a glycosidic (C–O–C) link and amino acids form a "
   "peptide (–CO–NH–) link. Repeated condensation gives polymers (polysaccharides, proteins), and both links are broken by hydrolysis."),
 C(27, "c", 174, "27.4", "Why is cholesterol included in the lipid family?",
   "Lipids are grouped by solubility: they are insoluble in water but soluble in non-polar organic solvents. Cholesterol is a largely "
   "non-polar steroid with this property, so it is classed as a (derived) lipid."),
 C(27, "d", 174, "27.4", "Why fats and oils are also called triacylglycerols?",
   "Fats and oils are triesters of glycerol: each of the three –OH groups of glycerol is esterified by a fatty acid, i.e. carries an "
   "acyl group (RCO–). Three acyl groups on glycerol give the name triacylglycerol (triglyceride)."),
 C(27, "e", 174, "27.5", "How hydrogen bonding is important in the double helix of DNA?",
   "Hydrogen bonds between complementary bases (A=T two, G≡C three) hold the two strands together and stabilise the double helix. They "
   "make base pairing specific, so each strand can act as a template, and being weak they let the strands separate for replication and transcription."),
 C(27, "f", 174, "27.5", "If the sequence T-A-C-C-G-A located on one strand of DNA, what sequence would be seen opposite to it on the other strand?",
   "A-T-G-G-C-T, because A pairs with T and G pairs with C."),
 L(27, 4, 174, "27.1", "Classify and describe the structure of polysaccharides.",
   "Polysaccharides are polymers of many monosaccharide units joined by glycosidic links. Classification: homopolysaccharides (one kind "
   "of unit: starch, glycogen, cellulose) and heteropolysaccharides (two or more kinds, e.g. hyaluronic acid, heparin); by function, "
   "storage (starch, glycogen) and structural (cellulose, chitin).\n"
   "Starch: amylose, unbranched α-glucose chains joined α(1→4) and coiled into a helix, plus amylopectin, α(1→4) chains with α(1→6) "
   "branches about every 24-30 units.\n"
   "Glycogen: like amylopectin but more highly branched (about every 8-12 units), compact for storage in liver and muscle.\n"
   "Cellulose: unbranched β-glucose chains joined β(1→4); the straight chains lie side by side held by hydrogen bonds into strong fibres."),
 L(27, 5, 174, "27.2", "How the structure of proteins support its function. Describe at each structure level.",
   "Primary: the sequence of amino acids joined by peptide bonds; it fixes every higher level, and one change can spoil function "
   "(sickle-cell haemoglobin).\n"
   "Secondary: α-helix or β-pleated sheet held by hydrogen bonds between C=O and N–H of the backbone; the α-helix of keratin gives "
   "strong, elastic hair, the β-sheets of silk fibroin give strength.\n"
   "Tertiary: folding of the chain into a definite 3-D shape held by hydrogen bonds, ionic bonds, disulfide bridges and hydrophobic "
   "interactions; it creates the active site of enzymes and binding sites of globular proteins.\n"
   "Quaternary: association of two or more chains, e.g. haemoglobin's four subunits, which together pick up and release O₂ efficiently."),
 L(27, 6, 174, "27.4", "Write an account of classification of lipids with suitable examples.",
   "Lipids are water-insoluble, organic-solvent-soluble biomolecules, classified into three groups.\n"
   "Simple lipids: esters of fatty acids with alcohols: fats and oils (triacylglycerols of glycerol, e.g. tristearin, olive oil) and "
   "waxes (esters of long-chain fatty acids with long-chain alcohols, e.g. beeswax).\n"
   "Compound lipids: esters containing extra groups: phospholipids (phosphate group, e.g. lecithin, cell membranes), glycolipids "
   "(carbohydrate, e.g. cerebrosides in nerve tissue), lipoproteins (with protein, e.g. LDL and HDL).\n"
   "Derived lipids: obtained by hydrolysis of the above or with lipid properties: fatty acids, steroids (cholesterol, sex hormones) "
   "and fat-soluble vitamins A, D, E, K."),
 L(27, 7, 174, "27.5", "What are nucleic acids? Describe the role of DNA and RNA in the protein synthesis.",
   "Nucleic acids (DNA and RNA) are polymers of nucleotides; each nucleotide has a pentose sugar (deoxyribose or ribose), a phosphate "
   "group and a nitrogenous base; nucleotides are joined by phosphodiester bonds.\n"
   "DNA stores the genetic code as a sequence of base triplets. Transcription: in the nucleus part of the DNA unwinds and mRNA is made "
   "on one strand by complementary base pairing (U in place of T).\n"
   "The mRNA carries the code to a ribosome (made of rRNA and protein). Translation: each tRNA carries a specific amino acid and its "
   "anticodon pairs with an mRNA codon.\n"
   "The ribosome joins the amino acids by peptide bonds in the order set by the codons until a stop codon is reached, and the polypeptide is released."),

 # ---- Chapter 28: Chromatography (exercise p. 180-182)
 M(28, 1, 180, "28.2", "Why must the solvent level be below the spot of the dye?",
   ["To increase temperature", "To prevent the dye from dissolving directly into the solvent", "To speed up chromatography",
    "To increase adsorption"], 1,
   "If the spot were under the solvent it would simply wash off into the solvent instead of moving up the paper."),
 M(28, 2, 180, "28.2", "Why do some components of a dye travel further up the paper than others?",
   ["They are more soluble in the water trapped in paper (stationary phase)", "They are more soluble in the solvent (mobile phase)",
    "They react with the paper", "They have higher density"], 1,
   "A component that partitions more into the moving solvent is carried further and has a higher Rf."),
 X("MCQ", 28, 3, "28.1", "A substance has a very low Rf value. This indicates that it:"),
 M(28, 4, 181, "28.3", "Which statement best explains adsorption?",
   ["Substance dissolves completely in another", "Substance sticks only to the surface of another material",
    "Substance changes its state", "Substance reacts chemically"], 1,
   "Adsorption is the holding of molecules on the surface of a solid or liquid, not throughout its bulk."),
 M(28, 5, 181, "28.3", "A polar compound in TLC will usually:",
   ["Travel farther up the plate", "Stay near the baseline", "Evaporate quickly", "Dissolve completely"], 1,
   "A polar compound is strongly adsorbed on the polar silica/alumina layer, so it moves little (low Rf)."),
 M(28, 6, 181, "28.3", "Why is TLC considered faster than paper chromatography?",
   ["It uses more solvent", "It has a solid stationary phase that allows quicker separation", "It requires higher temperature",
    "It uses colored substances only"], 1,
   "The thin, fine-grained solid layer lets the solvent rise quickly and gives sharp separation in minutes."),
 M(28, 7, 181, "28.4", "What is the role of the carrier gas in gas chromatography?",
   ["To react with the sample", "To act as stationary phase", "To carry vaporized sample through the column", "To detect the substances"], 2,
   "The inert carrier gas (He, N₂) is the mobile phase that sweeps the vaporized sample through the column."),
 M(28, 8, 181, "28.4", "Why must the stationary phase in GC have a high boiling point?",
   ["To evaporate quickly", "To increase pressure", "To remain in liquid form during the process", "To react with gases"], 2,
   "The liquid stationary phase must not vaporize and be carried away at the high column temperature."),
 M(28, 9, 181, "28.4", "What does the area under a peak in a chromatogram indicate?",
   ["Amount (proportion) of the substance", "Retention time", "Temperature of column", "Color of compound"], 0,
   "Peak area is proportional to the amount of that component; the peak's position gives retention time."),
 M(28, 10, 181, "28.4", "If two peaks have similar base width but different heights, how can composition be estimated?",
   ["By color", "By retention time", "By pressure", "By peak height"], 3,
   "With equal widths the peak areas are proportional to the heights, so the heights give the proportions.", "medium"),
 X("Short", 28, "a", "28.2", "What is the principle of paper chromatography?"),
 S(28, "b", 181, "28.2", "Why is pencil used instead of ink in chromatography to mark the baseline?",
   "Pencil graphite is insoluble in the solvent and does not move. Ink contains dyes that would dissolve, travel up the paper and mix "
   "with the spots being separated."),
 X("Short", 28, "c", "28.3", "Give two advantages of TLC over paper chromatography."),
 S(28, "d", 181, "28.3", "Why do polar substances move slowly in TLC?",
   "The stationary phase (silica gel or alumina) is polar, so polar substances are strongly adsorbed on it and are less soluble in the "
   "less polar mobile phase; they therefore move slowly and have low Rf values."),
 X("Short", 28, "e", "28.3", "Why is TLC not suitable for large-scale separation?"),
 S(28, "f", 181, "28.4", "What is the function of injector port in GC?",
   "The sample is injected through the port with a microsyringe; the port is heated so the sample vaporizes at once and is swept by "
   "the carrier gas into the column."),
 S(28, "g", 181, "28.4", "Why must samples be volatile in GC?",
   "The mobile phase is a gas, so a component can move through the column only as a vapour at the column temperature; non-volatile "
   "substances would stay on the column (or decompose) and not reach the detector."),
 S(28, "h", 181, "28.4", "State two limitations of gas chromatography.",
   "It works only for volatile, thermally stable compounds; and it cannot by itself identify an unknown compound (standards or a mass "
   "spectrometer are needed). Compounds with similar retention times may also overlap."),
 X("Short", 28, "i", "28.1", "What information does a chromatogram provide?"),
 S(28, "j", 182, "28.3", "What is adsorption? Give one example.",
   "Adsorption is the accumulation of molecules of a substance on the surface of a solid or liquid. Example: gases adsorbed on "
   "activated charcoal (or the components of a mixture held on silica gel in TLC)."),
 C(28, "a", 182, "28.3", "A mixture of amino acids is analysed using thin layer chromatography. On the chromatogram the solvent front is "
   "5.0 cm above the baseline, spot A is 3.55 cm and spot B is 1.45 cm above the baseline. Rf values in the same solvent: alanine 0.40, "
   "glutamic acid 0.29, leucine 0.71, valine 0.61.\n"
   "i) Use the chromatogram and the Rf values to deduce the amino acid responsible for spot A and spot B.\n"
   "ii) A second chromatogram of the same mixture is taken using a more polar solvent. Predict the effect on the Rf values of the amino acids. "
   "Explain your reasoning.",
   "i) Rf(A) = 3.55/5.0 = 0.71, so A is leucine; Rf(B) = 1.45/5.0 = 0.29, so B is glutamic acid. ii) The Rf values increase: amino acids "
   "are polar, so they are more soluble in a more polar mobile phase and are carried further up the plate.", "medium"),
 C(28, "b", 182, "28.4", "Gas chromatography involves a stationary phase and a mobile phase.\na) Name a suitable substance that could be used "
   "for each phase.\nb) A mixture of organic compounds is separated by gas chromatography; the chromatogram shows four peaks, for esters "
   "A, B, C and D. i) Explain the meaning of the term retention time.",
   "a) Stationary phase: a non-volatile, high-boiling liquid such as a long-chain alkane (squalane) or silicone oil coated on an inert "
   "solid support; mobile phase: an inert carrier gas such as helium or nitrogen. b)(i) Retention time is the time from injecting the "
   "sample until a component reaches the detector (peak maximum); it is characteristic of a compound under fixed conditions.", "medium"),
 C(28, "c", 182, "28.3", "An unknown amino acid is analysed by thin-layer chromatography. Two chromatograms of the unknown amino acid and four "
   "reference amino acids, P, Q, R and S, are obtained using two different solvents (solvent front 5.0 cm in each).\n"
   "Solvent 1, distance moved (cm): unknown 1.75, P 0.75, Q 1.75, R 3.25, S 1.75.\n"
   "Solvent 2, distance moved (cm): unknown 3.75, P 1.1, Q 2.5, R 3.75, S 3.75.\nIdentify the unknown amino acid. Justify your answer.",
   "The unknown is S. In solvent 1 it matches Q and S (Rf = 1.75/5.0 = 0.35) and in solvent 2 it matches R and S (Rf = 3.75/5.0 = 0.75); "
   "only S has the same Rf as the unknown in both solvents.", "medium"),
 L(28, 4, 182, "28.2", "Describe the principle and working of paper chromatography.",
   "Principle: partition. Water held in the cellulose fibres of the paper is the stationary phase and the solvent is the mobile phase; "
   "each component divides between the two according to its relative solubility, so components move at different rates.\n"
   "Working: draw a pencil baseline about 1-2 cm from the bottom of the paper, put a small concentrated spot of the mixture (and "
   "references) on it and let it dry.\n"
   "Dip the paper in a covered jar containing solvent below the baseline; the solvent rises by capillary action and carries the "
   "components to different heights.\n"
   "Remove the paper before the solvent reaches the top, mark the solvent front, dry, and locate colourless spots (e.g. ninhydrin for "
   "amino acids). Identify components by Rf = distance moved by substance ÷ distance moved by solvent front."),
 L(28, 5, 182, "28.3", "Explain the principle and working process of thin layer chromatography (TLC) in detail.",
   "Principle: adsorption. The stationary phase is a thin layer of silica gel or alumina on a glass, plastic or aluminium plate; "
   "components are adsorbed to different extents, polar ones more strongly, while the solvent (mobile phase) carries them up.\n"
   "Working: mark a pencil baseline about 1 cm from the bottom, spot the mixture and standards with a capillary and let them dry.\n"
   "Stand the plate in a covered tank with solvent below the baseline; the solvent rises through the layer and the components separate. "
   "Mark the solvent front when it is near the top and dry the plate.\n"
   "Locate spots under UV light (fluorescent layer), with iodine vapour or with ninhydrin; calculate Rf values and compare with standards. "
   "TLC is faster, more sensitive and gives sharper spots than paper chromatography."),
 L(28, 6, 182, "28.4", "Describe the main components of gas chromatography.",
   "1. Carrier gas supply: a cylinder of inert gas (He, N₂ or Ar) with pressure and flow control; it is the mobile phase.\n"
   "2. Injection port: heated inlet where the sample is injected by a microsyringe and vaporized at once.\n"
   "3. Column in a thermostatted oven: a long coiled packed or capillary tube whose inside or packing is coated with a non-volatile "
   "high-boiling liquid (stationary phase); components separate according to their partition between gas and liquid.\n"
   "4. Detector (e.g. flame ionization or thermal conductivity detector, or a mass spectrometer) and recorder/computer, which gives the "
   "chromatogram: retention time identifies a component and peak area gives its amount."),

 # ---- Chapter 29: Spectroscopy (exercise p. 196-198)
 M(29, 1, 196, "29.5", "Which of the following compounds could produce the IR spectrum shown below?\n(The spectrum shows a very broad, strong "
   "absorption from about 3300 to 2500 cm⁻¹, labelled X, and a strong, sharp absorption near 1720 cm⁻¹, labelled Y.)",
   ["propanoic acid", "4-hydroxybutanone", "pentan-1-ol", "2-hydroxybut-1-ene"], 0,
   "The very broad O–H band reaching down to 2500 cm⁻¹ plus a C=O band at about 1720 cm⁻¹ is typical of a –COOH group.", "medium"),
 M(29, 2, 196, "29.4", "What is the wavelength range of the UV spectrum?",
   ["100-500 nm", "200-800 nm", "300-1000 nm", "400-1600 nm"], 1,
   "UV-visible spectroscopy uses 200-400 nm (near UV) and 400-800 nm (visible), i.e. 200-800 nm."),
 M(29, 3, 197, "29.4", "The λ of σ to σ* transitions lies in the",
   ["IR region", "Visible region", "UV region", "None of these"], 2,
   "σ → σ* needs the most energy, so it absorbs at short wavelengths (below about 150 nm, far UV)."),
 M(29, 4, 197, "29.4", "The types of transitions possible in UV-visible region for a compound with molecular formula C₂H₄ are:",
   ["n → π*", "n → σ*", "σ → σ*", "π → π*"], 3,
   "Ethene has σ and π bonding electrons but no lone pairs; in the UV-visible region its C=C shows π → π*."),
 S(29, "a", 197, "29.6", "Bromobutane, CH₃CH₂CH₂CH₂Br, can be reacted with hot aqueous sodium hydroxide to prepare butan-1-ol.\n"
   "CH₃CH₂CH₂CH₂Br + OH⁻ → CH₃CH₂CH₂CH₂OH + Br⁻\nButan-1-ol produced can be analysed by mass spectrometry.\n"
   "i. Predict the formula of fragment ion which is produced to m/e value of 17.\n"
   "ii. Predict two other fragment ions that you would expect to see in the mass spectrum of butan-1-ol and state the m/e value of each ion.",
   "i) OH⁺ (m/e = 16 + 1 = 17). ii) For example CH₂OH⁺ at m/e 31 and C₄H₉⁺ at m/e 57 (also C₃H₇⁺ at 43, C₂H₅⁺ at 29; the molecular ion "
   "C₄H₉OH⁺ is at 74).", "medium"),
 S(29, "b", 197, "29.5", "Identify the functional groups responsible for the peaks labelled X and Y.\n(IR spectrum: X is a very broad, deep "
   "absorption from about 3300 to 2500 cm⁻¹; Y is a strong, sharp absorption near 1720 cm⁻¹.)",
   "X is the O–H stretch of a carboxylic acid, made very broad by hydrogen bonding (the C–H stretches near 3000 cm⁻¹ sit on it). "
   "Y is the C=O stretch of the carbonyl group; together they show a –COOH group."),
 S(29, "c", 197, "29.5", "Explain how the two isomers shown in the diagram can be distinguished using IR spectroscopy.\n"
   "(A is cyclopentanone; B is cyclopent-3-en-1-ol; both are C₅H₈O.)",
   "A (a ketone) shows a strong, sharp C=O absorption at about 1740 cm⁻¹ and no O–H band. B (an alcohol) shows a broad O–H absorption "
   "at about 3200-3550 cm⁻¹ and a weak C=C band near 1650 cm⁻¹, but no C=O band.", "medium"),
 S(29, "d", 198, "29.1", "The molecular formulas of but-1-ene and but-1,3-diene are given below:\nbut-1-ene: C₄H₈   but-1,3-diene: C₄H₆\n"
   "i. Find out the IHD for both of these compounds.\nii. Compare the UV absorption spectrum of but-1-ene to that of but-1,3-diene by "
   "stating the difference in their λmax qualitatively.",
   "i) IHD = (2C + 2 − H)/2: but-1-ene (10 − 8)/2 = 1; but-1,3-diene (10 − 6)/2 = 2. ii) But-1,3-diene has conjugated C=C bonds, so its "
   "π → π* gap is smaller and its λmax is longer (about 217 nm) than that of but-1-ene with an isolated C=C (below 200 nm).", "medium"),
 C(29, "a", 198, "29.6", "Compound X is an atmospheric pollutant emitted from fuel combustion of petrol and diesel vehicles. Compound X is a "
   "potent human carcinogen. Analysis of compound X showed the following percentage composition by mass: C, 88.89% and H, 11.1%. Mass "
   "spectrometry showed a molecular ion peak at m/e = 54. Compound X reacts with H₂ in the presence of a nickel catalyst in a 1 : 2 molar "
   "ratio. Analyse and interpret this information to determine a possible structure for compound X. Show all your working.",
   "C : H = 88.89/12 : 11.1/1 = 7.41 : 11.1 = 1 : 1.5 = 2 : 3, so the empirical formula is C₂H₃ (27); 54/27 = 2, so the molecular formula "
   "is C₄H₆ (IHD = 2). Taking up 2 H₂ per molecule means two C=C bonds; the pollutant is buta-1,3-diene, CH₂=CH–CH=CH₂.", "hard"),
 C(29, "b", 198, "29.4", "How will you differentiate between the following using the UV visible spectroscopy.\n"
   "i) 1-(buta-1,3-dien-1-yl)cyclohex-1-ene (a cyclohexene ring whose C=C is joined to CH=CH–CH=CH₂)\n"
   "ii) (buta-1,3-dien-1-yl)cyclohexane (a cyclohexane ring carrying CH=CH–CH=CH₂)",
   "Compound (i) has three conjugated C=C bonds, while (ii) has only two (the ring is saturated). Greater conjugation lowers the "
   "π → π* energy gap, so (i) absorbs at a longer λmax (and more intensely) than (ii).", "medium"),
 L(29, 4, 198, "29.4", "Describe various possible electronic transitions in a compound having sigma, pi bonds, and non-bonding electrons.",
   "On absorbing UV-visible light an electron moves from a bonding (σ, π) or non-bonding (n) orbital to an antibonding (σ*, π*) orbital. "
   "Energy order: σ → σ* > n → σ* > π → π* > n → π*.\n"
   "σ → σ*: highest energy, below about 150 nm (far UV), e.g. alkanes such as CH₄. n → σ*: lone-pair electrons of O, N, halogens, "
   "about 150-250 nm, e.g. CH₃OH, CH₃Cl.\n"
   "π → π*: in C=C, C=O, C≡C; about 170-190 nm for an isolated C=C (ethene) and shifts to longer λ with conjugation (buta-1,3-diene 217 nm); "
   "intense.\n"
   "n → π*: lowest energy, about 270-300 nm, weak; in carbonyl compounds. Propanone (CH₃COCH₃) has σ, π and n electrons and can show all four."),
 L(29, 5, 198, "29.2", "Explain two types of atomic spectrum.",
   "An atomic spectrum arises when electrons of atoms move between energy levels; since levels are quantized, only definite wavelengths "
   "appear as lines (line spectrum).\n"
   "Emission spectrum: atoms are excited by heat or electric discharge; as electrons fall back to lower levels they emit photons of "
   "energy ΔE = hν, seen as bright coloured lines on a dark background (e.g. hydrogen's Lyman, Balmer, Paschen series).\n"
   "Absorption spectrum: white (continuous) light is passed through the cool gas; atoms absorb photons of exactly the energies needed to "
   "raise electrons to higher levels, giving dark lines on a continuous bright background.\n"
   "The dark absorption lines of an element are at the same wavelengths as its bright emission lines, so both identify the element."),
 L(29, 6, 198, "29.6", "How mass spectrometry is used to determine the isotopic mass and average atomic masses of elements? Explain giving an example.",
   "In a mass spectrometer the vaporized sample is ionized (electron bombardment), the ions are accelerated and then deflected by a "
   "magnetic field according to m/e, and the detector records each ion as a peak.\n"
   "The position of each peak gives the isotopic mass (m/e of the singly charged ion), and its height gives the relative abundance of "
   "that isotope.\n"
   "Average atomic mass = Σ(isotopic mass × % abundance)/100.\n"
   "Example, chlorine: peaks at m/e 35 (³⁵Cl, 34.97, 75.77%) and 37 (³⁷Cl, 36.97, 24.23%) in a ratio of about 3:1; "
   "average = (34.97 × 75.77 + 36.97 × 24.23)/100 = 35.45.", "hard"),
]
globals().update(split(ITEMS))
