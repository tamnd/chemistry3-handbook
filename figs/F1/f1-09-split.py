"""F1, Chapter 9, fig:eig-split. A start of pure alpha as the mixture at rest and a surplus, and what one quarter does to each."""

import numpy as np

from _f1_09 import FIRST, KEEP, OTHER, REST, SWAP, M

from chb.figlib import FULL, figure

E = 100 * REST
D = 100 * REST[1] * SWAP
assert np.allclose(E + D, (100, 0)) and np.array_equal(np.round(0.69 * D, 1), (44.5, -44.5)) and np.allclose(E + 0.69 * D, M @ (100, 0))


@figure("f1-09-split", size=(FULL, 2.6), panels=3, kind="drawing",
        alt="Three graphs with alpha to the right and beta up. In each a green arrow goes from zero to 35.5, 64.5. From its tip a violet "
            "arrow goes down to the right, to 100, 0 at the start, to 80, 20 after 15 minutes and to 50, 50 after an hour. The green "
            "arrow is always the same and the violet one shrinks.")
def split(*cs):
    u = 0.028
    for c, n, words, end in zip(cs, (0, 1, 4), ("at the start", "after 15 min", "after 1 h"), ("(100, 0)", "(80, 20)", "(50.1, 49.9)"), strict=True):
        c.fixed = 1.0
        c.grid(0, 100 * u, 0, 80 * u, step=20 * u, color="light")
        t = E + 0.69**n * D
        assert end == f"({t[0]:g}, {t[1]:g})".replace("-0)", "0)") or np.allclose(t, [float(x) for x in end[1:-1].split(",")], atol=0.05)
        c.arrow((0, 0), E * u, color=KEEP, width=2.0)
        c.arrow(E * u, t * u, color=OTHER, width=2.0)
        c.arrow((0, 0), t * u, color=FIRST, width=1.2, dash="dashed")
        c.point(t * u, color=FIRST, r=2.2)
        c.text(t * u, end, pos="below" if n == 0 else "right", gap=5, color=FIRST)
        c.text((60 * u, 74 * u), {0: "64.5", 1: "64.5 × 0.69", 4: "64.5 × 0.69⁴"}[n], pos="right", gap=0, color=OTHER)
        c.view(-0.2, 3.85, -0.55, 2.4)
        c.caption = words
