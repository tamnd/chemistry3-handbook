"""P5, Chapter 9, fig:cfl-solvent. The weak jump of propanone in hexane and in water."""

import math

from _p5 import atom
from _p5_09 import FULL, GREY, SHAKE, W, figure, page, say, says, tint

H = 2.9


@figure("p5-09-solvent-moves-the-band", size=(FULL, H), kind="energy-profile",
        alt="Two pairs of levels. In hexane the jump from the lone pair to pi-star needs 35,840 per centimetre. In water both levels are lower. The lower level goes down by much and the upper one by little, so the jump needs 37,810 per centimetre. A small drawing shows a water molecule that points with a hydrogen atom to the oxygen of the group C=O.")
def draw(c):
    page(c, FULL, H)
    low, high = (2.5, 1.45), (5.7, 5.35)
    for k, (name, e) in enumerate((("in hexane", "35,840 cm⁻¹"), ("in water", "37,810 cm⁻¹"))):
        x = 0.9 + 4.6 * k
        for y in (low[k], high[k]):
            c.segment((x, y), (x + 2.6, y), width=1.6)
        c.arrow((x + 0.85, low[k]), (x + 0.85, high[k] - 0.02), color=SHAKE, width=1.7)
        say(c, x + 1.0, 3.7, e)
        say(c, x + 1.3, 6.35, name, pos="center")
    for a, b in (low, high):
        c.segment((3.5, a), (5.5, b), color="mutedtext", width=0.6, dash="dashed")
    say(c, 0.75, 2.5, "n", pos="left")
    say(c, 0.75, 5.7, "π*", pos="left")
    say(c, 4.55, 1.45, "down by much", pos="center", size="footnotesize", color="mutedtext")
    say(c, 4.55, 5.95, "down by little", pos="center", size="footnotesize", color="mutedtext")
    # water holds the lone pair
    for y, held in ((2.3, True), (5.2, False)):
        a, b = (9.35, y), (10.35, y)
        c.segment((a[0], y + 0.06), (b[0], y + 0.06), color=GREY, width=1.6)
        c.segment((a[0], y - 0.06), (b[0], y - 0.06), color=GREY, width=1.6)
        for s in (1, -1):
            c.segment(a, (a[0] - 0.5, y + 0.5 * s), color=GREY, width=1.4)
        c.path([(b[0] + 0.62 + 0.22 * _c(t), y + 0.17 * _s(t)) for t in range(0, 361, 12)], closed=True, color=SHAKE, width=1.0, dash="solid" if held else "dashed", fill=tint(SHAKE, 0.7) if held else "white")
        atom(c, *a, "C", 0.24)
        atom(c, *b, "O", 0.24)
        o = (12.35 if held else 12.65, y + 0.35)
        h = (o[0] - 0.62, y + 0.12)
        h2 = (o[0] + 0.25, o[1] + 0.6)
        c.segment(o, h, color=GREY, width=2.0)
        c.segment(o, h2, color=GREY, width=2.0)
        atom(c, *o, "O", 0.24)
        atom(c, *h, "H", 0.17)
        atom(c, *h2, "H", 0.17)
        say(c, 8.75, y - 0.95, "water holds the lone pair" if held else "after the jump: less to hold", size="small")
    say(c, 0.4, 0.45, "propanone, the steps are drawn too large", color="mutedtext")
    says(c, W - 0.3, 0.45, "measured energies")


def _c(t):
    return math.cos(math.radians(t))


def _s(t):
    return math.sin(math.radians(t))
