"""Q2, Chapter 3, fig:bas-two-errors. The error of the set and of the method for the dipole moment of water in 6-31G. Data: data/Q2/water-ladder, ladder.csv."""
from _q2_03 import FULL, HF, MEASURED, STRUT, WIDE, computed, figure, frame, ladder, lines, measured, page


@figure("q2-03-two-errors-two-causes", size=(FULL, 1.85), kind="drawing",
        alt="A line for the dipole moment from 1.7 to 2.8 D. A filled dot at 1.855 is the measured value, an open circle at 1.984 the end of the HF ladder, an open circle at 2.631 the value in 6-31G. "
            "An orange arrow of 0.647 leads from 1.984 to 2.631, the error of the set. A grey arrow of 0.129 leads from 1.855 to 1.984, the error of the method.")
def two(c):
    page(c, FULL, 1.85)
    l = ladder()
    end, v, m = l["aug-cc-pvtz"][2], l["6-31g"][2], 1.855
    f = frame(c, (1.68, 2.75), (0, 1), (0.5, 1.15, 13.0, 4.0))
    f.axes("", "", xticks=[1.8, 2.0, 2.2, 2.4, 2.6], yticks=[])
    y = f(0, 0.55)[1]
    for x in (m, end, v):
        c.segment((f(x, 0)[0], 1.15), (f(x, 0)[0], y + 0.4), color="light", width=0.9)
    c.arrow((f(m, 0)[0], y), (f(end, 0)[0], y), color=HF, width=3.0)
    c.arrow((f(end, 0)[0], y), (f(v, 0)[0], y), color=WIDE, width=3.0)
    measured(c, f(m, 0), MEASURED, r=3)
    computed(c, f(end, 0), HF, r=3)
    computed(c, f(v, 0), HF, r=3)
    lines(c, f(m, 0)[0] - 0.05, 3.95, "method,", "+0.129 D", pos="right", color=HF)
    lines(c, (f(end, 0)[0] + f(v, 0)[0]) / 2, 3.55, "error of the set, +0.647 D", color=WIDE)
    lines(c, f(m, 0)[0], 1.55, "measured", pos="left", gap=4, color=MEASURED)
    lines(c, f(end, 0)[0], 1.55, "end of the ladder", pos="right", gap=4, color=HF)
    lines(c, f(v, 0)[0], 1.55, "6-31G", pos="left", gap=4, color=HF)
    c.text((6.75, 0.25), STRUT + "dipole moment of water, D")
    assert abs(end - m - 0.1286) < 1e-4 and abs(v - end - 0.6474) < 1e-4
