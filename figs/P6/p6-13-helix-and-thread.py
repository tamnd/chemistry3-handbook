"""P6, Chapter 13, fig:nei-helix. The still picture of the moving figure: ten links, loose and wound."""

import itertools

from _p6_13 import DARK, ENERGY, FULL, SMALL, cos, page, radians, sin, words
from chb.figlib import figure

LOOSE = ((-7.2, -4.6, 0.0), (-5.3, -1.6, 1.4), (-6.0, 1.5, -0.7), (-3.3, 3.9, 0.4), (-0.7, 2.3, 2.7), (0.2, -0.9, 0.8), (2.6, -3.0, -1.2), (5.6, -1.4, 0.5),
         (5.4, 2.2, 1.7), (7.7, 4.4, -0.4))
WOUND = tuple((2.3 * sin(radians(100 * i)), 1.5 * (i - 4.5), 2.3 * cos(radians(100 * i))) for i in range(10))
K, R = 0.36, 0.24          # cm for one ångström, and the size of a ball on the page


def rod(x0, p, q):
    """The two ends of a rod between the balls p and q, where it comes out of their surfaces."""
    far = R / K / sum((a - b) ** 2 for a, b in zip(p, q)) ** 0.5
    return [(x0 + K * (p[0] + h * (q[0] - p[0])), 3.95 + K * (p[1] + h * (q[1] - p[1]))) for h in (far, 1 - far)]


@figure("p6-13-helix-and-thread", size=(FULL, 2.9), kind="molecule-3d",
        alt="Two threads of ten balls. Left a loose one with a bent path. Right the same ten links as an upright right-handed helix "
            "with 3.6 links in one turn. Six dashed lines go from a link to the fourth one after it.")
def f(c):
    page(c, FULL, 2.9)
    def seen(p, turn, tilt):
        a, b = radians(turn), radians(tilt)
        x, z = p[0] * cos(a) + p[2] * sin(a), p[2] * cos(a) - p[0] * sin(a)
        return x, p[1] * cos(b) - z * sin(b), p[1] * sin(b) + z * cos(b)
    for x0, thread, name in ((3.5, LOOSE, "loose"), (9.9, WOUND, "wound")):
        pts = [seen(p, 20, 10) for p in thread]
        at = [(x0 + K * p[0], 3.95 + K * p[1]) for p in pts]
        items = [(p[2] + 0.01, "ball", i) for i, p in enumerate(pts)]
        items += [((pts[i][2] + pts[i + 1][2]) / 2, "stick", i) for i in range(9)]
        if name == "wound":
            items += [((pts[i][2] + pts[i + 4][2]) / 2, "bond", i) for i in range(6)]
        for _, what, i in sorted(items):
            if what == "stick":
                c.segment(*rod(x0, pts[i], pts[i + 1]), color="ink", width=2.6)
            elif what == "bond":
                c.segment(*rod(x0, pts[i], pts[i + 4]), color=ENERGY, width=1.0, dash="dashed")
            else:
                c.circle(at[i], R, color="ink", fill=DARK if name == "wound" else "white", width=0.9)
        words(c, x0, 0.55, name)
    words(c, 11.35, 4.4, "dashed:", pos="right", size=SMALL, color=ENERGY)
    words(c, 11.35, 3.95, "hydrogen", pos="right", size=SMALL, color=ENERGY)
    words(c, 11.35, 3.5, "bond", pos="right", size=SMALL, color=ENERGY)
    steps = [sum((a - b) ** 2 for a, b in zip(p, q)) ** 0.5 for t in (LOOSE, WOUND) for p, q in itertools.pairwise(t)]
    assert all(3.6 < s < 4.0 for s in steps), steps
