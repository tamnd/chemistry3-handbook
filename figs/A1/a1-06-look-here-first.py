"""A1, Chapter 6, fig:act-look-here. One plus ion with two rings of neighbours, and the strip of the seven verbs."""

import math

import numpy as np
from _a1 import strip
from _a1_06 import MINUS, PLUS, STRUT, W, ion, page

from chb.figlib import FULL, figure

INNER = (-1, 1, -1, -1, -1, 1)
OUTER = (1, -1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1)
assert (INNER.count(-1), INNER.count(1), OUTER.count(-1), OUTER.count(1)) == (4, 2, 7, 6)


@figure("a1-06-look-here-first", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A plus ion in the middle of two rings. The first ring holds four minus ions and two plus ions, the second ring seven minus ions and six plus ions. Above "
            "stand the seven verbs of an analysis, and compare is lit.")
def look(c):
    page(c, FULL, 3.0)
    strip(c, 0.1, W - 0.35, 7.15, lit=("compare",))
    x0, y0, rng = 3.6, 3.25, np.random.default_rng(6)
    for r in (1.55, 2.85):
        c.circle((x0, y0), r, n=120, color="muted", width=0.8, dash="dashed")
    ion(c, x0, y0, 1, 0.34, width=1.6)
    for signs, r, size in ((INNER, 1.0, 0.24), (OUTER, 2.2, 0.24)):
        for k, z in enumerate(signs):
            a = 2 * math.pi * k / len(signs) + rng.uniform(-0.12, 0.12) + 0.4
            s = r + rng.uniform(-0.18, 0.18)
            ion(c, x0 + s * math.cos(a), y0 + s * math.sin(a), z, size)
    for y, (a, b), name, more in ((4.75, (4, 2), "first ring", "two more minus than plus"), (2.2, (7, 6), "second ring", "one more minus than plus")):
        c.text((7.6, y + 0.75), STRUT + name, pos="right", gap=0)
        for k in range(a):
            ion(c, 7.85 + 0.55 * k, y + 0.2, -1, 0.2)
        for k in range(b):
            ion(c, 7.85 + 0.55 * k, y - 0.35, 1, 0.2)
        c.text((7.6, y - 0.95), STRUT + more, pos="right", color="mutedtext", gap=0)
    assert MINUS != PLUS
