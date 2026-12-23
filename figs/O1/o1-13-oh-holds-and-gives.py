"""O1, Chapter 13, fig:oxy-holds. One molecule of ethanol with the three hydrogen bonds that its OH can take part in."""

import math

from _o1_13 import IN, OUT, aim, page, record, words

from chb.figlib import FULL, figure

W, H = 0.8 * FULL, 2.5


@figure("o1-13-oh-holds-and-gives", size=(W, H), aspect="auto", kind="particles",
        alt="A molecule of ethanol in the middle. A dashed line goes from its hydrogen atom on oxygen to the oxygen atom of a neighbour on the right, "
            "with the word gives. Two dashed lines come to its oxygen atom from the hydrogen atoms of two neighbours below, with the word takes.")
def oh_holds(c):
    page(c, W, H)
    mol = record("ethanol").with_hydrogens((3,))
    o = (5.0, 4.0)
    b = 0.95
    aim(c, mol, 3, o, 4, 8, h=(), bond=b, highlight=(3, 4))
    spot = lambda p, r, deg: (p[0] + r * math.cos(math.radians(deg)), p[1] + r * math.sin(math.radians(deg)))
    right = spot(o, 2.75, 8)
    aim(c, mol, 3, right, 4, -65, bond=b)
    c.segment(spot(o, b + 0.2, 8), spot(right, 0.24, 188), color=OUT, width=1.4, dash="dashed")
    words(c, *spot(o, 1.75, 21), "gives", OUT)
    for deg, flip in ((212, False), (296, True)):
        p = spot(o, 2.75, deg)
        aim(c, mol, 3, p, 4, deg - 180, flip=flip, bond=b)
        c.segment(spot(p, b + 0.2, deg - 180), spot(o, 0.26, deg), color=IN, width=1.4, dash="dashed")
    words(c, 4.95, 2.55, "takes two", IN)
