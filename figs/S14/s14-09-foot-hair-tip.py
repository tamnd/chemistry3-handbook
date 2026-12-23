"""S14, Chapter 9, fig:gec-foot-hair-tip. From a toe of the gecko to the atoms that touch the glass, in four steps."""

import math

from _s14 import page
from _s14_09 import HOLD, hold

from chb.figlib import BACK, FULL, figure, tint

SKIN, GLASS = "#8A6A3B", "#9FB4C0"
COLOURS = "real"                                   # the skin of the animal
R, Y = 1.5, 3.0
XS = (1.65, 5.03, 8.42, 11.8)


def glass(c, x, y):
    """The lower part of the circle round x is glass, up to the height y."""
    a0 = math.asin((y - Y) / R)
    c.path([(x + R * math.cos(t), Y + R * math.sin(t)) for t in [math.pi - a0 + (2 * a0 + math.pi) * k / 40 for k in range(41)]], color=None, closed=True,
           fill=tint(GLASS, 0.45), layer=BACK)
    h = math.sqrt(R * R - (y - Y) ** 2)
    c.segment((x - h, y), (x + h, y), width=0.9)


@figure("s14-09-foot-hair-tip", size=(FULL, 2.0), kind="drawing",
        alt="Four round pictures, each a small part of the one before. A toe with rows of hairs on glass. Some hairs side by side. One hair that splits into many tips. The "
            "end of one tip, 0.2 to 0.5 micrometres wide, whose atoms are joined by dots to the atoms of the glass.")
def steps(c):
    page(c, FULL, 2.0)
    for x, one, two in zip(XS, ("a toe with", "each hair a tenth", "one hair splits", "one tip,"),
                           ("rows of hairs", "of a human hair", "into hundreds of tips", "0.2 to 0.5 µm wide"), strict=True):
        c.circle((x, Y), R, width=1.0)
        c.text((x, 1.05), r"\strut " + one, size="small")
        c.text((x, 0.62), r"\strut " + two, size="small")
    for a, b, y in zip(XS, XS[1:], (2.45, 2.5, 2.38), strict=False):
        c.circle((a + 0.35, y), 0.2, width=0.9)
        for s in (1, -1):
            c.segment((a + 0.35, y + 0.2 * s), (b - R * math.cos(0.62), Y + s * R * math.sin(0.62)), color="muted", width=0.6)
    x = XS[0]                                      # the toe
    glass(c, x, 2.25)
    c.path([(x - 1.25, 3.75), (x - 0.6, 3.85), (x + 0.5, 3.65), (x + 1.05, 3.25), (x + 1.1, 2.9), (x + 0.9, 2.72), (x - 1.25, 2.72)], closed=True, fill=tint(SKIN, 0.5), width=0.9)
    for k in range(22):
        u = x - 1.15 + 0.095 * k
        c.path([(u, 2.72), (u + 0.04, 2.5), (u + 0.1, 2.25)], width=0.5, color=SKIN)
    x = XS[1]                                      # some hairs
    glass(c, x, 2.1)
    c.path([(x - 1.3, 3.75), (x + 1.3, 3.75), (x + 1.02, 4.1), (x + 0.5, 4.41), (x, 4.5), (x - 0.5, 4.41), (x - 1.02, 4.1)], closed=True, color=None, fill=tint(SKIN, 0.5), layer=BACK)
    c.segment((x - 1.3, 3.75), (x + 1.3, 3.75), width=0.9)
    for k in range(6):
        u = x - 1.05 + 0.36 * k
        c.path([(u, 3.75), (u + 0.05, 3.1), (u + 0.22, 2.45)], width=2.2, color=SKIN)
        for j in range(5):
            c.segment((u + 0.22, 2.45), (u + 0.1 + 0.07 * j, 2.1), width=0.5, color=SKIN)
    x = XS[2]                                      # one hair
    glass(c, x, 2.05)
    c.path([(x - 0.45, 4.42), (x - 0.3, 3.7), (x, 3.1)], width=4.5, color=SKIN)
    for k in range(11):
        e = x - 0.95 + 0.19 * k
        c.path([(x, 3.1), (x + 0.5 * (e - x), 2.65), (e, 2.2), (e, 2.07)], width=0.9, color=SKIN)
        c.segment((e - 0.07, 2.07), (e + 0.07, 2.07), width=1.6, color=SKIN)
    x, d = XS[3], 0.34                             # one tip
    for row in range(4):
        for k in range(-4, 5):
            for up in (True, False):
                p = (x + d * (k + 0.5 * (row % 2)) + (0 if up else 0.08), 3.12 + 0.3 * row if up else 2.62 - 0.3 * row)
                if math.dist(p, (x, Y)) < R - 0.18 and (not up or abs(p[0] - x) < 1.05):
                    c.circle(p, 0.165, fill=tint(SKIN if up else GLASS, 0.4), width=0.5)
                    if row == 0 and up:
                        hold(c, (p[0], p[1] - 0.2), (p[0] + 0.04, 2.82), r=0.02, step=0.055, colour=HOLD)
