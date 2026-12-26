"""O3, Chapter 7, fig:ham-amino. The amino ester from another solvent beside the line of the nine esters."""

import numpy as np
from _o3_07 import (
    FULL, HEIGHT_NINE, IN_ACETONE_25, NINE, RATE_NAME, RHO_NINE, SIGMA_NAME, dot, figure, graph, line, name, page, relative, say,
)

FAR = next((s, v) for p, g, s, v in relative(IN_ACETONE_25) if (p, g) == ("p", "NH2"))
assert round(FAR[1], 2) == -1.53


@figure("o3-07-amino-against-the-line", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The line of the nine esters, drawn on to the left as a dashed line. The amino ester stands as an open ring at sigma minus 0.66 "
            "and minus 1.53, close to the dashed line.")
def amino(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.3, 1.1, 13.0, 6.8), (-0.8, 0.9), (-2.2, 2.5), SIGMA_NAME, RATE_NAME, [-0.8, -0.4, 0, 0.4, 0.8], [-2, -1, 0, 1, 2], yd=0)
    low, high = min(x for x, _ in NINE), max(x for x, _ in NINE)
    line(c, f, RHO_NINE, HEIGHT_NINE, low, high)
    line(c, f, RHO_NINE, HEIGHT_NINE, -0.78, low, dash="dashed")
    for x, y in NINE:
        dot(c, f, x, y)
    dot(c, f, *FAR, name("p", "NH2"), "above", hollow=True, r=0.12, gap=7)
    say(c, *(np.array(f(FAR[0], FAR[1])) + (0.45, -0.25)), "other solvent, 25 °C", "mutedtext", "right")
    say(c, *f(0.30, 0.15), "the nine esters, 30 °C", "mutedtext", "right")
