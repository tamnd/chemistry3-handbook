"""O3, Chapter 7, fig:ham-milestone-line. The nine esters with their line, the two worst points in rings and the amino ester as an open point."""

import numpy as np
from _o3_07 import FULL, HEIGHT_NINE, OUT, RATE_NAME, RHO_NINE, SIGMA_NAME, dot, esters, figure, graph, lg, line, name, page, say

FAR = lg(8.40e-5 / 2.87e-3)
MISS = sorted(((abs(v - HEIGHT_NINE - RHO_NINE * s), p, g) for p, g, s, v in esters()), reverse=True)[:2]
assert {(p, g) for _, p, g in MISS} == {("p", "F"), ("m", "Cl")}


@figure("o3-07-milestone-line", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The nine esters against sigma with the line of the slope 2.48. Rings mark para F, above the line, and meta Cl, below it. An open "
            "point far to the left at minus 0.66 and minus 1.53 is the amino ester, close to the line drawn on.")
def milestone_line(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.3, 1.1, 13.0, 6.75), (-0.75, 0.9), (-2, 2.4), SIGMA_NAME, RATE_NAME, [-0.6, -0.4, -0.2, 0, 0.2, 0.4, 0.6, 0.8], [-2, -1, 0, 1, 2], yd=0)
    line(c, f, RHO_NINE, HEIGHT_NINE, -0.32, 0.86)
    line(c, f, RHO_NINE, HEIGHT_NINE, -0.72, -0.32, dash="dashed")
    for p, g, s, v in esters():
        ringed = (p, g) in {("p", "F"), ("m", "Cl")}
        dot(c, f, s, v, name(p, g), "above left" if g == "H" else "left" if v > HEIGHT_NINE + RHO_NINE * s else "right", gap=9 if ringed else 5)
        if ringed:
            c.circle(tuple(f(s, v)), 0.24, color=OUT, width=1.4)
    dot(c, f, -0.66, FAR, name("p", "NH2"), "below right", hollow=True, gap=6)
    say(c, *(np.array(f(-0.66, FAR)) + (1.75, -0.3)), "from another solvent", "mutedtext", "right")
