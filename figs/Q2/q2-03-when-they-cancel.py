"""Q2, Chapter 3, fig:bas-cancel. The two errors in five sets, for the dipole moment of water. Data: data/Q2/water-ladder, ladder.csv."""
from _q2_03 import FULL, HF, MEASURED, SET, STRUT, WIDE, computed, figure, frame, ladder, lines, page


@figure("q2-03-when-they-cancel", size=(FULL, 2.75), aspect="auto", kind="graph",
        alt="Five rows for STO-3G, 6-31G, 6-31G*, cc-pVTZ and aug-cc-pVTZ. In each a grey arrow of 0.129 D goes right from the measured value 1.855 D. From its tip an orange arrow leads to the computed value: left to 1.725 for STO-3G, far right to 2.631 for 6-31G, to 2.220 for 6-31G*, to 2.026 for cc-pVTZ, and no arrow for aug-cc-pVTZ.")
def cancel(c):
    page(c, FULL, 2.75)
    l = ladder()
    end, m = l["aug-cc-pvtz"][2], 1.855
    f = frame(c, (1.65, 2.75), (0, 5), (2.9, 1.15, 13.0, 6.1))
    f.axes("", "", grid=False, xticks=[1.8, 2.0, 2.2, 2.4, 2.6], yticks=[])
    c.segment(f(m, 0), f(m, 5), color=MEASURED, width=1.8)
    c.text((f(m, 0)[0], 6.5), STRUT + "measured")
    for i, s in enumerate(("sto-3g", "6-31g", "6-31g*", "cc-pvtz", "aug-cc-pvtz")):
        y, v = 4.5 - i, l[s][2]
        c.text((0.1, f(0, y)[1]), STRUT + SET[s], pos="right", gap=0)
        c.arrow(f(m, y + 0.12), f(end, y + 0.12), color=HF, width=2.4)
        if abs(v - end) > 0.001:
            c.arrow(f(end, y - 0.12), f(v, y - 0.12), color=WIDE, width=2.4)
        computed(c, f(v, y - 0.12), HF, r=3)
        c.text(f(max(v, end), y - 0.08), STRUT + f"{v - m:+.2f}".replace("-", "−") + " D", pos="right", gap=7)
    lines(c, 13.1, 2.7, "grey: the method", pos="left", color=HF)
    lines(c, 13.1, 2.25, "orange: the set", pos="left", color=WIDE)
    c.text((7.9, 0.25), STRUT + "dipole moment, D")
