"""P2, Chapter 7, fig:cat-pass-and-tunnel. An analogy: a high pass and a low tunnel join the same two villages."""

import math

from _p2_07 import MARK, PEROXIDE

from chb.figlib import BACK, WIDE, figure, tint

X = [0.1 * i for i in range(107)]


def ground(x):
    """The height of the ground: 1.6 at the left village, 0.3 at the right one, and a mountain between them."""
    side = 1.6 if x < 4.8 else 0.3
    return side + (5.6 - side) * math.exp(-(((x - 4.8) / (1.35 if x < 4.8 else 1.55)) ** 2))


HILL = [(x, ground(x)) for x in X]


def house(c, x, y):
    c.path([(x, y), (x + 0.6, y), (x + 0.6, y + 0.45), (x + 0.3, y + 0.8), (x, y + 0.45)], closed=True, width=0.9,
           fill="white")


@figure("p2-07-pass-and-tunnel", size=(WIDE, 2.7), kind="drawing",
        alt="A mountain with a village at its left foot and a second village lower down at its right foot. A road goes over "
            "the pass. A second road goes through a short tunnel far below the pass. Both roads join the same villages, "
            "and the road over the pass is still open.")
def pass_and_tunnel(c):
    c.path([*HILL, (10.6, -0.7), (0, -0.7)], closed=True, color=None, fill=tint("muted", 0.82), layer=BACK)
    c.path(HILL, color=PEROXIDE, width=1.4)
    c.path([(1.7, 1.63), (3.0, 1.95), (4.4, 1.85), (6.0, 1.25), (7.2, 0.75), (8.6, 0.32)], smooth=True,
           color=MARK, width=1.6, dash="dashed")
    for x in (0.2, 0.95):
        house(c, x, 1.6)
    for x in (9.0, 9.75):
        house(c, x, 0.3)
    c.text((4.85, 5.7), "the pass, still open", pos="above", color=PEROXIDE, gap=3)
    c.text((4.8, 2.2), "the tunnel", pos="above", color=MARK, gap=2)
    c.text((0.85, 1.2), "start", color="ink")
    c.text((9.65, -0.1), "end", color="ink")
