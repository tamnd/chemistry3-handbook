"""O1, Chapter 8, fig:sub-against-water. The rate of 2-chloro-2-methylpropane at 25 degrees in ethanol with more and more water, Cooper and co-authors (1948)."""

import math

from _o1_08 import CENTRE, OUT, page, table, tint, words

from chb.figlib import FULL, figure

ROWS = [r for r in table("solvent-1948", "rates") if r["celsius"] == "25" and r["way"] == "SN1+E1"]
CL = [(int(r["water_percent"]), 1e-5 * float(r["value"])) for r in ROWS if r["halide"].startswith("2-chloro")]
BR = [(int(r["water_percent"]), 1e-5 * float(r["value"])) for r in ROWS if r["halide"].startswith("2-bromo")]
assert len(CL) == 6 and len(BR) == 2 and round(CL[-1][1] / CL[0][1]) == 757 and round(BR[1][1] / CL[1][1]) == 40


@figure("o1-08-rate-against-water", size=(FULL, 2.9), kind="graph",
        alt="The constant of the first order against the share of water, on an axis with powers of ten. Six points of 2-chloro-2-methylpropane rise from 0.00000171 per second "
            "at 10 percent water to 0.00129 at 60 percent. Two points of 2-bromo-2-methylpropane stand at 0 and 20 percent, and the second one lies 40 times higher than the chloride with the same water. "
            "Half-lives on the right side go from 113 hours to 9 minutes.")
def against_water(c):
    page(c, FULL, 2.9)
    x0, x1, y0, y1 = 2.0, 10.6, 1.25, 6.8
    X = lambda w: x0 + (x1 - x0) * w / 65
    Y = lambda k: y0 + (y1 - y0) * (math.log10(k) + 6) / 3.4
    for n in range(-6, -2):
        c.segment((x0, Y(10.0 ** n)), (x1, Y(10.0 ** n)), color=tint("ink", 0.85), width=0.6)
        c.text((x0 - 0.2, Y(10.0 ** n)), "$10^{%d}$" % n, pos="left")
    c.segment((x0, y0), (x1, y0), color="ink", width=0.8)
    c.segment((x0, y0), (x0, y1), color="ink", width=0.8)
    for w in range(0, 61, 10):
        c.segment((X(w), y0), (X(w), y0 - 0.1), color="ink", width=0.8)
        c.text((X(w), y0 - 0.4), "$%d$" % w)
    words(c, (x0 + x1) / 2, 0.3, r"water in ethanol, percent of the volume", "mutedtext")
    words(c, 0.2, y1 + 0.3, r"$k$ in 1/s", "mutedtext", "right")
    for pts, colour in ((CL, CENTRE), (BR, OUT)):
        c.path([(X(w), Y(k)) for w, k in pts], color=colour, width=1.2)
        for w, k in pts:
            c.circle((X(w), Y(k)), 0.11, fill=colour, color=None)
    words(c, X(33), Y(3.2e-5), "2-chloro-2-methylpropane", CENTRE, "right")
    words(c, X(3), Y(9e-4), "2-bromo-2-methylpropane", OUT, "right")
    for w, k, say in ((10, CL[0][1], "half-life 113 h"), (60, CL[-1][1], "half-life 9 min")):
        words(c, X(w) + 0.25, Y(k) - (0.12 if w == 10 else 0), say, "ink", "right")
    assert round(math.log(2) / CL[0][1] / 3600) == 113 and round(math.log(2) / CL[-1][1] / 60) == 9
