"""O2, Chapter 1, fig:mov-faces. A hydride comes to pentan-2-one from above and from below: two mirror images."""

import math

from _o2 import IN, page
from _o2_01 import GREY, say, sticks

from chb.figlib import FULL, figure, molecules

H = 2.75
S3 = math.sqrt(3) / 2
F = math.radians(19.5)
TURN, TILT, SCALE = -30, 24, 0.72


def way(deg, r, fold=0.0):
    a = math.radians(deg)
    return (r * math.cos(fold) * math.cos(a), -r * math.sin(fold), -r * math.cos(fold) * math.sin(a))


def ketone(fold=0.0):
    """The places of C, O, the methyl group and the three carbon atoms of the propyl group; O is behind, propyl on the left, methyl on the right."""
    p1 = way(210, 1.5, fold)
    p2 = (p1[0] - 1.35, p1[1] + (0.0 if not fold else 0.35 * math.copysign(1, fold)), p1[2] - 0.65)
    p3 = (p2[0] - 1.35, p2[1], p2[2] + 0.65)
    return {"C": (0, 0, 0), "O": way(90, 1.35, fold), "M": way(330, 1.5, fold), "1": p1, "2": p2, "3": p3}


BONDS = [("C", "M", 1), ("C", "1", 1), ("1", "2", 1), ("2", "3", 1)]


@figure("o2-01-both-faces", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Left: a flat molecule of pentan-2-one with oxygen behind and a little to the right, the propyl group on the left and the methyl group on the right. A hydride ion stands above the carbon atom of C=O and one below it, each with an arrow to it. "
            "Right: the two products. In the upper one the new H atom points up and the other three bonds lean down, in the lower one the H atom points down and the other three lean up. A dashed line between them is the mirror.")
def faces(c):
    page(c, FULL, H)
    a = (3.7, 3.55)
    see = sticks(c, ketone(), [*BONDS, ("C", "O", 2)], {"O": "O"}, a, TURN, TILT, SCALE)
    say(c, a[0] - 2.35, a[1] - 0.95, "propyl", "mutedtext")
    say(c, a[0] + 1.35, a[1] - 0.95, "methyl", "mutedtext")
    for s in (1, -1):
        q = see((0, 2.6 * s, 0))
        c.circle(q, 0.3, color=IN, width=1.1, fill="white")
        c.label(q, "\\mathrm{H^-}", pos="center", color=IN)
        c.arrow(see((0, 2.05 * s, 0)), see((0, 0.35 * s, 0)), color=IN, width=1.2)
        molecules.reaction_arrow(c, (5.75, a[1] + 1.65 * s), "->", 1.2)
        b = (10.1, a[1] + 1.75 * s)
        up = {**ketone(s * F), "H": (0, 1.15 * s, 0)}
        sticks(c, up, [*BONDS, ("C", "O", 1), ("C", "H", 3)], {"O": "OH", "H": "H"}, b, TURN, TILT, SCALE)
    say(c, 6.35, a[1] + 2.15, "from above", IN)
    say(c, 6.35, a[1] - 1.2, "from below", IN)
    c.segment((7.4, a[1]), (13.2, a[1]), color=GREY, width=0.9, dash="dashed")
    say(c, 13.2, a[1] + 0.27, "mirror", "mutedtext", "left")
