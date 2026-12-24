"""F7, Chapter 3, fig:fbd-wobble. Hydrogen peroxide with five twists, from the side and along its O-O bond."""

import math

import numpy as np
from _f7 import MIRROR
from _f7_02 import made
from _f7_03 import page, shown

from chb.figlib import FULL, elements, figure

TWISTS = (114, 147, 180, 213, 246)


def peroxide(twist):
    """H-O-O-H with the O-O bond along x: O-O 1.45, O-H 0.96 angstroms and 100 degrees at each O."""
    a, half = math.radians(100), 1.4518 / 2
    along, off = -0.962 * math.cos(a), 0.962 * math.sin(a)
    h = [(s * (half + along), off * math.cos(math.radians(s * twist / 2)), off * math.sin(math.radians(s * twist / 2))) for s in (1, -1)]
    return made("OOHH", [(half, 0, 0), (-half, 0, 0), *h], [(0, 1), (0, 2), (1, 3)])


@figure("f7-03-peroxide-that-wobbles", size=(FULL, 2.9), kind="molecule-3d",
        alt="Five shapes of hydrogen peroxide with the twists 114, 147, 180, 213 and 246 degrees, each from the side and along the O-O bond. The front O-H bond points up in all lower pictures, and the back one goes round. At 180 degrees the molecule is flat, a mirror contains it, and it has no hand. The shapes at 114 and 246 degrees are mirror pictures.")
def wobble(c):
    page(c, FULL, 2.9)
    for k, twist in enumerate(TWISTS):
        x = 1.4 + 2.67 * k
        model = peroxide(twist)
        flat = abs(np.linalg.det(model[1][1:] - model[1][0])) < 1e-6
        assert flat == (twist == 180)
        shown(c, model, (22, 16, 0.75, (x, 5.75)))
        o, r = (x, 2.75), 0.95
        if flat:
            c.segment((x, 1.45), (x, 4.05), color=MIRROR, width=1.6, dash="dashed")
        b = math.radians(90 - twist)
        c.segment(o, (x + r * math.cos(b), o[1] + r * math.sin(b)), color="muted", width=1.3)
        c.circle((x + r * math.cos(b), o[1] + r * math.sin(b)), 0.2, color="muted", fill="white", width=1.2)
        elements.atom(c, o, "O", 0.32)
        c.segment((x, o[1] + 0.32), (x, o[1] + r), color="ink", width=2.2)
        elements.atom(c, (x, o[1] + r), "H", 0.2)
        c.label((x, 0.95), rf"{twist}^\circ", pos="center")
        c.text((x, 0.35), "no hand" if flat else "a hand", size="small")
