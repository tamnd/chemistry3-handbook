"""F7, Chapter 6, fig:chr-mean-arrow. A slanting arrow in ammonia, its six pictures from the side and from above, and their mean."""

import numpy as np
from _f7 import RIGHT, SAME, page
from _f7_06 import KIND, SIX, TEX, THREE, ammonia3, dart, elements, polar, spot3

from chb.figlib import FULL, figure

ARROW = np.array([1.45 * np.cos(np.radians(20)), 1.45 * np.sin(np.radians(20)), 1.15])


@figure("f7-06-mean-of-an-arrow", size=(FULL, 3.0), kind="molecule-3d",
        alt="Left: ammonia with one arrow that points up at a slant, and with its pictures after the six moves, which form a cone round the axis. Middle: the same six arrows from above. They form a star with pairs close together, and their parts across add up to zero. Right: the mean, a single green arrow that stands on the axis.")
def mean(c):
    page(c, FULL, 3.0)
    pictures = {n: THREE[n] @ ARROW for n in SIX}
    total = sum(pictures.values()) / 6
    assert np.allclose(total, (0, 0, ARROW[2]), atol=1e-6)
    v = (28, 24, 1.05, (2.4, 3.1))
    more = []
    for n in SIX:
        more += dart(c, v, (0, 0, 0), 1.45 * pictures[n], "ink" if n == "E" else KIND[n[0]], 2.8 if n == "E" else 1.5, "solid", 3)
    ammonia3(c, v, more)
    c.text((2.4, 0.45), "one arrow, six pictures")
    at = (7.2, 3.6)
    for a in (0, 120, 240):
        c.segment(at, polar(1.0, a, at), color="light", width=1.3)
        elements.atom(c, polar(1.0, a, at), "H", 0.2)
    elements.atom(c, at, "N", 0.27)
    for n in SIX:
        p = pictures[n]
        tip = (at[0] + 1.15 * p[0], at[1] + 1.15 * p[1])
        c.arrow(at, tip, color="ink" if n == "E" else KIND[n[0]], width=2.6 if n == "E" else 1.6)
        c.label((at[0] + 1.42 * p[0], at[1] + 1.42 * p[1]), TEX[n], pos="center", size="small", color=SAME if n == "E" else KIND[n[0]])
    c.text((7.2, 0.95), "from above: the parts")
    c.text((7.2, 0.45), "across cancel")
    v = (28, 24, 1.05, (11.5, 3.1))
    ammonia3(c, v, dart(c, v, (0, 0, 0), 1.75 * total, RIGHT, 3.2, lift=3))
    p = spot3(1.75 * total, v)[0]
    c.text((p[0], p[1] + 0.35), "the mean", color=RIGHT)
    c.text((11.5, 0.45), "one sixth of the sum")
