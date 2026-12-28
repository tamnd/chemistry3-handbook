"""B3, Chapter 2, fig:dhm-bonds-to-water. The pair of A with T, closed and open. Each group of the edge that had the partner has a molecule of water in the open pair."""

import numpy as np
from _b3 import DNA, page, tint
from _b3_01 import panel, words
from _b3_02 import SOFT, WET, base, bond, dots, frame, group
from chb.figlib import FULL, figure


def water(c, o, towards, gives, s):
    """A molecule of water with its O at o. When it gives an H, this H points along towards; when it takes one, its lone pair does."""
    u = np.asarray(towards, float) / np.linalg.norm(towards)
    n = np.array([-u[1], u[0]])
    ways = (u, -0.25 * u + 0.97 * n) if gives else (-0.6 * u + 0.8 * n, -0.6 * u - 0.8 * n)
    c.circle(o, 0.3, fill=tint(WET, 0.85), color=None)
    for w in ways:
        h = o + 0.98 * s * w
        bond(c, o, h, 0.16, 0.16)
        group(c, h, "H")
    group(c, o, "O")


@figure("b3-02-bonds-to-water", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="Left, A and T lie side by side with two dotted lines between them, and below them two pairs of water molecules, each with one dotted line. Right, they stand apart, and four molecules of water lie between them, one at each of the four groups. There are four dotted lines, two at A and two at T.")
def bonds_to_water(c):
    page(c, FULL, 2.75)
    s = 0.45
    panel(c, 0.1, 0.15, 5.75, 6.85, pale=0.97)
    panel(c, 5.95, 0.15, 13.35, 6.85, pale=0.97)
    words(c, 2.9, 0.55, "closed: 2 bonds, and 2 in the water")
    words(c, 9.7, 0.55, "open: 4 bonds, all to water")
    y = 4.75
    a = base(c, "A", frame((2.75, y), s), tint(DNA, 0.88))
    t = base(c, "T", frame((2.75, y), s, True), tint(SOFT, 0.85))
    dots(c, a["HN6"], t["O4"])
    dots(c, a["N1"], t["HN3"])
    for x in (1.0, 3.6):
        p, q = np.array((x, 1.75)), np.array((x + 1.35, 2.0))
        u = (q - p) / np.linalg.norm(q - p)
        water(c, p, u, True, s)
        water(c, q, -u, False, s)
        dots(c, p + 0.98 * s * u, q)
    y = 3.85
    a = base(c, "A", frame((8.75, y), s), tint(DNA, 0.88))
    t = base(c, "T", frame((10.6, y), s, True), tint(SOFT, 0.85))
    for p, gives, move in ((a["HN6"], False, (0.85, 0.42)), (a["N1"], True, (1.25, -0.55)), (t["O4"], True, (-1.0, 0.85)), (t["HN3"], False, (-0.8, -0.35))):
        o = p + np.array(move)
        if gives:
            u = (p - o) / np.linalg.norm(p - o)
            water(c, o, u, True, s)
            dots(c, o + 0.98 * s * u, p)
        else:
            water(c, o, p - o, False, s)
            dots(c, p, o)
