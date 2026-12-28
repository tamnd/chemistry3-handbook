"""T6, Chapter 2, fig:rfd-check-has-it-settled. Three outlets after a change of the flow: one at rest after two space times, one that still falls slowly, and one that swings."""

import math

from _t6 import TANK, curve, mol, page, plot, says, words
from _t6_02 import band

from chb.figlib import FULL, figure


@figure("t6-02-check-has-it-settled", size=(FULL, 2.8), kind="graph",
        alt="Three graphs of the outlet against time in space times, each with a grey band. In (a) the line falls and then stays "
            "level within the band from two space times on. In (b) the line falls in a slow straight way to the end. In (c) it "
            "swings up and down with the same height all the time.")
def views(c):
    page(c, FULL, 2.8)
    fs = [lambda t: 0.40 + 0.35 * math.exp(-1.9 * t), lambda t: 0.44 + 0.31 * math.exp(-2.4 * t) - 0.028 * t, lambda t: 0.45 + 0.30 * math.exp(-2 * t) * math.cos(4 * t) + 0.13 * (1 - math.exp(-t)) * math.sin(5 * t)]
    for k, f in enumerate(fs):
        x = 1.1 + 4.3 * k
        at = plot(c, (x, 1.4, x + 3.2, 5.6), (0, 5), (0, 0.8), (0, 1, 2, 3, 4, 5), (0, 0.4, 0.8), "space times", "", ytick=(lambda v: f"{v:g}") if k == 0 else (lambda v: ""))
        band(c, at, 0, 5, lambda t: f(t) - 0.02, lambda t: f(t) + 0.02, share=0.7)
        curve(c, at, f, 0, 5, colour=TANK, width=1.4)
        words(c, x + 1.6, 6.2, f"({'abc'[k]})")
    words(c, 0.2, 6.75, "outlet, mol/L", pos="right", colour="mutedtext", gap=0)
    says(c, 13.2, 6.75, "invented curves")
