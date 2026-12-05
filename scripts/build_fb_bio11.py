"""Build the Federal Board (FBISE) Biology 11 (HSSC-I) bank and topics from scripts/drafts/fb_bio11.py.
Units follow the model paper's topics; topic codes are internal (unit letter A-O). Kinds: obj / obj_s (0.5), srq (4), erq (6)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts")); sys.path.insert(0, os.path.dirname(__file__))
import fb_bio11 as d
from fb12_build import build

UNITS = {1: "Cell Biology", 2: "Biomolecules", 3: "Enzymes", 4: "Bioenergetics", 5: "Viruses", 6: "Bacteria", 7: "Fungi and Protists",
         8: "Plant Diversity", 9: "Plant Structure and Physiology", 10: "Animal Diversity", 11: "Ecology and Environment", 12: "Evolution",
         13: "Molecular Biology", 14: "Genetics and Inheritance", 15: "Human Reproduction"}
LETTER = {u: chr(64 + u) for u in UNITS}
SLO = {
    "A-01": "Cell organelles", "A-02": "Prokaryotic and eukaryotic cells", "A-03": "Cell membrane", "A-04": "Membrane transport",
    "A-05": "Stem cells", "A-06": "Cell wall", "A-07": "Cell signalling",
    "B-01": "Carbohydrates", "B-02": "Lipids", "B-03": "Nucleotides", "B-04": "Proteins",
    "C-01": "Enzyme action", "C-02": "Enzyme inhibition", "C-03": "Factors affecting enzymes", "C-04": "Digestive enzymes",
    "D-01": "Light-dependent reactions", "D-02": "Calvin cycle and photorespiration", "D-03": "Krebs cycle", "D-04": "Glycolysis",
    "D-05": "Electron transport chain and respiration", "D-06": "C₄ plants",
    "E-01": "Structure of viruses", "E-02": "Lytic and lysogenic cycles", "E-03": "HIV",
    "F-01": "Bacterial cell structure", "F-02": "Bacterial reproduction", "F-03": "Control of bacteria", "F-04": "Importance of bacteria",
    "G-01": "Fungi", "G-02": "Protists", "G-03": "Fungal diseases",
    "H-01": "Bryophytes", "H-02": "Ferns", "H-03": "Seed plants and angiosperms",
    "I-01": "Carnivorous plants", "I-02": "Leaf structure", "I-03": "Transport of water and food", "I-04": "Stomata", "I-05": "Osmosis in plants",
    "I-06": "Plant growth hormones", "I-07": "Photoperiodism", "I-08": "Supporting tissues",
    "J-01": "Flatworms", "J-02": "Arthropods and annelids", "J-03": "Chordates",
    "K-01": "Saprotrophs and decomposers", "K-02": "Nitrogen cycle", "K-03": "Greenhouse effect and global warming",
    "L-01": "Lamarckism", "L-02": "Homologous and analogous organs", "L-03": "Endosymbiotic theory", "L-04": "Evidence from the genetic code",
    "L-05": "Natural selection",
    "M-01": "Gene concept", "M-02": "RNA types", "M-03": "DNA as genetic material", "M-04": "Griffith's transformation experiment",
    "M-05": "Structure of DNA", "M-06": "Protein synthesis", "M-07": "Transcription",
    "N-01": "Polygenic inheritance", "N-02": "Epistasis", "N-03": "Incomplete dominance", "N-04": "Codominance",
    "N-05": "Sex determination", "N-06": "Chromosomal disorders",
    "O-01": "Male reproductive system", "O-02": "Hormonal control in males", "O-03": "Female reproductive system", "O-04": "Menstrual cycle",
}

if __name__ == "__main__":
    build(d, "B", "biology", UNITS, LETTER, SLO,
          "FBISE Assessment Framework and Model Question Paper, Biology HSSC-I, 50% MCQs (NCP 2022-23); National Book Foundation Biology 11",
          "Biology 11 (FBISE HSSC-I, NCP 2022-23), units = model paper topics", "B", cls=11)
