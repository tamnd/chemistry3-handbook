"""P1, Chapter 6, fig:orb-one-and-two-s. Thin slices through 1s, 2s and 3s of hydrogen on one scale, with the nodes."""

import math

from _p1_06 import SHADE, page, speckle
from _p1_06d import MINUS, NODES, PLUS, RING, slice_dots

from chb.figlib import FULL, figure

S = 3.1 / 1250                            # cm for 1 pm


@figure("p1-06-one-and-two-s", size=(FULL, 2.72), kind="orbital",
        alt="Three slices through clouds of dots, on one scale. 1s is a small round spot. 2s has a small spot, then an empty "
            "ring at 106 picometres, and a wide ring of dots. 3s has a spot, an empty ring at 101 picometres, a ring of dots, "
            "an empty ring at 376 picometres, and a very wide ring of dots. Dashed circles mark the empty rings.")
def s_orbitals(c):
    page(c, 13.46, 6.9)
    for n, x, count in ((1, 1.0, 400), (2, 4.3, 1400), (3, 10.15, 3000)):
        at = (x, 3.85)
        pts = [p for p in slice_dots(n, 0, 0, count) if math.hypot(p[0], p[1]) < 1290]
        for sign, colour in ((1, PLUS), (-1, MINUS)):
            speckle(c, ((at[0] + S * y, at[1] + S * z) for y, z, s in pts if s == sign), colour=colour, size=1.0)
        for r in NODES.get((n, 0), ()):
            c.circle(at, S * r, color=RING, width=0.8, dash="dashed", layer=3)
        c.text((x, 0.32), f"{n}s", pos="center", gap=0)
    c.segment((1.0 - S * 250, 6.35), (1.0 + S * 250, 6.35), color=SHADE, width=1.2)
    c.text((1.0, 6.35), "500 pm", pos="above", gap=2, size="footnotesize")
