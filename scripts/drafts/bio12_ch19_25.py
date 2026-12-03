# Class 12 Biology (Punjab, PECTAA 2026, English medium; 2027 exam) - draft questions, chapters 19-25 (22 excluded).
# Written in our own words following the textbook. Page = printed page number (same as PDF page).
# ALP 2026-27 (Notification 1258) removals avoided: replication differences in prokaryotes/eukaryotes, stability and variability
# of DNA, 19.7 regulating gene expression, boxes on minor mutations and treating genetic diseases; 20.4 GMOs; 21.3.2 cell-mediated
# and antibody-mediated immunity; chapter 22 (biostatistics) wholly; 23.4 monoclonal antibodies; 24.3 evidences of evolution;
# 25.1 levels of ecological organization, 25.4 characteristics of population, 25.6 ecosystems of Pakistan.
# Excluded exercise questions and all inquisitive questions are not used. Long part (a) = 4, part (b) = 4 marks.

def M(ch, sec, page, diff, q, o, a, why): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, o=o, a=a, why=why)
def S(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)
def L(ch, sec, page, diff, q, ans): return dict(ch=ch, sec=sec, page=page, diff=diff, q=q, ans=ans)

MCQ = [
 # ---- 19 Chromosomes and DNA
 M(19, "19.1.1", 116, "easy", "The point where two sister chromatids are joined is the:", ["telomere", "centromere", "chromomere", "satellite"], 1, "Primary constriction."),
 M(19, "19.1.2", 117, "medium", "DNA is wrapped around histone proteins to form:", ["nucleosomes", "ribosomes", "centrosomes", "lysosomes"], 0, "Bead-like units."),
 M(19, "19.2.1", 120, "medium", "In Griffith's experiment, the transforming principle converted:", ["S strain into R strain", "R strain into S strain", "bacteria into viruses", "phage into bacteria"], 1, "Heat-killed S transformed live R."),
 M(19, "19.2.2", 121, "medium", "Hershey and Chase labelled the phage DNA with:", ["³⁵S", "³²P", "¹⁵N", "¹⁴C"], 1, "DNA contains phosphorus."),
 M(19, "19.3.2", 124, "medium", "Meselson and Stahl proved that DNA replication is:", ["conservative", "semi-conservative", "dispersive", "random"], 1, "¹⁵N/¹⁴N density experiment."),
 M(19, "19.3.3", 127, "medium", "Okazaki fragments are joined by:", ["helicase", "ligase", "primase", "gyrase"], 1, "DNA ligase seals nicks."),
 M(19, "19.3.3", 126, "medium", "The enzyme that unwinds the DNA double helix is:", ["ligase", "helicase", "DNA polymerase", "primase"], 1, "Breaks hydrogen bonds."),
 M(19, "19.4.2", 132, "easy", "Which is a stop codon?", ["AUG", "UAA", "GCU", "UUU"], 1, "UAA, UAG, UGA."),
 M(19, "19.5", 135, "medium", "The GC hairpin structure mainly functions to:", ["start transcription", "stop RNA polymerase", "repair DNA", "translate protein"], 1, "Termination of transcription."),
 M(19, "19.8.2", 147, "medium", "Down syndrome is caused by:", ["trisomy 21", "monosomy X", "XXY", "deletion in chromosome 5"], 0, "Extra chromosome 21."),

 # ---- 20 Biotechnology
 M(20, "20.2.1", 156, "easy", "Restriction enzymes cut DNA at specific:", ["random sites", "palindromic recognition sequences", "telomeres", "promoters only"], 1, "Recognition sites."),
 M(20, "20.2.1", 156, "medium", "Which vector is specially designed for large DNA fragments?", ["BAC", "tRNA", "mRNA", "operon"], 0, "Bacterial artificial chromosome."),
 M(20, "20.2.1", 156, "easy", "The enzyme that joins DNA fragments in recombinant DNA technology is:", ["restriction endonuclease", "DNA ligase", "reverse transcriptase", "Taq polymerase"], 1, "Seals sugar–phosphate backbone."),
 M(20, "20.2.2", 159, "medium", "In blue-white screening, colonies with recombinant plasmids are:", ["blue", "white", "red", "colourless and dead"], 1, "Insert disrupts lacZ gene."),
 M(20, "20.2.2", 159, "medium", "The most reliable method to confirm the presence of a gene is:", ["antibiotic test", "blue-white screening", "DNA hybridization", "microscopy"], 2, "Labelled probe binds the gene."),
 M(20, "20.3", 160, "easy", "PCR is used to:", ["cut DNA", "amplify DNA", "sequence proteins", "join plasmids"], 1, "Millions of copies."),
 M(20, "20.3.1", 161, "medium", "Taq polymerase is used in PCR because it is:", ["cheap", "heat-stable", "fast at 37 °C", "from humans"], 1, "From Thermus aquaticus."),
 M(20, "20.3.1", 161, "medium", "In PCR, denaturation of DNA is carried out at about:", ["37 °C", "55 °C", "72 °C", "94–95 °C"], 3, "Separates strands."),
 M(20, "20.5", 165, "medium", "Human insulin produced by bacteria is an example of:", ["GMO plant", "recombinant DNA product", "monoclonal antibody", "vaccine"], 1, "Insulin gene inserted in E. coli."),

 # ---- 21 Immunity
 M(21, "21.1.1", 170, "easy", "The first line of defence includes:", ["antibodies", "skin and mucous membranes", "T-lymphocytes", "inflammation"], 1, "Physical and chemical barriers."),
 M(21, "21.2.1", 172, "easy", "Which white blood cells are the main phagocytes?", ["lymphocytes", "neutrophils and macrophages", "basophils", "platelets"], 1, "Engulf microbes."),
 M(21, "21.2.2", 173, "medium", "Interferons are produced by cells infected with:", ["bacteria", "viruses", "fungi", "protozoa"], 1, "Protect neighbouring cells."),
 M(21, "21.2.2", 173, "medium", "The membrane-attack complex is formed by:", ["antibodies", "complement proteins", "interferons", "histamine"], 1, "Makes pores in microbial membranes."),
 M(21, "21.2.3", 174, "medium", "Histamine released during inflammation causes:", ["vasoconstriction", "vasodilation and increased permeability", "fever only", "antibody formation"], 1, "Redness and swelling."),
 M(21, "21.3.1", 176, "medium", "B-lymphocytes mature in the:", ["thymus", "bone marrow", "spleen", "lymph nodes"], 1, "T cells mature in thymus."),
 M(21, "21.3.3", 182, "medium", "An immune reaction against harmless substances like pollen is:", ["autoimmunity", "allergy", "immunodeficiency", "vaccination"], 1, "Hypersensitivity."),
 M(21, "21.3.3", 183, "medium", "Type I diabetes is an example of:", ["allergy", "autoimmune disease", "infectious disease", "immunodeficiency"], 1, "Antibodies destroy β-cells."),

 # ---- 23 Pharmacology
 M(23, "23.1.1", 208, "easy", "The first step in drug discovery is:", ["lead optimization", "preclinical testing", "target identification", "hit identification"], 2, "Find the disease target."),
 M(23, "23.1.2", 209, "medium", "Phase 1 clinical trials are carried out on:", ["animals", "20–100 healthy volunteers", "1000–3000 patients", "cell cultures"], 1, "Safety and dose."),
 M(23, "23.2.1", 210, "medium", "Penicillin kills bacteria by inhibiting:", ["protein synthesis", "cell wall synthesis", "DNA gyrase", "folic acid synthesis"], 1, "Blocks peptidoglycan cross-links."),
 M(23, "23.2.2", 211, "medium", "Tetracycline acts by inhibiting:", ["cell wall synthesis", "protein synthesis at the ribosome", "DNA replication", "folate synthesis"], 1, "Binds 30S subunit."),
 M(23, "23.2.3", 211, "medium", "Fluoroquinolones inhibit bacterial:", ["cell wall", "DNA gyrase", "ribosome", "membrane"], 1, "Blocks DNA replication."),
 M(23, "23.2.4", 211, "medium", "Sulfonamides inhibit the bacterial synthesis of:", ["folic acid", "proteins", "cell wall", "RNA"], 0, "Compete with PABA."),
 M(23, "23.3", 212, "medium", "Antiretroviral drugs are used against:", ["all bacteria", "retroviruses such as HIV", "fungi", "worms"], 1, "Retroviruses."),
 M(23, "23.1.2", 209, "easy", "Monitoring a drug for rare side effects after its release is called:", ["preclinical research", "post-marketing surveillance", "lead optimization", "target validation"], 1, "Phase after approval."),

 # ---- 24 Evolution
 M(24, "24.2", 216, "easy", "The theory of natural selection was proposed by:", ["Lamarck", "Darwin", "Mendel", "Hardy"], 1, "Origin of Species, 1859."),
 M(24, "24.2.2", 218, "medium", "Neo-Darwinism is based on the:", ["theory of inheritance of acquired characters", "Hardy-Weinberg theorem", "endosymbiotic theory", "theory of spontaneous generation"], 1, "Population genetics."),
 M(24, "24.2.2", 219, "medium", "Changes in gene frequency due to migration of individuals are called:", ["genetic drift", "mutation", "gene flow", "genetic recombination"], 2, "Movement of alleles between populations."),
 M(24, "24.2.2", 219, "medium", "Genetic drift is also called:", ["natural selection", "neutral selection", "artificial selection", "sexual selection"], 1, "Chance changes in small populations."),
 M(24, "24.4", 222, "medium", "The endosymbiotic theory was proposed by:", ["Darwin", "Lynn Margulis", "Lamarck", "Wallace"], 1, "Origin of mitochondria and chloroplasts."),
 M(24, "24.5", 223, "easy", "The theory of inheritance of acquired characters was given by:", ["Darwin", "Lamarck", "Weismann", "de Vries"], 1, "Use and disuse."),
 M(24, "24.2.2", 218, "medium", "In the Hardy-Weinberg equation, 2pq represents the frequency of:", ["homozygous dominant", "heterozygotes", "homozygous recessive", "the recessive allele"], 1, "p² + 2pq + q² = 1."),
 M(24, "24.1", 215, "easy", "Evolution means:", ["change in an individual during life", "gradual change in populations over generations", "growth of organisms", "mutation only"], 1, "Descent with modification."),

 # ---- 25 Ecology
 M(25, "25.2", 230, "easy", "The primary reservoir of sedimentary cycles is the:", ["atmosphere", "oceans", "Earth's crust", "biosphere"], 2, "Rocks and soil."),
 M(25, "25.2.2", 233, "medium", "Which group of bacteria is involved in nitrification?", ["Azotobacter", "Nitrosomonas", "Clostridium", "Rhizobium"], 1, "NH₃ → NO₂⁻."),
 M(25, "25.2.2", 234, "medium", "Denitrifying bacteria convert:", ["N₂ to NH₃", "nitrates to N₂", "NH₃ to nitrites", "proteins to NH₃"], 1, "E.g. Pseudomonas."),
 M(25, "25.2.2", 232, "medium", "More than 90% of nitrogen fixation is done by:", ["lightning", "industry", "soil microorganisms", "animals"], 2, "Biological fixation."),
 M(25, "25.3.2", 234, "medium", "Only about how much energy passes from one trophic level to the next?", ["1%", "10%", "50%", "90%"], 1, "Ten percent law."),
 M(25, "25.3.1", 234, "easy", "Green plants occupy which trophic level?", ["first", "second", "third", "fourth"], 0, "Producers."),
 M(25, "25.5", 238, "medium", "Which gas contributes most to the enhanced greenhouse effect?", ["O₂", "N₂", "CO₂", "Ar"], 2, "From burning fossil fuels."),
 M(25, "25.2.1", 230, "easy", "The loss of water vapour from leaves is:", ["evaporation", "transpiration", "condensation", "precipitation"], 1, "Part of the water cycle."),
]

SHORT = [
 # ---- 19
 S(19, "19.1.2", 117, "medium", "Why does DNA have a strong affinity for histone proteins?", "DNA is negatively charged (phosphate groups) and histones are positively charged (rich in lysine and arginine), so they attract each other."),
 S(19, "19.1.3", 118, "easy", "Differentiate between gene and allele.", "A gene is a segment of DNA coding for a trait/protein at a locus; alleles are alternative forms of a gene at the same locus."),
 S(19, "19.2.1", 120, "medium", "Evaluate Griffith's hypothesis about the role of the polysaccharide coat in virulence.", "S strain with capsule killed mice, R strain without capsule did not, and heat-killed S did not; so the coat was linked to virulence. But heat-killed S + live R killed mice and live S were recovered, showing a transforming principle (later shown to be DNA) passed the capsule-making ability."),
 S(19, "19.2.2", 122, "medium", "What did the Hershey-Chase experiment prove?", "Phage DNA labelled with ³²P entered bacteria while ³⁵S-labelled protein coat stayed outside, proving DNA is the genetic material."),
 S(19, "19.3.2", 125, "medium", "What is a pulse-chase experiment?", "Cells are briefly given a labelled precursor (pulse) and then an excess of unlabelled precursor (chase); following the label over time shows the path and fate of molecules."),
 S(19, "19.3.3", 127, "medium", "What are Okazaki fragments?", "Short DNA pieces made discontinuously on the lagging strand during replication, later joined by DNA ligase."),
 S(19, "19.4.2", 132, "easy", "Give two characteristics of the genetic code.", "It is a triplet code, universal, non-overlapping, degenerate (more than one codon per amino acid), with start (AUG) and stop codons."),
 S(19, "19.5", 133, "medium", "What is transcription? Name the enzyme involved.", "Synthesis of RNA from a DNA template strand; catalysed by RNA polymerase."),
 S(19, "19.6", 136, "medium", "What are the roles of mRNA, tRNA and rRNA in translation?", "mRNA carries the codons; tRNA brings specific amino acids and has anticodons; rRNA forms ribosomes and catalyses peptide bonds."),
 S(19, "19.8.1", 143, "medium", "What is a point mutation? Give an example.", "A change in one or a few nucleotides of a gene, e.g. sickle-cell anaemia (substitution GAG → GTG gives valine for glutamic acid)."),
 # ---- 20
 S(20, "20.2.1", 156, "easy", "What is meant by a palindromic sequence in restriction sites?", "A DNA sequence that reads the same 5′→3′ on both strands (e.g. GAATTC), recognized and cut by restriction enzymes."),
 S(20, "20.2.2", 158, "medium", "How does a vector turn into a recombinant vector?", "The plasmid is cut with the same restriction enzyme as the donor DNA, producing matching sticky ends; the gene is inserted and DNA ligase joins it, forming recombinant DNA."),
 S(20, "20.2.2", 159, "medium", "Differentiate between blue colonies and white colonies in blue-white screening.", "Blue colonies have non-recombinant plasmids with an intact lacZ gene (β-galactosidase acts on X-gal); white colonies have recombinant plasmids where the insert disrupts lacZ."),
 S(20, "20.2.1", 156, "easy", "What are restriction enzymes?", "Bacterial enzymes (endonucleases) that cut DNA at specific recognition sequences, often producing sticky ends, e.g. EcoRI."),
 S(20, "20.2.1", 157, "medium", "What are vectors? Give two examples.", "DNA carriers that take a foreign gene into a host cell and replicate there, e.g. plasmids, bacteriophages, BACs."),
 S(20, "20.3", 160, "easy", "What is PCR? Give its importance.", "Polymerase chain reaction: in-vitro amplification of a DNA segment into millions of copies; used in diagnosis, forensics (DNA fingerprinting) and research."),
 S(20, "20.3.1", 161, "medium", "Why is Taq polymerase used in PCR?", "It comes from the hot-spring bacterium Thermus aquaticus and is heat-stable, so it is not destroyed at 94 °C during denaturation."),
 S(20, "20.5", 165, "medium", "How is human insulin produced in bacteria?", "The insulin gene (A and B chains) is inserted into plasmids, put into E. coli; bacteria multiply and make the chains, which are purified and joined to form insulin."),
 # ---- 21
 S(21, "21.1.2", 171, "easy", "How does the respiratory tract provide a first line of defence?", "Mucus traps microbes and dust; cilia sweep it up to the throat to be swallowed or coughed out; nasal hairs filter air."),
 S(21, "21.1.1", 170, "easy", "How does skin defend against pathogens?", "Tough keratinized barrier, acidic sweat and sebum with antimicrobial chemicals, and normal flora prevent entry of microbes."),
 S(21, "21.2.2", 173, "medium", "How does the membrane-attack complex (MAC) destroy microbes?", "Activated complement proteins assemble into a ring-shaped pore in the microbe's membrane; water and ions enter and the cell bursts (lysis)."),
 S(21, "21.2.2", 173, "medium", "What are interferons?", "Proteins released by virus-infected cells that make neighbouring cells resistant to viral replication."),
 S(21, "21.2.3", 174, "medium", "What is the role of histamine in inflammation?", "Released by mast cells; it dilates blood vessels and increases their permeability, causing redness, warmth and swelling and bringing phagocytes."),
 S(21, "21.2.4", 175, "medium", "How does fever help in fighting infection?", "Higher temperature inhibits growth of many microbes and speeds up phagocytosis and repair."),
 S(21, "21.3.1", 176, "medium", "Differentiate between B and T lymphocytes.", "B cells mature in bone marrow and make antibodies; T cells mature in the thymus and attack infected cells or regulate the immune response."),
 S(21, "21.3.3", 182, "medium", "What is an allergy?", "An exaggerated immune response to a harmless antigen (allergen) such as pollen or dust, causing histamine release (sneezing, rashes, asthma)."),
 S(21, "21.3.3", 183, "medium", "What are autoimmune diseases? Give two examples.", "Diseases in which the immune system attacks the body's own cells: type I diabetes, rheumatoid arthritis."),
 # ---- 23
 S(23, "23.1.1", 208, "easy", "Name the stages of drug discovery.", "Target identification, target validation, lead compound identification and lead optimization."),
 S(23, "23.1.2", 209, "medium", "What are the three phases of clinical trials?", "Phase 1: 20–100 healthy volunteers for safety and dose; Phase 2: 100–300 patients for effectiveness and side effects; Phase 3: 1000–3000 patients to confirm efficacy and monitor adverse reactions."),
 S(23, "23.2.1", 210, "easy", "Explain how penicillin kills bacteria.", "It blocks the enzyme (transpeptidase) that cross-links peptidoglycan; the weakened cell wall cannot resist osmotic pressure and the bacterium bursts."),
 S(23, "23.2.2", 211, "medium", "Write the mode of action of tetracycline.", "It binds the 30S ribosomal subunit and prevents tRNA attachment, stopping bacterial protein synthesis (bacteriostatic)."),
 S(23, "23.2.4", 211, "medium", "How do sulfonamides act on bacteria?", "They compete with PABA and inhibit folic acid synthesis, which bacteria must make themselves; growth stops (bacteriostatic) and human cells are unaffected."),
 S(23, "23.3", 212, "medium", "Differentiate between antiviral and antiretroviral drugs.", "Antivirals treat viral infections in general (influenza, hepatitis, herpes); antiretrovirals are a type of antiviral that treat retrovirus infections such as HIV by blocking reverse transcriptase, integrase or protease. All antiretrovirals are antivirals but not vice versa."),
 S(23, "23.2.3", 211, "medium", "How do fluoroquinolones act?", "They inhibit DNA gyrase (topoisomerase) so bacterial DNA cannot replicate; they are bactericidal."),
 S(23, "23.1", 208, "easy", "What is pharmacology?", "The branch of biology dealing with drugs: their sources, properties, therapeutic uses and effects on living organisms."),
 # ---- 24
 S(24, "24.2.1", 217, "medium", "State the main points of Darwin's theory of natural selection.", "Overproduction, struggle for existence, variation, survival of the fittest, and inheritance of favourable variations leading to new species."),
 S(24, "24.2.2", 219, "medium", "Differentiate between natural selection and neutral selection.", "Natural selection changes gene frequencies according to fitness (survival and reproduction); neutral selection (genetic drift) changes them by chance, especially in small populations."),
 S(24, "24.2.2", 218, "easy", "State the Hardy-Weinberg theorem.", "In a large, randomly mating population with no mutation, migration or selection, allele and genotype frequencies remain constant from generation to generation: p + q = 1 and p² + 2pq + q² = 1."),
 S(24, "24.2.2", 219, "medium", "Name the factors that disturb Hardy-Weinberg equilibrium.", "Mutation, gene flow (migration), genetic drift, non-random mating and natural selection."),
 S(24, "24.4", 222, "medium", "What is the endosymbiotic theory?", "Proposed by Lynn Margulis: mitochondria and chloroplasts arose from free-living aerobic bacteria and cyanobacteria engulfed by a larger cell, forming eukaryotes."),
 S(24, "24.5", 223, "medium", "State Lamarck's theory of evolution.", "Use and disuse of organs changes them during life, and these acquired characters are inherited (e.g. giraffe's long neck)."),
 S(24, "24.5.1", 224, "medium", "Give two drawbacks of Lamarckism.", "Acquired characters are not inherited (Weismann's tail-cutting experiment); changes in body cells do not affect germ cells/DNA."),
 S(24, "24.2.2", 218, "medium", "In a population, the frequency of a recessive allele is 0.3. Find the frequency of heterozygotes.", "p = 0.7, q = 0.3; 2pq = 2(0.7)(0.3) = 0.42."),
 # ---- 25
 S(25, "25.2.2", 233, "medium", "Write a note on ammonification.", "Decomposers (bacteria and fungi) break down proteins and nitrogenous wastes of dead organisms into ammonia (NH₃/NH₄⁺)."),
 S(25, "25.2.2", 233, "medium", "What is nitrification?", "Conversion of ammonia to nitrites by Nitrosomonas and nitrites to nitrates by Nitrobacter, making nitrogen usable by plants."),
 S(25, "25.2.2", 232, "medium", "What is nitrogen fixation? Give its types.", "Conversion of atmospheric N₂ into ammonia/nitrates: biological (bacteria like Rhizobium), atmospheric (lightning) and industrial (Haber process)."),
 S(25, "25.3.2", 234, "medium", "Explain how energy is lost between trophic levels in an ecosystem.", "Most energy is used in respiration and lost as heat; some is in undigested material, excreta and parts not eaten; only about 10% passes to the next level."),
 S(25, "25.2.1", 230, "easy", "Name the main processes of the water cycle.", "Evaporation, transpiration, condensation, precipitation, infiltration and runoff."),
 S(25, "25.5", 238, "medium", "What is the greenhouse effect?", "Trapping of outgoing infrared radiation by gases such as CO₂, CH₄ and water vapour, warming the Earth; human emissions enhance it causing global warming."),
 S(25, "25.5", 239, "medium", "Design a simple strategy to protect agriculture from climate change impacts.", "Grow heat- and drought-tolerant varieties, use efficient irrigation (drip) and water harvesting, adjust sowing dates, plant trees/windbreaks and diversify crops."),
 S(25, "25.5", 239, "medium", "Give two effects of global warming.", "Melting glaciers and rising sea level; more extreme weather such as heatwaves, floods and droughts affecting crops."),
]

LONG_B = [
 # ---- 19 (Q9 b)
 L(19, "19.2.1", 120, "medium", "Explain the experimental work conducted by Griffith that demonstrated DNA is the hereditary material.", "Griffith (1928) used Streptococcus pneumoniae: capsulated S strain (virulent) killed mice; non-capsulated R strain did not; heat-killed S strain did not; heat-killed S + live R killed mice and live S bacteria were recovered. Something from dead S cells transformed R into S (transforming principle). Avery, MacLeod and McCarty later showed it was DNA, as only DNase destroyed the transforming activity."),
 L(19, "19.3.2", 124, "medium", "Describe the Meselson-Stahl experiment and what it proved about DNA replication.", "E. coli were grown in ¹⁵N medium (heavy DNA), then transferred to ¹⁴N. DNA was separated by density gradient centrifugation. After one generation all DNA was intermediate (¹⁵N/¹⁴N), ruling out conservative replication; after two generations half was intermediate and half light, ruling out dispersive. Hence replication is semi-conservative."),
 L(19, "19.3.3", 126, "medium", "Describe the mechanism of DNA replication.", "Helicase unwinds DNA at origins forming replication forks; single-strand binding proteins keep strands apart; topoisomerase relieves tension. Primase makes RNA primers. DNA polymerase III adds nucleotides 5′→3′: continuously on the leading strand, discontinuously as Okazaki fragments on the lagging strand. DNA polymerase I replaces primers with DNA and ligase joins fragments. Each new molecule has one old and one new strand."),
 L(19, "19.6", 136, "medium", "Describe the process of translation.", "Initiation: small ribosomal subunit binds mRNA at AUG; initiator tRNA-Met pairs with it; large subunit joins (P site). Elongation: aminoacyl-tRNA enters A site by codon–anticodon pairing, peptide bond forms, ribosome moves one codon (translocation), empty tRNA leaves from E site. Termination: stop codon (UAA, UAG, UGA) binds release factor; polypeptide is released and ribosome separates."),
 # ---- 20 (Q8 b)
 L(20, "20.3.1", 160, "medium", "Explain the steps of polymerase chain reaction (PCR).", "Reaction mix: template DNA, two primers, dNTPs, Taq polymerase, buffer. (1) Denaturation at ~94 °C separates strands. (2) Annealing at ~50–65 °C: primers bind complementary ends of the target. (3) Extension at ~72 °C: Taq polymerase adds nucleotides from primers. Cycle repeated 25–35 times in a thermocycler; DNA doubles each cycle (2ⁿ copies)."),
 L(20, "20.2.2", 157, "medium", "Describe the steps of recombinant DNA technology.", "Isolation of the desired gene and vector (plasmid); cutting both with the same restriction enzyme to get sticky ends; joining gene into the plasmid with DNA ligase (recombinant DNA); transformation of host bacteria; selection/screening of transformed cells (antibiotic resistance, blue-white screening, DNA hybridization); cloning and expression of the gene product."),
 L(20, "20.5", 165, "medium", "Explain how human insulin is produced in bacteria.", "Genes for the A and B chains of insulin are synthesized/isolated and inserted separately into plasmids next to the lacZ gene; plasmids are introduced into E. coli; transformed bacteria are cultured in fermenters and produce the chains; chains are extracted, purified and joined by disulphide bonds to give human insulin (Humulin) used for diabetics."),
 # ---- 21 (Q7 b)
 L(21, "21.2.3", 174, "medium", "How does the inflammatory response act as a non-specific response to infections?", "Injury or infection makes mast cells release histamine and other chemicals; arterioles dilate and capillaries become leaky — redness, heat, swelling, pain. Phagocytes (neutrophils, macrophages) move to the site by chemotaxis and engulf microbes; clotting proteins wall off the area; pus forms from dead cells; tissue repair follows. It acts against any invader (non-specific)."),
 L(21, "21.2", 172, "medium", "Describe the second line of defence.", "Non-specific internal defences: phagocytic white cells (neutrophils, macrophages) and natural killer cells; protective proteins — complement (opsonization, inflammation, membrane-attack complex) and interferons (antiviral); inflammatory response; fever, which inhibits microbes and speeds up defence."),
 L(21, "21.3.3", 182, "medium", "Describe the disorders of the immune system.", "Allergy: overreaction to harmless antigens (pollen, dust), IgE and histamine cause sneezing, asthma, rashes; severe form anaphylaxis. Autoimmune diseases: immune system attacks self (type I diabetes, rheumatoid arthritis). Immunodeficiency: weak immunity, inherited (SCID) or acquired (AIDS caused by HIV destroying helper T cells)."),
 # ---- 24 (Q6 b)
 L(24, "24.2.1", 217, "medium", "Explain the theory of natural selection as proposed by Darwin.", "Organisms produce more offspring than can survive (overproduction); resources are limited, so there is a struggle for existence; individuals vary and many variations are inherited; those with favourable variations survive and reproduce more (survival of the fittest / natural selection); over many generations favourable traits accumulate, leading to new species."),
 L(24, "24.2.2", 218, "medium", "State the Hardy-Weinberg theorem and its conditions, and explain how it is used as the basis of Neo-Darwinism.", "Allele and genotype frequencies remain constant over generations (p + q = 1; p² + 2pq + q² = 1) if the population is large, mating is random, and there is no mutation, migration or selection. Evolution is defined as a change in allele frequencies; departures from equilibrium show that mutation, gene flow, genetic drift or natural selection are acting."),
 L(24, "24.4", 222, "medium", "Explain the evolution of eukaryotes from prokaryotes by the endosymbiotic theory.", "Lynn Margulis: a large anaerobic host cell engulfed aerobic bacteria that survived inside and became mitochondria; later photosynthetic cyanobacteria became chloroplasts. Evidence: these organelles have double membranes, their own circular DNA and 70S ribosomes, divide by binary fission and resemble bacteria in size."),
 # ---- 25 (Q5 b)
 L(25, "25.3", 234, "medium", "Explain the flow of energy in successive trophic levels.", "Sun's energy is fixed by producers (first trophic level) by photosynthesis; herbivores (primary consumers), carnivores (secondary, tertiary) obtain it by feeding. Flow is one-way; at each level most energy is lost as heat in respiration and in waste and uneaten parts, so only ~10% passes on (10% law). Hence food chains are short (4–5 levels) and pyramids of energy are upright."),
 L(25, "25.2.2", 232, "medium", "Describe the nitrogen cycle.", "Nitrogen fixation: N₂ → NH₃ by bacteria (Rhizobium in root nodules, Azotobacter), lightning and the Haber process. Nitrification: NH₃ → NO₂⁻ (Nitrosomonas) → NO₃⁻ (Nitrobacter). Assimilation: plants absorb nitrates to make proteins; animals eat plants. Ammonification: decomposers turn dead matter and wastes into NH₃. Denitrification: Pseudomonas and Thiobacillus convert nitrates back to N₂ in waterlogged soils."),
 L(25, "25.5", 238, "medium", "What is the greenhouse effect? Discuss the causes and effects of global warming.", "Greenhouse gases (CO₂, CH₄, N₂O, water vapour, CFCs) let sunlight in but trap outgoing infrared heat. Burning fossil fuels, deforestation, agriculture and industry increase them, raising global temperature (~1.1 °C since pre-industrial times). Effects: melting glaciers, sea-level rise, extreme weather, floods and droughts, crop losses, spread of diseases and loss of biodiversity."),
]

LONG_A = [
 # crossovers (a) for chapters 19, 20, 21, 24, 25 and both parts for chapter 23
 L(19, "19.5", 133, "medium", "Describe the process of transcription.", "Initiation: RNA polymerase binds the promoter and unwinds DNA. Elongation: it moves along the template strand 3′→5′ adding ribonucleotides 5′→3′ by base pairing (A–U, G–C). Termination: at a terminator a GC-rich region forms a hairpin loop followed by a run of U's; the polymerase pauses, the weak A–U pairing breaks and the RNA is released. In eukaryotes pre-mRNA is processed (cap, tail, splicing)."),
 L(19, "19.8.2", 146, "medium", "What are chromosomal mutations? Describe changes in chromosome number and structure with examples.", "Structural: deletion, duplication, inversion and translocation of segments. Numerical (aneuploidy from non-disjunction): Down syndrome (trisomy 21: mental retardation, broad face), Klinefelter syndrome (XXY: sterile male), Turner syndrome (XO: sterile female, short stature). Polyploidy (extra sets) is common in plants."),
 L(20, "20.2.2", 159, "medium", "How are recombinant bacteria identified? Explain antibiotic-resistance markers, blue-white screening and DNA hybridization.", "Antibiotic markers: only bacteria that took up the plasmid grow on antibiotic medium. Blue-white screening: plasmid lacZ gene makes β-galactosidase that turns X-gal blue; an insert disrupts lacZ, so recombinant colonies are white. DNA hybridization: a labelled probe complementary to the gene binds only colonies carrying it — the most reliable confirmation."),
 L(21, "21.2.2", 173, "medium", "Describe the role of protective proteins (complement system and interferons) in defence.", "Complement: about 30 plasma proteins activated in a cascade; they coat microbes for phagocytosis (opsonization), attract phagocytes, promote inflammation and form the membrane-attack complex that punches holes in microbial membranes causing lysis. Interferons: released by virus-infected cells; they bind neighbouring cells and induce antiviral proteins that block viral replication."),
 L(23, "23.1", 208, "medium", "Explain the drug discovery and development process.", "Discovery: target identification, target validation, lead compound identification (screening), lead optimization. Development: preclinical research (in vitro and animals for safety/efficacy), clinical trials — phase 1 (20–100 healthy volunteers, safety and dose), phase 2 (100–300 patients, effectiveness), phase 3 (1000–3000 patients, confirm efficacy); regulatory review (FDA/EMA); manufacturing and marketing; post-marketing surveillance."),
 L(23, "23.2", 209, "medium", "Describe four classes of antibiotics and their modes of action.", "Penicillins: inhibit cell-wall peptidoglycan cross-linking — bactericidal. Tetracyclines: bind 30S ribosome, block tRNA attachment — stop protein synthesis (bacteriostatic, broad spectrum). Fluoroquinolones: inhibit DNA gyrase/topoisomerase, stopping DNA replication — bactericidal. Sulfonamides: compete with PABA, block folic acid synthesis — bacteriostatic; selective since humans get folate from food."),
 L(24, "24.2.2", 219, "medium", "Explain the factors that change gene frequencies in populations.", "Mutation creates new alleles. Gene flow: migration adds or removes alleles. Genetic drift (neutral selection): chance changes, strong in small populations (founder effect, bottleneck). Non-random mating changes genotype frequencies. Natural selection: individuals with favourable alleles survive and reproduce more, increasing those alleles."),
 L(25, "25.3.1", 234, "medium", "What are trophic levels? Explain food chains and the loss of energy between trophic levels.", "Feeding positions in a food chain: producers (1st), herbivores (2nd), carnivores (3rd, 4th). Energy enters through photosynthesis and passes along the chain one way. At each transfer much is lost: respiration (heat), excretion, uneaten and undigested parts. About 10% reaches the next level, limiting the number of levels."),
 L(20, "20.2.1", 156, "medium", "Describe the tools used in recombinant DNA technology.", "Restriction endonucleases cut DNA at palindromic sites (sticky or blunt ends, e.g. EcoRI). DNA ligase joins fragments. Vectors carry genes: plasmids (with origin, antibiotic-resistance markers), bacteriophages, BACs for large fragments. Host cells such as E. coli. Reverse transcriptase can make cDNA from mRNA."),
 L(21, "21.1", 170, "medium", "Explain the first line of defence of the human body.", "Physical and chemical barriers: skin (keratin layer, acidic sweat, sebum, normal flora); mucous membranes of respiratory tract with mucus and cilia; nasal hairs; digestive tract with saliva lysozyme, stomach HCl, normal gut flora; tears with lysozyme; urine flow flushing urinary tract."),
 L(24, "24.5", 223, "medium", "Describe Lamarckism and its drawbacks.", "Lamarck (1809): environment creates needs; use and disuse enlarges or reduces organs; these acquired characters are inherited (giraffe stretching its neck). Drawbacks: acquired characters are not inherited (Weismann cut mouse tails for 22 generations, tails stayed normal; germplasm theory); body changes do not alter genes."),
 L(25, "25.2.1", 230, "medium", "Describe the water cycle and its importance.", "Water evaporates from oceans and land and transpires from plants; vapour rises, cools and condenses into clouds; precipitation (rain, snow) returns it; it runs off into rivers and seas or infiltrates soil to form groundwater. It distributes heat, supplies fresh water and supports all life."),
]
LONG_B += [
 L(23, "23.3", 212, "medium", "Differentiate between antiviral and antiretroviral drugs and explain why viral infections are harder to treat than bacterial infections.", "Antivirals stop multiplication of viruses (influenza, hepatitis, herpes) by blocking entry, replication or release; antiretrovirals specifically treat retroviruses such as HIV by inhibiting reverse transcriptase, integrase or protease and are used in combination (ART). Viruses live inside host cells and use host machinery, so drugs must avoid harming host cells; viruses mutate quickly and develop resistance."),
 L(23, "23.2.1", 210, "medium", "Explain the mode of action of penicillin and tetracycline.", "Penicillin binds and inhibits transpeptidase (penicillin-binding protein) that cross-links peptidoglycan; new cell wall is weak and the bacterium bursts by osmotic lysis (bactericidal, mainly Gram-positive). Tetracycline enters bacteria and binds the 30S ribosomal subunit, preventing aminoacyl-tRNA from attaching to the A site, so protein synthesis stops (bacteriostatic, broad spectrum)."),
]
