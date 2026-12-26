"""M1, Chapter 9, fig:cop-why-a-bottle-has-two-monomers. Drawn, not measured: a few units of another shape disturb the packing."""

import math

from _m1_09 import GREY, page, panel, string, words
from chb.figlib import FULL, figure


@figure("m1-09-why-a-bottle-has-two-monomers", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left: five straight chains lie tidily side by side. Right: in each chain a few units of another kind make a bend, and the chains no longer fit side by side.")
def why_a_bottle_has_two_monomers(c):
    page(c, FULL, 2.6)
    for x0, x1, title, note in ((0.2, 6.5, "all units straight", "chains fit side by side: a crystal can grow"), (6.95, 13.25, "a few bent units", "chains do not fit: crystals grow slowly")):
        panel(c, x0, 1.2, x1, 5.9, k=0.97)
        words(c, x0 + 0.05, 6.25, title, pos="right")
        words(c, (x0 + x1) / 2, 0.65, note, colour=GREY)
    for k in range(5):
        string(c, [(0.75 + 0.4 * j, 1.95 + 0.8 * k) for j in range(14)], "a" * 14, r=0.12, width=1.0)
    for k, bends in enumerate(((4, 9), (7,), (3, 10), (6,), (5, 11))):
        x, y, spots, text = 7.45, 1.65 + 0.8 * k, [], ""
        angle = 0.0
        for j in range(14):
            spots.append((x, y))
            if j in bends:
                angle = 0.0 if angle else 0.2
                text += "b"
            else:
                text += "a"
            x, y = x + 0.4 * math.cos(angle), y + 0.4 * math.sin(angle)
        string(c, spots, text, r=0.12, width=1.0)
