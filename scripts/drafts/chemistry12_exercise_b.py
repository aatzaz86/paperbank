# -*- coding: utf-8 -*-
"""Class 12 Chemistry (Punjab) - the book's END-OF-CHAPTER EXERCISE, chapters 21-24. See chemistry12_exercise_helpers.py.
Exercise pages (printed): ch21 p. 82-84, ch22 p. 95-97, ch23 p. 112-114, ch24 p. 129-130.

Left out:
- MCQ 22.8 ("When phenol is treated with excess bromine water it gives m-bromophenol?"): the stem is garbled and only three
  options are printed (o- and p-bromophenol / 2,4-dibromophenol / 2,4,6-tribromophenol); impossible as printed
  (removed by the ALP anyway).

Book labelling / misprints fixed:
- Ch22 Q3 (CRQ) is numbered I, ii, iii, iv, v, vi in the book; kept as CRQ 22(a)-(f) (the ALP's CRQ "a", "d" = I, iv).
- Short 22(a): the book numbers the parts i, ii, iii, v (no iv); written as (i)-(iv).
- Short 22(c) is split into (i), (ii) and (iii) (the book has three parts; the ALP removes only c(ii)).
- Short 22(d): structure B is printed as CH3CH2C(CH3)2OH, which is C5H12O, not C4H10O; written as butan-2-ol, the one
  C4H10O alcohol missing from A-D (A = 2-methylpropan-2-ol, C = butan-1-ol, D = 2-methylpropan-1-ol). The structures
  are put into words.
- CRQ 24(b): the book repeats the heading "1,3,5-Tribromobenzene from benzene" over a sequence (HNO3/H2SO4, Cl2/FeCl3,
  Sn/HCl, NaNO2/HCl, H2O) that gives 3-chlorophenol; the wrong heading is dropped.
- MCQ 23.2 option "3-Pentanoacid" -> "3-pentanone"; MCQ 23.3 "carboxyl acid", "alchol", "Ethers" -> "carboxylic acid",
  "alcohol", "Ether"; MCQ 23.6 "hybridizalion" -> "hybridization"; MCQ 23.8 "Electron with drawing", "loan pairs" ->
  "Electron withdrawing", "lone pairs"; Short 23(c) "iodofrom" -> "iodoform"; Short 23(i) "3-hydroxypentanl" ->
  "3-hydroxypentanal" ("2-chlorobutanol" kept, answered as 2-chlorobutan-1-ol); Desc 23.6 "SOCl" -> "SOCl₂";
  MCQ 24.4 "if" -> "of"; MCQ 24.5 "areacts" -> "reacts"; MCQ 24.6 "hydrozine" -> "hydrazine"; MCQ 21.5 "Forwhich" ->
  "For which". MCQ 21.2 option (b) "Chloride > Bromide > Fluoride > Chloride" kept as printed (a wrong option anyway).
- MCQ 22.10: option (a) "Br₂ and NaOH" kept as printed (probably meant I₂/NaOH); the haloform reaction with NaOBr still
  picks out the CH3CH(OH)- group of propan-2-ol, so (a) is the answer.

Duplicates of the site bank (X): MCQ 22.6, MCQ 24.3, Short 24(a), 24(b), 24(e), Descriptive 21.7.
Not marked: Short 23(a) = bank ch22 short "How is ethanol converted into acetic acid?" (bank item is filed under ch22).

Topic vs ALP mismatches (honest sec used; rem is automatic):
- Removed topic, not named by the ALP (so "Not in 2027" anyway): CRQ 21(c) (21.5), Descriptive 21.5 (21.4),
  CRQ 22(b) (22.2), CRQ 22(f) (22.6.2), Descriptive 22.5 (22.6.2), Short 23(f) (23.8), Short 23(h) (23.3.2),
  MCQ 24.10 (24.5), Short 24(i) (24.4).
- Named by the ALP although its topic is live: CRQ 22(d) (22.4), Short 22(c)(ii) (22.4), Short 23(g) (23.6),
  CRQ 23(c) (23.4), Short 24(f) (24.1), Short 24(k) (24.6).
- The ALP lists ch22 SAQ "f", but the book's Q2 of ch22 ends at (e)."""
exec(open("scripts/drafts/chemistry12_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 21: Halogenoalkanes (exercise p. 82-84)
 M(21, 1, 82, "21.1", "Which of the following compounds is a primary halogenoalkane?",
   ["1-bromo-2,2-dimethylpropane", "2-bromo-3-methylbutane", "2-bromopropane", "2-bromo-2-methylpropane"], 0,
   "In (CH₃)₃C–CH₂Br the C–Br carbon is joined to only one other carbon, so it is primary."),
 M(21, 2, 82, "21.3", "The reactivity order of halogenoalkanes for a particular alkyl group is:",
   ["Fluoride > Chloride > Bromide > Iodide", "Chloride > Bromide > Fluoride > Chloride",
    "Iodide > Bromide > Chloride > Fluoride", "Bromide > Iodide > Chloride > Fluoride"], 2,
   "C–X bond strength falls from C–F to C–I, so iodides react fastest."),
 M(21, 3, 82, "21.3", "SN2 reactions can be best carried out with:",
   ["Primary halogenoalkanes", "Secondary halogenoalkanes", "Tertiary halogenoalkanes", "Halogenoarenes"], 0,
   "Backside attack is easiest at the least hindered (primary) carbon."),
 M(21, 4, 82, "21.3E", "Elimination bimolecular (E2) reactions involve:",
   ["First order kinetics", "Second order kinetics", "Third order kinetics", "Zero order kinetics"], 1,
   "E2 is one step involving both substrate and base: rate = k[RX][base]."),
 M(21, 5, 82, "21.3E", "For which mechanisms is the first step the same?",
   ["E1 and E2", "E2 and SN2", "SN1 and E2", "E1 and SN1"], 3,
   "Both E1 and SN1 begin with slow ionisation of the C–X bond to a carbocation."),
 M(21, 6, 83, "21.3", "Halogenoalkanes are considered to be very reactive compounds towards nucleophiles, because:",
   ["They have an electrophilic carbon", "They have an electrophilic carbon and a good leaving group",
    "They have an electrophilic carbon and a bad leaving group", "They have a nucleophilic carbon and a good leaving group"], 1,
   "The polar C–X bond makes the carbon δ+, and the halide ion leaves easily."),
 M(21, 7, 83, "21.3", "2-chloropropane will follow which mechanism when it reacts with aqueous KOH resulting in the formation of an alcohol?",
   ["SN1", "SN2", "Mixed SN1 and SN2", "E1"], 2,
   "Secondary halogenoalkanes react by both SN1 and SN2 pathways."),
 M(21, 8, 83, "21.3", "Which one of the following is not a nucleophile?",
   ["H₂O", "H₂S", "BF₃", "NH₃"], 2,
   "BF₃ has an empty orbital and no lone pair to donate; it is an electrophile (Lewis acid)."),
 M(21, 9, 83, "21.4", "When aqueous solutions of alkyl halides are reacted with AgNO₃, the most rapid precipitate formation occurs with:",
   ["fluoroalkane", "chloroalkane", "bromoalkane", "iodoalkane"], 3,
   "The C–I bond is weakest, so iodide ions are released (and AgI precipitates) fastest."),
 M(21, 10, 83, "21.3E", "The rate of E1 reaction depends upon:",
   ["The concentration of the substrate", "The concentration of the base",
    "The concentrations of substrate as well as base", "Neither the concentration of substrate nor the base"], 0,
   "The slow step is ionisation of the substrate alone: rate = k[RX]."),
 S(21, "a", 83, "21.3", "Why are halogenoalkanes known to be very reactive compounds?",
   "The C–X bond is polar (halogen more electronegative), so the carbon carries δ+ and is attacked by nucleophiles, "
   "and the halide ion is a good leaving group. Bases can also remove a β-hydrogen, so they undergo both substitution "
   "and elimination easily."),
 S(21, "b", 83, "21.3", "Why do fluoroalkanes rarely undergo nucleophilic substitution reactions?",
   "The C–F bond is very short and strong (about 485 kJ mol⁻¹), and F⁻ is a poor leaving group, so the bond is "
   "very hard to break even though it is the most polar C–X bond."),
 S(21, "c", 83, "21.3", "Why do primary halogenoalkanes undergo substitution reactions by SN2 mechanism?",
   "The C–X carbon of a primary halogenoalkane carries only one alkyl group, so it is not hindered and the nucleophile "
   "can attack from the back side in one step. A primary carbocation would also be very unstable, so the SN1 route is "
   "not favoured."),
 S(21, "d", 83, "21.3E", "Does 1-bromo-2,2-dimethylpropane undergo elimination reaction or not? Justify.",
   "No. In (CH₃)₃C–CH₂Br the carbon next to the C–Br carbon (the β-carbon) is a quaternary carbon with no hydrogen, "
   "so there is no β-hydrogen for a base to remove and no C=C can form (β-elimination is impossible)."),
 S(21, "e", 83, "21.3E", "Why do tertiary halogenoalkanes undergo elimination reaction by E1 mechanism?",
   "A tertiary halogenoalkane ionises easily to a stable tertiary carbocation (stabilised by the +I effect of three "
   "alkyl groups), while its crowded carbon blocks a one-step attack. The carbocation then loses a β-H⁺ to a base, "
   "giving an alkene in two steps (E1); the rate depends only on [RX]."),
 S(21, "f", 83, "21.3E", "Hydroxide ion is a good base as well as a good nucleophile. Justify.",
   "OH⁻ carries a negative charge and lone pairs. It can donate a lone pair to the δ+ carbon of C–X (nucleophile, "
   "substitution giving an alcohol, e.g. in aqueous NaOH), or accept a proton from a β-carbon (base, elimination "
   "giving an alkene, e.g. in hot ethanolic KOH)."),
 S(21, "g", 83, "21.5", "What is the role of iron chloride (FeCl₃) during the chlorination of benzene?",
   "FeCl₃ is a Lewis acid (halogen carrier) catalyst: Cl₂ + FeCl₃ → Cl⁺ + FeCl₄⁻. It polarises Cl₂ and produces the "
   "electrophile Cl⁺, which attacks the benzene ring in electrophilic substitution; FeCl₃ is regenerated."),
 S(21, "h", 83, "21.5", "Which among haloalkanes or haloarenes is more reactive towards nucleophiles?",
   "Haloalkanes. In haloarenes the lone pair of the halogen is delocalised into the benzene ring, giving the C–X bond "
   "partial double-bond character (stronger bond), and the electron-rich ring repels nucleophiles."),
 S(21, "i", 83, "21.4", "Write the equation for the reaction of 1-chloropropane with AgNO₃.",
   "In aqueous ethanol the chloroalkane is slowly hydrolysed and the chloride precipitates as white AgCl:\n"
   "CH₃CH₂CH₂Cl + H₂O → CH₃CH₂CH₂OH + H⁺ + Cl⁻;  Ag⁺(aq) + Cl⁻(aq) → AgCl(s) (white)\n"
   "Overall: CH₃CH₂CH₂Cl + AgNO₃ + H₂O → CH₃CH₂CH₂OH + AgCl↓ + HNO₃"),
 C(21, "a", 84, "21.3", "Predict the mechanism which the chloroalkane will adopt while giving nucleophilic substitution reactions.",
   "It depends on the class of the chloroalkane: a primary chloroalkane (e.g. CH₃CH₂Cl) reacts by SN2 (one step, "
   "backside attack, rate = k[RCl][Nu⁻]); a tertiary chloroalkane reacts by SN1 through a stable carbocation "
   "(rate = k[RCl]); a secondary one can follow both."),
 C(21, "b", 84, "21.3E", "Why do nucleophilic substitution and elimination reactions of haloalkanes proceed together under similar conditions?",
   "The attacking species (OH⁻, CN⁻, RO⁻) is both a nucleophile and a base. It can attack the δ+ carbon (substitution) "
   "or remove a β-hydrogen (elimination) at the same time, so both products form; aqueous solvent and lower temperature "
   "favour substitution, ethanolic solvent and heat favour elimination."),
 C(21, "c", 84, "21.5", "It is difficult for chlorobenzene to undergo nucleophilic substitution reactions but it is easier for it to undergo electrophilic substitution reactions. Give reasons.",
   "A lone pair on Cl is delocalised into the ring, so the C–Cl bond gets partial double-bond character and is hard to "
   "break; the π-electron cloud of the ring also repels nucleophiles. The same ring is rich in π electrons, so it readily "
   "attracts electrophiles (e.g. NO₂⁺, Cl⁺) and undergoes electrophilic substitution (Cl directs to 2- and 4-positions)."),
 C(21, "d", 84, "21.3E", "Differentiate between E2 and E1 reactions. Draw a table for your response.",
   "E2: one step (concerted); rate = k[RX][base], second order; favoured by primary RX and strong, concentrated base; "
   "no carbocation, no rearrangement.\n"
   "E1: two steps (ionisation then loss of H⁺); rate = k[RX], first order; favoured by tertiary RX and weak base/polar "
   "solvent; carbocation intermediate, may rearrange."),
 C(21, "e", 84, "21.4", "Why does CH₃–CH₂–I give a precipitate with aqueous silver nitrate earlier than CH₃–CH₂–Cl?",
   "The C–I bond (about 228 kJ mol⁻¹) is much weaker than the C–Cl bond (about 346 kJ mol⁻¹), so iodoethane is hydrolysed "
   "faster and releases I⁻ sooner; yellow AgI therefore appears before white AgCl."),
 L(21, 4, 84, "21.1P", "Describe how substitution of alcohol with following reagents helps to synthesize halogenoalkanes: "
   "(i) KBr with H₂SO₄ (ii) SOCl₂/pyridine (iii) PCl₃ (iv) PCl₅",
   "The –OH group of an alcohol is replaced by a halogen atom.\n"
   "(i) KBr + conc. H₂SO₄ make HBr in the flask, which substitutes on warming: KBr + H₂SO₄ → KHSO₄ + HBr; "
   "CH₃CH₂OH + HBr → CH₃CH₂Br + H₂O.\n"
   "(ii) Thionyl chloride with pyridine (absorbs HCl): CH₃CH₂OH + SOCl₂ → CH₃CH₂Cl + SO₂↑ + HCl↑. Both by-products are "
   "gases, so the chloroalkane is obtained pure.\n"
   "(iii) Phosphorus trichloride (warm): 3CH₃CH₂OH + PCl₃ → 3CH₃CH₂Cl + H₃PO₃ (PBr₃/PI₃, made from red P and Br₂/I₂, "
   "give bromo- and iodoalkanes the same way).\n"
   "(iv) Phosphorus pentachloride at room temperature: CH₃CH₂OH + PCl₅ → CH₃CH₂Cl + POCl₃ + HCl (steamy fumes of HCl; "
   "also a test for –OH)."),
 L(21, 5, 84, "21.4", "Describe nucleophilic substitution reactions of halogenoalkanes starting from bromoethane with the following "
   "reagents: (i) aqueous NaOH (ii) ethanolic KCN (iii) ethanolic NH₃",
   "In each case the nucleophile attacks the δ+ carbon of C–Br and Br⁻ leaves (bromoethane is primary, so SN2).\n"
   "(i) Warm aqueous NaOH (hydrolysis) gives ethanol: CH₃CH₂Br + NaOH(aq) → CH₃CH₂OH + NaBr.\n"
   "(ii) KCN in ethanol, heated under reflux, gives propanenitrile; the carbon chain grows by one C: "
   "CH₃CH₂Br + KCN → CH₃CH₂CN + KBr. (Hydrolysis of the nitrile gives propanoic acid; reduction gives propylamine.)\n"
   "(iii) Excess NH₃ in ethanol, heated in a sealed tube, gives ethylamine: CH₃CH₂Br + NH₃ → CH₃CH₂NH₃⁺Br⁻; "
   "CH₃CH₂NH₃⁺Br⁻ + NH₃ → CH₃CH₂NH₂ + NH₄Br. With excess bromoethane, secondary/tertiary amines and a quaternary salt form."),
 L(21, 6, 84, "21.5", "Compare the reactivity of halogenoalkanes and halogenoarenes using chloroethane and chlorobenzene as examples.",
   "Chloroethane: the C–Cl bond is polar, the carbon is δ+ and sp³, and Cl⁻ leaves easily. So it undergoes nucleophilic "
   "substitution, e.g. CH₃CH₂Cl + NaOH(aq) → CH₃CH₂OH + NaCl (warm), and elimination with hot ethanolic KOH "
   "(→ CH₂=CH₂). With water it is hydrolysed slowly (days at 100 °C).\n"
   "Chlorobenzene: a lone pair on Cl overlaps with the π system of the ring, so the C–Cl bond has partial double-bond "
   "character, is shorter and stronger; the carbon is sp²; the π electron cloud repels nucleophiles. It does not react "
   "with NaOH(aq) or water under normal conditions (only at about 350 °C and high pressure → phenol), gives no "
   "elimination and no precipitate with AgNO₃.\n"
   "Chlorobenzene instead undergoes electrophilic substitution of the ring (Cl is 2,4-directing).\n"
   "Conclusion: halogenoalkanes are far more reactive towards nucleophiles than halogenoarenes."),
 X("Descriptive", 21, 7, "21.3", "Describe the SN1 and SN2 mechanisms of nucleophilic substitution in halogenoalkanes."),

 # ---- Chapter 22: Hydroxy Compounds (exercise p. 95-97)
 M(22, 1, 95, "22.4", "Which compound can be oxidised to form (CH₃)₂CHCOCH₃?",
   ["2-methylpropan-1-ol", "2,2-dimethylpropanol", "2-methylbutan-2-ol", "3-methylbutan-2-ol"], 3,
   "(CH₃)₂CHCOCH₃ is 3-methylbutan-2-one, the ketone from the secondary alcohol (CH₃)₂CHCH(OH)CH₃."),
 M(22, 2, 95, "22.4", "Which alcohol forms a mixture of alkenes when dehydrated?",
   ["propan-1-ol", "propan-2-ol", "pentan-1-ol", "pentan-2-ol"], 3,
   "Pentan-2-ol can lose H from C1 or C3, giving pent-1-ene and pent-2-ene (cis and trans)."),
 M(22, 3, 95, "22.4", "Which alcohol can be oxidised by acidified potassium dichromate(VI) but cannot be dehydrated by heating with concentrated sulfuric acid?",
   ["2,3-dimethylbutan-2-ol", "2,2-dimethylpropan-1-ol", "2-methylpropan-2-ol", "pentan-3-ol"], 1,
   "(CH₃)₃CCH₂OH is primary (oxidisable) but its β-carbon has no hydrogen, so no alkene can form."),
 M(22, 4, 95, "22.3", "Which one of the following mechanisms is not involved in the reaction sequence below?\n"
   "CH₃CH₃ → CH₃CH₂Cl → CH₃CH₂OH → CH₂=CH₂ → CH₃CH₂Br",
   ["electrophilic addition", "electrophilic substitution", "nucleophilic substitution", "free-radical substitution"], 1,
   "Steps: free-radical substitution, nucleophilic substitution, elimination, electrophilic addition; no electrophilic substitution."),
 M(22, 5, 95, "22.4", "Which one of the following does not represent an oxidation?",
   ["ethanal → ethanol", "propan-1-ol → propanal", "propan-2-ol → propanone", "ethanol → ethanoic acid"], 0,
   "Ethanal → ethanol adds hydrogen: it is a reduction."),
 X("MCQ", 22, 6, "22.4", "Dehydration of alcohols is an example of:"),
 M(22, 7, 95, "22.6.2", "Bromine reacts with phenol and its orange colour is decolourised. Which coloured precipitate is formed?",
   ["white precipitate", "pink precipitate", "blue precipitate", "black precipitate"], 0,
   "Bromine water gives a white precipitate of 2,4,6-tribromophenol."),
 M(22, 9, 95, "22.4", "What are the correct reagents for the conversion below?\nCH₃CH₂CH(OH)CH₃ → CH₃CH₂CHBrCH₃",
   ["Br₂ and H₂SO₄", "Br₂ and NaOH", "NaBr and H₂SO₄", "NaBr and NaOH"], 2,
   "NaBr + conc. H₂SO₄ produce HBr, which substitutes Br for –OH."),
 M(22, 10, 95, "22.4", "Give a chemical test used in distinguishing propan-1-ol and propan-2-ol.",
   ["Br₂ and NaOH", "SOCl₂", "Acidified K₂Cr₂O₇", "NaOH(aq)"], 0,
   "Halogen/NaOH gives the haloform reaction only with the CH₃CH(OH)– group of propan-2-ol; K₂Cr₂O₇ turns green with both."),
 S(22, "a", 96, "22.4", "Six alcohols are given below:\n(i) butan-2-ol (ii) ethane-1,2-diol (iii) 2-methylpentan-3-ol "
   "(iv) 2-methylpropan-2-ol (v) propan-1-ol (vi) propan-2-ol\n"
   "(i) Which alcohol is an example of a tertiary alcohol?\n(ii) Which alcohol is an example of an alcohol that can be oxidized to a carboxylic acid?\n"
   "(iii) Which alcohol is an example of an alcohol that can be oxidized to a ketone?\n(iv) Which alcohol can't change the colour of acidified potassium dichromate?",
   "(i) 2-methylpropan-2-ol, (CH₃)₃COH.\n(ii) Propan-1-ol (primary) → propanoic acid (ethane-1,2-diol, with two primary "
   "–OH groups, is also oxidised).\n(iii) Butan-2-ol → butanone (also propan-2-ol → propanone, 2-methylpentan-3-ol → "
   "2-methylpentan-3-one).\n(iv) 2-methylpropan-2-ol: a tertiary alcohol has no H on the C–OH carbon, so the orange "
   "dichromate stays orange."),
 S(22, "b", 96, "22.6.2", "Phenylamine reacts with HNO₂(aq) at 4 °C to form compound P. Compound P reacts with phenol under alkaline "
   "conditions at 4 °C. The product of this reaction is acidified, forming azo compound Q. (i) Draw the structures of "
   "compounds P and Q. (ii) Circle the azo group on your structure. (iii) State one use of an azo compound such as Q.",
   "(i) P = benzenediazonium chloride, C₆H₅–N⁺≡N Cl⁻ (C₆H₅NH₂ + HNO₂ + HCl → C₆H₅N₂⁺Cl⁻ + 2H₂O). Q = 4-hydroxyazobenzene "
   "(4-(phenylazo)phenol), C₆H₅–N=N–C₆H₄–OH (OH at position 4).\n(ii) The azo group is the –N=N– link between the two rings.\n"
   "(iii) Azo compounds are coloured and are used as dyes (e.g. for fabrics, food colouring) and as indicators (e.g. methyl orange)."),
 S(22, "c", 96, "22.3", "Cyclohexane can be converted into cyclohexene via a three-stage synthesis: cyclohexane → (stage 1, Cl₂) "
   "compound A → (stage 2) cyclohexanol → (stage 3) cyclohexene.\n(i) In stage 1, cyclohexane reacts with chlorine to form the organic product, compound A. Show the structure of compound A.",
   "A is chlorocyclohexane, C₆H₁₁Cl (a six-membered ring with one Cl on a ring carbon), formed by free-radical "
   "substitution in UV light: C₆H₁₂ + Cl₂ → C₆H₁₁Cl + HCl. (Stage 2: warm with aqueous NaOH gives cyclohexanol.)",
   sub="(i)"),
 S(22, "c", 96, "22.4", "Cyclohexane can be converted into cyclohexene via a three-stage synthesis: cyclohexane → (stage 1, Cl₂) "
   "compound A → (stage 2) cyclohexanol → (stage 3) cyclohexene.\n(ii) Stage 3 involves the dehydration of an alcohol. State a suitable reagent for dehydrating an alcohol.",
   "Concentrated H₂SO₄ (or conc. H₃PO₄) and heat (about 170 °C), or pass the vapour over heated Al₂O₃ (about 350 °C).",
   sub="(ii)"),
 S(22, "c", 96, "22.4", "Cyclohexane can be converted into cyclohexene via a three-stage synthesis: cyclohexane → (stage 1, Cl₂) "
   "compound A → (stage 2) cyclohexanol → (stage 3) cyclohexene.\n(iii) Write a balanced equation for the dehydration of cyclohexanol, C₆H₁₁OH.",
   "C₆H₁₁OH → C₆H₁₀ + H₂O (conc. H₂SO₄ or H₃PO₄, heat; or Al₂O₃, heat); the product is cyclohexene.",
   sub="(iii)"),
 S(22, "d", 96, "22.4", "There are four structurally isomeric alcohols of molecular formula C₄H₁₀O. A = (CH₃)₃C–OH, "
   "B = CH₃CH₂CH(OH)CH₃, C = CH₃CH₂CH₂CH₂OH and D = (CH₃)₂CHCH₂OH.\n(i) Identify the type of alcohol represented by A and by B.\n"
   "(ii) Give the name of alcohol A.\n(iii) Select one of the alcohols A, B, C or D which will, on oxidation, produce an aldehyde. "
   "Give the structural formula of the aldehyde produced by this reaction.\n(iv) All the alcohols A, B, C and D may be readily dehydrated. "
   "Explain what is meant by the term dehydration. State the type of compound formed by dehydration of alcohols.\n"
   "(v) Suggest suitable reagent(s) and condition(s) for the dehydration of alcohols.",
   "(i) A is a tertiary alcohol; B is a secondary alcohol.\n(ii) A = 2-methylpropan-2-ol.\n(iii) C (butan-1-ol) gives "
   "butanal, CH₃CH₂CH₂CHO (or D gives 2-methylpropanal, (CH₃)₂CHCHO), distilled off as it forms with acidified K₂Cr₂O₇.\n"
   "(iv) Dehydration is the removal of a water molecule (–OH and an H from the next carbon) from a molecule; alcohols "
   "give alkenes.\n(v) Heat with excess conc. H₂SO₄ at about 170 °C (or conc. H₃PO₄), or pass the vapour over heated "
   "Al₂O₃ at about 350 °C."),
 S(22, "e", 97, "22.4", "Select one of the alcohols A, B, C or D (A = (CH₃)₃C–OH, B = CH₃CH₂CH(OH)CH₃, C = CH₃CH₂CH₂CH₂OH, "
   "D = (CH₃)₂CHCH₂OH) which, on dehydration, would give a single product. Draw the structural formula of this product.",
   "A, 2-methylpropan-2-ol: all its β-hydrogens are equivalent, so it gives only 2-methylpropene, CH₂=C(CH₃)₂. "
   "(D also gives 2-methylpropene and C gives but-1-ene; B gives a mixture of but-1-ene and but-2-ene.)"),
 C(22, "a", 97, "22.6.2", "Why is nitration of phenol easier than that of benzene? Which product is formed when phenol is nitrated with conc. HNO₃ at room temperature?",
   "A lone pair on the O of –OH is delocalised into the ring, raising its electron density (especially at 2-, 4- and "
   "6-positions), so the ring is activated and attacked by electrophiles more easily than benzene. Dilute HNO₃ at room "
   "temperature gives a mixture of 2-nitrophenol and 4-nitrophenol; concentrated HNO₃ gives 2,4,6-trinitrophenol "
   "(picric acid)."),
 C(22, "b", 97, "22.2", "Sodium hydroxide reacts with phenol but not with ethanol. Give reason.",
   "Phenol is a weak acid (pKa about 10) because the negative charge of the phenoxide ion is delocalised into the "
   "benzene ring, so it neutralises NaOH: C₆H₅OH + NaOH → C₆H₅O⁻Na⁺ + H₂O. Ethanol (pKa about 16) is a weaker acid "
   "than water; the +I effect of the ethyl group destabilises the ethoxide ion, so it does not react with NaOH."),
 C(22, "c", 97, "22.4", "Give reactions of methanol with SOCl₂ and PCl₅.",
   "CH₃OH + SOCl₂ → CH₃Cl + SO₂ + HCl (chloromethane, with pyridine)\nCH₃OH + PCl₅ → CH₃Cl + POCl₃ + HCl"),
 C(22, "d", 97, "22.4", "How can propanol be converted into propanal?",
   "Warm propan-1-ol with acidified potassium dichromate(VI) (K₂Cr₂O₇/dil. H₂SO₄) and distil off the propanal as it forms, "
   "so it is not further oxidised to propanoic acid:\nCH₃CH₂CH₂OH + [O] → CH₃CH₂CHO + H₂O (orange → green)."),
 C(22, "e", 97, "22.4", "Write down the reactions for the substitution of each of Cl, Br and I for –OH in 2-propanol.",
   "(CH₃)₂CHOH + HCl (conc., ZnCl₂) → (CH₃)₂CHCl + H₂O (or with PCl₅ / SOCl₂)\n"
   "(CH₃)₂CHOH + HBr (KBr + conc. H₂SO₄) → (CH₃)₂CHBr + H₂O\n"
   "3(CH₃)₂CHOH + PI₃ (red P + I₂) → 3(CH₃)₂CHI + H₃PO₃"),
 C(22, "f", 97, "22.6.2", "Construct a reaction for the preparation of nitro-substituted naphthol. Is a single product produced? Explain.",
   "Like phenol, naphthol is nitrated by dilute HNO₃ at room temperature, e.g. naphthalen-2-ol + HNO₃ → "
   "1-nitronaphthalen-2-ol + H₂O. A single product is not guaranteed: the –OH group activates and directs to more than "
   "one ring position (ortho/para-type positions), so a mixture of isomeric nitronaphthols forms, as phenol gives both "
   "2- and 4-nitrophenol."),
 L(22, 4, 97, "22.2", "Explain the acidity of phenol.",
   "Phenol ionises slightly in water: C₆H₅OH + H₂O ⇌ C₆H₅O⁻ + H₃O⁺ (Ka about 1.3 × 10⁻¹⁰, pKa about 10); it is a weak "
   "acid, more acidic than water and ethanol, less acidic than carboxylic acids.\n"
   "Reason: a lone pair on the O atom of the phenoxide ion overlaps with the π electrons of the ring, so the negative "
   "charge is delocalised over the ring (2-, 4-, 6-positions). The phenoxide ion is stabilised, so the equilibrium lies "
   "further to the right than for water or ethanol.\n"
   "Evidence: phenol reacts with sodium, 2C₆H₅OH + 2Na → 2C₆H₅O⁻Na⁺ + H₂, and with NaOH, C₆H₅OH + NaOH → C₆H₅O⁻Na⁺ + H₂O, "
   "but not with carbonates (it cannot release CO₂ from Na₂CO₃), showing it is weaker than carbonic acid.\n"
   "Electron-withdrawing groups (e.g. –NO₂) increase its acidity; electron-donating groups (–CH₃) decrease it."),
 L(22, 5, 97, "22.6.2", "Explain why the reagents and conditions for the nitration and bromination of phenol are different from those for benzene.",
   "In phenol a lone pair on the oxygen of –OH is delocalised into the benzene ring. This raises the electron density "
   "of the ring, especially at the 2-, 4- and 6-positions, so the ring is strongly activated and attracts electrophiles "
   "much more easily than benzene.\n"
   "Nitration: benzene needs a mixture of conc. HNO₃ and conc. H₂SO₄ at about 55 °C to make NO₂⁺; phenol reacts with "
   "dilute HNO₃ at room temperature, giving 2-nitrophenol and 4-nitrophenol (conc. HNO₃ gives 2,4,6-trinitrophenol).\n"
   "Bromination: benzene needs pure Br₂ with a halogen carrier (FeBr₃) and gives only bromobenzene; phenol decolourises "
   "bromine water at room temperature without a catalyst, giving a white precipitate of 2,4,6-tribromophenol: "
   "C₆H₅OH + 3Br₂ → C₆H₂Br₃OH + 3HBr.\n"
   "So milder reagents and conditions are enough for phenol, and multiple substitution occurs."),
 L(22, 6, 97, "22.6.1", "Describe how phenylamine can be converted into phenol, including reagents and conditions.",
   "Step 1 (diazotisation): phenylamine is dissolved in dilute HCl and cooled below 10 °C (0-5 °C); cold aqueous NaNO₂ "
   "is added. Nitrous acid formed in situ (NaNO₂ + HCl → HNO₂ + NaCl) converts it to benzenediazonium chloride:\n"
   "C₆H₅NH₂ + HNO₂ + HCl → C₆H₅N₂⁺Cl⁻ + 2H₂O.\n"
   "The low temperature is needed because the diazonium salt decomposes above about 10 °C.\n"
   "Step 2 (hydrolysis): the solution of the diazonium salt is warmed (to about 50 °C) with water; nitrogen gas is "
   "evolved and phenol forms:\nC₆H₅N₂⁺Cl⁻ + H₂O → C₆H₅OH + N₂ + HCl.\n"
   "Phenol is then separated (e.g. by steam distillation)."),
 L(22, 7, 97, "22.2", "Explain why ethanol is less acidic than water, but water is less acidic than phenol.",
   "Acid strength depends on the stability of the anion formed when O–H loses H⁺.\n"
   "Ethanol: CH₃CH₂OH ⇌ CH₃CH₂O⁻ + H⁺ (pKa about 16). The ethyl group pushes electrons (+I effect) onto the O atom, "
   "increasing the negative charge on the ethoxide ion and destabilising it, so ethanol ionises less than water.\n"
   "Water: H₂O ⇌ OH⁻ + H⁺ (pKa about 14-15.7); OH⁻ has no electron-donating group, the charge stays on O.\n"
   "Phenol: C₆H₅OH ⇌ C₆H₅O⁻ + H⁺ (pKa about 10). The negative charge of the phenoxide ion is delocalised into the "
   "benzene ring, which stabilises it, so phenol ionises more than water.\n"
   "Order of acidity: ethanol < water < phenol. Evidence: sodium reacts with all three, but only phenol reacts with "
   "NaOH(aq)."),

 # ---- Chapter 23: Carbonyl Compounds and Carboxylic Acids (exercise p. 112-114)
 M(23, 1, 112, "23.1", "Ketones are prepared by the oxidation of ______ alcohols:",
   ["Primary", "Secondary", "Tertiary", "Quaternary"], 1,
   "Oxidation of a secondary alcohol (R₂CHOH) gives a ketone (R₂C=O)."),
 M(23, 2, 112, "23.3.2", "Which of the following will not give the iodoform test?",
   ["Acetaldehyde", "2-pentanone", "3-pentanone", "Acetone"], 2,
   "3-pentanone (CH₃CH₂COCH₂CH₃) has no CH₃CO– group."),
 M(23, 3, 112, "23.5", "When a carboxylic acid reacts with an alcohol, the product is an:",
   ["Ether", "Ester", "Anhydride", "Amide"], 1,
   "Esterification: RCOOH + R'OH ⇌ RCOOR' + H₂O (conc. H₂SO₄)."),
 M(23, 4, 113, "23.5", "Carboxylic acids react with carbonates to produce ______ gas.",
   ["H₂", "CO", "CO₂", "CH₄"], 2,
   "2RCOOH + Na₂CO₃ → 2RCOONa + H₂O + CO₂ (effervescence)."),
 M(23, 5, 113, "23.1", "Which type of alcohols produces aldehydes?",
   ["Primary", "Secondary", "Tertiary", "both primary and secondary"], 0,
   "Mild oxidation of a primary alcohol (RCH₂OH) gives an aldehyde (RCHO)."),
 M(23, 6, 113, "23.3.1", "The hybridization of the oxygen of the carbonyl group is:",
   ["sp", "sp²", "sp³", "dsp²"], 1,
   "The O of C=O has one σ bond, two lone pairs in sp² orbitals and one π bond."),
 M(23, 7, 113, "23.5", "Which is the main product of the reaction between acetic acid and PCl₅?",
   ["CH₃–Cl", "CH₃COCl", "HCl", "POCl₃"], 1,
   "CH₃COOH + PCl₅ → CH₃COCl + POCl₃ + HCl; the organic product is ethanoyl chloride."),
 M(23, 8, 113, "23.6", "The acidic character of a chlorine-substituted carboxylic acid is higher because chlorine is:",
   ["Electropositive", "Electron withdrawing due to –I", "Electron donating due to +I", "having three lone pairs"], 1,
   "Cl withdraws electrons and spreads the charge of the carboxylate ion, stabilising it."),
 M(23, 9, 113, "23.5", "When formic acid is oxidized, which of the following is formed?",
   ["water", "carbon dioxide", "carbon dioxide and water", "carbon monoxide"], 2,
   "HCOOH + [O] → CO₂ + H₂O (it still has an aldehyde-like H)."),
 M(23, 10, 113, "23.8", "The mechanism by which acyl chlorides react with alcohols is:",
   ["Addition", "Elimination", "Addition-elimination", "Substitution"], 2,
   "The alcohol adds to the C=O, then HCl is eliminated: nucleophilic addition-elimination."),
 S(23, "a", 113, "23.4", "How is ethanol converted to acetic acid?",
   "Heat ethanol under reflux with excess acidified potassium dichromate(VI) (K₂Cr₂O₇/dil. H₂SO₄); it is oxidised through "
   "ethanal to ethanoic acid (orange → green):\nCH₃CH₂OH + 2[O] → CH₃COOH + H₂O"),
 S(23, "b", 113, "23.3.1", "Give the mechanism for the reduction of ethanal with NaBH₄.",
   "NaBH₄ supplies hydride ions (H⁻). Step 1: H⁻ attacks the δ+ carbonyl carbon and the π electrons move onto O, giving "
   "the alkoxide CH₃CH₂O⁻. Step 2: the alkoxide takes H⁺ from water (or dilute acid), giving ethanol:\n"
   "CH₃CHO + 2[H] → CH₃CH₂OH (nucleophilic addition)."),
 S(23, "c", 113, "23.3.2", "What is the iodoform reaction?",
   "Compounds with a CH₃CO– group (or CH₃CH(OH)– group, oxidised to it) warmed with iodine and aqueous NaOH give a yellow "
   "precipitate of triiodomethane (iodoform, CHI₃) with an antiseptic smell: CH₃COR + 3I₂ + 4NaOH → CHI₃ + RCOONa + 3NaI "
   "+ 3H₂O. It is a test for methyl ketones, ethanal and such alcohols."),
 S(23, "d", 113, "23.5", "Methanoic acid can be oxidized but other carboxylic acids cannot. Why?",
   "Methanoic acid, H–COOH, has a hydrogen atom on the carbonyl carbon (an aldehyde-like –CHO group), so oxidising agents "
   "(acidified KMnO₄, Tollens' or Fehling's reagent) oxidise it to CO₂ and H₂O. Other acids (RCOOH) have a C–C bond "
   "there instead, which is not oxidised."),
 S(23, "e", 113, "23.6", "Explain the influence of chlorine substitution on the acidity of carboxylic acids.",
   "Chlorine is electronegative and withdraws electrons (–I effect), which spreads the negative charge of the "
   "carboxylate ion and stabilises it, so acidity increases. More Cl atoms and Cl closer to –COOH give stronger acids: "
   "CH₃COOH < ClCH₂COOH < Cl₂CHCOOH < Cl₃CCOOH."),
 S(23, "f", 113, "23.8", "Give the reaction of an acyl chloride with phenol.",
   "Ethanoyl chloride reacts with phenol (in the presence of a base, e.g. NaOH or pyridine) to give the ester phenyl "
   "ethanoate and HCl:\nCH₃COCl + C₆H₅OH → CH₃COOC₆H₅ + HCl"),
 S(23, "g", 113, "23.6", "Explain why a carboxylic acid is more acidic than ethanol.",
   "In the carboxylate ion RCOO⁻ the negative charge is delocalised over two oxygen atoms (resonance), so it is stable "
   "and the acid ionises readily (pKa about 4.8 for ethanoic acid). In the ethoxide ion the charge stays on one O and the "
   "+I effect of the ethyl group destabilises it (pKa about 16)."),
 S(23, "h", 113, "23.3.2", "Give the reaction of methanal with Tollens' reagent.",
   "Warming methanal with Tollens' reagent (ammoniacal silver nitrate) gives a silver mirror; methanal is oxidised to "
   "methanoate (and further to carbonate):\nHCHO + 2[Ag(NH₃)₂]⁺ + 3OH⁻ → HCOO⁻ + 2Ag↓ + 4NH₃ + 2H₂O"),
 S(23, "i", 113, "23.1", "Write down the structural formulae of the following compounds: (i) 2-methylhexanal "
   "(ii) 2-methyl-3-pentanone (iii) 3-hydroxypentanal (iv) 4-nitro-2-pentanone (v) 2-chlorobutanol",
   "(i) CH₃CH₂CH₂CH₂CH(CH₃)CHO\n(ii) (CH₃)₂CHCOCH₂CH₃\n(iii) CH₃CH₂CH(OH)CH₂CHO\n(iv) CH₃COCH₂CH(NO₂)CH₃\n"
   "(v) CH₃CH₂CHClCH₂OH (2-chlorobutan-1-ol)"),
 C(23, "a", 114, "23.3.1", "Write down the equation for the reaction of CH₃CH₂CHO with LiAlH₄ (dry ether).",
   "LiAlH₄ in dry ether (then dilute acid) reduces propanal to propan-1-ol:\nCH₃CH₂CHO + 2[H] → CH₃CH₂CH₂OH"),
 C(23, "b", 114, "23.4", "An alcohol, C₄H₁₀O, undergoes oxidation to form a carboxylic acid, C₄H₈O₂. Give a chemical equation along with conditions.",
   "A primary alcohol is needed, e.g. butan-1-ol, heated under reflux with excess acidified K₂Cr₂O₇ (dil. H₂SO₄):\n"
   "CH₃CH₂CH₂CH₂OH + 2[O] → CH₃CH₂CH₂COOH + H₂O (butanoic acid; orange → green). "
   "(2-methylpropan-1-ol gives 2-methylpropanoic acid in the same way.)"),
 C(23, "c", 114, "23.4", "Write the structures of all the isomeric alcohols with formula C₄H₁₀O. Give their systematic names. "
   "Which one of them forms the above carboxylic acid? Explain why the others do not.",
   "CH₃CH₂CH₂CH₂OH butan-1-ol (1°); CH₃CH₂CH(OH)CH₃ butan-2-ol (2°); (CH₃)₂CHCH₂OH 2-methylpropan-1-ol (1°); "
   "(CH₃)₃COH 2-methylpropan-2-ol (3°). Butan-1-ol gives butanoic acid (2-methylpropan-1-ol gives the isomeric "
   "2-methylpropanoic acid). Only primary alcohols (–CH₂OH) oxidise to acids; butan-2-ol stops at the ketone butanone "
   "and 2-methylpropan-2-ol has no H on the C–OH carbon, so it is not oxidised."),
 C(23, "d", 114, "23.5", "Propanoic acid can be reduced to propan-1-ol by reduction with LiAlH₄. Give a balanced chemical equation. "
   "Can we use NaBH₄ for this reaction? If not, give reason.",
   "CH₃CH₂COOH + 4[H] → CH₃CH₂CH₂OH + H₂O (LiAlH₄ in dry ether, then dilute acid). NaBH₄ cannot be used: it is a milder "
   "hydride donor and the carboxyl carbon (or the carboxylate ion it forms) is not electrophilic enough, so it reduces "
   "aldehydes and ketones but not carboxylic acids."),
 L(23, 4, 114, "23.1", "What are aldehydes and ketones? Give the preparation of each.",
   "Aldehydes and ketones are carbonyl compounds (contain C=O). In aldehydes the carbonyl carbon carries at least one H "
   "(R–CHO, e.g. ethanal CH₃CHO); in ketones it is joined to two carbon groups (R–CO–R', e.g. propanone CH₃COCH₃).\n"
   "Preparation of aldehydes: oxidation of a primary alcohol with acidified K₂Cr₂O₇, distilling the aldehyde off as it "
   "forms so that it is not oxidised further: CH₃CH₂OH + [O] → CH₃CHO + H₂O (orange → green). (Also ozonolysis of "
   "alkenes, e.g. RCH=CHR → 2RCHO.)\n"
   "Preparation of ketones: oxidation of a secondary alcohol with acidified K₂Cr₂O₇ (heat under reflux; ketones are not "
   "oxidised further): CH₃CH(OH)CH₃ + [O] → CH₃COCH₃ + H₂O.\n"
   "Industrially, ethanal is made by catalytic oxidation of ethene and propanone from propan-2-ol (or cumene)."),
 L(23, 5, 114, "23.4", "Give four methods for the preparation of carboxylic acids.",
   "1. Oxidation of primary alcohols: heat under reflux with excess acidified K₂Cr₂O₇ or KMnO₄: "
   "CH₃CH₂OH + 2[O] → CH₃COOH + H₂O.\n"
   "2. Oxidation of aldehydes: CH₃CHO + [O] → CH₃COOH (acidified K₂Cr₂O₇, reflux).\n"
   "3. Hydrolysis of nitriles: heat under reflux with dilute acid: CH₃CN + 2H₂O + HCl → CH₃COOH + NH₄Cl (with alkali the "
   "salt forms, then acidify).\n"
   "4. Oxidation of alkylbenzenes: heat with alkaline KMnO₄, then acidify: C₆H₅CH₃ + 3[O] → C₆H₅COOH + H₂O (benzoic acid).\n"
   "Also: hydrolysis of esters, RCOOR' + H₂O ⇌ RCOOH + R'OH (dilute acid, heat)."),
 L(23, 6, 114, "23.5", "How does ethanoic acid react with: (i) NaOH (ii) ethanol (iii) SOCl₂ (iv) PCl₅?",
   "(i) Neutralisation, forming a salt and water: CH₃COOH + NaOH → CH₃COONa + H₂O (sodium ethanoate).\n"
   "(ii) Esterification: warm with ethanol and a few drops of conc. H₂SO₄ (catalyst); the reaction is reversible: "
   "CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O (ethyl ethanoate, fruity smell).\n"
   "(iii) Thionyl chloride gives ethanoyl chloride; the by-products are gases: CH₃COOH + SOCl₂ → CH₃COCl + SO₂ + HCl.\n"
   "(iv) PCl₅ at room temperature gives ethanoyl chloride with steamy fumes of HCl: CH₃COOH + PCl₅ → CH₃COCl + POCl₃ + HCl.\n"
   "In (iii) and (iv) the –OH of the carboxyl group is replaced by –Cl."),
 L(23, 7, 114, "23.3.1", "Give the mechanisms of the reactions of carbonyl compounds with: (i) HCN (ii) NaBH₄",
   "Both are nucleophilic additions to the polar C=O (δ+ C, δ− O).\n"
   "(i) HCN (with a little KCN or NaOH to supply CN⁻): step 1, CN⁻ attacks the δ+ carbonyl carbon, the π electrons move to "
   "O and an alkoxide ion forms, CH₃CH(O⁻)CN (slow step); step 2, the alkoxide takes H⁺ from HCN (regenerating CN⁻), giving "
   "the hydroxynitrile: CH₃CHO + HCN → CH₃CH(OH)CN (2-hydroxypropanenitrile). Ketones react the same way, e.g. propanone "
   "→ 2-hydroxy-2-methylpropanenitrile.\n"
   "(ii) NaBH₄ (in water or methanol) supplies H⁻: step 1, H⁻ attacks the δ+ carbon giving an alkoxide ion; step 2, the "
   "alkoxide is protonated by water/dilute acid: CH₃CHO + 2[H] → CH₃CH₂OH (aldehyde → primary alcohol); "
   "CH₃COCH₃ + 2[H] → CH₃CH(OH)CH₃ (ketone → secondary alcohol)."),
 L(23, 8, 114, "23.6", "Explain the relative acidities of chlorine-substituted carboxylic acids.",
   "Carboxylic acids ionise: RCOOH ⇌ RCOO⁻ + H⁺; anything that stabilises RCOO⁻ increases acidity.\n"
   "Chlorine is more electronegative than carbon and withdraws electrons through the σ bonds (–I effect). This pulls "
   "electron density away from the –COO⁻ group, spreading its negative charge and stabilising the anion, so substituted "
   "acids are stronger than ethanoic acid.\n"
   "Number of Cl atoms: more Cl atoms, stronger acid: CH₃COOH (pKa 4.76) < ClCH₂COOH (2.86) < Cl₂CHCOOH (1.29) < "
   "Cl₃CCOOH (0.65).\n"
   "Position: the –I effect weakens with distance, so 2-chlorobutanoic acid > 3-chlorobutanoic acid > 4-chlorobutanoic "
   "acid > butanoic acid.\n"
   "Nature of halogen: FCH₂COOH > ClCH₂COOH > BrCH₂COOH > ICH₂COOH (electronegativity order)."),
 L(23, 9, 114, "23.9", "Explain the relative ease of hydrolysis of acyl chlorides, alkyl chlorides and halogenoarenes.",
   "Acyl chlorides (e.g. CH₃COCl) are hydrolysed fastest: they react vigorously with cold water in minutes, with steamy "
   "fumes of HCl: CH₃COCl + H₂O → CH₃COOH + HCl. The carbonyl carbon is attached to two electronegative atoms (O and Cl), "
   "so it is strongly δ+, and it is sp² (planar), so water attacks easily (addition-elimination).\n"
   "Alkyl chlorides (e.g. CH₃CH₂Cl) are hydrolysed slowly: the carbon is attached to only one Cl, so it is less δ+; water "
   "takes days even at 100 °C (faster with warm NaOH(aq)): CH₃CH₂Cl + H₂O → CH₃CH₂OH + HCl.\n"
   "Halogenoarenes (e.g. C₆H₅Cl) are not hydrolysed under normal conditions: a lone pair of Cl is delocalised into the ring, "
   "giving the C–Cl bond partial double-bond character (stronger), and the π cloud repels nucleophiles; hydrolysis needs "
   "about 350 °C and high pressure with NaOH.\n"
   "Order of ease of hydrolysis: acyl chloride > alkyl chloride > aryl chloride (shown by the speed of AgCl precipitation)."),

 # ---- Chapter 24: Organic Nitrogen Compounds (exercise p. 129-130)
 M(24, 1, 129, "24.1", "Primary, secondary and tertiary amines (of the same molecular formula) are regarded as:",
   ["Tautomers", "Metamers", "Functional group isomers", "Position isomers"], 2,
   "e.g. C₃H₉N: propan-1-amine (1°), N-methylethanamine (2°), trimethylamine (3°) contain different amine groups."),
 M(24, 2, 129, "24.1", "General formula for secondary amines is:",
   ["RNH₂", "RNHR", "R₃N", "RCONH₂"], 1,
   "A secondary amine has two alkyl groups on nitrogen: R₂NH."),
 X("MCQ", 24, 3, "24.3.1", "Which one of the following is the strongest base?"),
 M(24, 4, 129, "24.4", "Acid hydrolysis of nitriles produces:",
   ["Alcohol", "Ketone", "Carboxylic acid", "Ester"], 2,
   "RCN + 2H₂O + H⁺ → RCOOH + NH₄⁺."),
 M(24, 5, 129, "24.3.3", "Phenylamine reacts with aqueous Br₂ to form:",
   ["Phenol", "2,4,6-Tribromophenylamine", "An azo compound", "None of these"], 1,
   "The –NH₂ group activates the ring: C₆H₅NH₂ + 3Br₂ → C₆H₂Br₃NH₂ (white ppt) + 3HBr."),
 M(24, 6, 129, "24.3.3", "Benzenediazonium chloride reacts with phenol in NaOH to form:",
   ["Phenyl hydrazine", "Nitro compound", "Azo compound", "Alcohol"], 2,
   "Coupling gives the orange-yellow azo dye 4-hydroxyazobenzene."),
 M(24, 7, 129, "24.3.3", "What is the structure of an azo compound?",
   ["R₁–N=N–R₂", "R₁–NH–R₂", "R–O–R", "R–C≡N"], 0,
   "Azo compounds contain the –N=N– group linking two (usually aryl) groups."),
 M(24, 8, 129, "24.3.3", "When a diazonium salt is heated with water, the gas evolved is:",
   ["Nitrogen", "Ammonia", "Nitric oxide", "Nitrogen dioxide"], 0,
   "C₆H₅N₂⁺Cl⁻ + H₂O → C₆H₅OH + N₂ + HCl."),
 M(24, 9, 129, "24.6", "An aqueous solution of glycine is neutral because of the formation of:",
   ["Carbanion", "Carbocation", "Zwitterion", "Free radical"], 2,
   "Glycine exists as ⁺H₃NCH₂COO⁻, with one acidic and one basic group balancing each other."),
 M(24, 10, 129, "24.5", "Which amines are produced by the reduction of amides?",
   ["Primary", "Secondary", "Tertiary", "None of these"], 0,
   "RCONH₂ + 4[H] (LiAlH₄) → RCH₂NH₂ + H₂O, a primary amine."),
 X("Short", 24, "a", "24.2", "Give two preparations of phenylamine."),
 X("Short", 24, "b", "24.2", "Give two preparations of secondary amines."),
 S(24, "c", 130, "24.3.3", "What is the chromophore in azo dyes? What is its function in dyes?",
   "The chromophore is the azo group, –N=N–, linking two aromatic rings. It extends the delocalised π system, so the "
   "molecule absorbs visible light; the unabsorbed (complementary) light gives the dye its colour (yellow, orange, red)."),
 S(24, "d", 130, "24.5", "Why are amides less basic than ammonia?",
   "In an amide, RCONH₂, the lone pair on nitrogen is delocalised onto the electron-withdrawing C=O group (resonance), "
   "so it is not available to accept a proton; amides are almost neutral, while the lone pair of NH₃ is fully available."),
 X("Short", 24, "e", "24.6", "What is a zwitterion?"),
 S(24, "f", 130, "24.1", "Differentiate between primary, secondary and tertiary amines.",
   "They differ in the number of alkyl/aryl groups on the nitrogen atom: primary RNH₂ (one, e.g. CH₃NH₂), secondary R₂NH "
   "(two, e.g. (CH₃)₂NH), tertiary R₃N (three, e.g. (CH₃)₃N). Primary amines have two N–H bonds, secondary one and "
   "tertiary none."),
 S(24, "g", 130, "24.1", "Write the names and structures of four isomeric amines having the molecular formula C₃H₉N.",
   "CH₃CH₂CH₂NH₂ propan-1-amine (1°); CH₃CH(NH₂)CH₃ propan-2-amine (1°); CH₃CH₂NHCH₃ N-methylethanamine (2°); "
   "(CH₃)₃N N,N-dimethylmethanamine (trimethylamine, 3°)."),
 S(24, "h", 130, "24.5", "Convert ethanamine into methanamine.",
   "CH₃CH₂NH₂ + HNO₂ → CH₃CH₂OH + N₂ + H₂O; oxidise with excess acidified K₂Cr₂O₇: CH₃CH₂OH → CH₃COOH; with NH₃ and "
   "heat: CH₃COOH → CH₃COONH₄ → CH₃CONH₂; Hofmann degradation with Br₂ and NaOH removes one carbon: "
   "CH₃CONH₂ + Br₂ + 4NaOH → CH₃NH₂ + Na₂CO₃ + 2NaBr + 2H₂O."),
 S(24, "i", 130, "24.4", "How will you synthesize ethanal from ethanenitrile?",
   "Partial reduction of the nitrile to the imine and hydrolysis (Stephen reduction): CH₃C≡N + SnCl₂/HCl → CH₃CH=NH "
   "(as its salt), then warm with water: CH₃CH=NH + H₂O → CH₃CHO + NH₃. (Alternatively hydrolyse to ethanoic acid, reduce "
   "with LiAlH₄ to ethanol and oxidise mildly with acidified K₂Cr₂O₇, distilling off ethanal.)"),
 S(24, "j", 130, "24.6", "Define peptide bond. How many peptide bonds are there in a tripeptide?",
   "A peptide bond is the amide link –CO–NH– formed when the –COOH group of one amino acid condenses with the –NH₂ group "
   "of another, eliminating water. A tripeptide (three amino acids) has two peptide bonds."),
 S(24, "k", 130, "24.6", "Give all the tripeptides that could possibly be synthesized from glycine (Gly) and alanine (Ala).",
   "With repetition allowed there are 2³ = 8: Gly-Gly-Gly, Gly-Gly-Ala, Gly-Ala-Gly, Ala-Gly-Gly, Gly-Ala-Ala, "
   "Ala-Gly-Ala, Ala-Ala-Gly, Ala-Ala-Ala (the 6 middle ones contain both amino acids)."),
 C(24, "a", 130, "24.3.3", "Complete the following reaction sequence for making 1,3,5-tribromobenzene from benzene by giving the structures of the compounds A to E:\n"
   "benzene → (HNO₃/H₂SO₄) A → (Sn/HCl) B → (Br₂ excess/FeBr₃) C → (NaNO₂/HCl) D → (H₃PO₂, −N₂) E",
   "A = nitrobenzene, C₆H₅NO₂; B = phenylamine, C₆H₅NH₂; C = 2,4,6-tribromophenylamine, C₆H₂Br₃NH₂ (–NH₂ directs Br to "
   "2,4,6); D = 2,4,6-tribromobenzenediazonium chloride, C₆H₂Br₃N₂⁺Cl⁻ (below 10 °C); E = 1,3,5-tribromobenzene, C₆H₃Br₃ "
   "(H₃PO₂ replaces –N₂⁺ by H)."),
 C(24, "b", 130, "24.3.3", "Complete the following reaction sequence by giving the structures of the compounds A to E:\n"
   "benzene → (HNO₃/H₂SO₄) A → (Cl₂/FeCl₃) B → (Sn/HCl) C → (NaNO₂/HCl) D → (H₂O, −N₂) E",
   "A = nitrobenzene, C₆H₅NO₂; B = 3-chloronitrobenzene (–NO₂ is a meta director); C = 3-chlorophenylamine, ClC₆H₄NH₂; "
   "D = 3-chlorobenzenediazonium chloride, ClC₆H₄N₂⁺Cl⁻; E = 3-chlorophenol, ClC₆H₄OH (warming with water)."),
 C(24, "c", 130, "24.3.3", "Keeping in view the schemes above, devise a reaction sequence to prepare 4-hydroxybenzoic acid from benzene.",
   "Benzene + CH₃Cl/AlCl₃ → methylbenzene; conc. HNO₃/H₂SO₄ → 4-nitromethylbenzene (separated from the 2-isomer); hot "
   "alkaline KMnO₄, then acid → 4-nitrobenzoic acid; Sn/conc. HCl, then NaOH → 4-aminobenzoic acid; NaNO₂/HCl below 10 °C "
   "→ diazonium salt; warm with water (−N₂) → 4-hydroxybenzoic acid, HOC₆H₄COOH."),
 L(24, 4, 130, "24.3.1", "Describe the relative basicity of aqueous ammonia, ethylamine and phenylamine.",
   "Basicity depends on how available the lone pair on nitrogen is to accept a proton: RNH₂ + H₂O ⇌ RNH₃⁺ + OH⁻.\n"
   "Ammonia (pKb about 4.75): the lone pair is on N with only H atoms attached.\n"
   "Ethylamine (pKb about 3.3) is a stronger base than ammonia: the ethyl group is electron-donating (+I effect), "
   "increasing the electron density on N and making the lone pair more available; the ethylammonium ion is also "
   "stabilised.\n"
   "Phenylamine (pKb about 9.4) is a much weaker base than ammonia: the lone pair on N overlaps with the π electrons of "
   "the benzene ring and is delocalised into it, so it is less available to accept H⁺.\n"
   "Order of basic strength: phenylamine < ammonia < ethylamine. (Ethylamine and ammonia turn red litmus blue; a solution "
   "of phenylamine is only very weakly basic, but it still dissolves in HCl as C₆H₅NH₃⁺Cl⁻.)"),
 L(24, 5, 130, "24.2", "Give two preparation methods for each of the following: (i) primary amines (ii) secondary amines",
   "(i) Primary amines:\n1. Heat a halogenoalkane with excess ethanolic ammonia in a sealed tube: CH₃CH₂Br + 2NH₃ → "
   "CH₃CH₂NH₂ + NH₄Br (excess NH₃ reduces further substitution).\n2. Reduce a nitrile with LiAlH₄ in dry ether (or H₂/Ni): "
   "CH₃CN + 4[H] → CH₃CH₂NH₂. (Phenylamine: reduce nitrobenzene with Sn/conc. HCl, then NaOH: C₆H₅NO₂ + 6[H] → C₆H₅NH₂ + 2H₂O.)\n"
   "(ii) Secondary amines:\n1. Heat a primary amine with a halogenoalkane in ethanol: CH₃CH₂NH₂ + CH₃CH₂Br → "
   "(CH₃CH₂)₂NH + HBr (as the salt, freed with NaOH).\n2. Reduce an N-substituted amide with LiAlH₄: CH₃CONHCH₃ + 4[H] → "
   "CH₃CH₂NHCH₃ + H₂O (or react excess halogenoalkane with ammonia, when secondary amines form along with others)."),
 L(24, 6, 130, "24.6", "Write a note on electrophoresis.",
   "Electrophoresis separates charged particles (amino acids, peptides, proteins, DNA) by their movement in an electric "
   "field.\n"
   "Method: a strip of paper or gel soaked in a buffer solution of fixed pH is placed between two electrodes; the mixture "
   "is spotted in the middle and a voltage is applied. Positive ions move towards the cathode, negative ions towards the "
   "anode; a species at its isoelectric point (no overall charge) does not move.\n"
   "The charge of an amino acid depends on pH: below its isoelectric point it is a cation (⁺H₃NCHRCOOH), above it an anion "
   "(H₂NCHRCOO⁻). Ions move faster if they carry more charge and are smaller (lighter).\n"
   "Amino acids are colourless, so the strip is sprayed with ninhydrin and heated: purple spots show their positions; they "
   "are identified by comparison with known samples.\n"
   "Uses: analysing amino acid mixtures from protein hydrolysis, DNA fingerprinting. It is analytical (small quantities), "
   "not for separating large amounts."),
 L(24, 7, 130, "24.3.3", "Explain the formation of azo compounds from phenylamine and illustrate the preparation of a dye using this.",
   "Step 1 (diazotisation): phenylamine in dilute HCl is cooled to 0-5 °C and cold NaNO₂ solution is added; nitrous acid "
   "(NaNO₂ + HCl → HNO₂ + NaCl) converts it to benzenediazonium chloride:\nC₆H₅NH₂ + HNO₂ + HCl → C₆H₅N₂⁺Cl⁻ + 2H₂O. "
   "The temperature is kept below 10 °C, otherwise the salt decomposes to phenol and N₂.\n"
   "Step 2 (coupling): the diazonium ion is a weak electrophile and attacks an activated ring, e.g. phenol in NaOH solution "
   "at below 10 °C, at the 4-position:\nC₆H₅N₂⁺ + C₆H₅O⁻ → C₆H₅–N=N–C₆H₄–OH (4-hydroxyazobenzene, an orange-yellow dye); "
   "with naphthalen-2-ol a red dye forms.\n"
   "The azo group –N=N– joins two benzene rings, extending the delocalised π system, so the compound absorbs visible light "
   "and is coloured. Such azo dyes are used for textiles, foods and as indicators (methyl orange)."),
]

globals().update(split(ITEMS))
