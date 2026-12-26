"""O3, Chapter 7, fig:ham-problem-ortho. Four ortho esters on the para ruler, with the line of the nine others."""

import numpy as np
from _o3_07 import ESTERS_ORTHO, FULL, HEIGHT_NINE, OUT, RATE_NAME, RHO_NINE, dot, figure, graph, lg, line, name, page, say, sigma

FOUR = [(g, sigma("p", g) if g != "NO2" else 0.77, lg(k / 81.7)) for g, k in ESTERS_ORTHO.items()]


@figure("o3-07-problem-ortho-leaves", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The line of the nine esters with the slope 2.48, and four squares for ortho guests on the para ruler. CH3 at minus 0.17 and minus "
            "0.71, below the line. F at 0.06 and 0.75, above it. Cl at 0.22 and 0.51, a little below it. NO2 at 0.77 and 1.05, far below it.")
def ortho_leaves(c):
    page(c, FULL, 2.8)
    f = graph(c, (1.3, 1.1, 13.0, 6.25), (-0.35, 0.9), (-1, 2.3), r"$\sigma_p$ of the guest", RATE_NAME, [-0.2, 0, 0.2, 0.4, 0.6, 0.8], [-1, 0, 1, 2], yd=0)
    line(c, f, RHO_NINE, HEIGHT_NINE, -0.32, 0.86)
    say(c, *(np.array(f(0.5, HEIGHT_NINE + RHO_NINE * 0.5)) + (-0.3, 0.35)), "the nine others", "accent", "left")
    for g, s, v in FOUR:
        dot(c, f, s, v, name("o", g), "left" if g == "F" else "right", colour=OUT, r=0.11, gap=6, square=True)
