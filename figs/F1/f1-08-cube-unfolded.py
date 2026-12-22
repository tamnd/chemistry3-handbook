"""F1, Chapter 8, fig:vec-cube-net. The net of an open box, with a slit at four corners."""

import itertools

import numpy as np
from _f1_08 import FIRST

from chb.figlib import WIDE, figure

S = 8.0
# the place of each marked corner on the net, the direction of its slit, and its place in the folded box
SLITS = (((S, 0), (-1, 1), (S, 0, 0)), ((0, S), (1, -1), (0, S, 0)), ((-S, 0), (1, 1), (0, 0, S)), ((2 * S, S), (-1, -1), (S, S, S)))
for p, q in itertools.combinations([s[2] for s in SLITS], 2):
    assert sum(a != b for a, b in zip(p, q, strict=True)) == 2      # no two of them share an edge


@figure("f1-08-cube-unfolded", size=(WIDE, 3.6), kind="drawing",
        alt="A net of five squares of 8 centimetres, one in the middle and one at each side. Four corners have a blue ring and a short slanting slit: "
            "two corners of the middle square, one outer corner of the left square and one outer corner of the right square.")
def cube_unfolded(c):
    c.fixed = 1.0
    k = 0.325

    def at(x, y):
        return (k * (x - S / 2), k * (y - S / 2))

    for x, y in ((0, 0), (-S, 0), (S, 0), (0, S), (0, -S)):
        c.polygon([at(x, y), at(x + S, y), at(x + S, y + S), at(x, y + S)], fill="light", color="none")
    outline = [(0, 0), (0, -S), (S, -S), (S, 0), (2 * S, 0), (2 * S, S), (S, S), (S, 2 * S), (0, 2 * S), (0, S), (-S, S), (-S, 0)]
    c.polygon([at(*p) for p in outline], fill="none", color="ink", width=1.6)
    for p, q in (((0, 0), (S, 0)), ((S, 0), (S, S)), ((S, S), (0, S)), ((0, S), (0, 0))):
        c.segment(at(*p), at(*q), color="ink", width=1.0, dash="dashed")
    for (x, y), way, _ in SLITS:
        end = np.array([x, y]) + 1.1 * np.array(way)
        c.segment(at(x, y), at(*end), color=FIRST, width=2.4)
        c.circle(at(x, y), 0.2, color=FIRST, width=1.6)
    c.text(at(S / 2, S / 2), "bottom", pos="center")
    for x, y in ((-S / 2, S / 2), (1.5 * S, S / 2), (S / 2, 1.5 * S), (S / 2, -S / 2)):
        c.text(at(x, y), "wall", pos="center", color="muted")
    c.arrow(at(0, -S - 1.4), at(S, -S - 1.4), color="ink", width=0.9)
    c.arrow(at(S, -S - 1.4), at(0, -S - 1.4), color="ink", width=0.9)
    c.text(at(S / 2, -S - 1.6), "8 cm", pos="below", gap=3)
