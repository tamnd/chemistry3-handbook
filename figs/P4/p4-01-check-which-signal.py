"""P4, Chapter 1, fig:rat-check-which-signal. For check question 4: three reactions and three instruments."""

import math

from _p4_01 import FORWARD, FORMED, FULL, USED, WATER, card, page, tint

from chb.figlib import figure


def vessel(c, x, y, fill, cover=False):
    c.path([(x - 0.8, y + 0.55), (x - 0.8, y - 0.8), (x + 0.8, y - 0.8), (x + 0.8, y + 0.55)], closed=True, color=None, fill=fill)
    c.path([(x - 0.8, y + 0.95), (x - 0.8, y - 0.8), (x + 0.8, y - 0.8), (x + 0.8, y + 0.95)], width=1.0)


@figure("p4-01-check-which-signal", size=(FULL, 2.55), kind="graph",
        alt="Above, three reactions: a gas leaves an open cup, a colour in a closed cell fades, hydrogen ions are used up in water without colour. "
            "Below, three instruments with the letters A, B and C: an electrode, a scale, a lamp with a light meter.")
def match(c):
    page(c, FULL, 2.55)
    y = 5.0
    vessel(c, 2.2, y, tint(WATER, 0.85))
    for u, v in ((-0.4, -0.4), (0.1, 0.1), (0.45, -0.2), (-0.1, -0.55), (-0.5, 0.25), (0.35, 0.35)):
        c.circle((2.2 + u, y + v), 0.075, n=24, width=0.6, color=FORMED, fill="white")
    for u in (-0.4, 0.05, 0.5):
        c.arrow((2.2 + u, y + 0.75), (2.2 + u, y + 1.3), width=0.9, color=FORMED)
    for j, k in enumerate((0.35, 0.65, 0.9)):
        x = 5.75 + 1.0 * j
        c.path([(x - 0.35, y + 0.75), (x - 0.35, y - 0.8), (x + 0.35, y - 0.8), (x + 0.35, y + 0.75)], closed=True, width=0.9, fill=tint(USED, k))
        if j:
            c.arrow((x - 0.62, y), (x - 0.4, y), width=0.8)
    vessel(c, 11.3, y, tint(WATER, 0.85))
    for u, v in ((-0.42, 0.2), (0.4, 0.05), (-0.1, -0.42)):
        c.label((11.3 + u, y + v), r"\mathrm{H^+}", pos="center", color=USED)
    for x, n, w in ((2.2, "1", "a gas leaves"), (6.75, "2", "a colour fades"), (11.3, "3", "ions are used up")):
        c.text((x, 3.7), f"{n}: {w}", pos="center")
    y = 1.75
    c.path([(2.05, y + 0.75), (2.05, y - 0.55), (2.35, y - 0.55), (2.35, y + 0.75)], closed=True, width=0.8, fill="white")
    c.circle((2.2, y - 0.6), 0.2, width=0.8, fill=tint(FORWARD, 0.75))
    c.path([(2.2, y + 0.75), (2.2, y + 1.0), (2.8, y + 1.0)], width=0.8)
    card(c, 2.8, y + 0.7, 4.0, y + 1.3, "ink", "white", r=0.05)
    c.text((3.4, y + 1.0), "mV", pos="center", tick=True)
    c.path([(5.65, y - 0.6), (7.85, y - 0.6), (7.75, y + 0.05), (5.75, y + 0.05)], closed=True, width=0.9, fill=tint("ink", 0.86))
    card(c, 6.1, y - 0.5, 7.4, y - 0.05, "ink", "white", r=0.04, width=0.5)
    c.text((6.75, y - 0.275), "g", pos="center", tick=True)
    c.path([(5.65, y + 0.25), (5.8, y + 0.12), (7.7, y + 0.12), (7.85, y + 0.25)], width=1.1, color="muted")
    c.circle((9.9, y + 0.1), 0.28, width=0.9, fill="white")
    for a in range(0, 360, 45):
        r = math.radians(a)
        c.segment((9.9 + 0.36 * math.cos(r), y + 0.1 + 0.36 * math.sin(r)), (9.9 + 0.5 * math.cos(r), y + 0.1 + 0.5 * math.sin(r)), width=0.7)
    c.arrow((10.55, y + 0.1), (12.1, y + 0.1), width=1.6)
    c.path([(12.2, y + 0.55), (12.55, y + 0.55), (12.55, y - 0.35), (12.2, y - 0.35)], closed=True, width=0.9, fill=tint("ink", 0.8))
    for x, w in ((2.2, "A"), (6.75, "B"), (11.3, "C")):
        c.text((x, 0.4), w, pos="center")
