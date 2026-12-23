"""S14, Chapter 11, fig:gia-pencil-on-paper. The tip of a pencil over the fibres of paper, from the side."""

import math

from _s14_11 import CARBON, STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

FIBRES = ((0.3, 1.2, 0.0), (1.55, 1.5, 0.3), (2.7, 1.1, 1.2), (3.95, 1.55, 2.0), (5.2, 1.2, 0.7), (6.4, 1.5, 2.6), (7.65, 1.1, 1.7), (8.8, 1.5, 0.4), (10.05, 1.2, 2.2), (11.3, 1.5, 1.0), (12.5, 1.15, 0.1))


def pile(c, x, y, turn, n=4, long=0.75):
    """A flake: a few thin plates on each other, each a little to the side."""
    a = math.radians(turn)
    for k in range(n):
        s, h = 0.09 * k, 0.085 * k
        p = (x + s * math.cos(a) - h * math.sin(a), y + s * math.sin(a) + h * math.cos(a))
        c.segment(p, (p[0] + long * math.cos(a), p[1] + long * math.sin(a)), color=CARBON, width=1.7)


@figure("s14-11-pencil-on-paper", size=(FULL, 1.95), kind="particles",
        alt="The tip of a pencil from the side, over a rough row of pale round fibres. An arrow shows that it moves to the right. Behind it small dark piles of plates lie on the tops of the fibres. "
            "In front of it the fibres are free.")
def pencil_on_paper(c):
    page(c, FULL, 1.95)
    for x, y, t in FIBRES:
        c.circle((x + 0.3, y - 0.75), 0.62, fill="#EADFC6", color="#B8A67E", width=0.7, layer=FILL)
    for x, y, t in FIBRES:
        c.circle((x + 0.25, y), 0.62, fill="#F6F1E7", color="#B8A67E", width=0.9)
    for x, y, turn in ((0.25, 1.86, 6), (1.45, 2.16, -4), (2.6, 1.76, 8), (3.9, 2.22, 3), (5.05, 1.86, -5), (6.15, 2.2, 5)):
        pile(c, x, y, turn, n=5)
    lean = math.radians(68)                          # the pencil leans to the right, and its tip is worn flat
    u, n = (math.cos(lean), math.sin(lean)), (math.sin(lean), -math.cos(lean))
    side = [((7.35 + d * u[0] + s * w * n[0]), (1.95 + d * u[1] + s * w * n[1])) for s in (1, -1) for d, w in ((0.0, 0.16), (2.1, 0.75), (3.6, 1.15))]
    c.polygon([*side[:3], *side[:2:-1]], fill=tint("#B7791F", 0.45), color="ink", width=1.0)
    c.polygon([side[0], side[1], side[4], side[3]], fill=tint(CARBON, 0.2), color="ink", width=1.0)
    c.arrow((10.3, 3.9), (11.9, 3.9), width=1.8)
    c.text((11.1, 4.3), STRUT + "the pencil moves")
    c.text((3.5, 3.6), STRUT + "flakes stay on the fibres")
    c.segment((3.5, 3.35), (2.95, 2.3), color="muted", width=0.7)
    c.segment((3.5, 3.35), (4.25, 2.75), color="muted", width=0.7)
    c.text((11.2, 2.75), STRUT + "fibres of the paper")
    c.segment((11.2, 2.5), (11.5, 2.05), color="muted", width=0.7)
