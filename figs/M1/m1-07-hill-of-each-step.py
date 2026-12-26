"""M1, Chapter 7: hill of each step."""

import math

import numpy as np
from _m1_07 import FILL, ONE, RADICAL, THREE, graph, page, tint, words

from chb.figlib import FULL, figure


H = 2.2
STEPS = (("birth", 130.2, RADICAL), ("growth", 32.5, ONE), ("end", 25.0, THREE))


@figure("m1-07-hill-of-each-step", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Three hills on one axis of energy. The birth climbs 130 kilojoules per mole, the growth 32.5 and the end 25.")
def hills(c):
    page(c, FULL, H)
    f = graph(c, (0, 3), (0, 140), (1.35, 0.75, 13.3, 4.85), (), (0, 50, 100), "", "energy to climb in kJ/mol")
    for k, (name, high, ink) in enumerate(STEPS):
        pts = [f(k + 0.5 + s, high * math.exp(-(s / 0.17) ** 2)) for s in np.linspace(-0.48, 0.48, 81)]
        c.polygon([*pts, f(k + 0.98, 0), f(k + 0.02, 0)], fill=tint(ink, 0.88), color=None, layer=FILL)
        c.path(pts, color=ink, width=1.8)
        words(c, f(k + 0.5, 0)[0], 0.4, name)
        words(c, f(k + 0.5, 0)[0] + (0.75 if k == 0 else 0), f(0, high)[1] + (-0.2 if k == 0 else 0.25), f"{high:.0f}" if high > 100 or high == 25 else f"{high:.1f}", ink, "right" if k == 0 else "center")
