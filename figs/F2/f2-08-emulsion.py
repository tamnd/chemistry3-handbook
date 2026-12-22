"""F2, Chapter 8, fig:dis-emulsion. A band of foam between two layers, and two drops in it that do not meet."""

import math
import random

from _f2_08 import note
from _f2_08_funnel import LIGHT, OIL, WET, beaker

from chb.figlib import FULL, figure

GUARD = "#7A2A6B"


@figure("f2-08-emulsion", size=(FULL, 2.4), panels=2, share=False, kind="particles",
        alt="Left, a glass with water below, solvent above, and between them a white band full of drops. Right, two drops of solvent close together in water. Each is covered by a skin of small particles, "
            "and a thin film of water stays between the skins.")
def emulsion(a, b):
    a.view(-4, 9.5, -0.5, 8.6)
    a.caption = "the band in the middle"
    a.path([(-3, 0), (3, 0), (3, 2.6), (-3, 2.6)], closed=True, color=None, fill=WET)
    a.path([(-3, 4.7), (3, 4.7), (3, 7.0), (-3, 7.0)], closed=True, color=None, fill=OIL)
    a.path([(-3, 2.6), (3, 2.6), (3, 4.7), (-3, 4.7)], closed=True, color=None, fill="#E9EDF0")
    rng, drops = random.Random(5), []
    for _ in range(4000):
        r = rng.uniform(0.09, 0.34)
        p = (rng.uniform(-2.95 + r, 2.95 - r), rng.uniform(2.62 + r, 4.68 - r))
        if all(math.dist(p, q) > r + s + 0.02 for q, s in drops):
            drops.append((p, r))
    assert len(drops) > 60
    for p, r in drops:
        a.circle(p, r, fill=OIL, color=LIGHT, width=0.4)
    beaker(a, 0, 0, w=6.0, h=8.0)
    for y, words in ((5.9, "solvent"), (3.6, "emulsion"), (1.3, "water")):
        note(a, (4.2, y), words, (2.4, y))
    b.view(-6.0, 6.0, -4.1, 3.9)
    b.caption = "two drops of it"
    b.path([(-6, -4), (6, -4), (6, 3.8), (-6, 3.8)], closed=True, color=None, fill=WET)
    for s in (-1, 1):
        m, R = (2.75 * s, 0.4), 2.1
        b.circle(m, R, fill=OIL, color=LIGHT, width=0.8)
        for i in range(20):
            t = 2 * math.pi * (i + 0.5) / 20
            b.circle((m[0] + (R + 0.18) * math.cos(t), m[1] + (R + 0.18) * math.sin(t)), 0.2, fill=GUARD, color=GUARD, width=0.3)
        b.text(m, "solvent", gap=0)
    note(b, (0.0, -2.9), "a skin of small particles", (-1.9, -1.72), pos="below")
