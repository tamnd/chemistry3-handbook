"""F7, Chapter 6, fig:chr-three. Three things in ammonia after the mirror that holds x."""

import numpy as np
from _f7 import plane
from _f7_06 import INVERSION, MIRROR, THREE, TURN, X, Y, ammonia3, dart, page, spot3, wheel

from chb.figlib import FULL, figure


@figure("f7-06-arrow-wheel-and-pair", size=(FULL, 2.6), kind="molecule-3d",
        alt="Ammonia three times, with a mirror that holds one hydrogen atom, and three things after the move of this mirror. An arrow on the axis stands as before. A bent arrow round the axis runs the other way than its faint picture before. Of the two arrows across, x stays in the mirror and y points to the opposite side.")
def three(c):
    page(c, FULL, 2.6)
    m = THREE["s1"]
    assert np.allclose(m[:, 0], (1, 0, 0)) and np.allclose(m[:, 1], (0, -1, 0)) and np.allclose(m[:, 2], (0, 0, 1))
    for k, words in enumerate(("the arrow", "the wheel", "the pair")):
        v = (28, 24, 1.05, (2.25 + 4.48 * k, 3.0))
        more = plane(c, (1, 0, 0), *v, half=1.45)
        if k == 0:
            more += dart(c, v, (0, 0, 0.45), (0, 0, 2.15), TURN, 2.8, lift=3)
        if k == 1:
            more += wheel(c, v, 1.05, 0.72, 1, "muted", 1.2, "dashed", 2, start=100, by=250) + wheel(c, v, 1.55, 0.72, -1, INVERSION, 2.4, lift=3, start=-100, by=250)
        if k == 2:
            more += dart(c, v, (0, 0, 0), (0, 1.75, 0), "muted", 1.2, "dashed", 2)
            for j, (color, word) in enumerate(((X, "x"), (Y, "y"))):
                more += dart(c, v, (0, 0, 0), 1.75 * m[:, j], color, 2.6, lift=4)
                p = spot3(2.05 * m[:, j], v)[0]
                more.append((20, lambda p=p, color=color, word=word: c.label(p, word, pos="center", color=color)))
        ammonia3(c, v, more)
        c.text((v[3][0], 0.45), words)
    c.label((0.75, 5.9), r"\sigma_1", pos="center", color=MIRROR)
