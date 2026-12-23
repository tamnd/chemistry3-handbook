"""O1, Chapter 10, fig:alk-metal. Hydrogen and ethene on a metal in three pictures. Drawn; the sizes of the metal atoms are round."""

import math

from _o1_10 import GREY, built, clouded, mol, page, tint, words

from chb.figlib import FULL, elements, figure, models

H, S = 2.2, 0.62
X = (2.2, 6.73, 11.25)
METAL = "#9CA3AF"


def floor(c, x, y=1.2):
    for k in range(5):
        c.circle((x + 0.78 * (k - 2), y), 0.39, fill=tint(METAL, 0.35), color="muted", width=0.7)


def hydrogen(c, x, y):
    elements.atom(c, (x, y), "H", 0.2, "symbol")


@figure("o1-10-hydrogen-on-a-metal", size=(FULL, H), kind="particles",
        alt="Three pictures over a row of metal atoms. First, a hydrogen molecule comes down to the metal, and ethene is above it. Second, two single hydrogen atoms sit on the metal, "
            "and ethene lies flat on it with its cloud. Third, ethane leaves the metal, and its two new hydrogen atoms are on the side of the metal.")
def metal(c):
    page(c, FULL, H)
    e = mol("ethene")
    for x in X:
        floor(c, x)
    for dx in (-0.17, 0.17):
        hydrogen(c, X[0] - 1.0 + dx, 2.6)
    c.path([(X[0] - 1.0, 2.35), (X[0] - 1.0, 1.75)], color=GREY, width=0.8, arrow="->")
    clouded(c, e, 1, 2, 10, 10, S, (X[0] + 0.6, 3.9))
    for dx in (-1.17, 1.17):
        hydrogen(c, X[1] + dx, 1.78)
    clouded(c, e, 1, 2, 10, 10, S, (X[1], 2.55))
    models.molecule(c, built("CC", _ethane()), 10, 10, 0.72, (X[2], 3.3))
    c.path([(X[2] + 1.6, 2.4), (X[2] + 1.6, 3.6)], color=GREY, width=0.8, arrow="->")
    words(c, X[2], 1.98, "two new hydrogen atoms", GREY)
    for x, t in zip(X, ("hydrogen lands", "single atoms on the floor", "both from one side"), strict=True):
        words(c, x, 0.3, t)


def _ethane():
    """Ethane with its ends turned so that two hydrogen atoms point down, one on each carbon atom: round lengths."""
    a = math.radians(109.5)
    u, v = -math.cos(a), math.sin(a)
    out = [(-0.77, 0, 0), (0.77, 0, 0)]
    for s in (-1, 1):
        for f in (270, 30, 150):
            out.append((s * (0.77 + 1.09 * u), 1.09 * v * math.sin(math.radians(f)), 1.09 * v * math.cos(math.radians(f))))
    return out
