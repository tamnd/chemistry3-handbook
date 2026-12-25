"""B2, Chapter 12: three views of a leaf."""

import math

from _b2_12 import ELECTRON, LEAF, RED, SUN, lines, page, panel, photon, tint, words

from chb.figlib import FULL, figure

H = 2.35


@figure("b2-12-three-views-leaf", size=(FULL, H), aspect="auto", kind="three-views",
        alt="Three pictures side by side. Left: a green leaf with veins in the light. Middle: a green oval body with flat sacs that lie in stacks. Right: a ladder of "
            "potentials on which an electron goes up twice and falls twice, in the shape of a Z on its side.")
def views(c):
    page(c, FULL, H)
    for k, (a, b) in enumerate((("what you see", "a leaf"), ("inside a cell", "sacs in stacks"), ("the electron", "two lifts, two falls"))):
        x0 = 0.1 + 4.45 * k
        panel(c, x0, 0.75, x0 + 4.3, 5.85, LEAF, 0.97)
        words(c, x0 + 2.15, 5.5, a, "mutedtext")
        words(c, x0 + 2.15, 0.38, b)
    # the leaf
    up = [(0.75 + 3.0 * t, 2.9 + 0.35 * t + 1.25 * math.sin(math.pi * t) ** 0.8) for t in [k / 40 for k in range(41)]]
    dn = [(0.75 + 3.0 * t, 2.9 + 0.35 * t - 1.05 * math.sin(math.pi * t) ** 0.8) for t in [k / 40 for k in range(40, -1, -1)]]
    c.polygon(up + dn, fill=tint(LEAF, 0.45), color=LEAF, width=1.4)
    c.segment((0.35, 2.72), (3.75, 3.25), color="#365314", width=1.4)
    for t in (0.25, 0.42, 0.6, 0.76):
        x, y, s = 0.75 + 3.0 * t, 2.9 + 0.35 * t, math.sin(math.pi * t)
        c.segment((x, y), (x + 0.42, y + 0.78 * s), color="#365314", width=0.7)
        c.segment((x, y), (x + 0.42, y - 0.62 * s), color="#365314", width=0.7)
    photon(c, (1.0, 5.1), (1.7, 4.2), SUN, 3, 0.07)
    photon(c, (1.9, 5.1), (2.6, 4.3), SUN, 3, 0.07)
    # the chloroplast
    pts = [(6.7 + 1.95 * math.cos(a), 3.3 + 1.75 * math.sin(a)) for a in [2 * math.pi * k / 72 for k in range(72)]]
    c.polygon(pts, fill=tint(LEAF, 0.85), color=LEAF, width=1.4)
    for x, n in ((5.55, 4), (6.75, 6), (7.85, 4)):
        for j in range(n):
            y = 3.3 + 0.27 * (j - (n - 1) / 2)
            c.rounded_rect(x - 0.42, y - 0.1, x + 0.42, y + 0.1, 0.09, fill=tint(LEAF, 0.25), color="#365314", width=0.7)
    for x0, x1, y in ((5.97, 6.33, 3.435), (7.17, 7.43, 3.165)):
        c.segment((x0, y), (x1, y), color="#365314", width=1.6)
    # the letter
    x0 = 9.1
    c.arrow((x0 + 0.3, 1.0), (x0 + 0.3, 5.1), color="mutedtext", width=0.8)
    way = [(9.8, 2.1), (10.35, 1.55), (10.35, 3.75), (11.75, 2.45), (11.75, 4.75), (12.95, 3.6)]
    for k, (p, q) in enumerate(zip(way, way[1:])):
        up_ = k in (1, 3)
        c.arrow(p, q, color=RED if up_ else ELECTRON, width=2.2 if up_ else 1.4)
    words(c, 9.95, 2.4, "H₂O")
    words(c, 12.85, 3.3, "NADPH")
    lines(c, 10.9, 4.35, ["light"], RED)
    words(c, 11.05, 1.9, "light", RED)
