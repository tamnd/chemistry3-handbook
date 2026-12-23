"""S14, Chapter 10, fig:ice-three-views. Ice in three views."""

import math

import numpy as np
from _s14 import LONE, pair
from _s14_10 import block, dots, net, step

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("s14-10-three-views-ice", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of ice. Three clear cubes. A net of rings of six: red balls for the oxygen atoms, joined by dotted lines. The formula H2O with two lone pairs, and "
            "four dotted lines that end at it: two at the H and two at the lone pairs.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9.4)
    block(see, 3.1, 2.75, 3.3, turn=4, r=0.4)
    block(see, 6.9, 2.7, 3.2, turn=-7, r=0.4)
    block(see, 5.0, 6.15, 3.2, turn=12, r=0.4)
    # one flat layer of the net, along the channels: two heights that are 0.9 angstrom apart, drawn as one
    o, _ = net(4, 4, 1)
    flat = {(round(float(x), 2), round(float(y), 2)) for x, y, _ in o}
    k, (x0, y0) = 0.8, (0.35, -0.55)
    at = [p for p in ((5 + k * (x - 3.6 + x0), 4.7 + k * (y - 5.85 + y0)) for x, y in sorted(flat)) if 0.6 < p[0] < 9.4 and 0.6 < p[1] < 8.8]
    near = k * 2.602
    for i, p in enumerate(at):
        for q in at[:i]:
            if math.dist(p, q) < 1.02 * near:
                dots(do, p, q, 0.42, 0.42, r=0.075, gap=0.28)
    for p in at:
        ch.atom(do, p, "O", r=0.42, show="none")
    # one molecule in signs
    m = np.array((5.0, 4.9))
    symbols.label(m, r"\mathrm{O}", pos="center")
    for a in (-142, -38):
        h = step(m, a, 1.9)
        symbols.segment(step(m, a, 0.55), step(m, a, 1.4), width=1.2)
        symbols.label(h, r"\mathrm{H}", pos="center")
        dots(symbols, step(h, a, 0.55), step(h, a, 2.1), r=0.075, gap=0.3)
    for a in (55, 125):
        pair(symbols, step(m, a, 0.62), a, LONE, gap=0.16, r=0.09)
        dots(symbols, step(m, a, 1.05), step(m, a, 3.3), r=0.075, gap=0.3)
    symbols.text((5, 1.0), "four dotted lines")
