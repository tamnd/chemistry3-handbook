"""B1, Chapter 5, fig:fld-solid. The wrong idea of a protein as a stone, and the same chain at four moments."""

import numpy as np
from _b1 import STRUT, cross, page
from _b1_05 import beads, opened, places
from chb.figlib import FULL, figure


def loose(x, y, step, seed, much):
    """The folded chain with each bead moved a little, more at the border than inside."""
    rng = np.random.default_rng(seed)
    p = places(x, y, step)
    far = np.linalg.norm(p - (x, y), axis=1) / (2 * step)
    return p + much * step * far[:, None] * rng.uniform(-1, 1, p.shape)


@figure("b1-05-error-solid-thing", size=(FULL, 2.4), kind="drawing",
        alt="Left: a grey stone with a word protein on it, crossed out in red. Right: four pictures of one chain of 19 beads, joined by arrows. In the first, second and fourth it is folded, each time a bit different. In the third it is open.")
def draw(c):
    page(c, FULL, 2.4)
    y = 3.2
    c.polygon([(0.45, y - 0.7), (0.75, y + 0.45), (1.45, y + 0.95), (2.25, y + 0.65), (2.55, y - 0.15), (2.2, y - 0.85), (1.1, y - 1.0)], fill="#C9CDD3", color="#4B5563", width=1.2)
    c.path([(0.75, y + 0.45), (1.35, y + 0.2), (2.25, y + 0.65)], color="#6B7280", width=0.8)
    c.path([(1.35, y + 0.2), (1.25, y - 0.45), (1.1, y - 1.0)], color="#6B7280", width=0.8)
    cross(c, 1.5, y - 0.02, 1.05, width=2.2)
    c.text((1.5, 1.35), STRUT + "a stone")
    c.segment((3.15, 0.5), (3.15, 5.6), color="light", width=0.9)
    xs = (4.55, 7.15, 9.75, 12.3)
    for k, x in enumerate(xs):
        at = opened(x, y - 0.2, 0.345) if k == 2 else loose(x, y, 0.42, (3, 5, 0, 11)[k], (0.12, 0.3, 0, 0.3)[k])
        beads(c, at, r=0.15, width=1.6)
        c.text((x, 1.35), STRUT + ("folded", "folded", "open", "folded again")[k])
        if k:
            c.arrow((xs[k - 1] + 1.12, y - 0.75) if k != 3 else (x - 1.42, y - 0.75), (x - 1.05, y - 0.75), color="ink", width=0.9)
    c.text((1.75, 5.35), STRUT + "not so")
    c.text((8.4, 5.35), STRUT + "one chain, four moments")
