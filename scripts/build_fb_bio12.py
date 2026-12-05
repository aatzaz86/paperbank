"""Build the Federal Board (FBISE) Biology 12 (HSSC-II) bank and topics from scripts/drafts/fb_bio12.py.
Units are the content areas of the FBISE Assessment Framework (NCP 2022-23). Kinds: obj (1), srq (3), erq (6-7)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "drafts")); sys.path.insert(0, os.path.dirname(__file__))
import fb_bio12 as d
from fb12_build import build

UNITS = {1: "Gaseous Exchange", 2: "Excretion and Osmoregulation", 3: "Digestion", 4: "Circulation", 5: "Support and Movement",
         6: "Thermoregulation and Homeostasis", 7: "Nervous System and Sense Receptors", 8: "Endocrine System", 9: "Immunity",
         10: "Biotechnology", 11: "Biostatistics and Data Handling", 12: "Structural and Computational Biology",
         13: "Pharmacological Drugs", 14: "Climate Change", 15: "Selected Topics"}
LETTER = {**{u: "R" for u in range(1, 7)}, 7: "G", 8: "G", 9: "I", 10: "J", 11: "K", 12: "L", 13: "T", 14: "U", 15: "V"}
SLO = {
    "R-01": "Respiratory surfaces", "R-02": "Human respiratory system", "R-03": "Mechanism of breathing", "R-04": "Control of breathing",
    "R-05": "Transport of oxygen", "R-06": "Chloride shift", "R-07": "Transport of carbon dioxide", "R-08": "Respiratory disorders and smoking",
    "R-10": "Osmoregulation in animals", "R-11": "Structure and function of the nephron", "R-12": "Ultrafiltration",
    "R-14": "Reabsorption in the loop of Henle", "R-15": "Concentration of urine", "R-16": "Role of ADH", "R-19": "Kidney stones",
    "R-21": "Urinary tract infections", "R-22": "Dialysis and kidney transplant",
    "R-26": "Stomach and gastric digestion", "R-27": "Bile and the liver", "R-28": "Digestion in the small intestine",
    "R-29": "Pancreatic and intestinal enzymes", "R-30": "Absorption of fats", "R-31": "Absorption in the small intestine",
    "R-33": "Digestive disorders",
    "R-38": "Structure of the heart", "R-42": "Cardiac cycle", "R-44": "Pacemaker and conducting system", "R-46": "Electrocardiogram",
    "R-48": "Blood pressure", "R-53": "Lymphatic system", "R-55": "Cardiovascular disorders",
    "R-62": "Bone fracture and repair", "R-63": "Joints", "R-64": "Intervertebral disc and disc slip", "R-65": "Skeletal disorders",
    "R-66": "Osteoporosis and arthritis", "R-67": "Structure of skeletal muscle", "R-68": "Sliding filament model",
    "R-69": "Role of calcium in contraction", "R-70": "Muscle fatigue and tetany",
    "R-74": "Ectotherms and endotherms", "R-75": "Homeostasis and negative feedback", "R-77": "Responses to heat",
    "R-78": "Responses to cold", "R-80": "Role of the hypothalamus", "R-83": "Fever",
    "G-06": "Resting membrane potential", "G-08": "Action potential", "G-09": "Saltatory conduction", "G-11": "Synaptic transmission",
    "G-12": "Neurotransmitters", "G-16": "Sense receptors in skin", "G-20": "Nervous disorders", "G-22": "Drugs and the nervous system",
    "G-29": "Pituitary gland", "G-30": "Anterior pituitary hormones", "G-31": "Thyroid gland", "G-33": "Pancreas and blood glucose",
    "G-35": "Adrenal gland", "G-36": "Nervous and hormonal coordination",
    "I-03": "Skin as a barrier", "I-05": "Phagocytes and macrophages", "I-07": "Inflammation and fever", "I-08": "Antibodies",
    "I-09": "Antibody-mediated immunity", "I-12": "Types of immunity", "I-15": "Interferons", "I-20": "Allergy", "I-21": "Autoimmunity",
    "J-02": "Restriction enzymes", "J-03": "Recombinant DNA tools", "J-04": "Polymerase chain reaction", "J-05": "Vectors and insulin production",
    "J-06": "Genetically modified organisms",
    "K-02": "Measures of central tendency and spread", "K-03": "Calculating statistics", "K-04": "Error bars", "K-06": "Experimental design",
    "L-01": "Structural biology", "L-04": "Structural homology", "L-05": "Biological databases", "L-06": "Computational biology",
    "T-01": "Drug discovery", "T-04": "Antibiotics", "T-05": "Antivirals and monoclonal antibodies",
    "U-01": "Causes of climate change", "U-02": "Climate change and the oceans", "U-03": "Climate change, flora and fauna",
    "V-04": "Omics, synthetic biology and biological computers",
}

if __name__ == "__main__":
    build(d, "B", "biology", UNITS, LETTER, SLO,
          "FBISE Assessment Framework and Model Question Paper, Biology HSSC-II (NCP 2022-23); National Book Foundation Biology 12",
          "Biology 12 (FBISE HSSC-II, NCP 2022-23), topics = Assessment Framework content areas", "B")
