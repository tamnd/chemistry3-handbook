"""F7, Chapter 6, fig:chr-squares. The patterns of x squared plus y squared, x squared minus y squared, and x times y."""

import math

from _f7 import page
from _f7_06 import MIRROR, TURN, elements, polar, tint

from chb.figlib import FULL, figure


def field(c, at, r, start, by, sign, beside=0):
    pts = [at] + [polar(r, start + by * k / 24, at) for k in range(25)]
    x, y = polar(1.0, start + by / 2 + beside, (0, 0))
    assert sign
    c.path(pts, closed=True, color="muted", fill=tint(TURN, 0.72) if sign > 0 else "white", width=0.8)
    c.label((at[0] + 0.66 * r * x, at[1] + 0.66 * r * y), "+" if sign > 0 else "-", pos="center", color=TURN if sign > 0 else MIRROR)


@figure("f7-06-squares-in-a-table", size=(FULL, 2.4), kind="drawing",
        alt="Three round patterns seen along the axis of ammonia. The first, x squared plus y squared, is a ring with plus everywhere. The second, x squared minus y squared, has plus at the right and left and minus at the top and bottom. The third, x times y, has plus at the upper right and lower left and minus in the two other fields.")
def squares(c):
    page(c, FULL, 2.4)
    r = 1.5
    ats = [(2.3 + 4.45 * k, 3.55) for k in range(3)]
    c.circle(ats[0], r, color="muted", fill=tint(TURN, 0.72), width=0.8)
    c.circle(ats[0], 0.62, color="muted", fill="white", width=0.8)
    for a in (45, 135, 225, 315):
        c.label(polar(1.05, a, ats[0]), "+", pos="center", color=TURN)
    for a in (0, 90, 180, 270):
        s = (math.cos(math.radians(a)) ** 2 - math.sin(math.radians(a)) ** 2)
        field(c, ats[1], r, a - 45, 90, s, beside=22)
        s = math.cos(math.radians(a + 45)) * math.sin(math.radians(a + 45))
        field(c, ats[2], r, a, 90, s)
    for at in ats:
        c.arrow((at[0] - 1.75, at[1]), (at[0] + 1.85, at[1]), color="muted", width=0.9)
        c.arrow((at[0], at[1] - 1.75), (at[0], at[1] + 1.85), color="muted", width=0.9)
        c.label((at[0] + 2.02, at[1]), "x", pos="center", size="small", color="mutedtext")
        c.label((at[0] + 0.22, at[1] + 1.9), "y", pos="center", size="small", color="mutedtext")
        elements.atom(c, at, "N", 0.24)
    for at, name, words in zip(ats, ("x^2 + y^2", "x^2 - y^2", "xy"), ("in $\\mathrm{A_1}$", "in $\\mathrm{E}$, one of a pair", "in $\\mathrm{E}$, the other one"), strict=True):
        c.label((at[0], 1.15), name, pos="center")
        c.text((at[0], 0.5), words, size="small")
