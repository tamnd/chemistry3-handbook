"""P4, Chapter 1, fig:rat-the-end-that-nobody-waited-for. Run 26 with the right end and with an end 5 mmHg off."""

import math

from _p4_01 import FORWARD, FULL, GONE26, HIDDEN, START, T26, USED, dots, frame, np, page, pl

from chb.figlib import figure

fits = {}
for off in (0, 5, -5):
    fits[off] = pl.linear_fit(T26, np.log(START - GONE26 + off))
assert [round(-fits[o].slope, 4) for o in (0, 5, -5)] == [0.0900, 0.0816, 0.1025]


@figure("p4-01-the-end-that-nobody-waited-for", size=(FULL, 2.7), kind="graph",
        alt="Logarithm of the N2O5 that is still to come against time for the 16 points of run 26. With the right end the points lie "
            "on a straight line, k 0.0900. With an end that is 5 mmHg too high they bend up, 0.0816. With an end 5 mmHg too low they "
            "bend down, 0.1025. The three sets lie together at the start and fly apart after 25 minutes.")
def ends(c):
    page(c, FULL, 2.7)
    f = frame(c, (0, 40), (1, 6), (1.0, 0.8, 9.6, 6.1))
    f.axes("t", "\\ln p", "min", "", xticks=range(0, 41, 10), yticks=range(1, 7), over=0.3)
    for off, colour, dash in ((5, HIDDEN, "dashed"), (-5, FORWARD, "dash dot"), (0, USED, "solid")):
        y = np.log(START - GONE26 + off)
        c.path(f.pts(T26, y), color=colour, width=1.1, dash=dash)
        dots(c, f, T26, y, color=colour, r=1.7)
        k = -fits[off].slope
        name = {0: "the right end", 5: "5 mmHg too high", -5: "5 mmHg too low"}[off]
        yy = {0: 2.82, 5: 3.72, -5: 1.92}[off]
        c.text(f(40.9, yy), name, pos="right", gap=0, color=colour)
        c.label(f(40.9, yy - 0.42), f"k = {k:.4f}\\ \\mathrm{{min^{{-1}}}}", pos="right", gap=0, color=colour)
