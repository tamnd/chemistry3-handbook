"""Q2, Chapter 3, fig:bas-ladder-dipole. The dipole moment of water by HF in sixteen sets, and the measured value. Data: data/Q2/water-ladder, ladder.csv."""
from _q2_03 import AUG, DEF2, DUNNING, FULL, HF, HYBRID, INK, MEASURED, POPLE, SET, STRUT, WIDE, computed, figure, frame, ladder, lines, math, page


@figure("q2-03-ladder-of-dipoles", size=(FULL, 3.35), aspect="auto", kind="graph",
        alt="A graph with the number of functions from 7 to 201 to the right and the dipole moment from 1.6 to 2.7 D upwards. The points go up from 1.73 to 2.63 D and come down in a zigzag. From 40 functions on the sets with wide functions lie at 1.98 to 2.00 D. A black line at 1.855 D is the measured value, and no family ends there.")
def dipoles(c):
    page(c, FULL, 3.35)
    l = ladder()
    f = frame(c, (math.log2(6), math.log2(240)), (1.6, 2.75), (1.2, 1.15, 12.95, 7.55))
    f.axes("", "", grid=True, xticks=[math.log2(k) for k in (6.25, 12.5, 25, 50, 100, 200)], xticklabels=["6", "12", "25", "50", "100", "200"], yticks=[1.6, 1.8, 2.0, 2.2, 2.4, 2.6])
    c.segment(f(math.log2(6), 1.855), f(math.log2(240), 1.855), color=MEASURED, width=1.8)
    where = {"sto-3g": "below right", "3-21g": "left", "6-31g": "right", "6-31g*": "below left", "6-31g**": "above", "6-311++g**": "above right", "cc-pvdz": "below left", "cc-pvqz": "above", "cc-pv5z": "above",
             "aug-cc-pvdz": "below", "aug-cc-pvtz": "below", "def2-tzvp": "above right"}
    for family, col, dash in ((POPLE, HF, "dashed"), (DUNNING, HYBRID, "solid"), (AUG, WIDE, "solid"), (DEF2, INK, "dotted")):
        at = [f(math.log2(l[s][0]), l[s][2]) for s in family]
        c.path(at, color=col, width=1.1, dash=dash)
        for s, p in zip(family, at, strict=True):
            computed(c, p, col, r=2.6)
            if s in where:
                c.text(p, STRUT + SET[s], pos=where[s], gap=3, color=col)
    computed(c, f(math.log2(l["def2-tzvpd"][0]), l["def2-tzvpd"][2]), WIDE, r=2.6)
    lines(c, *f(math.log2(100), 1.80), "measured, 1.855 D", pos="right", color=MEASURED)
    c.text(f(math.log2(70), 2.2), STRUT + "cc-pVTZ", pos="right", gap=0, color=HYBRID)
    c.segment(f(math.log2(69), 2.18), f(math.log2(59), 2.045), color=HYBRID, width=0.6)
    c.text((0.05, 7.95), STRUT + "dipole moment, D", pos="right", gap=0)
    c.text((7.0, 0.25), STRUT + "number of functions")
