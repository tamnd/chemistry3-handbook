"""O1, Chapter 5, fig:trn-ring-flip. Three models of methylcyclohexane on the way of a flip. A circle marks the methyl carbon."""

import numpy as np
from _o1_05r import DEAR, methyl_ring, page, space_model, words

from chb.figlib import FULL, figure

H = 2.2


def gap(theta):
    """The distance from a hydrogen of the methyl group to the nearest hydrogen of a corner that is two bonds away."""
    at, symbols, bonds, m = methyl_ring(theta)
    own = [b for a, b in bonds if a == m]
    far = [b for a, b in bonds if a in (2, 3, 4) and symbols[b] == "H"]
    return min(float(np.linalg.norm(at[i] - at[j])) for i in own for j in far)


assert gap(0) < 2.6 < gap(180)


@figure("o1-05-ring-flip-slider", size=(FULL, H), aspect="auto", kind="molecule-3d",
        alt="Three models of methylcyclohexane. In the first chair the methyl group stands upright over the ring. In the twist form the ring "
            "is bent. In the second chair the methyl group points outward.")
def ring_flip(c):
    page(c, FULL, H)
    for x, theta, name in ((2.2, 0, "chair, upright"), (6.7, 90, "twist form"), (11.2, 180, "chair, outward")):
        at, symbols, bonds, m = methyl_ring(theta)
        space_model(c, at, symbols, bonds, 20, 16, 0.55, (x, 2.7), ring=m, color=DEAR)
        words(c, x, 0.45, name)
