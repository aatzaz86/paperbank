"""Topics of the Class 12 Physics book (PECTAA 2026, English medium; chapters numbered 13-21), with ALP 2026-27
(Notification 1258) removals marked. Page = printed page number (PDF page - 3). The ALP's page numbers for chapters 17-18
follow an earlier print; removals are matched by topic name."""
import json
X = "removed"
T = {
 13: [("13.1","Brownian motion",1),("13.2","Kinetic theory of gases",2),("13.3","Pressure in a gas (PV = ⅓Nm<v²>)",3),
      ("13.4","Average translational kinetic energy of a gas",6),("13.5","Kinetic theory and statistical physics",8),("13.6","Stellar evolution",9,X)],
 14: [("14.2","Simple harmonic motion",18),("14.3","Practical SHM systems (mass-spring, simple pendulum)",18),("14.4","SHM and uniform circular motion",22,X),
      ("14.5","Phase",25),("14.6","Graphical representation of SHM",28,X),("14.7","Conservation of energy in SHM",28),("14.8","Free and forced oscillations",32),
      ("14.9","Damped oscillations",32),("14.10","Resonance",33),("14.11","Sharpness of resonance",35,X)],
 15: [("15.1","Wavefronts",42),("15.2","Huygens' principle",43),("15.3","Interference and coherence",44),("15.4","Interference of microwaves",46,X),
      ("15.5","Young's double slit experiment",47),("15.6","Interference in thin films",50),("15.7","Newton's rings",51,X),("15.8","Diffraction grating",52,X),
      ("15.9","Diffraction of X-rays by crystals (Bragg's law)",53)],
 16: [("16.1","Electric potential difference",59),("16.2","Electric potential",59),("16.3","Electric potential energy",62),("16.4","Capacitors (parallel plate)",64),
      ("16.5","Dielectrics",66),("16.6","Combined capacitance of capacitors",68,X),("16.7","Energy stored in a capacitor",71),("16.8","Charging and discharging a capacitor",73),
      ("16.9","Exponential decay of a discharging capacitor",75,X),("16.10","Uses of capacitors",77)],
 17: [("17.1","Alternating current and its characteristics (rms, average, power)",82),("17.4","AC circuits",89),("17.5","AC through a resistor",89),
      ("17.6","AC through an inductor",91),("17.7","Choke",93),("17.8","AC through a capacitor",93),("17.10","AC through RC-series circuit",96,X),
      ("17.11","AC through RL-series circuit",97,X),("17.12","RLC-series circuit and resonance",99),("17.13","RLC-parallel circuit",102),("17.14","Rectification",103,X),
      ("17.16","Self induction and energy stored in an inductor",107),("17.17","Mutual induction",110)],
 18: [("18.1","Quantum theory of radiation",116),("18.2","Photoelectric effect",116),("18.3","Compton effect",120),("18.4","Wave nature of particles (de Broglie)",122),
      ("18.5","Wave-particle duality",124,X),("18.6","Electron microscope",125,X),("18.7","Atomic spectra",125,X),("18.8","Uncertainty principle",128)],
 19: [("19.1","Mass defect and binding energy",135),("19.2","Nuclear fission",137),("19.3","Nuclear reactor",140,X),("19.4","Nuclear fusion",142),
      ("19.5","Activity and half-life",144),("19.6","Radioactive tracers",147,X),("19.7","Annihilation reactions",148,X)],
 20: [("20.1","Ultrasound and piezoelectric effect",154),("20.2","Diagnostic use of ultrasound",155),("20.3","X-rays: production, spectra and imaging",157),
      ("20.4","Computed tomography (CT) scanning",159,X),("20.5","Positron emission tomography (PET) scanning",161,X)],
 21: [("21.1","Luminosity of stars",167),("21.2","Radiant flux intensity",168),("21.3","Standard candles",169),("21.4","Blackbody radiation (Wien, Stefan-Boltzmann)",169),
      ("21.5","Radius of a star",171),("21.6","Emission and absorption spectra of stars",171,X),("21.7","Cosmic redshift",172,X),("21.8","Hubble's law",173),
      ("21.9","Earth's climate system",175),("21.10","Ocean currents and wind patterns",176,X),("21.11","Global climate and energy budget",176),
      ("21.12","Atmospheric circulation and cells",178),("21.13","Role of salt and density in ocean circulation",179),("21.14","Thermohaline circulation",179),
      ("21.15","Satellite remote sensing",181,X)],
}
out = {"book": "Physics 12 (PECTAA 2026, English medium)",
       "note": "Topics marked removed are excluded by the ALP 2026-27 notification (1258); some exercise questions in live topics are excluded too.",
       "chapters": {str(c): [{"sec": t[0], "label": t[0], "name": t[1], "page": t[2], "removed": len(t) > 3} for t in v] for c, v in T.items()}}
json.dump(out, open("src/data/topics-punjab-12-physics.json", "w"), indent=1, ensure_ascii=False)
print(sum(len(v) for v in T.values()), "topics,", sum(1 for v in T.values() for t in v if len(t) > 3), "removed")
