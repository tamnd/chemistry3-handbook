"""A3, Chapter 11: slope of three ions."""

from _a3_11 import ANALYTE, DISTURB, GREY, RIGHT, Graph, ion, nernst, page, words
from chb.figlib import FULL, figure


@figure("a3-11-slope-of-three-ions", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Voltage against activity from a hundred thousandth to a tenth, in steps of ten. The line for potassium rises by 59 "
            "millivolts for each step, the line for calcium by 30, and the line for fluoride falls by 59. All meet at one "
            "thousandth.")
def slope_of_three_ions(c):
    page(c, FULL, 2.8)
    g = Graph(c, (-5, -1), (-140, 140), (1.6, 1.3, 9.0, 4.9), [(k, f"$10^{{{k}}}$") for k in range(-5, 0)], [-100, -50, 0, 50, 100], "activity of the ion", "voltage, mV")
    c.segment(g(-5, 0), g(-1, 0), color=GREY, width=0.7, dash="dashed")
    for s, t, ink, dash in ((nernst(), "potassium, $z = 1$", ANALYTE, "solid"), (nernst(charge=2), "calcium, $z = 2$", RIGHT, "dashed"), (-nernst(), "fluoride, $z = -1$", DISTURB, "dotted")):
        c.segment(g(-5, -2 * s), g(-1, 2 * s), color=ink, width=1.9, dash=dash)
        words(c, 10.75, g(-1, 2 * s)[1], t, ink, "right")
