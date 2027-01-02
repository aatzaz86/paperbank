# -*- coding: utf-8 -*-
"""Class 11 Biology (Punjab) - the book's END-OF-CHAPTER EXERCISE, chapters 1-3. See biology11_exercise_helpers.py.
Exercise pages (printed): chapter 1 p. 30-32 (PDF 33-35), chapter 2 p. 45-47 (PDF 48-50), chapter 3 p. 86-90 (PDF 89-93;
the chapter 3 exercise starts on p. 86, below Figure 3.39).
Left out: MCQ 2.8 ("Which one of the following are not Nitrifying bacteria?" - Nitrosomonas, Nitrobacter, Azotobacter,
Pseudomonas: two options are right as printed, Azotobacter is a nitrogen fixer and Pseudomonas a denitrifier);
Short 3.14 (name structures A to G on a printed diagram of a mitochondrion: the letters exist only in the figure).
Short 3.15 (electron micrograph of a cell) is kept with the figure put into words; Short 3.3 (YES/NO table) is kept with the
table's three rows put into words.
Misprints fixed: MCQ 3.4 options printed "(b) b) ...", "(c) c) ...", "(d) d) ..." (doubled letters dropped); Short 1.4
"Sac like" -> "Sac-like", "cephalochordate" -> "cephalochordates"; Short 3.2 "How we can validate it?" -> "How can we validate
it?"; Short 3.10 "lysosomes?]" (X item, bank text used); Long 1.3 "Protista nd" (X item, bank text used); Long 1.4 "following
animal phyla" -> "the following animal phyla"; Long 2.3 "bacterium flagellum" -> "a bacterial flagellum"; Long 3.5 "structure,
and functions" -> "structure and functions".
Notes: MCQ 3.4 keeps the book's key wording "double-membrane system" for RER (the flattened cisternae appear as paired
membranes; each cisterna is bounded by one membrane) - option (a) is the only one that fits. MCQ 3.11 key: RER -> SER ->
Golgi -> cell membrane (the option set has no RER -> Golgi -> membrane route).
Duplicates of the site bank are listed with X(...)."""
exec(open("scripts/drafts/biology11_exercise_helpers.py", encoding="utf-8").read())

ITEMS = [
 # ---- Chapter 1: Biodiversity and Classification (exercise p. 30-32)
 X("MCQ", 1, 1, "1.1", "Which domain of life is characterized by organisms that often live in extreme environments and have ether-linked membrane lipids?"),
 X("MCQ", 1, 2, "1.1", "A key difference between Bacteria and Archaea is that:"),
 X("MCQ", 1, 3, "1.3", "Which kingdom includes mostly unicellular eukaryotes that may be autotrophic or heterotrophic?"),
 X("MCQ", 1, 4, "1.3", "In which kingdom are organisms mostly multicellular, autotrophic and with cellulose cell walls?"),
 M(1, 5, 31, "1.6", "Which of the following criteria is commonly used to classify viruses?",
   ["Their ability to cause specific diseases", "The type of nucleic acid they contain", "The colour of the virus particles", "Their mode of transmission"], 1,
   "Viruses are classified mainly by their nucleic acid (DNA or RNA, single- or double-stranded) and how they replicate."),
 M(1, 6, 31, "1.6", "Which virus group includes viruses such as Coronaviruses and influenza viruses?",
   ["Double-stranded DNA viruses", "Single-stranded DNA viruses", "Double-stranded RNA viruses", "Single-stranded RNA viruses"], 3,
   "Coronaviruses and influenza viruses have single-stranded RNA genomes."),
 M(1, 7, 31, "1.7", "At which level of biodiversity assessment do we evaluate the variety of different species within a particular habitat or ecosystem?",
   ["Genetic diversity", "Ecosystem diversity", "Species diversity", "Functional diversity"], 2,
   "Species diversity is the number and variety of species in one habitat or ecosystem."),
 M(1, 8, 31, "1.7", "Which method is best suited for assessing the distribution of species across a gradient of environmental conditions within a single geographical area?",
   ["Quadrat Sampling", "Point Counts", "Transect Sampling", "Remote Sensing"], 2,
   "A transect is a line laid across the gradient; recording species along it shows how they change with conditions."),
 M(1, 9, 31, "1.8", "Which of the following statements is true regarding the concept of a species?",
   ["A species is always defined by its physical characteristics alone.", "Different species can interbreed and produce fertile offspring.",
    "Members of the same species are reproductively isolated from members of other species.", "The concept of a species can be defined solely based on genetic similarity."], 2,
   "By the biological species concept, a species is a group of interbreeding populations reproductively isolated from other groups."),
 M(1, 10, 31, "1.8", "What type of speciation occurs when populations are geographically separated by a physical barrier?",
   ["Sympatric Speciation", "Parapatric Speciation", "Allopatric Speciation", "Peripatric Speciation"], 2,
   "Allopatric ('other homeland') speciation follows geographical isolation by a barrier."),
 X("Short", 1, 1, "1.1", "What are the three domains of life and how do they differ in cell structure?"),
 S(1, 2, 31, "1.1", "Describe one key feature that differentiates Archaea from Bacteria.",
   "The cell wall: bacterial cell walls contain peptidoglycan, while archaeal cell walls have no peptidoglycan (they have "
   "pseudopeptidoglycan or protein). Archaea also have ether-linked membrane lipids, while bacteria have ester-linked lipids."),
 X("Short", 1, 3, "1.4", "How do sponges reproduce asexually?"),
 S(1, 4, 31, "1.4", "Differentiate the following: (i) Sac-like and tube-like digestive system (ii) Polyps and medusae "
   "(iii) Urochordata and cephalochordates (iv) Ectotherms and endotherms (v) Marsupial and placental mammals (vi) Gymnosperms and angiosperms.",
   "(i) Sac-like: one opening serves as both mouth and anus (cnidarians, flatworms); tube-like: separate mouth and anus, food moves one way (roundworms onward).\n"
   "(ii) Polyp: cylindrical, attached (sessile) form with mouth and tentacles facing up (Hydra); medusa: umbrella-shaped, free-swimming form with mouth facing down (jellyfish).\n"
   "(iii) Urochordata (tunicates): notochord only in the tail of the larva, adult covered by a tunic; Cephalochordata (Amphioxus): notochord extends to the head and persists throughout life.\n"
   "(iv) Ectotherms get body heat from the surroundings, body temperature varies (fish, amphibians, reptiles); endotherms produce heat by metabolism and keep a constant body temperature (birds, mammals).\n"
   "(v) Marsupials: young born very immature and complete development in the mother's pouch, placenta short-lived (kangaroo); placentals: young develop fully in the uterus nourished by a true placenta (humans).\n"
   "(vi) Gymnosperms: naked seeds on cones, no flowers or fruits (pine); angiosperms: flowering plants with seeds enclosed in a fruit (mango).", "medium"),
 S(1, 5, 32, "1.3", "Which kingdom is characterized by organisms with chitin in their cell walls and that are mostly decomposers?",
   "Kingdom Fungi. Fungi have chitin in their cell walls and are heterotrophs that absorb food; most are decomposers (saprotrophs)."),
 S(1, 6, 32, "1.1", "What type of speciation occurs when populations are geographically separated?",
   "Allopatric speciation. A geographical barrier splits a population; the isolated groups evolve independently until they can no longer interbreed."),
 S(1, 7, 32, "1.1", "What is the role of genetic drift in the process of speciation?",
   "Genetic drift is a random change in allele frequencies, strongest in small populations. In a small isolated population "
   "(e.g. founder or peripatric populations) it can quickly make the gene pool different from the parent population, helping "
   "reproductive isolation and a new species to arise.", "medium"),
 S(1, 8, 32, "1.1", "What is the primary method used to assess species distribution along an environmental gradient?",
   "Transect sampling: a line (transect) is laid across the gradient and the species are recorded at intervals along it."),
 S(1, 9, 32, "1.1", "Which level of biodiversity assessment involves evaluating the variety of ecosystems in a region?",
   "Ecosystem diversity: the variety of habitats, communities and ecological processes (e.g. forests, deserts, lakes) in a region."),
 L(1, 1, 32, "1.1", "Compare and contrast the domains Archaea and Bacteria and discuss how these differences reflect their evolutionary histories.",
   "Similarities: both are prokaryotes - unicellular, no nucleus or membrane-bound organelles, circular DNA, 70S ribosomes, binary fission.\n"
   "Differences: (1) Cell wall: Bacteria have peptidoglycan; Archaea lack it (pseudopeptidoglycan or protein). (2) Membrane lipids: "
   "Bacteria ester-linked unbranched fatty acids; Archaea ether-linked branched isoprenoid chains. (3) Genes: archaeal DNA may have histones and introns; bacterial DNA has neither. "
   "(4) RNA polymerase: one simple type in Bacteria; several complex types in Archaea, like eukaryotes. (5) Antibiotics such as streptomycin "
   "affect Bacteria, not Archaea. (6) Habitat: many Archaea are extremophiles (methanogens, halophiles, thermoacidophiles).\n"
   "Evolution: rRNA sequencing (Carl Woese) shows the two lines split very early from a common ancestor. The similarities of Archaea to "
   "Eukarya (histones, introns, RNA polymerase, start of protein synthesis) show that Archaea and Eukarya share a more recent common ancestor; "
   "the unique membranes of Archaea suit the hot, salty, oxygen-poor conditions of early Earth."),
 L(1, 2, 32, "1.8", "Explain the concept of a species according to the biological species concept. How does this definition help in understanding species boundaries and the process of speciation? Provide examples to illustrate your points.",
   "Biological species concept (Ernst Mayr): a species is a group of actually or potentially interbreeding natural populations that produce "
   "fertile offspring and are reproductively isolated from other such groups.\n"
   "Species boundaries: the boundary is set by reproductive isolation, not by looks. Cryptic species look alike but do not interbreed, so they "
   "are separate species; dogs of very different breeds interbreed, so they are one species. A horse and a donkey mate but the mule is sterile, so they are different species.\n"
   "Speciation: a new species forms when gene flow between populations stops and differences build up until they can no longer interbreed - "
   "e.g. allopatric speciation of Darwin's finches on the Galapagos Islands; sympatric speciation by polyploidy in plants.\n"
   "Limitations: it cannot be applied to asexual organisms or fossils."),
 X("Long", 1, 3, "1.3", "Describe the major groups of kingdom Protista and kingdom Fungi."),
 L(1, 4, 32, "1.4", "Describe the general characteristics of the following animal phyla. (i) Phylum Cnidaria (ii) Phylum Platyhelminthes (iii) Phylum Mollusca (iv) Phylum Arthropoda (v) Phylum Echinodermata",
   "(i) Cnidaria: aquatic, diploblastic, radially symmetrical; tissue level; sac-like gut (gastrovascular cavity) with one opening; tentacles with "
   "cnidocytes containing nematocysts; polyp and medusa forms (alternation); e.g. Hydra, jellyfish, corals.\n"
   "(ii) Platyhelminthes (flatworms): dorsoventrally flattened, bilateral, triploblastic, acoelomate; sac-like gut or none; flame cells for excretion; "
   "mostly hermaphrodite; many parasitic; e.g. Planaria, liver fluke, tapeworm.\n"
   "(iii) Mollusca: soft unsegmented body with head, muscular foot and visceral mass; mantle secretes a calcareous shell; radula for feeding; "
   "gills; open circulation (closed in cephalopods); e.g. snail, mussel, octopus.\n"
   "(iv) Arthropoda: largest phylum; segmented body (head, thorax, abdomen); jointed appendages; chitinous exoskeleton shed by moulting; open "
   "circulation with haemocoel; compound eyes; e.g. insects, crabs, spiders.\n"
   "(v) Echinodermata: marine; spiny skin; larvae bilateral, adults pentaradial; water vascular system with tube feet for movement and feeding; "
   "endoskeleton of calcareous plates; great power of regeneration; e.g. starfish, sea urchin."),
 X("Long", 1, 5, "1.4", "Describe the general characteristics of phylum Chordata."),
 L(1, 6, 32, "1.5", "Write notes on the three groups of mammals.",
   "Mammals have hair and mammary glands; they are grouped by how the young develop.\n"
   "(1) Monotremes (Prototheria): egg-laying mammals; have a cloaca; mammary glands without nipples, milk licked from the skin; e.g. duck-billed platypus, spiny anteater (echidna).\n"
   "(2) Marsupials (Metatheria): give birth to very immature young after a short pregnancy with a short-lived placenta; young crawl into the "
   "mother's pouch (marsupium) and feed on milk from nipples until developed; e.g. kangaroo, koala, opossum.\n"
   "(3) Placental mammals (Eutheria): young develop fully inside the uterus, nourished through a true placenta; born in an advanced state; "
   "largest group; e.g. humans, bats, whales, cats."),
 L(1, 7, 32, "1.8", "Discuss the mechanisms of allopatric and sympatric speciation.",
   "Speciation is the formation of new species by the build-up of genetic differences that lead to reproductive isolation.\n"
   "Allopatric speciation: (1) a geographical barrier (mountain, river, sea) divides a population; (2) gene flow stops; (3) the isolated groups "
   "face different environments and change by mutation, natural selection and genetic drift; (4) over time they cannot interbreed even if the "
   "barrier is removed. Example: Darwin's finches on the Galapagos Islands.\n"
   "Sympatric speciation: new species arise in the same area without a physical barrier. Mechanisms: (1) polyploidy - an error in cell division "
   "gives extra chromosome sets; the polyploid cannot breed with the parent and is instantly isolated (common in plants, e.g. wheat); "
   "(2) niche differentiation - subpopulations use different resources, habitats or breeding times, so gene flow stops."),
 L(1, 8, 32, "1.6", "Outline the major classification systems for viruses based on their structural features and replication methods. Discuss the significance of these classifications in virology.",
   "Structural features: (1) nucleic acid - DNA or RNA, single- or double-stranded, linear or circular; (2) capsid symmetry - helical (tobacco "
   "mosaic virus), icosahedral/polyhedral (adenovirus) or complex (bacteriophage); (3) envelope present (HIV, influenza) or absent (naked, polio); (4) host - plant, animal or bacterial viruses.\n"
   "Replication (Baltimore classification, seven groups by how mRNA is made): I dsDNA (herpes); II ssDNA; III dsRNA (rotavirus); IV (+)ssRNA "
   "(polio, coronavirus); V (-)ssRNA (influenza, rabies); VI ssRNA-RT, retroviruses (HIV); VII dsDNA-RT (hepatitis B).\n"
   "Significance: groups related viruses and predicts their behaviour; explains how a virus replicates and so which drugs can target it (e.g. reverse "
   "transcriptase inhibitors for retroviruses); helps vaccine design, diagnosis and tracking of new viruses; gives a common language to virologists."),
 L(1, 9, 32, "1.7", "Explain the different levels at which biodiversity can be assessed. How do these levels contribute to our understanding of biological diversity and conservation efforts?",
   "Levels: (1) Genetic diversity - variety of genes/alleles within a species (e.g. varieties of rice); (2) Species diversity - number (richness) and "
   "relative abundance (evenness) of species in an area; (3) Ecosystem diversity - variety of habitats, communities and ecological processes in a region (forests, wetlands, deserts).\n"
   "Contribution: genetic diversity shows a species' ability to adapt and survive disease or climate change, so small inbred populations need "
   "protection; species diversity identifies rich areas (hotspots) and endangered or keystone species; ecosystem diversity shows which habitats "
   "and services (clean water, pollination) must be kept. Together they guide conservation: protected areas, seed/gene banks, captive breeding, "
   "habitat restoration and monitoring of change."),
 L(1, 10, 32, "1.7", "Discuss the importance of random sampling methods in ecological studies.",
   "It is usually impossible to count every organism in an area, so samples are taken and the results are scaled up.\n"
   "Random sampling means every part of the area has an equal chance of being chosen (e.g. quadrats placed at random coordinates).\n"
   "Importance: (1) removes the observer's bias (not choosing only rich or easy spots); (2) the sample represents the whole area, so estimates of "
   "population size, density, frequency and percentage cover are reliable; (3) results can be tested statistically and compared between places or "
   "over time; (4) saves time, labour and cost; (5) causes less disturbance to the habitat.\n"
   "Methods include random quadrats, point counts and capture-recapture; enough samples must be taken for accuracy."),
 L(1, 11, 32, "1.7", "Describe the concept of an ecosystem and niche.",
   "Ecosystem: a community of all living organisms (biotic components) in an area interacting with each other and with their non-living "
   "environment (abiotic components - light, water, temperature, soil, air). Biotic parts are producers, consumers and decomposers. Energy flows "
   "through food chains and food webs and nutrients are recycled. Examples: pond, forest, desert; ecosystems can be natural or artificial.\n"
   "Niche: the role or 'profession' of a species in its ecosystem - where it lives, what it eats, when it is active, how it interacts with other "
   "organisms and how it affects the environment. The fundamental niche is the full range it could use; the realized niche is the part it "
   "actually uses because of competition. By the competitive exclusion principle, two species cannot occupy the same niche for long."),
 I(1, 1, 32, "1.6", "How are viruses classified based on their nucleic acid content and replication method?",
   "By nucleic acid, viruses are DNA or RNA viruses, and each may be single- or double-stranded. The Baltimore system combines nucleic acid "
   "type with the way the virus makes its mRNA, giving seven groups: dsDNA (herpes), ssDNA (parvovirus), dsRNA (rotavirus), (+)ssRNA used "
   "directly as mRNA (polio, coronavirus), (-)ssRNA copied into mRNA (influenza), ssRNA retroviruses that use reverse transcriptase to make "
   "DNA (HIV), and dsDNA viruses that replicate through an RNA stage (hepatitis B). This tells how each virus replicates in the host."),
 I(1, 2, 32, "1.8", "What may be the drawback in the definition of species according to the biological species concept?",
   "The concept depends on interbreeding, so it cannot be used for organisms that reproduce asexually (bacteria, many protists, some plants) "
   "or for extinct organisms known only from fossils. It is hard to test for populations that are geographically separated, since we cannot "
   "see whether they would interbreed. Some distinct species (many plants, e.g. oaks) hybridize and produce fertile offspring, which blurs "
   "the boundary. So other concepts (morphological, phylogenetic) are also used."),
 I(1, 3, 32, "1.7", "How does biodiversity help maintain balance in an ecosystem?",
   "A diverse ecosystem has many species linked in complex food webs, so if one species declines, others can take its role and energy "
   "flow continues. Different species perform different functions - producers, pollinators, predators that control pests, decomposers that "
   "recycle nutrients - keeping populations in check. Genetic and species diversity make the ecosystem more stable and resilient to disease, "
   "drought or climate change. Loss of species, especially keystone species, can upset this balance and cause collapse."),

 # ---- Chapter 2: Bacteria and Viruses (exercise p. 45-47)
 X("MCQ", 2, 1, "2.1", "Which component is NOT found in all kinds of bacteria?"),
 X("MCQ", 2, 2, "2.1", "The bacterial chromosome is typically:"),
 X("MCQ", 2, 3, "2.1", "In bacterial cells, respiration occurs at the:"),
 M(2, 4, 45, "2.6", "Which group of bacteria is known as a good source of antibiotics?",
   ["Omnibacteria", "Spirochaetes", "Pseudomonads", "Actinomycetes"], 3,
   "Actinomycetes such as Streptomyces produce most antibiotics (streptomycin, tetracycline)."),
 X("MCQ", 2, 5, "2.4", "The primary function of flagella in bacteria is:"),
 M(2, 6, 46, "2.3", "Which type of motility in bacteria is mediated by pili?",
   ["Brownian movement", "Gliding motility", "Twitching motility", "Swarming motility"], 2,
   "In twitching motility type IV pili extend, attach and retract, pulling the cell forward."),
 X("MCQ", 2, 7, "2.4", "Which bacterial structure is responsible for detecting and responding to chemicals?"),
 X("MCQ", 2, 9, "2.8", "The enzyme that converts HIV RNA into DNA is:"),
 X("MCQ", 2, 10, "2.8", "The HIV capsid contains:"),
 S(2, 1, 46, "2.1", "Write about the structural components of a bacterial cell wall and their arrangement.",
   "The main component is peptidoglycan (murein): chains of alternating NAG and NAM sugars cross-linked by short peptides into a mesh. "
   "Gram-positive walls have a thick peptidoglycan layer with teichoic acids; Gram-negative walls have a thin peptidoglycan layer in the "
   "periplasm covered by an outer membrane of lipopolysaccharides, lipoproteins and phospholipids.", "medium"),
 X("Short", 2, 2, "2.1", "Write the composition of the peptidoglycan layer in bacterial cell walls."),
 X("Short", 2, 3, "2.1", "What are mesosomes? What are their functions?"),
 X("Short", 2, 4, "2.1", "How can plasmids be used in genetic engineering?"),
 X("Short", 2, 5, "2.2", "Define sporulation."),
 X("Short", 2, 6, "2.1", "What is the function of the bacterial capsule?"),
 X("Short", 2, 7, "2.1", "Write the role of pili. How do they differ from flagella?"),
 X("Short", 2, 8, "2.1", "What are plasmids? How do they help bacteria?"),
 X("Short", 2, 9, "2.2", "Write about the role of endospores in bacterial survival."),
 X("Short", 2, 10, "2.1", "What is the significance of lipopolysaccharides and lipoproteins in Gram-negative bacteria?"),
 S(2, 11, 46, "2.3", "How do spirochetes achieve motility?",
   "Spirochetes have axial filaments (endoflagella) that lie in the periplasmic space between the cell wall and outer sheath. When they "
   "rotate, the whole helical cell twists like a corkscrew and moves, even through thick fluids."),
 S(2, 12, 46, "2.3", "Differentiate between twitching and gliding movements in bacterial motility.",
   "Twitching: jerky movement over a surface by extension, attachment and retraction of type IV pili (e.g. Pseudomonas, Neisseria). "
   "Gliding: smooth movement over a surface without flagella or pili, using surface proteins/motors and slime secretion (e.g. Myxobacteria, cyanobacteria)."),
 S(2, 13, 46, "2.3", "How do bacteria without flagella achieve motility?",
   "By twitching motility using pili, by gliding over surfaces using surface proteins and slime, or, in spirochetes, by rotating axial "
   "filaments (endoflagella) inside the cell envelope; some also float by gas vesicles."),
 S(2, 14, 47, "2.3", "What is the difference between swimming motility and swarming motility in bacteria?",
   "Swimming: individual cells move through liquid by rotating their flagella. Swarming: groups of elongated, highly flagellated cells move "
   "together rapidly over a moist solid surface, often helped by secreted surfactants."),
 X("Long", 2, 1, "2.1", "Compare and contrast the cell wall of Gram-positive and Gram-negative bacteria."),
 L(2, 2, 47, "2.3", "Explain different methods of movement in bacteria.",
   "(1) Flagellar movement: rotation of the helical flagellum by a motor in the basal body. Swimming - single cells move through liquid; "
   "swarming - many flagellated cells move together over moist surfaces. Cells run and tumble, giving chemotaxis toward food and away from harmful chemicals.\n"
   "(2) Spirochete movement: axial filaments (endoflagella) in the periplasm rotate and the helical cell moves like a corkscrew.\n"
   "(3) Twitching motility: type IV pili extend, attach to a surface and retract, pulling the cell in jerks (Pseudomonas, Neisseria).\n"
   "(4) Gliding motility: smooth movement over solid surfaces without flagella, by surface protein motors and slime secretion (Myxobacteria, cyanobacteria).\n"
   "(5) Buoyancy: gas vesicles let aquatic bacteria move up or down in water.\n"
   "Brownian movement is not true motility - it is random jiggling caused by water molecules."),
 L(2, 3, 47, "2.4", "Explain the structure of a bacterial flagellum.",
   "A bacterial flagellum is a long, thin, hollow helical appendage for motility, thinner than a eukaryotic flagellum and not covered by the cell membrane. It has three parts:\n"
   "(1) Filament: the long outer part made of the protein flagellin arranged in a helix around a hollow core; it grows at its tip.\n"
   "(2) Hook: a short curved part at the cell surface, made of a different protein, that joins the filament to the basal body and works as a universal joint.\n"
   "(3) Basal body: anchors the flagellum in the cell wall and membrane by a central rod and rings - four rings (L, P, S, M) in Gram-negative and two in "
   "Gram-positive bacteria. It acts as a rotary motor powered by the proton motive force, turning the filament like a propeller (no 9+2 microtubules, no ATP use)."),
 X("Long", 2, 4, "2.2", "State the formation of an endospore in bacteria."),
 L(2, 5, 47, "2.6", "Briefly describe the ecological and economic importance of bacteria.",
   "Ecological: (1) decomposers - break down dead bodies and wastes and recycle carbon, nitrogen and other elements; (2) nitrogen cycle - "
   "nitrogen-fixing bacteria (Rhizobium, Azotobacter) add nitrogen to soil, nitrifying bacteria (Nitrosomonas, Nitrobacter) make nitrates, "
   "denitrifiers return N2 to air; (3) photosynthetic cyanobacteria produce oxygen and food; (4) symbiosis - gut bacteria of cattle digest cellulose; (5) clean oil spills and sewage.\n"
   "Economic: useful - dairy products (Lactobacillus in yogurt, cheese), vinegar, antibiotics (Streptomyces), vitamins, enzymes, retting of fibres, "
   "biogas, insulin by genetic engineering, sewage treatment; harmful - diseases of humans (cholera, tuberculosis, typhoid), animals and crops, food spoilage and poisoning."),
 L(2, 6, 47, "2.6", "Explain the use of bacteria in research and technology.",
   "(1) Model organisms: E. coli grows fast and cheaply, so it is used to study DNA replication, gene expression and the genetic code.\n"
   "(2) Genetic engineering: plasmids serve as vectors; restriction enzymes and DNA ligase from bacteria cut and join DNA; bacteria make human insulin, growth hormone and vaccines.\n"
   "(3) Agrobacterium tumefaciens transfers genes into plants to make transgenic crops; Bacillus thuringiensis (Bt) gives an insecticidal protein gene.\n"
   "(4) PCR uses heat-stable Taq polymerase from Thermus aquaticus; CRISPR-Cas9 gene editing comes from bacterial immunity.\n"
   "(5) Industry: production of antibiotics, enzymes, amino acids, vitamins, biofuels and biodegradable plastics; bioremediation of oil spills; "
   "bioleaching of metals; sewage treatment; food fermentation."),
 X("Long", 2, 7, "2.7", "Define normal flora. State the benefits we get from normal bacterial flora."),
 X("Long", 2, 8, "2.8", "Explain the structure of a model bacteriophage and HIV."),
 I(2, 1, 47, "2.1", "Why do bacteria have ribosomes even though they do not have membrane-bound organelles?",
   "Every living cell must make proteins - enzymes, structural and transport proteins - and ribosomes are the site of protein synthesis. "
   "Ribosomes are not membrane-bound organelles; they are small particles of rRNA and protein, so they can exist freely in prokaryotic "
   "cytoplasm. Bacterial 70S ribosomes translate mRNA even while it is still being transcribed, since there is no nucleus. Without them "
   "bacteria could not grow or reproduce."),
 I(2, 2, 47, "2.1", "If bacteria do not have mitochondria, how do they generate energy for survival?",
   "Bacteria carry out respiration at their cell membrane: the enzymes of the electron transport chain and ATP synthase lie in the "
   "plasma membrane (and its infoldings, mesosomes), and glycolysis and the Krebs cycle occur in the cytoplasm. Aerobic bacteria use oxygen "
   "as the final electron acceptor; anaerobes use fermentation or other acceptors (nitrate, sulphate). Photosynthetic bacteria trap light on "
   "membrane folds, and chemosynthetic bacteria oxidize inorganic chemicals for energy."),
 I(2, 3, 47, "2.3", "Why do certain bacteria exhibit twitching motility using pili instead of flagella?",
   "Twitching is useful on moist solid surfaces, where swimming with flagella is not effective. Type IV pili extend, stick to the surface "
   "or to host cells and retract, pulling the cell along, so the bacteria can spread over surfaces, form biofilms and colonize host tissues "
   "(e.g. Pseudomonas, Neisseria). The same pili help attachment and DNA uptake, so one structure serves several purposes. Some bacteria "
   "also lack flagella altogether and depend on pili for movement."),
 I(2, 4, 47, "2.8", "Give reasons in favour of the statement \u201cPrevention is better than cure\u201d and present your arguments in the class.",
   "Many diseases, such as AIDS, have no complete cure, so preventing infection is the only protection. Prevention (vaccination, hygiene, "
   "safe blood transfusion, sterilized needles, safe behaviour, clean water) is much cheaper than long treatment and hospital care. It "
   "avoids suffering, disability and death, and protects others by stopping the spread of infection. Over-use of drugs to cure infections "
   "also leads to antibiotic resistance, which prevention avoids."),
 I(2, 5, 47, "2.8", "Correlate the social and cultural values of a country with the prevalence of AIDS.",
   "HIV spreads mainly by unsafe sexual contact, infected blood and shared needles, and from mother to child. Societies whose values "
   "encourage faithful marriage, avoiding drugs and open health education tend to have lower AIDS prevalence. Where there is stigma, "
   "silence about sexual health, poverty, drug abuse or low literacy, people avoid testing and treatment and the disease spreads more. "
   "Religious and cultural values that promote responsible behaviour, together with awareness, screening of blood and care for patients "
   "without discrimination, help control AIDS."),

 # ---- Chapter 3: Cells and Subcellular Organelles (exercise p. 86-90)
 M(3, 1, 86, "3.4", "Which one of the following eukaryotic cell structures does not contain DNA?",
   ["Nucleus", "Mitochondrion", "Endoplasmic reticulum", "Chloroplast"], 2,
   "The nucleus, mitochondria and chloroplasts have DNA; the ER has none."),
 M(3, 2, 86, "3.4", "Which of the following is not an accurate description of a chromosome?",
   ["It is a coloured body localized in the nucleus", "It is a protein and nucleic acid complex",
    "It is the cellular structure that contains the genetic material", "In eukaryotes, it is composed of many DNA molecules attached end to end"], 3,
   "Each eukaryotic chromosome has a single long DNA molecule (two identical ones after replication), not many joined end to end."),
 M(3, 3, 86, "3.4", "A centriole is an organelle that is:",
   ["Present in the centre of a cell's cytoplasm", "Composed of microtubules and important for organizing the spindle fibres", "Surrounded by a membrane", "Part of a chromosome"], 1,
   "A centriole is a non-membranous cylinder of nine triplets of microtubules that helps organize the spindle."),
 M(3, 4, 87, "3.4", "The rough endoplasmic reticulum is:",
   ["An intracellular double-membrane system to which ribosomes are attached", "An intracellular membrane that is studded with microtubular structures",
    "A membranous structure found within mitochondria", "Only found in prokaryotic cells"], 0,
   "RER is the ER membrane system (flattened sacs) studded with ribosomes; the other options are wrong."),
 M(3, 5, 87, "3.4", "In the nucleus of eukaryotic cells, the genetic material is complexed with protein and organized into linear structures called:",
   ["Centrioles", "Histones", "Chromosomes", "Plasmids"], 2,
   "DNA with histone proteins forms chromatin, which condenses into linear chromosomes."),
 M(3, 6, 87, "3.4", "Which of the following statements does not apply to the nuclear envelope?",
   ["It is a double membrane", "It is continuous with the endoplasmic reticulum", "It has pores through which material enters and leaves", "It has infoldings to form cristae"], 3,
   "Cristae are infoldings of the inner mitochondrial membrane, not of the nuclear envelope."),
 M(3, 7, 87, "3.4", "Lysosomes are formed by budding from which cellular organelle?",
   ["Smooth endoplasmic reticulum", "Golgi apparatus", "Rough endoplasmic reticulum", "Nucleus"], 1,
   "Primary lysosomes bud off from the trans face of the Golgi apparatus."),
 M(3, 8, 87, "3.4", "All peroxisomes carry out this function:",
   ["Break down fats and amino acids into smaller molecules that can be used for energy production by mitochondria", "Digest macromolecules using the hydrolytic enzymes they contain",
    "Synthesize membrane components such as fatty acids and phospholipids", "Control the flow of ions into and out of the cell"], 0,
   "Peroxisomes oxidize fatty acids and amino acids (making H\u2082O\u2082, broken down by catalase); the products go to mitochondria. Hydrolytic digestion is done by lysosomes.", "medium"),
 M(3, 9, 87, "3.4", "How would the absence of peroxisomes in a cell affect its metabolism, and what would be the likely symptoms?",
   ["The cell would be unable to carry out oxidative phosphorylation, leading to reduced ATP production.", "The cell would accumulate hydrogen peroxide, leading to oxidative stress and potential cellular damage.",
    "The cell would have impaired protein synthesis, leading to muscle weakness.", "The cell would fail to produce lipids, causing membrane instability"], 1,
   "Peroxisomal catalase breaks down toxic H\u2082O\u2082; without peroxisomes it builds up and damages the cell.", "medium"),
 M(3, 10, 88, "3.4", "Which of the following does not apply to chloroplasts?",
   ["They contain chlorophyll and the enzymes required for photosynthesis.", "They contain an internal membrane system consisting of thylakoids.",
    "They synthesize ATP.", "They are bounded by two membranes, the inner of which is folded into the cristae."], 3,
   "The inner membrane folded into cristae describes mitochondria; the chloroplast inner membrane is not folded."),
 M(3, 11, 88, "3.4", "What is the correct sequence of membrane compartments through which a secretory protein moves from synthesis to release from the cell?",
   ["SER \u2192 Golgi apparatus \u2192 RER \u2192 Cell membrane", "Cell membrane \u2192 Golgi apparatus \u2192 RER \u2192 SER",
    "RER \u2192 Golgi \u2192 Cell membrane \u2192 SER", "RER \u2192 SER \u2192 Golgi apparatus \u2192 Cell membrane"], 3,
   "The protein is made on RER, passes through (transitional) smooth ER in vesicles to the Golgi, and secretory vesicles fuse with the cell membrane.", "medium"),
 M(3, 12, 88, "3.7", "How does the process of facilitated diffusion differ from active transport?",
   ["Facilitated diffusion requires energy, active transport does not", "Facilitated diffusion does not require energy, active transport does",
    "Both processes require energy", "Both processes do not require energy"], 1,
   "Facilitated diffusion is passive (down the gradient through carriers/channels); active transport uses ATP to move substances against the gradient."),
 S(3, 1, 88, "3.3", "Compare the resolution and magnification of light microscope and electron microscope?",
   "Light microscope: magnification up to about 1500x; resolution about 0.2 \u00b5m (200 nm), limited by the wavelength of light. Electron "
   "microscope: magnification up to about 500,000x or more; resolution about 0.1-1 nm, because electrons have a much shorter wavelength.", "medium"),
 S(3, 2, 88, "3.2", "State the cell theory. How can we validate it? What are the exceptions to cell theory?",
   "Cell theory: all organisms are made of one or more cells; the cell is the basic unit of structure and function; all cells arise from "
   "pre-existing cells. It is validated by microscopic study of all kinds of organisms and by observing cell division. Exceptions: viruses "
   "(not cells), and unusual cells such as multinucleate fungal hyphae, skeletal muscle fibres and enucleate red blood cells.", "medium"),
 S(3, 3, 88, "3.7", "The table below compares the process of diffusion, facilitated diffusion and active transport. Fill in the blank cells, using the words \u201cYES\u201d or \u201cNO\u201d. "
   "Rows: Is ATP required? Are carrier proteins involved? Is direction of transport always from higher to lower concentration? "
   "Columns: Simple Diffusion, Facilitated Diffusion, Active Transport.",
   "Is ATP required? - Simple diffusion: NO; Facilitated diffusion: NO; Active transport: YES.\n"
   "Are carrier proteins involved? - Simple diffusion: NO; Facilitated diffusion: YES; Active transport: YES.\n"
   "Is direction always from higher to lower concentration? - Simple diffusion: YES; Facilitated diffusion: YES; Active transport: NO.", "medium"),
 S(3, 4, 89, "3.4", "Categorize the organelles as (i) single membrane bounded, (ii) double membrane bounded and (iii) lacking any membrane.",
   "(i) Single membrane: endoplasmic reticulum, Golgi apparatus, lysosomes, peroxisomes/glyoxysomes, vacuoles, vesicles. (ii) Double membrane: "
   "nucleus (nuclear envelope), mitochondria, chloroplasts. (iii) No membrane: ribosomes, centrioles, cytoskeleton (microtubules, microfilaments), nucleolus.", "medium"),
 X("Short", 3, 5, "3.4", "State two functions of the proteins in the plasma membrane."),
 X("Short", 3, 6, "3.4", "State two features that mitochondria have in common with prokaryotes."),
 X("Short", 3, 7, "3.5", "List three ways in which prokaryotic cells differ from eukaryotic cells."),
 X("Short", 3, 8, "3.4", "List the structures and molecules which can cross the nuclear envelope."),
 S(3, 9, 89, "3.7", "Distinguish each of the following pairs. a- exocytosis and endocytosis b- phagocytosis and pinocytosis c- peroxisome and glyoxysomes",
   "a- Exocytosis: vesicles fuse with the cell membrane and release materials out of the cell; endocytosis: the membrane folds in and takes materials into the cell in vesicles.\n"
   "b- Phagocytosis ('cell eating'): engulfs large solid particles or cells in large vacuoles (white blood cells); pinocytosis ('cell drinking'): takes in droplets of fluid with dissolved solutes in small vesicles.\n"
   "c- Peroxisomes: in most cells, oxidize fatty acids and amino acids and break H\u2082O\u2082 with catalase; glyoxysomes: special peroxisomes of germinating fatty seeds that convert stored fats into sugars by the glyoxylate cycle.", "medium"),
 X("Short", 3, 10, "3.4", "What are the main functions of lysosomes?"),
 X("Short", 3, 11, "3.4", "Describe the role of the Golgi body in forming lysosomes."),
 X("Short", 3, 12, "3.4", "What are histones? Where are they found?"),
 X("Short", 3, 13, "3.8", "What is a stem cell? Write two uses of stem cells."),
 S(3, 15, 89, "3.4", "The diagram below shows an electron micrograph of a cell (an animal cell showing a nucleus with nucleolus, rough endoplasmic reticulum, "
   "a large Golgi apparatus with many vesicles, and mitochondria). a- Label the parts of the cell. b- What evidence can be seen in the diagram that "
   "suggests that the cell is metabolically active and involved in secretion of enzymes?",
   "a- Parts to label: cell membrane, cytoplasm, nucleus, nuclear envelope (with pores), nucleolus, rough endoplasmic reticulum with ribosomes, "
   "Golgi apparatus, secretory vesicles, mitochondria.\n"
   "b- Many mitochondria (supply ATP, so high metabolic activity); extensive rough ER (synthesis of enzyme proteins); a large Golgi apparatus with "
   "many vesicles (packaging and secretion); a large nucleolus (making ribosomes).", "medium"),
 X("Long", 3, 1, "3.4", "Write details of the structure and chemical composition of the cell walls of eukaryotes and prokaryotes."),
 L(3, 2, 90, "3.4", "Explain the chemical composition and the functions of plasma membrane.",
   "Chemical composition: (1) Lipids (about 40%) - mainly phospholipids forming a bilayer with hydrophilic heads outside and hydrophobic tails "
   "inside; cholesterol between them regulates fluidity; glycolipids. (2) Proteins (about 50-60%) - integral (transmembrane) and peripheral proteins "
   "floating in the bilayer (fluid mosaic model). (3) Carbohydrates (2-10%) - short chains attached to proteins and lipids on the outer surface "
   "(glycoproteins, glycolipids) forming the glycocalyx.\n"
   "Functions: (1) boundary that separates the cell contents from the surroundings; (2) selectively permeable - controls entry and exit by "
   "diffusion, osmosis, facilitated diffusion, active transport, endocytosis and exocytosis; (3) carrier and channel proteins transport ions "
   "and molecules; (4) receptor proteins receive hormones and signals; (5) glycoproteins and glycolipids act in cell recognition; (6) membrane enzymes "
   "catalyse reactions; (7) junction proteins join neighbouring cells; (8) attachment to the cytoskeleton maintains shape."),
 L(3, 3, 90, "3.4", "Identify the role of glycolipids and glycoproteins as the cell surface markers.",
   "Glycolipids are lipids and glycoproteins are proteins with short branched carbohydrate chains attached; the chains project from the outer "
   "surface of the plasma membrane and form the glycocalyx. Their sugar sequences differ between species, individuals and cell types, so they "
   "act as identity tags (markers).\n"
   "Roles: (1) cell-cell recognition - cells recognize similar cells to form tissues during development; (2) immune recognition - the immune "
   "system distinguishes self from non-self (MHC glycoproteins), so foreign cells and transplanted organs are rejected; (3) ABO blood groups "
   "are determined by glycolipid/glycoprotein antigens on red blood cells; (4) act as receptors for hormones, neurotransmitters and other "
   "signals; (5) sites of attachment for viruses and bacteria; (6) help cell adhesion and protect the cell surface."),
 X("Long", 3, 4, "3.4", "Explain the structure, chemical composition and function of ribosomes."),
 L(3, 5, 90, "3.4", "Explain the structure and functions of Golgi complex.",
   "Structure: discovered by Camillo Golgi; a stack of 4-8 flattened, curved, membrane-bound sacs (cisternae) with associated tubules and "
   "vesicles. It is polar: the cis (forming) face lies near the ER and receives transport vesicles; the trans (maturing) face releases secretory "
   "vesicles. In plant cells it occurs as many separate units called dictyosomes.\n"
   "Functions: (1) receives proteins and lipids from the ER and modifies them, e.g. adds carbohydrates to form glycoproteins and glycolipids; "
   "(2) sorts and packages them into vesicles for secretion (enzymes, hormones, mucus) - exocytosis; (3) forms lysosomes; (4) makes some "
   "polysaccharides, e.g. cell wall materials (pectin, hemicellulose) and cell plate in plants; (5) adds new membrane to the plasma membrane; "
   "(6) forms the acrosome of sperm."),
 X("Long", 3, 6, "3.4", "Describe the structure, chemical composition and function of chromosomes."),
 X("Long", 3, 7, "3.4", "Discuss the nuclear envelope and nuclear pore complex."),
 L(3, 8, 90, "3.4", "Explain how Golgi apparatus is involved in making cell secretions.",
   "(1) Secretory proteins (enzymes, hormones) are made by ribosomes on the rough ER and enter its lumen, where folding and first glycosylation occur.\n"
   "(2) They are carried in transport vesicles that bud from the ER and fuse with the cis face of the Golgi apparatus.\n"
   "(3) As they move through the cisternae from cis to trans face, they are modified - carbohydrates are added or trimmed (glycoproteins), "
   "sulphate or phosphate groups are added, and some are cut into active forms.\n"
   "(4) At the trans face they are sorted and packaged into secretory vesicles (and lysosomes for enzymes kept inside the cell).\n"
   "(5) Secretory vesicles move to the plasma membrane, fuse with it and release the contents by exocytosis; their membrane adds to the plasma membrane.\n"
   "Examples: digestive enzymes of the pancreas, mucus of goblet cells, insulin; in plants, cell wall polysaccharides. Secretory cells have a large Golgi."),
 X("Long", 3, 9, "3.4", "Describe the structure and functions of smooth and rough endoplasmic reticulum."),
 X("Long", 3, 10, "3.4", "Explain the role of lysosomes and peroxisomes in the cell."),
 X("Long", 3, 11, "3.4", "Describe the structure of the three fibres that make the cytoskeleton."),
 X("Long", 3, 12, "3.4", "Describe the formation and functions of lysosomes."),
 X("Long", 3, 13, "3.4", "Compare mitochondria and chloroplasts as organelles involved in energy conversion."),
 L(3, 14, 90, "3.4", "Describe the basic structure of a mitochondrion, from outside inward.",
   "Mitochondria are rod-shaped or oval organelles (about 0.5-1 \u00b5m wide, up to 10 \u00b5m long), the site of aerobic respiration.\n"
   "(1) Outer membrane: smooth, permeable to small molecules because of porin proteins.\n"
   "(2) Intermembrane space: between the two membranes; protons are pumped into it during electron transport.\n"
   "(3) Inner membrane: less permeable, folded into cristae that increase the surface area; carries the electron transport chain and "
   "stalked particles (F\u2081 particles / ATP synthase) that make ATP.\n"
   "(4) Matrix: gel-like fluid inside the inner membrane; contains Krebs cycle enzymes, circular DNA, 70S ribosomes, RNA and granules. Its own "
   "DNA and ribosomes let it make some of its proteins and divide, supporting the endosymbiont theory."),
 X("Long", 3, 15, "3.6", "Describe the pathway of protein signal and steroid signal from outside a cell to the inside."),
 L(3, 16, 90, "3.8", "Categorize and explain different types of stem cells.",
   "Stem cells are unspecialized cells that can divide repeatedly (self-renew) and differentiate into specialized cells.\n"
   "By potency: (1) Totipotent - can form all cell types including placenta (zygote and first cells of the embryo). (2) Pluripotent - can form "
   "all body cell types but not placenta (inner cell mass of blastocyst; embryonic stem cells). (3) Multipotent - form a few related types "
   "(bone marrow stem cells form blood cells). (4) Oligopotent - a few types (lymphoid stem cells). (5) Unipotent - one cell type (skin, muscle stem cells).\n"
   "By source: (1) Embryonic stem cells - from the blastocyst, pluripotent, raise ethical issues. (2) Adult (somatic) stem cells - in bone "
   "marrow, skin, liver; multipotent; repair tissues. (3) Induced pluripotent stem cells (iPSCs) - adult cells such as skin fibroblasts "
   "reprogrammed by adding genes to behave like embryonic stem cells. (4) Umbilical cord blood stem cells."),
 L(3, 17, 90, "3.8", "What are the advantages and disadvantages of using induced Pluripotent Stem Cells?",
   "iPSCs are adult body cells (e.g. skin fibroblasts) reprogrammed, by adding certain genes/factors, into a pluripotent state like embryonic stem cells.\n"
   "Advantages: (1) no destruction of embryos, so fewer ethical objections; (2) made from the patient's own cells, so the tissue matches and "
   "is not rejected by the immune system; (3) can form almost any cell type for repairing tissues; (4) used to model diseases and test drugs "
   "on human cells; (5) an unlimited supply can be grown.\n"
   "Disadvantages: (1) reprogramming can introduce genetic changes; (2) they may form tumours (teratomas) when transplanted; (3) directing them "
   "to become specific, fully functional cells is difficult and it is hard to ensure they work properly; (4) the process is slow, costly and inefficient."),
 I(3, 1, 90, "3.4", "If a researcher observes that a certain cell type has an exceptionally large Golgi apparatus, what can be inferred about the function of this cell?",
   "The Golgi apparatus modifies, sorts and packages proteins and other products into vesicles for secretion. A very large Golgi therefore "
   "shows that the cell is a secretory cell that produces large amounts of products for export, such as digestive enzymes (pancreatic acinar "
   "cells), hormones, mucus (goblet cells) or antibodies (plasma cells). Such a cell would also be expected to have much rough ER and many "
   "mitochondria. In plant cells it could mean active cell wall formation."),
 I(3, 2, 90, "3.6", "If a signalling molecule is lipid-soluble, like a steroid hormone, what is the most likely mechanism for its action within the target cell?",
   "A lipid-soluble molecule can diffuse directly through the phospholipid bilayer, so it does not need a surface receptor. Inside the cell "
   "it binds to a specific intracellular receptor protein in the cytoplasm or nucleus. The hormone-receptor complex enters the nucleus, binds "
   "to particular DNA sequences and acts as a transcription factor, switching certain genes on or off. The new mRNA is translated into "
   "proteins that produce the cell's response, so the effect is slower but longer lasting."),
 I(3, 3, 90, "3.7", "Why do we categorize endocytosis and exocytosis in active transport?",
   "Both processes need energy from ATP, which is the feature of active transport. Energy is used to change the shape of the membrane, to "
   "form and move vesicles along the cytoskeleton by motor proteins, and to fuse vesicles with the membrane. They can also move materials "
   "regardless of the concentration gradient, taking in or releasing large molecules and particles that cannot pass through the membrane. "
   "So they are called bulk (vesicular) active transport."),
 I(3, 4, 90, "3.4", "Justify why the membrane may be described as fluid.",
   "In the fluid mosaic model the phospholipid molecules are not fixed; they move sideways within their layer, rotate and (rarely) flip to "
   "the other layer, so the bilayer behaves like a fluid rather than a solid. Many membrane proteins also drift laterally, as shown when "
   "proteins of fused mouse and human cells mix within minutes. Unsaturated fatty acid tails keep it fluid, while cholesterol moderates "
   "fluidity. This fluidity allows vesicle formation, endocytosis, cell growth, and self-sealing of the membrane."),
]

globals().update(split(ITEMS))
