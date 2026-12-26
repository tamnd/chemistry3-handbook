"""B1, Chapter 8, fig:mmk-brake. Two runs with the brake of the products and without it. Still picture of a model to move."""

import numpy as np
from _b1 import page
from _b1_03 import graph
from _b1_08 import BRAKE, KM, RMAX, RUN, plain, sample, say, share
from chb.figlib import FULL, figure


@figure("b1-08-slide-the-products", size=(FULL, 3.0), kind="graph",
        alt="Share of the sugar that has been split against time for 20.8 and 83 millimoles per litre, each as a solid line with the brake and a dashed line without it. Both pairs begin together and "
            "part later, and the solid line is always the lower one.")
def draw(c):
    page(c, FULL, 3.0)
    at = graph(c, 1.35, 1.35, 11.4, 5.4, (0, 240), (0, 1.1), range(0, 241, 40), (0, 0.25, 0.5, 0.75, 1), "time in minutes", "share of the sugar that has been split", fx=plain, fy=plain)
    t = 240 * np.linspace(0, 1, 120) ** 1.3
    for s0, p, side in ((20.8, (85, 1.045), "center"), (83.0, (150, 0.68), "right")):
        free, slow = ([share(s0, v, KM, RMAX, a) for v in t] for a in (0.0, BRAKE))
        assert all(x >= y for x, y in zip(free, slow)) and share(s0, 10, KM, RMAX) - share(s0, 10, KM, RMAX, BRAKE) < 0.03
        c.path([at(*q) for q in zip(t, free)], color=RUN[s0], width=1.6, dash="dashed")
        c.path([at(*q) for q in zip(t, slow)], color=RUN[s0], width=2.4)
        say(c, at(*p), f"{s0:g} mmol/L", side, RUN[s0])
    x, y = at(150, 0.26)
    sample(c, x, y, "ink", "without the brake", "dashed", width=1.6)
    sample(c, x, y - 0.6, "ink", "with the brake", width=2.4)
