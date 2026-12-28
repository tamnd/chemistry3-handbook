"""Q2, Chapter 3, fig:bas-ladder-energy. The HF energy of water in sixteen sets. Data: data/Q2/water-ladder, ladder.csv."""
from _q2_03 import AUG, DEF2, DUNNING, FULL, HF, HYBRID, INK, POPLE, SET, STRUT, WIDE, computed, figure, frame, ladder, lines, math, page

LIMIT = -76.0676          # our estimate of the end, sec:bas-trust


@figure("q2-03-ladder-of-energies", size=(FULL, 3.35), aspect="auto", kind="graph",
        alt="A graph with the number of functions from 12 to 220 to the right, on a scale with equal steps for equal factors, and the energy from minus 76.08 to minus 75.95 hartree upwards. The points of each family fall along a curve and come close to a dashed line at minus 76.0676. "
            "STO-3G and 3-21G lie far above the picture.")
def energies(c):
    page(c, FULL, 3.35)
    l = ladder()
    f = frame(c, (math.log2(11), math.log2(240)), (-76.075, -75.948), (1.9, 1.15, 12.95, 7.55))
    f.axes("", "", grid=True, xticks=[math.log2(k) for k in (12, 25, 50, 100, 200)], xticklabels=["12", "25", "50", "100", "200"],
           yticks=[-76.06, -76.04, -76.02, -76.00, -75.98, -75.96], yticklabels=["−76.06", "−76.04", "−76.02", "−76.00", "−75.98", "−75.96"])
    c.segment(f(math.log2(11), LIMIT), f(math.log2(240), LIMIT), color=INK, width=1.0, dash="dashed")
    where = {"6-31g": "right", "6-31g*": "right", "6-31g**": "left", "6-311++g**": "below left", "cc-pvdz": "below left", "cc-pvqz": "above", "cc-pv5z": "above",
             "aug-cc-pvdz": "above right", "def2-svp": "right"}
    for family, col, dash in ((POPLE[2:], HF, "dashed"), (DUNNING, HYBRID, "solid"), (AUG, WIDE, "solid"), (DEF2, INK, "dotted")):
        at = [f(math.log2(l[s][0]), l[s][1]) for s in family]
        c.path(at, color=col, width=1.1, dash=dash)
        for s, p in zip(family, at, strict=True):
            computed(c, p, col, r=2.6)
            if s in where:
                c.text(p, STRUT + SET[s], pos=where[s], gap=3, color=col)
    computed(c, f(math.log2(l["def2-tzvpd"][0]), l["def2-tzvpd"][1]), INK, r=2.6)
    lines(c, 13.0, 7.1, "far above the picture:", "STO-3G at −74.963, 3-21G at −75.585", pos="left", color=HF)
    c.text(f(math.log2(66), -76.0455), STRUT + "cc-pVTZ", pos="right", gap=0, color=HYBRID)
    c.segment(f(math.log2(65.5), -76.047), f(math.log2(59.3), -76.0552), color=HYBRID, width=0.6)
    c.text((0.05, 7.95), STRUT + "energy, " + r"$E_\mathrm{h}$", pos="right", gap=0)
    c.text((7.4, 0.25), STRUT + "number of functions")
    lines(c, *f(math.log2(12), LIMIT - 0.004), "estimate of the end", pos="right")
