"""Topics of the Class 10 Physics book (PECTAA 2026-27 English medium), with ALP 2026-27 (Notification 1266) removals marked.
Page = printed page number (PDF page - 3). Some section names are short forms where the scan hid the heading."""
import json
X = "removed"
T = {
 10: [("10.1","Thermal expansion of solids, liquids and gases",2),("10.2","Specific heat capacity",7,X),("10.3","Change of state",10),
      ("10.4","Evaporation",10,X),("10.5","Latent heat",13),("10.6","Superconductivity",15,X)],
 11: [("11.1","Conduction",20),("11.2","Convection in liquids and gases",21),("11.3","Heat transfer through radiation",25,X),("11.4","Greenhouse effect",29)],
 12: [("12.1","Waves and nature of waves",33),("12.2","Mechanical and electromagnetic waves",34),("12.3","Characteristics of waves and wave equation",37),
      ("12.4","Properties of waves",39,X),("12.5","Seismic and tsunami waves",41,X)],
 13: [("13.1","Production and propagation of sound",47),("13.2","Speed of sound",50),("13.3","Characteristics of sound",50),
      ("13.4","Reflection of sound (echo)",53,X),("13.5","Refraction and diffraction of sound",55,X),("13.6","Audible frequency, infrasound and ultrasound",56),
      ("13.7","Acoustic protection of buildings",59,X)],
 14: [("14.1","Reflection of light and mirrors",64),("14.2","Refraction of light",66),("14.2R","Prism and total internal reflection",69,X),
      ("14.3","Optical fibre",73,X),("14.4","Thin lenses and image formation",74),("14.5","Optical devices",80,X),("14.6","Image formation in the eye",81),
      ("14.7","Gravitational lens and acoustic lens",83,X),("14.8","Dispersion of light by prism",84,X)],
 15: [("15.1","Electric charge",89),("15.2","Electrostatic induction and electroscope",91),("15.3","Applications of electrostatics",93,X),
      ("15.4","Coulomb's law",95),("15.5","Electric field and field lines",96),("15.6","Conduction of electric charges",98,X),("15.7","Accumulation of charges",99,X)],
 16: [("16.1","Electric current",106),("16.2","Electromotive force and potential difference",108),("16.3","Ohm's law",112),
      ("16.4","Combination of resistances",113,X),("16.5","Electrical resistivity",115),("16.6","Potential divider, thermistors and LDRs",116),
      ("16.7","Resistor colour codes",117,X),("16.8","Common uses of electricity",119,X),("16.9","Electric power, Joule's law and kWh",119),
      ("16.10","Household circuits and safety",121,X)],
 17: [("17.1","Magnetic effects of steady current",127),("17.2","Force on a current-carrying conductor",130),("17.3","Turning effect on a current-carrying coil",131),
      ("17.4","Electric motor",132,X),("17.5","Uses of magnetic effects of current",133,X),("17.6","Earth's magnetic field",135)],
 18: [("18.1","Electromagnetic induction, Faraday's and Lenz's laws",139),("18.2","A.C. generator",143,X),("18.3","Transformer",144),
      ("18.4","Deflection of electron beam",146,X),("18.5","Waveform on oscilloscope",147,X),("18.6","Scattering of light",149,X),("18.7","Particle nature of light",150)],
 19: [("19.1","Semiconductors, diodes and LEDs",154),("19.2","Analog and digital electronics",158,X),("19.3","Boolean logic",159,X),
      ("19.4","Logic gates",161),("19.5","Applications of logic gates",163,X)],
 20: [("20.1","Atomic structure",168,X),("20.2","Atomic nucleus",169,X),("20.3","Isotopes",170,X),("20.4","Radioactivity and alpha, beta, gamma radiations",171),
      ("20.5","Radioactive decay",173,X),("20.6","Nuclear reactions: fission and fusion",175),("20.7","Interconversion of matter and energy",177),
      ("20.8","Activity, half-life and carbon dating",178),("20.9","Effects and uses of nuclear radiation",181,X)],
 21: [("21.1","Sun and planetary data",187,X),("21.2","Global warming and geothermal activity",190),("21.3","Radiation exposure",193)],
}
out = {"book": "Physics 10 (PECTAA 2026-27 English medium)",
       "note": "Topics marked removed are excluded by the ALP 2026-27 notification (1266); some exercise questions in live topics are excluded too.",
       "chapters": {str(c): [{"sec": t[0], "label": t[0].rstrip("R"), "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-10-physics.json", "w"), indent=1)
print(sum(len(v) for v in T.values()), "topics,", sum(1 for v in T.values() for t in v if len(t) > 3), "removed")
