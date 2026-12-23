"""O1, Chapter 6, fig:mir-flat. Butan-2-one is flat at the carbon atom with the double bond. From above and from below come two hands."""

import numpy as np
from _o1_06 import CENTRE, IN, ONE, OTHER, OUT, broad, grey, named, page, polar, star, tint, words

from chb.figlib import FULL, figure

RANK = ("OH", "ethyl", "methyl", "H")


def letter(place):
    """R or S from the places of the four neighbours round the centre."""
    # In this file y points toward the reader, so its sign changes for a frame with the thumb of the right hand up.
    a, b, d = (np.array(place[g], float) * (1, -1, 1) for g in RANK[:3])
    return "R" if np.dot(np.cross(a, b), d) < 0 else "S"


# x to the right, y toward the reader, z up. The flat molecule lies in the level plane.
FLAT = {"OH": (0, -1.0, 0), "ethyl": (0.87, 0.5, 0), "methyl": (-0.87, 0.5, 0)}


def seen(p, at, s=1.0):
    """A slanted look on the level plane: what is nearer to the reader is lower on the page."""
    return np.array(at) + s * np.array([p[0] - 0.5 * p[1], p[2] - 0.42 * p[1]])


def product(side):
    """The places round the centre when the new H has come from one side: the other three bend away from it."""
    return {k: (v[0], v[1], -0.33 * side) for k, v in FLAT.items()} | {"H": (0, 0, 1.0 * side)}


# With the new H on top, OH, ethyl, methyl go with the clock for an eye above, so against the clock for an eye below: S.
assert letter(product(1)) == "S" and letter(product(-1)) == "R"
NAME = {"OH": "OH", "ethyl": r"$\mathrm{CH_2CH_3}$", "methyl": r"$\mathrm{CH_3}$", "H": "H"}
WAY = {"OH": (0.3, 0.16), "ethyl": (0.62, -0.16), "methyl": (-0.42, -0.1)}


def draw(c, place, at, s=1.15):
    o = np.array(at, float)
    for g, p in place.items():
        q = seen(p, at, s)
        near = p[1] > 0
        if near:                                          # a full wedge for the two groups that come toward the reader
            u = (q - o) / np.linalg.norm(q - o)
            n = 0.09 * np.array([-u[1], u[0]])
            c.path([tuple(o), tuple(q + n), tuple(q - n)], closed=True, fill="ink", color="ink", width=0.5)
        else:
            u = (q - o) / np.linalg.norm(q - o)
            n = np.array([-u[1], u[0]])
            if g == "H":
                c.segment(tuple(o), tuple(q), color=IN, width=1.6)
            else:                                         # a broken wedge for the group that goes away from the reader
                for k in np.linspace(0.2, 1, 6):
                    m = o + k * (q - o)
                    c.segment(tuple(m - 0.09 * k * n), tuple(m + 0.09 * k * n), color="ink", width=1.2)
        t = q + (np.array(WAY[g]) if g != "H" else (0, 0.24 * np.sign(p[2])))
        words(c, *t, NAME[g], IN if g == "H" else "ink")
    star(c, tuple(o), 0.12)


@figure("o1-06-flat-in-both-out", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="In the middle butan-2-one lies flat on a level sheet. A broad arrow with H comes from above and leads to one hand of butan-2-ol. A broad "
            "arrow with H from below leads to the other hand. Each is one half of the product.")
def flat(c):
    page(c, FULL, 3.0)
    at = (3.4, 3.8)
    sheet = [seen(p, at, 1.0) for p in ((-2.2, -1.5, 0), (2.2, -1.5, 0), (2.2, 1.5, 0), (-2.2, 1.5, 0))]
    c.path([tuple(p) for p in sheet], closed=True, fill=tint(CENTRE, 0.88), color="light", width=0.8, layer=0)
    o = np.array(at)
    for g in ("ethyl", "methyl"):
        q = seen(FLAT[g], at, 1.05)
        c.segment(at, tuple(q), color="ink", width=1.6)
        words(c, *(q + np.array([0.6 if g == "ethyl" else -0.36, -0.08])), NAME[g])
    q = seen((0, -1.0, 0), at, 1.05)
    for d in (-0.05, 0.05):
        c.segment((o[0] + d, o[1] - d), (q[0] + d, q[1] - d), color="ink", width=1.4)
    words(c, q[0] + 0.1, q[1] + 0.22, "O")
    star(c, at, 0.12)
    for side, y in ((1, 5.55), (-1, 1.95)):
        broad(c, (at[0] - 0.75, at[1] + 2.75 * side), (at[0] - 0.75, at[1] + 1.05 * side), 0.3, IN)
        words(c, at[0] - 0.2, at[1] + 2.4 * side, "H, from above" if side == 1 else "H, from below", IN, pos="right")
        place = product(side)
        broad(c, (6.1, 3.8 + 0.55 * side), (7.3, 3.8 + 1.2 * side), 0.2)
        draw(c, place, (9.75, y))
        hand = letter(place)
        z = y + 1.3 if side == 1 else y - 0.95
        words(c, 10.3, z, named(hand) + r"-butan-2-ol", ONE if hand == "S" else OTHER, pos="right")
        grey(c, 10.3, z - 0.45, "one half", pos="right")
    grey(c, 4.6, 2.9, "flat", pos="right")
