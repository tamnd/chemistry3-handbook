"""P5, Chapter 9, fig:cfl-lone-pair. The three highest levels of a group C=O and two jumps."""

import math

from _p5 import atom
from _p5_09 import FULL, GREY, JUMP, SHAKE, W, figure, page, say, says, tint
from _rows_09 import lobe

H = 2.7


@figure("p5-09-lone-pair-up", size=(FULL, H), kind="energy-profile",
        alt="Three levels of a group C=O. The lowest is the filled pi cloud, with one half above both atoms and one half below. A little higher is the filled lone pair n at the oxygen alone; it lies across the bond in the plane of the molecule, with one half to the front and one to the back. Far above is the empty pi-star cloud, with four separate halves. A long arrow goes from pi to pi-star, and a shorter one from n to pi-star.")
def draw(c):
    page(c, FULL, H)
    levels = ((1.35, "π cloud, filled"), (2.65, "lone pair n, filled"), (5.7, "π* cloud, empty"))
    for k, (y, name) in enumerate(levels):
        c.segment((1.0, y), (5.0, y), width=1.6)
        say(c, 5.15, y, name)
        if k < 2:
            for d, up in ((1.35, 1), (1.52, -1)):
                c.arrow((d, y - 0.2 * up), (d, y + 0.24 * up), width=0.9)
    c.arrow((2.35, 1.35), (2.35, 5.68), color=JUMP, width=1.7)
    c.arrow((4.0, 2.65), (4.0, 5.68), color=SHAKE, width=1.7, dash="dashed")
    say(c, 2.2, 4.2, "strong", pos="left", color=JUMP)
    say(c, 3.85, 4.2, "weak", pos="left", color=SHAKE)
    x = 9.4
    for k, y in enumerate((1.35, 3.45, 5.7)):
        a, b = (x, y), (x + 1.15, y)
        if k == 0:
            for s in (1, -1):
                c.path([(x + 0.575 + 1.0 * _c(t), y + s * (0.18 + 0.5 * max(0.0, _s(t)))) for t in range(0, 181, 6)], closed=True, color=JUMP if s == 1 else "mutedtext", width=0.9, fill="#D3B1F0" if s == 1 else "#E3E6EA")
                say(c, x + 0.575, y + s * 0.42, "$+$" if s == 1 else "$-$", pos="center", size="footnotesize")
        elif k == 1:
            c.polygon([(x - 0.75, y - 0.62), (x + 1.75, y - 0.62), (x + 2.4, y + 0.62), (x - 0.1, y + 0.62)], color=GREY, width=0.5, fill=tint(GREY, 0.92), layer=0)
            lobe(c, *b, 65, 0.8, 0.28, plus=False)
            lobe(c, *b, 245, 0.8, 0.28)
        else:
            for p, d in ((a, 112), (a, 248), (b, 68), (b, 292)):
                lobe(c, *p, d, 0.85, 0.3, plus=d in (112, 292))
        c.segment(a, b, color="mutedtext", width=2.6)
        atom(c, *a, "C", 0.22)
        atom(c, *b, "O", 0.22)
        c.segment((8.0 if k != 1 else 8.3, (1.35, 2.65, 5.7)[k]), (x - 0.75, y), color="mutedtext", width=0.4, dash="dotted")
    say(c, 0.4, 6.4, "energy", color="mutedtext")
    c.arrow((0.55, 1.0), (0.55, 6.1), color="mutedtext", width=0.9)
    says(c, W - 0.3, 0.35, "drawn, not to scale")


def _c(t):
    return math.cos(math.radians(t))


def _s(t):
    return math.sin(math.radians(t))
