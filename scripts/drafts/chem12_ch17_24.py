# Class 12 Chemistry (Punjab, PECTAA 2026, English medium; 2027 exam) - draft questions, chapters 17-24.
# Written in our own words following the textbook. Sections and pages are resolved from topic keys by SEC below.
# ALP 2026-27 (Notification 1258) removals avoided: 17.5 solubility of sulphates/hydroxides, 17.6 complex ions,
# 17.8 uses; 18.9 stereoisomerism, 18.10 redox of transition metals; 19.8 mechanisms, 19.9 isomerism, 19.10;
# 20.3 reactivity comparison, 20.6 other reactions of benzene; 21.4 examples of reactions, 21.5 halogenoarenes;
# 22.2 acidity of alcohols and phenols, 22.6.2 ring reactions of phenol; 23.3 oxidation of aldehydes and ketones,
# 23.8 acyl chlorides, 23.9 hydrolysis of acyl/alkyl/aryl chlorides; 24.3.2, 24.3.3 reactions of phenylamine,
# 24.4 nitriles, 24.5 amides. Long part (a) and (b) = 4 marks each.

# Topic keys are resolved to (section, page) by scripts/drafts/chem12_sec.py (see the end of this file).

def M(ch, key, diff, q, o, a, why): return dict(ch=ch, key=key, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, key, diff, q, ans): return dict(ch=ch, key=key, diff=diff, q=q, ans=ans)
def L(ch, key, diff, q, ans): return dict(ch=ch, key=key, diff=diff, q=q, ans=ans)

MCQ = [
 # ---- 17 Group 2 elements
 M(17, "props", "easy", "The general valence shell configuration of Group 2 elements is:", ["ns¹", "ns²", "ns²np¹", "(n − 1)d¹ns²"], 1, "Two s electrons."),
 M(17, "props", "easy", "Down Group 2, the first ionization energy:", ["increases", "decreases", "remains constant", "first increases then decreases"], 1, "Outer electrons farther from nucleus and more shielded."),
 M(17, "props", "medium", "Down Group 2, the atomic radius increases because:", ["nuclear charge decreases", "a new shell is added in each period", "electronegativity increases", "metallic bonding weakens"], 1, "Extra shell outweighs extra protons."),
 M(17, "react", "easy", "Which Group 2 oxide forms the most alkaline solution in water?", ["BeO", "MgO", "CaO", "SrO"], 3, "Basic character increases down the group."),
 M(17, "react", "easy", "Magnesium reacts with steam to give:", ["Mg(OH)₂ and H₂", "MgO and H₂", "MgO and O₂", "MgH₂"], 1, "Mg + H₂O(g) → MgO + H₂."),
 M(17, "react", "medium", "Which Group 2 metal reacts most vigorously with cold water?", ["Be", "Mg", "Ca", "Ba"], 3, "Reactivity increases down the group."),
 M(17, "react", "medium", "The oxide of beryllium is:", ["basic", "acidic", "amphoteric", "neutral"], 2, "BeO reacts with both acids and bases."),
 M(17, "thermal", "medium", "Thermal decomposition of strontium nitrate gives:", ["SrO, NO₂ and O₂", "Sr(NO₂)₂ and O₂", "SrO and N₂", "Sr and NO₂"], 0, "2Sr(NO₃)₂ → 2SrO + 4NO₂ + O₂."),
 M(17, "thermal", "medium", "Which carbonate decomposes at the lowest temperature?", ["MgCO₃", "CaCO₃", "SrCO₃", "BaCO₃"], 0, "Small Mg²⁺ polarizes the carbonate ion most."),
 M(17, "thermal", "medium", "Thermal stability of Group 2 carbonates down the group:", ["decreases", "increases", "remains the same", "first decreases then increases"], 1, "Larger cations polarize the anion less."),
 M(17, "extr", "medium", "In Dow's process, magnesium is obtained from:", ["bauxite", "sea water", "limestone", "haematite"], 1, "Mg²⁺ precipitated from sea water as Mg(OH)₂."),
 M(17, "extr", "medium", "In Dow's process, magnesium is finally obtained by:", ["reduction with carbon", "electrolysis of molten MgCl₂", "heating Mg(OH)₂", "displacement by sodium"], 1, "Mg²⁺ + 2e⁻ → Mg at the cathode."),

 # ---- 18 Transition metals
 M(18, "config", "easy", "Transition elements are also called:", ["s-block elements", "p-block elements", "d-block elements", "f-block elements"], 2, "Their d subshells are being filled."),
 M(18, "config", "medium", "The electronic configuration of Cr (Z = 24) is:", ["[Ar] 3d⁴4s²", "[Ar] 3d⁵4s¹", "[Ar] 3d⁶", "[Ar] 3d³4s²4p¹"], 1, "Half-filled d subshell is more stable."),
 M(18, "config", "medium", "The electronic configuration of Cu (Z = 29) is:", ["[Ar] 3d⁹4s²", "[Ar] 3d¹⁰4s¹", "[Ar] 3d¹⁰4s²", "[Ar] 3d⁸4s²4p¹"], 1, "Completely filled d subshell."),
 M(18, "props", "easy", "Transition metals show variable oxidation states because:", ["they have large atoms", "3d and 4s electrons have similar energies", "they are reactive", "they form ionic compounds only"], 1, "Both 4s and 3d electrons can be lost."),
 M(18, "props", "medium", "Which property makes transition metals good catalysts?", ["high density", "variable oxidation states and ability to adsorb reactants", "low melting points", "ionic bonding"], 1, "E.g. Fe in the Haber process, V₂O₅ in the Contact process."),
 M(18, "props", "medium", "A substance with unpaired electrons is:", ["diamagnetic", "paramagnetic", "ferromagnetic only", "non-magnetic"], 1, "Attracted into a magnetic field."),
 M(18, "complex", "easy", "In the complex ion [Fe(CN)₆]⁴⁻, the coordination number of the central metal ion is:", ["2", "4", "6", "8"], 2, "Six cyanide ligands."),
 M(18, "complex", "medium", "The oxidation state of iron in [Fe(CN)₆]⁴⁻ is:", ["+2", "+3", "+4", "+6"], 0, "x + 6(−1) = −4."),
 M(18, "complex", "medium", "Ethylenediamine (en) is a ______ ligand.", ["monodentate", "bidentate", "tridentate", "hexadentate"], 1, "Two N donor atoms."),
 M(18, "complex", "easy", "A ligand donates to the central metal ion a:", ["proton", "lone pair of electrons", "single electron", "hydride ion"], 1, "Dative (coordinate) bond."),
 M(18, "colour", "medium", "In an octahedral complex the d orbitals split into:", ["t₂g (lower) and eg (higher)", "eg (lower) and t₂g (higher)", "five equal levels", "three levels"], 0, "eg orbitals point at the ligands."),
 M(18, "colour", "medium", "Zn²⁺ compounds are colourless because:", ["Zn²⁺ has a d¹⁰ configuration", "Zn is a metal", "Zn²⁺ is small", "Zn has no d electrons"], 0, "No d–d transition possible."),

 # ---- 19 Basics of organic chemistry
 M(19, "intro", "easy", "Which of the following is organic in nature?", ["CO₂", "CS₂", "HCN", "CHCl₃"], 3, "Contains a C–H bond."),
 M(19, "fg", "easy", "The functional group of a ketone is:", ["–CHO", "–COOH", ">C=O", "–OH"], 2, "Carbonyl between two carbons."),
 M(19, "fg", "easy", "–COOR is the functional group of:", ["ethers", "esters", "acids", "aldehydes"], 1, "Ester."),
 M(19, "naming", "medium", "The IUPAC name of CH₃CH₂CN is:", ["ethanenitrile", "propanenitrile", "propyl cyanide", "ethyl nitrile"], 1, "Three carbons including the CN carbon."),
 M(19, "naming", "medium", "The IUPAC name of CH₃COCH₂CH₂CH₃ is:", ["pentan-3-one", "pentan-2-one", "pentanal", "butanone"], 1, "Carbonyl at C-2 of a five-carbon chain."),
 M(19, "hybrid", "medium", "The hybridization of carbon in ethyne is:", ["sp", "sp²", "sp³", "dsp²"], 0, "Linear molecule."),
 M(19, "reagents", "easy", "Which one of the following is not a nucleophile?", ["H₂O", "H₂S", "BF₃", "NH₃"], 2, "BF₃ is an electron-pair acceptor (electrophile)."),
 M(19, "reagents", "medium", "Homolytic fission of a covalent bond produces:", ["ions", "free radicals", "carbocations", "carbanions"], 1, "Each atom takes one electron."),
 M(19, "reagents", "medium", "Which species is an electrophile?", ["OH⁻", "NO₂⁺", "NH₃", "CN⁻"], 1, "Electron-deficient."),

 # ---- 20 Aromatic hydrocarbons
 M(20, "structure", "easy", "The C–C bond length in benzene is:", ["equal to a C–C single bond", "equal to a C=C double bond", "intermediate between single and double bonds", "longer than a single bond"], 2, "Delocalized π electrons."),
 M(20, "structure", "medium", "In benzene each carbon atom is:", ["sp³ hybridized", "sp² hybridized", "sp hybridized", "unhybridized"], 1, "Trigonal planar."),
 M(20, "structure", "medium", "The extra stability of benzene due to delocalization is called:", ["bond energy", "resonance (delocalization) energy", "lattice energy", "activation energy"], 1, "About 150 kJ mol⁻¹."),
 M(20, "ese", "easy", "Benzene typically undergoes:", ["electrophilic addition", "electrophilic substitution", "nucleophilic substitution", "free radical addition"], 1, "Substitution keeps the aromatic ring."),
 M(20, "ese", "medium", "The electrophile in the nitration of benzene is:", ["NO₂⁻", "NO₂⁺", "NO₃⁻", "HNO₃"], 1, "Nitronium ion from HNO₃ + H₂SO₄."),
 M(20, "ese", "medium", "The catalyst used in Friedel–Crafts alkylation is:", ["Fe", "anhydrous AlCl₃", "Ni", "Pt"], 1, "Generates the carbocation."),
 M(20, "directing", "medium", "Which group is meta-directing?", ["–OH", "–CH₃", "–NO₂", "–Cl"], 2, "Electron-withdrawing, deactivating."),
 M(20, "directing", "medium", "Which group activates the benzene ring?", ["–NO₂", "–COOH", "–CHO", "–OH"], 3, "Lone pair donated into the ring."),

 # ---- 21 Halogenoalkanes
 M(21, "class", "easy", "(CH₃)₃C–Br is a:", ["primary halogenoalkane", "secondary halogenoalkane", "tertiary halogenoalkane", "halogenoarene"], 2, "C–Br carbon is attached to three carbons."),
 M(21, "prep", "medium", "Ethanol reacts with PCl₅ to give:", ["chloroethane", "ethene", "ethanal", "ethoxyethane"], 0, "OH replaced by Cl."),
 M(21, "sn", "medium", "SN2 reactions proceed with:", ["retention of configuration", "inversion of configuration", "racemization", "no stereochemical change"], 1, "Backside attack."),
 M(21, "sn", "medium", "The rate of an SN1 reaction depends on the concentration of:", ["nucleophile only", "substrate only", "both substrate and nucleophile", "solvent only"], 1, "Unimolecular rate-determining step."),
 M(21, "sn", "medium", "Tertiary halogenoalkanes mainly react by the:", ["SN1 mechanism", "SN2 mechanism", "free radical mechanism", "addition mechanism"], 0, "Stable tertiary carbocation."),
 M(21, "elim", "medium", "Heating bromoethane with alcoholic KOH gives:", ["ethanol", "ethene", "ethane", "ethoxyethane"], 1, "Elimination of HBr."),
 M(21, "sn", "medium", "Which bond is weakest and so reacts fastest in hydrolysis?", ["C–F", "C–Cl", "C–Br", "C–I"], 3, "Lowest bond enthalpy."),

 # ---- 22 Hydroxy compounds
 M(22, "alc_react", "easy", "Dehydration of alcohols is an example of:", ["substitution reaction", "addition reaction", "elimination reaction", "redox reaction"], 2, "Water is removed to form an alkene."),
 M(22, "alc_class", "easy", "Propan-2-ol is a:", ["primary alcohol", "secondary alcohol", "tertiary alcohol", "phenol"], 1, "OH carbon attached to two carbons."),
 M(22, "alc_prep", "medium", "Hydration of ethene to ethanol is carried out using:", ["steam and H₃PO₄ catalyst", "NaOH", "KMnO₄", "Ni and H₂"], 0, "Industrial method."),
 M(22, "alc_react", "medium", "Which alcohol is not oxidized by acidified K₂Cr₂O₇?", ["ethanol", "propan-1-ol", "propan-2-ol", "2-methylpropan-2-ol"], 3, "Tertiary alcohols resist oxidation."),
 M(22, "alc_react", "medium", "Primary alcohols on mild oxidation give:", ["ketones", "aldehydes", "ethers", "alkenes"], 1, "Distilled off as formed."),
 M(22, "alc_react", "medium", "Ethanol reacts with sodium metal to give:", ["sodium ethoxide and hydrogen", "ethene", "ethanal", "sodium hydroxide"], 0, "2C₂H₅OH + 2Na → 2C₂H₅ONa + H₂."),
 M(20, "directing", "medium", "Bromine reacts more readily with phenol than with benzene because:", ["phenol's ring is more open to nucleophiles", "the OH deactivates the ring", "a lone pair on O overlaps with the delocalized ring electrons", "phenol acts as an electrophile"], 2, "Activated ring."),

 # ---- 23 Carbonyl compounds and carboxylic acids
 M(23, "prep", "easy", "Ketones are prepared by the oxidation of:", ["primary alcohols", "secondary alcohols", "tertiary alcohols", "phenol"], 1, "Secondary alcohols give ketones."),
 M(23, "nucadd", "medium", "Aldehydes and ketones characteristically undergo:", ["electrophilic substitution", "nucleophilic addition", "free radical substitution", "elimination"], 1, "Polar C=O."),
 M(23, "nucadd", "medium", "Propanal is reduced to propan-1-ol by:", ["NaBH₄", "K₂Cr₂O₇", "HCN", "PCl₅"], 0, "Hydride reducing agent."),
 M(23, "tests", "medium", "2,4-Dinitrophenylhydrazine gives an orange precipitate with:", ["alcohols", "carbonyl compounds", "carboxylic acids", "esters"], 1, "Test for C=O."),
 M(23, "tests", "medium", "The iodoform test is given by compounds containing:", ["CH₃CO– group", "–CHO only", "–COOH", "–OH on a tertiary carbon"], 0, "Yellow CHI₃ precipitate."),
 M(23, "acid_react", "easy", "Carboxylic acid reacts with alcohol in the presence of an acid catalyst to form:", ["alkane", "alcohol", "aldehyde", "ester"], 3, "Esterification."),
 M(23, "acidity", "medium", "Which is the strongest acid?", ["CH₃COOH", "ClCH₂COOH", "Cl₂CHCOOH", "Cl₃CCOOH"], 3, "More electron-withdrawing Cl atoms stabilize the anion."),
 M(23, "acid_react", "medium", "Carboxylic acids are reduced to primary alcohols by:", ["NaBH₄", "LiAlH₄", "H₂/Ni at room temperature", "Zn/HCl"], 1, "Strong reducing agent."),

 # ---- 24 Organic nitrogen compounds
 M(24, "basicity", "medium", "Which one of the following is the strongest base?", ["ammonia", "ethylamine", "phenylamine", "diethylamine"], 3, "Two electron-donating alkyl groups."),
 M(24, "basicity", "medium", "Phenylamine is a weaker base than ammonia because:", ["it is larger", "the N lone pair is delocalized into the ring", "it has no lone pair", "it is insoluble"], 1, "Lone pair less available."),
 M(24, "class", "easy", "(CH₃)₂NH is a:", ["primary amine", "secondary amine", "tertiary amine", "amide"], 1, "Two alkyl groups on N."),
 M(24, "prep", "medium", "Phenylamine is prepared by reducing nitrobenzene with:", ["Sn and conc. HCl", "KMnO₄", "NaOH", "Br₂"], 0, "Followed by NaOH."),
 M(24, "amino", "easy", "An amino acid exists in solution mainly as a:", ["free radical", "zwitterion", "carbocation", "anion only"], 1, "⁺H₃N–CHR–COO⁻."),
 M(24, "amino", "medium", "The bond that joins two amino acids is a:", ["glycosidic bond", "peptide (amide) bond", "ester bond", "hydrogen bond"], 1, "–CO–NH–."),
 M(21, "prep", "medium", "Which reagent converts ethanol into iodoethane?", ["HI alone at room temperature", "red phosphorus and iodine", "NaI in water", "I₂ alone"], 1, "PI₃ formed in situ."),
 M(22, "alc_prep", "easy", "The enzyme that converts glucose into ethanol during fermentation is:", ["diastase", "maltase", "zymase", "invertase"], 2, "From yeast."),
 M(22, "alc_class", "easy", "The general formula of saturated monohydric alcohols is:", ["CₙH₂ₙOH", "CₙH₂ₙ₊₁OH", "CₙH₂ₙ₋₁OH", "CₙHₙOH"], 1, "Alkyl group + OH."),
 M(24, "class", "easy", "CH₃NH₂ is named:", ["methanamine", "methanamide", "aminoethane", "dimethylamine"], 0, "Primary amine."),
 M(24, "amino", "medium", "Amino acids are amphoteric because they contain:", ["two –COOH groups", "–NH₂ and –COOH groups", "only –NH₂", "a benzene ring"], 1, "Basic and acidic groups."),
]

SHORT = [
 # ---- 17
 S(17, "props", "easy", "Why do Group 2 elements form +2 ions?", "They have two electrons in their outermost s orbital, which are lost relatively easily to give a stable noble-gas configuration."),
 S(17, "props", "medium", "Why does the reactivity of Group 2 metals increase down the group?", "Ionization energies decrease down the group as atomic size and shielding increase, so the outer electrons are lost more easily."),
 S(17, "react", "easy", "Write equations for the reaction of calcium with water and with dilute HCl.", "Ca + 2H₂O → Ca(OH)₂ + H₂; Ca + 2HCl → CaCl₂ + H₂."),
 S(17, "react", "medium", "How does the basic character of Group 2 oxides change down the group? Give an equation.", "It increases (BeO amphoteric, MgO weakly basic, CaO/SrO/BaO strongly basic). CaO + H₂O → Ca(OH)₂."),
 S(17, "thermal", "easy", "Give the products of the thermal decomposition of strontium nitrate with an equation.", "2Sr(NO₃)₂ → 2SrO + 4NO₂ + O₂: strontium oxide, brown nitrogen dioxide and oxygen."),
 S(17, "thermal", "medium", "Why does the thermal stability of Group 2 carbonates increase down the group?", "Cations become larger with the same charge, so their polarizing power falls; the carbonate ion is distorted less and needs more heat to break into oxide and CO₂."),
 S(17, "thermal", "medium", "Write the equation for the thermal decomposition of calcium carbonate and name the products.", "CaCO₃ → CaO + CO₂: quicklime and carbon dioxide."),
 S(17, "extr", "medium", "How is Mg(OH)₂ obtained from sea water in Dow's process?", "Sea water is treated with slaked lime (from calcined shells): Mg²⁺ + Ca(OH)₂ → Mg(OH)₂↓ + Ca²⁺."),
 # ---- 18
 S(18, "config", "easy", "Define transition elements.", "Elements that form at least one stable ion with a partially filled d subshell (d-block elements, Sc to Cu in period 4)."),
 S(18, "config", "medium", "Why are Zn, Cd and Hg not regarded as typical transition elements?", "They have completely filled d¹⁰ subshells in the atom and in their common +2 ion, so they do not show typical properties such as coloured compounds."),
 S(18, "props", "easy", "How do transition metals act as effective catalysts? Give examples.", "They have variable oxidation states and can adsorb reactants on their surfaces, providing a lower-energy path. E.g. Fe (Haber process), V₂O₅ (Contact process), Ni (hydrogenation)."),
 S(18, "props", "medium", "Why do transition metals show variable oxidation states?", "The 4s and 3d electrons have similar energies, so different numbers of electrons can be lost or shared."),
 S(18, "complex", "easy", "Define ligand and coordination number.", "Ligand: an ion or molecule that donates a lone pair to a central metal ion. Coordination number: the number of dative bonds formed with the central ion."),
 S(18, "complex", "medium", "Give the oxidation state and coordination number of the metal in [Cu(NH₃)₄]²⁺ and [Fe(CN)₆]³⁻.", "[Cu(NH₃)₄]²⁺: +2, CN 4. [Fe(CN)₆]³⁻: +3, CN 6."),
 S(18, "complex", "medium", "Distinguish between monodentate and bidentate ligands with examples.", "Monodentate: one donor atom (H₂O, NH₃, Cl⁻, CN⁻). Bidentate: two donor atoms (ethylenediamine, oxalate)."),
 S(18, "colour", "medium", "Why are most transition metal complexes coloured?", "Ligands split the d orbitals; an electron absorbs visible light to jump to the higher level (d–d transition) and the complementary colour is seen."),
 S(18, "colour", "medium", "Why is [Ti(H₂O)₆]³⁺ coloured but [Sc(H₂O)₆]³⁺ colourless?", "Ti³⁺ is d¹ and can undergo a d–d transition; Sc³⁺ is d⁰ with no d electrons."),
 # ---- 19
 S(19, "intro", "easy", "Alkanes have no functional group. Justify.", "Alkanes contain only C–C and C–H single bonds; there is no reactive atom or group of atoms that determines characteristic properties, so the whole molecule is relatively unreactive."),
 S(19, "intro", "easy", "Why are organic compounds so numerous?", "Carbon shows catenation, forms strong single, double and triple bonds with itself and other atoms, and its compounds show isomerism."),
 S(19, "fg", "easy", "What is a functional group? Give two examples.", "An atom or group of atoms that determines the characteristic reactions of a compound, e.g. –OH (alcohol), –COOH (carboxylic acid)."),
 S(19, "naming", "medium", "Give the systematic names of CH₃CH₂CN, CH₃COCH₂CH₂CH₃ and CH₃CH₂COOH.", "Propanenitrile, pentan-2-one, propanoic acid."),
 S(19, "naming", "medium", "Write structural formulae of 2-methylpropan-2-ol and but-2-ene.", "(CH₃)₃C–OH; CH₃–CH=CH–CH₃."),
 S(19, "hybrid", "medium", "State the hybridization of each carbon in CH₂=CH–C≡CH.", "C1 and C2 sp²; C3 and C4 sp."),
 S(19, "reagents", "easy", "Define electrophile and nucleophile with two examples each.", "Electrophile: electron-pair acceptor, e.g. NO₂⁺, H⁺, Br⁺. Nucleophile: electron-pair donor, e.g. OH⁻, CN⁻, NH₃, H₂O."),
 S(19, "reagents", "medium", "Distinguish between homolytic and heterolytic fission.", "Homolytic: the bond breaks evenly, each atom keeps one electron, giving free radicals. Heterolytic: one atom takes both electrons, giving a cation and an anion."),
 # ---- 20
 S(20, "structure", "easy", "Explain what is meant by delocalized π electrons in benzene.", "The six p electrons of the ring carbons are not fixed between two atoms; they spread over all six carbons as rings of electron density above and below the ring."),
 S(20, "structure", "medium", "Give two pieces of evidence against the Kekulé structure of benzene.", "All C–C bonds are equal (139 pm), and benzene is more stable (lower enthalpy of hydrogenation) than expected; it does not decolourize bromine water easily."),
 S(20, "structure", "medium", "Why does benzene prefer substitution to addition?", "Substitution keeps the stable delocalized π system; addition would destroy it."),
 S(20, "ese", "medium", "Write the equation for the nitration of benzene and show how the electrophile is formed.", "HNO₃ + 2H₂SO₄ → NO₂⁺ + H₃O⁺ + 2HSO₄⁻; C₆H₆ + HNO₃ → C₆H₅NO₂ + H₂O (conc. H₂SO₄, 50 °C)."),
 S(20, "ese", "medium", "Write the Friedel–Crafts alkylation of benzene with chloromethane.", "C₆H₆ + CH₃Cl —(AlCl₃)→ C₆H₅CH₃ + HCl."),
 S(20, "ese", "medium", "How is chlorobenzene prepared from benzene?", "C₆H₆ + Cl₂ —(FeCl₃ or AlCl₃, dark)→ C₆H₅Cl + HCl."),
 S(20, "directing", "easy", "What is a meta-directing group? Give two examples.", "A substituent that directs further substitution to the 3-position, usually electron-withdrawing and deactivating: –NO₂, –COOH, –CHO, –CN."),
 S(20, "directing", "medium", "Why is –OH an ortho/para-directing group?", "A lone pair on oxygen is delocalized into the ring, increasing electron density especially at the 2-, 4- and 6-positions."),
 # ---- 21
 S(21, "class", "easy", "Classify the following as primary, secondary or tertiary: CH₃CH₂Br, (CH₃)₂CHBr, (CH₃)₃CBr.", "Primary, secondary, tertiary."),
 S(21, "prep", "medium", "Give two methods to prepare bromoethane.", "C₂H₅OH + HBr (from NaBr + H₂SO₄) → C₂H₅Br + H₂O; CH₂=CH₂ + HBr → CH₃CH₂Br."),
 S(21, "elim", "easy", "How does 1-chloropropane react with alcoholic KOH?", "Elimination: CH₃CH₂CH₂Cl + KOH(alc) → CH₃CH=CH₂ + KCl + H₂O on heating."),
 S(21, "sn", "medium", "Why is the C–X carbon of a halogenoalkane attacked by nucleophiles?", "The halogen is more electronegative, so the carbon carries a partial positive charge."),
 S(21, "sn", "medium", "Write the hydrolysis of bromoethane with aqueous NaOH.", "C₂H₅Br + NaOH(aq) → C₂H₅OH + NaBr (nucleophilic substitution)."),
 S(21, "sn", "medium", "Why do iodoalkanes react faster than chloroalkanes in nucleophilic substitution?", "The C–I bond is longer and weaker than C–Cl, so it breaks more easily."),
 # ---- 22
 S(22, "alc_class", "easy", "Classify alcohols with one example of each type.", "Primary: CH₃CH₂OH; secondary: (CH₃)₂CHOH; tertiary: (CH₃)₃COH."),
 S(22, "alc_prep", "medium", "Give two methods for the preparation of ethanol.", "Hydration of ethene (steam, H₃PO₄, 300 °C, 60 atm); fermentation of glucose with yeast: C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂."),
 S(22, "alc_react", "easy", "How is ethanol converted into acetic acid?", "Heat under reflux with excess acidified K₂Cr₂O₇: CH₃CH₂OH + 2[O] → CH₃COOH + H₂O."),
 S(22, "alc_react", "medium", "Write the dehydration of ethanol with an equation and conditions.", "CH₃CH₂OH —(conc. H₂SO₄, 170 °C or Al₂O₃)→ CH₂=CH₂ + H₂O."),
 S(22, "alc_react", "medium", "How can primary, secondary and tertiary alcohols be distinguished by oxidation?", "With acidified K₂Cr₂O₇ (orange): primary → aldehyde/acid and secondary → ketone, both turning it green; tertiary gives no change."),
 S(22, "alc_react", "medium", "Write the reaction of ethanol with ethanoic acid.", "CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O (conc. H₂SO₄, heat): ethyl ethanoate."),
 S(22, "phenol", "medium", "How is phenol prepared from chlorobenzene or benzenesulphonic acid? Give one method.", "Fuse sodium benzenesulphonate with NaOH and acidify: C₆H₅SO₃Na + 2NaOH → C₆H₅ONa + Na₂SO₃ + H₂O; C₆H₅ONa + HCl → C₆H₅OH + NaCl."),
 S(22, "phenol", "medium", "Write the reaction of phenol with sodium hydroxide.", "C₆H₅OH + NaOH → C₆H₅ONa + H₂O (sodium phenoxide)."),
 # ---- 23
 S(23, "prep", "medium", "How is propanone prepared from propan-2-ol?", "Oxidation with acidified K₂Cr₂O₇: (CH₃)₂CHOH + [O] → CH₃COCH₃ + H₂O."),
 S(23, "nucadd", "easy", "How do you convert propanal to propan-1-ol?", "Reduce with NaBH₄ (or LiAlH₄): CH₃CH₂CHO + 2[H] → CH₃CH₂CH₂OH."),
 S(23, "nucadd", "medium", "Write the reaction of ethanal with HCN and name the product.", "CH₃CHO + HCN → CH₃CH(OH)CN, 2-hydroxypropanenitrile (a cyanohydrin)."),
 S(23, "tests", "medium", "How does 2,4-DNPH test identify carbonyl compounds?", "It reacts with aldehydes and ketones (addition–elimination) to give orange-red crystalline precipitates whose melting points identify the compound."),
 S(23, "tests", "medium", "Which compounds give the iodoform test? Name the precipitate.", "Compounds with CH₃CO– (e.g. ethanal, propanone) or CH₃CH(OH)– groups; yellow precipitate of tri-iodomethane (CHI₃)."),
 S(23, "acid_prep", "medium", "Give two methods for preparing ethanoic acid.", "Oxidation of ethanol with excess acidified K₂Cr₂O₇ under reflux; hydrolysis of ethanenitrile with dilute acid: CH₃CN + 2H₂O + H⁺ → CH₃COOH + NH₄⁺."),
 S(23, "acid_react", "medium", "How is a carboxylic acid converted into an amide?", "Form the ammonium salt with NH₃ and heat it: CH₃COOH + NH₃ → CH₃COONH₄ → CH₃CONH₂ + H₂O."),
 S(23, "acid_react", "medium", "Write the reaction of ethanoic acid with sodium carbonate.", "2CH₃COOH + Na₂CO₃ → 2CH₃COONa + CO₂ + H₂O (effervescence)."),
 S(23, "acidity", "medium", "Why is chloroethanoic acid stronger than ethanoic acid?", "The electronegative Cl withdraws electron density, spreading the negative charge of the carboxylate ion and stabilizing it."),
 # ---- 24
 S(24, "class", "easy", "Classify amines with examples.", "Primary RNH₂ (CH₃NH₂), secondary R₂NH ((CH₃)₂NH), tertiary R₃N ((CH₃)₃N)."),
 S(24, "basicity", "medium", "Why are amines basic?", "The nitrogen atom has a lone pair that can accept a proton: RNH₂ + H₂O ⇌ RNH₃⁺ + OH⁻."),
 S(24, "basicity", "medium", "Arrange ammonia, ethylamine and phenylamine in order of basic strength and explain.", "Ethylamine > ammonia > phenylamine; the ethyl group pushes electrons onto N, while in phenylamine the lone pair is delocalized into the ring."),
 S(24, "prep", "easy", "Give two preparations of phenylamine.", "Reduction of nitrobenzene with Sn/conc. HCl then NaOH: C₆H₅NO₂ + 6[H] → C₆H₅NH₂ + 2H₂O; catalytic hydrogenation of nitrobenzene (H₂/Ni)."),
 S(24, "prep", "medium", "Give two preparations of secondary amines.", "Heating a primary amine with a halogenoalkane: CH₃NH₂ + CH₃Br → (CH₃)₂NH + HBr; also from ammonia with excess halogenoalkane in sealed tube (mixture separated)."),
 S(24, "prep", "medium", "How is ethylamine prepared from bromoethane?", "Heat with excess ethanolic ammonia in a sealed tube: C₂H₅Br + 2NH₃ → C₂H₅NH₂ + NH₄Br."),
 S(24, "amino", "easy", "What is a zwitterion?", "A dipolar ion with both positive and negative charges, such as ⁺H₃N–CH(R)–COO⁻ formed by an amino acid in solution."),
 S(24, "amino", "medium", "Write the structure of glycine and show the formation of a dipeptide.", "H₂N–CH₂–COOH. Two glycines: H₂N–CH₂–CO–NH–CH₂–COOH + H₂O (peptide bond)."),
 S(21, "prep", "medium", "Write the reaction of ethanol with thionyl chloride and give one advantage of this method.", "C₂H₅OH + SOCl₂ → C₂H₅Cl + SO₂ + HCl; by-products are gases and escape, leaving pure chloroethane."),
 S(21, "sn", "medium", "Give two differences between SN1 and SN2 reactions.", "SN1: two steps via a carbocation, rate = k[RX], racemization, favoured by tertiary. SN2: one step via a transition state, rate = k[RX][Nu], inversion, favoured by primary."),
]

LONG_A = [
 # ---- 17 (Q5 a)
 L(17, "extr", "medium", "Explain the extraction of magnesium from sea water by Dow's process.", "Sea water is treated with slaked lime to precipitate Mg(OH)₂ (Mg²⁺ + Ca(OH)₂ → Mg(OH)₂ + Ca²⁺). The hydroxide is filtered and dissolved in HCl: Mg(OH)₂ + 2HCl → MgCl₂ + 2H₂O. The solution is evaporated and dried to MgCl₂, which is fused (with NaCl/CaCl₂ to lower the melting point) and electrolysed at about 700 °C: cathode Mg²⁺ + 2e⁻ → Mg; anode 2Cl⁻ → Cl₂ + 2e⁻. Chlorine is recycled to make HCl."),
 L(17, "react", "medium", "Describe the reactions of Group 2 elements with oxygen, water and dilute acids, with equations and trends.", "Oxygen: 2M + O₂ → 2MO (Ba also forms BaO₂); vigour increases down the group. Water: Be does not react; Mg reacts slowly with hot water, rapidly with steam (Mg + H₂O → MgO + H₂); Ca, Sr, Ba react with cold water increasingly vigorously (M + 2H₂O → M(OH)₂ + H₂). Dilute HCl: M + 2HCl → MCl₂ + H₂; rate increases down the group."),
 L(17, "thermal", "medium", "Explain the thermal decomposition of Group 2 nitrates and carbonates and the trend in their stability.", "MCO₃ → MO + CO₂; 2M(NO₃)₂ → 2MO + 4NO₂ + O₂. Down the group decomposition temperature increases because cation radius increases at constant charge, lowering its polarizing power; the anion's electron cloud is distorted less, so the C–O/N–O bonds are weakened less."),
 L(17, "props", "medium", "Discuss the trends in atomic radius, ionization energy, melting point and reactivity of Group 2 elements.", "Atomic radius increases down the group (extra shells); first and second ionization energies decrease (more shielding, larger distance); melting points generally decrease (weaker metallic bonding as the delocalized electrons are farther from larger cations, Mg anomalous); reactivity increases because electrons are lost more easily."),
 # ---- 18 (Q6 a)
 L(18, "colour", "medium", "Describe the splitting of d orbitals and colour formation in octahedral and tetrahedral complexes.", "In a free ion the five d orbitals are degenerate. In an octahedral field ligands approach along the axes, so dx²−y² and dz² (eg) are raised and dxy, dxz, dyz (t₂g) lowered (splitting Δo). In a tetrahedral field the order is reversed and the splitting is smaller (Δt ≈ 4/9 Δo). An electron absorbs a photon of energy ΔE = hν in the visible range and moves to the higher set; the complementary colour is observed, e.g. [Ti(H₂O)₆]³⁺ absorbs green-yellow and appears purple. d⁰ and d¹⁰ ions are colourless."),
 L(18, "props", "medium", "Explain the following properties of transition elements: variable oxidation states, catalytic activity and magnetic behaviour.", "Variable oxidation states: 4s and 3d energies are close, e.g. Mn shows +2 to +7. Catalysis: variable oxidation states let them pass electrons (Fe²⁺/Fe³⁺ in S₂O₈²⁻ + I⁻), and surfaces adsorb reactants (Fe in Haber, Ni in hydrogenation). Magnetism: unpaired d electrons make ions paramagnetic; moment ≈ √(n(n + 2)) BM; Fe, Co, Ni are ferromagnetic."),
 L(18, "complex", "medium", "What are complex compounds? Explain ligands, coordination number and the naming of [Co(NH₃)₆]Cl₃ and K₄[Fe(CN)₆].", "A complex has a central metal atom/ion bonded by dative bonds to ligands (lone-pair donors: monodentate H₂O, NH₃, Cl⁻; bidentate en, oxalate). Coordination number = number of dative bonds (2, 4, 6). [Co(NH₃)₆]Cl₃: hexaamminecobalt(III) chloride, CN 6. K₄[Fe(CN)₆]: potassium hexacyanidoferrate(II), CN 6."),
 L(18, "config", "medium", "Write the electronic configurations of the first-row transition elements and explain the anomalies of Cr and Cu.", "Sc [Ar]3d¹4s², Ti 3d²4s², V 3d³4s², Cr 3d⁵4s¹, Mn 3d⁵4s², Fe 3d⁶4s², Co 3d⁷4s², Ni 3d⁸4s², Cu 3d¹⁰4s¹, Zn 3d¹⁰4s². Cr and Cu promote a 4s electron because half-filled (d⁵) and completely filled (d¹⁰) subshells have extra exchange stability and symmetrical charge distribution."),
 # ---- 20 (Q7 a)
 L(20, "structure", "medium", "Explain the atomic orbital model for the structure of benzene.", "Each carbon is sp² hybridized: two sp² orbitals overlap with neighbouring carbons and one with H 1s, giving a planar hexagon with 120° angles (σ framework). Each carbon has one unhybridized p orbital perpendicular to the ring; the six p orbitals overlap sideways all round the ring to form a delocalized π cloud above and below the plane. Hence all C–C bonds are equal (139 pm) and benzene has resonance stabilization (~150 kJ mol⁻¹)."),
 L(20, "ese", "medium", "Explain the mechanism of electrophilic substitution in benzene taking nitration as an example.", "Generation of electrophile: HNO₃ + 2H₂SO₄ → NO₂⁺ + H₃O⁺ + 2HSO₄⁻. Attack: the π electrons attack NO₂⁺ forming a σ-complex (arenium ion) in which the positive charge is delocalized and aromaticity lost. Loss of proton: HSO₄⁻ removes H⁺, restoring the aromatic ring: C₆H₅NO₂ + H₂SO₄. Conditions conc. HNO₃/H₂SO₄ at about 50 °C."),
 L(20, "ese", "medium", "Describe halogenation, sulphonation and Friedel–Crafts reactions of benzene with equations.", "Halogenation: C₆H₆ + Cl₂ —FeCl₃→ C₆H₅Cl + HCl (electrophile Cl⁺ from Cl₂ + FeCl₃). Sulphonation: C₆H₆ + H₂SO₄(fuming) → C₆H₅SO₃H + H₂O (electrophile SO₃). Alkylation: C₆H₆ + CH₃Cl —AlCl₃→ C₆H₅CH₃ + HCl. Acylation: C₆H₆ + CH₃COCl —AlCl₃→ C₆H₅COCH₃ + HCl."),
 L(20, "directing", "medium", "Explain the orientation of electrophilic substitution in substituted benzenes with examples of activating and deactivating groups.", "Electron-donating groups (–OH, –NH₂, –CH₃, –OCH₃) increase ring electron density, activate the ring and direct to 2- and 4-positions (e.g. toluene nitrates to 2- and 4-nitrotoluene). Halogens deactivate but direct ortho/para (lone-pair donation). Electron-withdrawing groups (–NO₂, –COOH, –CHO, –CN) deactivate and direct to the 3-position (nitrobenzene gives 1,3-dinitrobenzene) because the ortho/para intermediates are least stable."),
 # ---- 22 (Q8 a)
 L(22, "alc_prep", "medium", "Describe four methods for the preparation of alcohols.", "(1) Hydration of alkenes: CH₂=CH₂ + H₂O —H₃PO₄, 300 °C→ C₂H₅OH. (2) Hydrolysis of halogenoalkanes: C₂H₅Br + NaOH(aq) → C₂H₅OH + NaBr. (3) Reduction of aldehydes/ketones with NaBH₄ or LiAlH₄: CH₃CHO + 2[H] → C₂H₅OH; (CH₃)₂CO + 2[H] → (CH₃)₂CHOH. (4) Fermentation: C₆H₁₂O₆ —zymase→ 2C₂H₅OH + 2CO₂. (Also reduction of carboxylic acids with LiAlH₄.)"),
 L(22, "alc_react", "medium", "Describe the reactions of ethanol with sodium, PCl₅, conc. H₂SO₄ and acidified K₂Cr₂O₇.", "2C₂H₅OH + 2Na → 2C₂H₅ONa + H₂. C₂H₅OH + PCl₅ → C₂H₅Cl + POCl₃ + HCl. With conc. H₂SO₄: at 170 °C dehydration to ethene; at 140 °C with excess ethanol, ethoxyethane. K₂Cr₂O₇/H⁺: distil to get ethanal, reflux to get ethanoic acid; colour orange → green."),
 L(22, "phenol", "medium", "Describe the preparation of phenol and the reactions of its –OH group with sodium, sodium hydroxide and ethanoyl chloride.", "Preparation: fusion of sodium benzenesulphonate with NaOH, then acidification (or from cumene). 2C₆H₅OH + 2Na → 2C₆H₅ONa + H₂; C₆H₅OH + NaOH → C₆H₅ONa + H₂O; C₆H₅OH + CH₃COCl → CH₃COOC₆H₅ (phenyl ethanoate) + HCl. Phenol does not form esters directly with carboxylic acids."),
 L(22, "alc_react", "medium", "How will you distinguish between primary, secondary and tertiary alcohols by oxidation and by Lucas test?", "Oxidation (K₂Cr₂O₇/H⁺): primary → aldehyde → acid; secondary → ketone; tertiary no reaction (stays orange). Lucas reagent (ZnCl₂ + conc. HCl): tertiary gives turbidity immediately, secondary in about 5 min, primary none at room temperature."),
 # ---- 23 (Q9 a)
 L(23, "acidity", "medium", "Explain the relative acidic strengths of unsubstituted and substituted carboxylic acids.", "RCOOH ⇌ RCOO⁻ + H⁺; strength depends on stability of the carboxylate ion. Electron-donating alkyl groups increase negative charge, so ethanoic acid (pKa 4.76) is weaker than methanoic acid (3.75). Electron-withdrawing groups (Cl, F, NO₂) disperse the charge: ClCH₂COOH (2.86) < Cl₂CHCOOH (1.29) < Cl₃CCOOH (0.65) in pKa, so acidity increases with number of Cl; F > Cl > Br; effect falls as the substituent moves away from COOH (2-chlorobutanoic > 3-chlorobutanoic)."),
 L(23, "nucadd", "medium", "Explain the mechanism of nucleophilic addition of HCN to ethanal.", "C=O is polar (Cδ⁺). CN⁻ (from HCN with a trace of base/KCN) attacks the carbonyl carbon, the π electrons move to oxygen forming an alkoxide intermediate; this takes H⁺ from HCN regenerating CN⁻. Product: CH₃CH(OH)CN, 2-hydroxypropanenitrile. Aldehydes react faster than ketones (less steric hindrance and less electron donation)."),
 L(23, "acid_react", "medium", "Describe four reactions of carboxylic acids with equations.", "With metals: 2CH₃COOH + Mg → (CH₃COO)₂Mg + H₂. With carbonates: 2CH₃COOH + Na₂CO₃ → 2CH₃COONa + CO₂ + H₂O. Esterification: CH₃COOH + C₂H₅OH ⇌ CH₃COOC₂H₅ + H₂O (H₂SO₄). Reduction: CH₃COOH + 4[H] —LiAlH₄→ C₂H₅OH + H₂O. Amide formation via ammonium salt."),
 L(23, "tests", "medium", "How are aldehydes and ketones prepared from alcohols? How can they be identified by 2,4-DNPH and the iodoform test?", "Primary alcohol + K₂Cr₂O₇/H⁺ (distil) → aldehyde; secondary alcohol + K₂Cr₂O₇/H⁺ → ketone. 2,4-DNPH gives orange precipitates (hydrazones) with both. Iodoform (I₂/NaOH) gives yellow CHI₃ with methyl ketones and ethanal: CH₃COCH₃ + 3I₂ + 4NaOH → CHI₃ + CH₃COONa + 3NaI + 3H₂O."),
 L(21, "class", "medium", "Classify halogenoalkanes with examples and explain why tertiary halogenoalkanes react by SN1 while primary ones react by SN2.", "Primary (CH₃CH₂Cl), secondary ((CH₃)₂CHCl), tertiary ((CH₃)₃CCl). Tertiary: three alkyl groups stabilize the carbocation by electron donation and crowd the backside, so SN1. Primary: unstable primary carbocation, little steric hindrance, so backside attack (SN2)."),
 L(21, "prep", "medium", "Give methods for the preparation of halogenoalkanes from alcohols and alkenes, and explain the effect of the halogen on reactivity.", "ROH + HX (NaBr/H₂SO₄); ROH + PCl₅ → RCl + POCl₃ + HCl; 3ROH + PI₃ (red P + I₂) → 3RI + H₃PO₃; ROH + SOCl₂ → RCl + SO₂ + HCl; CH₂=CH₂ + HBr → C₂H₅Br. Reactivity: R–I > R–Br > R–Cl > R–F because C–X bond enthalpy decreases down the group."),
]

LONG_B = [
 # ---- 21 (Q5 b)
 L(21, "sn", "medium", "Describe the SN1 and SN2 mechanisms of nucleophilic substitution in halogenoalkanes.", "SN2: one step; the nucleophile attacks the δ⁺ carbon from the side opposite the halogen while C–X breaks; a five-coordinate transition state; rate = k[RX][Nu⁻]; inversion of configuration; favoured by primary halogenoalkanes. SN1: two steps; slow ionization R–X → R⁺ + X⁻ forms a planar carbocation, then fast attack by Nu⁻ from either side; rate = k[RX]; racemization; favoured by tertiary halogenoalkanes (stable carbocations)."),
 L(21, "elim", "medium", "Compare substitution and elimination reactions of halogenoalkanes with KOH. How do conditions decide the product?", "Aqueous KOH, warm: OH⁻ acts as nucleophile → alcohol (C₂H₅Br → C₂H₅OH). Ethanolic KOH, hot: OH⁻ acts as base removing H from the β-carbon → alkene (C₂H₅Br → CH₂=CH₂ + KBr + H₂O). Tertiary substrates and high temperature favour elimination; primary and aqueous conditions favour substitution."),
 # ---- 26 placeholders are in the chapters 25-33 file
]
LONG_A += [
 # crossovers (a) for chapters 19, 21, 24 so chapter tests can pair parts
 L(19, "reagents", "medium", "Explain homolytic and heterolytic bond fission and the reactive intermediates formed, with examples of electrophiles and nucleophiles.", "Homolytic: Cl–Cl → 2Cl• (free radicals, in UV light). Heterolytic: (CH₃)₃C–Br → (CH₃)₃C⁺ + Br⁻ (carbocation) or carbanions. Electrophiles (electron-pair acceptors): H⁺, NO₂⁺, Br⁺, AlCl₃, BF₃. Nucleophiles (donors): OH⁻, CN⁻, NH₃, H₂O."),
 L(19, "naming", "medium", "Write IUPAC names and identify functional groups: CH₃CH₂CHO, CH₃COOCH₃, CH₃CH(OH)CH₃, CH₃CH₂NH₂, CH₃CH₂CN.", "Propanal (aldehyde), methyl ethanoate (ester), propan-2-ol (secondary alcohol), ethylamine/ethanamine (primary amine), propanenitrile (nitrile)."),
 L(24, "basicity", "medium", "Explain the basic nature of amines and compare the basicity of ammonia, ethylamine, diethylamine and phenylamine.", "Lone pair on N accepts H⁺. Alkyl groups are electron donating, so diethylamine > ethylamine > ammonia. In phenylamine the lone pair is delocalized into the benzene ring, so it is less available: phenylamine is weaker than ammonia."),
 L(24, "amino", "medium", "Describe the structure of amino acids, zwitterion formation and the formation of peptides.", "General formula H₂N–CHR–COOH; in solution the COOH donates H⁺ to NH₂ giving the zwitterion ⁺H₃N–CHR–COO⁻ (high m.p., soluble in water); acts as buffer and has an isoelectric point. Condensation between COOH of one and NH₂ of another eliminates water forming a peptide (amide) bond –CO–NH–; many give polypeptides/proteins."),
]
LONG_B += [
 L(17, "react", "medium", "Write equations for the reactions of Group 2 oxides and hydroxides with water and acids and state the trend in basicity.", "MO + H₂O → M(OH)₂ (CaO + H₂O → Ca(OH)₂); MO + 2HCl → MCl₂ + H₂O; M(OH)₂ + 2HCl → MCl₂ + 2H₂O. BeO is amphoteric (it reacts with both acids and alkalis); basic strength increases down the group."),
 L(17, "thermal", "medium", "Explain with reasons why MgCO₃ decomposes at a lower temperature than BaCO₃.", "Mg²⁺ is much smaller than Ba²⁺ with the same charge, so it has a higher charge density and polarizes the large carbonate ion more, weakening a C–O bond; MgCO₃ → MgO + CO₂ at about 540 °C, BaCO₃ needs about 1360 °C. MgO also has a higher lattice energy, favouring decomposition."),
 L(18, "complex", "medium", "Explain the bonding in complex ions and give examples of monodentate, bidentate and polydentate ligands.", "The ligand donates a lone pair into vacant orbitals of the metal ion forming coordinate bonds. Monodentate: H₂O, NH₃, Cl⁻, CN⁻. Bidentate: ethylenediamine, oxalate. Polydentate: EDTA⁴⁻ (hexadentate). Shapes: CN 2 linear ([Ag(NH₃)₂]⁺), 4 tetrahedral/square planar ([CuCl₄]²⁻), 6 octahedral ([Fe(H₂O)₆]²⁺)."),
 L(18, "props", "medium", "Explain why transition elements have high melting points, high densities and form coloured ions.", "Both 4s and 3d electrons take part in strong metallic bonding → high m.p. and hardness; small atoms with large mass → high density. Partly filled d orbitals split in the presence of ligands; d–d transitions absorb visible light, giving colour."),
 L(20, "structure", "medium", "Discuss the resonance and Kekulé structures of benzene and the evidence for delocalization.", "Kekulé proposed alternating single and double bonds in a ring of six carbons. Evidence against: only one 1,2-disubstituted isomer, equal bond lengths (139 pm), hydrogenation enthalpy −208 kJ mol⁻¹ versus −360 expected, low tendency to add Br₂. The real structure is a resonance hybrid with delocalized π electrons, ~150 kJ mol⁻¹ more stable."),
 L(20, "ese", "medium", "Why does benzene undergo electrophilic substitution? Explain Friedel–Crafts alkylation and acylation with mechanism of electrophile formation.", "The π cloud is electron rich and attracts electrophiles; substitution preserves aromaticity. Alkylation: CH₃Cl + AlCl₃ → CH₃⁺ + AlCl₄⁻; C₆H₆ + CH₃⁺ → σ-complex → C₆H₅CH₃ + H⁺ (H⁺ + AlCl₄⁻ → HCl + AlCl₃). Acylation: CH₃COCl + AlCl₃ → CH₃CO⁺ + AlCl₄⁻ giving C₆H₅COCH₃."),
 L(22, "alc_prep", "medium", "Describe the industrial preparation of ethanol by fermentation.", "Starch (from grains/potatoes) is converted to maltose by diastase, maltose to glucose by maltase, and glucose to ethanol by zymase from yeast at 25–35 °C in anaerobic conditions: C₆H₁₂O₆ → 2C₂H₅OH + 2CO₂. Molasses (sucrose) is also used (invertase). The 10–15% wash is fractionally distilled to rectified spirit (95.6%)."),
 L(22, "phenol", "medium", "Compare the properties of ethanol and phenol.", "Both react with Na to give H₂. Phenol reacts with NaOH forming sodium phenoxide; ethanol does not. Phenol gives a violet colour with neutral FeCl₃; ethanol does not. Ethanol is oxidized by acidified K₂Cr₂O₇, is dehydrated to ethene and forms esters directly with carboxylic acids; phenol does none of these (it forms esters with acyl chlorides)."),
 L(23, "prep", "medium", "Describe the preparation of ethanal and propanone from alcohols, and the reduction of these compounds.", "CH₃CH₂OH + [O] —K₂Cr₂O₇/H⁺, distil→ CH₃CHO + H₂O. (CH₃)₂CHOH + [O] → CH₃COCH₃ + H₂O. Reduction with NaBH₄ or LiAlH₄ (nucleophilic addition of H⁻) gives back the alcohols: CH₃CHO → C₂H₅OH, CH₃COCH₃ → (CH₃)₂CHOH."),
 L(23, "acid_prep", "medium", "Give methods for the preparation of carboxylic acids and explain esterification with conditions.", "Oxidation of primary alcohols/aldehydes with excess K₂Cr₂O₇/H⁺ under reflux; hydrolysis of nitriles: RCN + 2H₂O + H⁺ → RCOOH + NH₄⁺. Esterification: RCOOH + R′OH ⇌ RCOOR′ + H₂O, conc. H₂SO₄ catalyst and heat; reversible, yield increased by excess alcohol or removing water; esters have fruity smells."),
 L(24, "prep", "medium", "Describe the preparation of primary amines from halogenoalkanes and of phenylamine from nitrobenzene.", "C₂H₅Br + 2NH₃ (excess, ethanol, heat in sealed tube) → C₂H₅NH₂ + NH₄Br; with excess halogenoalkane secondary, tertiary amines and quaternary salts form. Nitrobenzene + Sn/conc. HCl (reflux) → C₆H₅NH₃⁺Cl⁻; NaOH liberates phenylamine: C₆H₅NO₂ + 6[H] → C₆H₅NH₂ + 2H₂O."),
 L(24, "amino", "medium", "What are amino acids? Explain their amphoteric nature and isoelectric point.", "Compounds with both –NH₂ and –COOH (α-amino acids H₂N–CHR–COOH). In acid they take H⁺ (⁺H₃N–CHR–COOH); in base they lose H⁺ (H₂N–CHR–COO⁻), so they are amphoteric. At the isoelectric point the zwitterion predominates, net charge zero, and it does not move in an electric field."),
 L(19, "hybrid", "medium", "Explain sp³, sp² and sp hybridization in carbon with methane, ethene and ethyne as examples.", "Methane: one 2s and three 2p mix → four sp³ (109.5°, tetrahedral), four σ bonds. Ethene: three sp² (120°, planar) form σ bonds; unhybridized p orbitals overlap sideways forming a π bond. Ethyne: two sp (180°, linear) form σ bonds; two p orbitals on each C form two π bonds (C≡C)."),
 L(19, "fg", "medium", "Classify organic compounds on the basis of carbon skeleton and functional groups with examples.", "Open-chain (acyclic: butane), closed-chain: homocyclic — alicyclic (cyclohexane) and aromatic (benzene); heterocyclic (pyridine, furan). Functional groups: alkenes C=C, alkynes C≡C, alcohols –OH, ethers –O–, aldehydes –CHO, ketones >C=O, acids –COOH, esters –COOR, amines –NH₂, nitriles –CN, halogenoalkanes –X."),
]

exec(open("scripts/drafts/chem12_sec.py").read())
for _l in (MCQ, SHORT, LONG_A, LONG_B): resolve(_l)
