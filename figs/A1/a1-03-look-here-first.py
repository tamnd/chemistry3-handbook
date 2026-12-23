"""A1, Chapter 3, fig:std-look-here. The surface of a crystal, where molecules of water arrive from the air and leave."""

import numpy as np
from _a1_03 import STRUT, W, heap, page, saucer

from chb.figlib import FULL, figure, particles

rng = np.random.default_rng(12)


@figure("a1-03-look-here-first", size=(FULL, 2.1), aspect="auto", kind="particles",
        alt="Left, a saucer with a white powder, and a small circle on its surface. Right, the content of the circle, much larger: below, the ordered rows of "
            "a crystal, above, single molecules of water in the air. Some arrows point at the surface and some away from it.")
def look(c):
    page(c, FULL, 2.1)
    heap(c, 1.75, saucer(c, 1.75, 1.2, 2.9), 2.0, 1.0, seed=2)
    c.circle((2.05, 2.25), 0.16, n=30, color="accent", width=1.4)
    x0, x1, y0, y1 = 4.3, W - 0.15, 0.2, 5.1
    c.segment((2.12, 2.4), (x0, y1), color="accent", width=0.8)
    c.segment((2.12, 2.1), (x0, y0), color="accent", width=0.8)
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="#F6FAFC", color="accent", width=1.2)
    top = 1.62
    c.polygon([(x0 + 0.03, y0 + 0.03), (x1 - 0.03, y0 + 0.03), (x1 - 0.03, top), (x0 + 0.03, top)], fill="#F1EFE6", color=None)
    for j in range(4):
        for i in range(24):
            big = (i + j) % 2 == 0
            c.circle((x0 + 0.27 + 0.366 * i, y0 + 0.21 + 0.36 * j), 0.17 if big else 0.12, n=22, fill="#C7D7E6" if big else "#E4C9A6", color="#6B7280", width=0.5)
    for k, (x, y) in enumerate(((5.1, 4.3), (5.75, 2.4), (6.6, 3.6), (7.5, 4.6), (7.75, 2.05), (8.6, 3.35), (9.5, 2.5), (9.9, 4.3), (10.9, 3.4), (11.45, 2.05), (12.1, 4.45), (12.75, 2.9))):
        particles.molecule(c, (x, y), "H2O", r=0.2, turn=float(rng.uniform(0, 360)))
        if k in (1, 6):
            c.arrow((x + 0.05, y - 0.35), (x + 0.2, top + 0.12), color="#1D4ED8", width=1.6)
        elif k in (4, 9):
            c.arrow((x + 0.1, y + 0.33), (x + 0.3, y + 1.05), color="#B45309", width=1.6)
    c.text((5.95, 1.95), STRUT + "arrives", pos="right", color="#1D4ED8")
    c.text((11.95, 2.35), STRUT + "leaves", pos="right", color="#B45309")
    c.text((1.75, 0.6), STRUT + "a powder in a saucer", color="mutedtext")
