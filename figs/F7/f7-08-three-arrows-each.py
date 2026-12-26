"""F7, Chapter 8, fig:wig-three-arrows. Water with three arrows on each atom, and the sum of them."""

import numpy as np
from _f7 import page
from _f7_08 import WATER, X, Y, Z, ball_and_stick, from_edge, spot3

from chb.figlib import FULL, figure


@figure("f7-08-three-arrows-each", size=(FULL, 2.5), kind="drawing",
        alt="A large molecule of water with three arrows on each atom: x comes toward the reader, y goes to the right and z goes up. The atoms have the names O, H1 and H2. Beside it stands the product: three atoms times three arrows are nine arrows.")
def three_each(c):
    page(c, FULL, 2.5)
    v = (28, 18, 2.35, (4.3, 3.75))
    parts = []
    for p in WATER:
        for color, word, way in zip((X, Y, Z), "xyz", np.eye(3), strict=True):
            (a, z), (b, w) = spot3(p, v), spot3(np.array(p) + 0.52 * way, v)
            a, b = from_edge(a, b, 0.33 if p == WATER[0] else 0.27)
            end = (b[0] + {"x": -0.22, "y": -0.32, "z": -0.2}[word], b[1] + {"x": -0.08, "y": 0.2, "z": 0.0}[word])
            parts.append((max(z, w) - 0.02, lambda a=a, b=b, color=color: c.arrow(a, b, color=color, width=2.0)))
            parts.append((99, lambda end=end, word=word, color=color: c.label(end, word, pos="center", size="small", color=color)))
    at = ball_and_stick(c, v, "OHH", WATER, [(0, 1), (0, 2)], size=1.35, more=parts)
    for p, word, d in ((at[1], r"\mathrm{H1}", (-0.62, -0.1)), (at[2], r"\mathrm{H2}", (-0.4, -0.5))):
        c.label((p[0] + d[0], p[1] + d[1]), word, pos="center", color="mutedtext")
    for y, words in ((4.2, "3 atoms"), (3.4, "3 arrows on each"), (2.2, "9 arrows")):
        c.text((10.6, y), words)
    c.label((8.75, 3.4), r"\times", pos="center")
    c.segment((8.6, 2.8), (12.6, 2.8), color="ink", width=1.0)
    assert 3 * len(WATER) == 9
