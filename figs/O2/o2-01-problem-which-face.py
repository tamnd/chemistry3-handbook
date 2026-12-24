"""O2, Chapter 1, fig:mov-problem-face. Ethanal, pentan-3-one and pentan-2-one lying flat, with a hydride above."""

import math

from _o2 import IN, page
from _o2_01 import say, sticks

from chb.figlib import FULL, figure

H = 1.75
TILT, SCALE = 28, 0.66


def way(deg, r):
    a = math.radians(deg)
    return (r * math.cos(a), 0.0, -r * math.sin(a))


def chain(side, n):
    """n carbon atoms on the left (-1) or on the right (1) of the carbon atom of C=O, in the plane."""
    x, _, z = way(210 if side < 0 else 330, 1.5)
    out = [(x, 0.0, z)]
    for k in range(1, n):
        out.append((out[-1][0] + side * 1.3, 0.0, z - (0.75 if k % 2 else 0)))
    return out


THREE = (("ethanal", chain(-1, 1), "H", 2.2), ("pentan-3-one", chain(-1, 2), chain(1, 2), 6.3), ("pentan-2-one", chain(-1, 3), chain(1, 1), 11.3))


@figure("o2-01-problem-which-face", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three flat molecules seen from above and a little from the front. In each one the oxygen atom of C=O is at the back, a little to the right, and a hydride ion stands above the carbon atom. Ethanal has a methyl group on the left and an H atom on the right. "
            "Pentan-3-one has an ethyl group on each side. Pentan-2-one has a propyl group on the left and a methyl group on the right.")
def face(c):
    page(c, FULL, H)
    for name, left, right, x in THREE:
        places, words = {"C": (0, 0, 0), "O": way(90, 1.35)}, {"O": "O"}
        bonds = [("C", "O", 2)]
        for tag, atoms in (("l", left), ("r", right)):
            if atoms == "H":
                places["h"] = way(330, 1.3)
                bonds.append(("C", "h", 1))
                continue
            for k, p in enumerate(atoms):
                places[f"{tag}{k}"] = p
                bonds.append(("C" if k == 0 else f"{tag}{k - 1}", f"{tag}{k}", 1))
        see = sticks(c, places, bonds, words, (x, 1.65), -30, TILT, SCALE)
        if "h" in places:                       # black: only the hydride that comes in is blue
            c.circle(see(places["h"]), 0.22, color="white", width=0.1, fill="white")
            c.label(see(places["h"]), "\\mathrm{H}", pos="center", color="ink")
        q = see((0, 2.9, 0))
        c.circle(q, 0.3, color=IN, width=1.1, fill="white")
        c.label(q, "\\mathrm{H^-}", pos="center", color=IN)
        c.arrow(see((0, 2.25, 0)), see((0, 0.4, 0)), color=IN, width=1.2)
        say(c, x, 0.35, name)
