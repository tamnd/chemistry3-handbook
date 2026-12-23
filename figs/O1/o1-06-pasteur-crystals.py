"""O1, Chapter 6, fig:mir-crystals. A simple crystal with four cut corners, and its mirror image."""

import itertools

import numpy as np
from _o1_06 import ONE, OTHER, crystal, grey, page, plane, words

from chb.figlib import FULL, figure

# No turn brings the cut corners of the one crystal onto those of the other: a box with three unequal edges has only the half turns.
CUT = {s for s in itertools.product((1, -1), repeat=3) if np.prod(s) == 1}
IMAGE = {(-a, b, d) for a, b, d in CUT}
for turn in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)):
    assert {tuple(int(k) for k in np.multiply(turn, s)) for s in CUT} == CUT
    assert not CUT & IMAGE


@figure("o1-06-pasteur-crystals", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Two crystals like boxes, with small coloured faces where corners are cut off. Between them stands a broken line, the mirror. The "
            "corners that are cut at the one crystal are whole at the other.")
def crystals(c):
    page(c, FULL, 1.95)
    m = 2.54 * FULL / 2
    crystal(c, m - 3.1, 2.8, 1, 1.12)
    crystal(c, m + 3.1, 2.8, -1, 1.12)
    plane(c, m, 0.75, m, 4.75)
    grey(c, m, 0.4, "mirror")
    words(c, m - 3.1, 0.4, "small faces, one way", ONE)
    words(c, m + 3.1, 0.4, "small faces, the other way", OTHER)
