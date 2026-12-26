"""P6, Chapter 12, fig:ups-no-spring. What pulls back: energy in a steel spring, ways in a chain."""

from _p6_12 import ENERGY, FILL, FULL, GREY, MANY, MARK, SMALL, STORE, WAY, arrow, cos, hatch, page, radians, rect, sin, spring, tint, words

from chb.figlib import figure


@figure("p6-12-no-spring-inside", size=(FULL, 2.8), kind="drawing",
        alt="Left: a steel spring at rest and pulled; atoms in a row, closer and farther apart; the energy bar grows. Right: a "
        "crooked chain and a nearly straight one; the bar of the energy stays the same and the bar of the ways shrinks.")
def f(c):
    page(c, FULL, 2.8)
    c.segment((6.75, 0.5), (6.75, 6.9), color=GREY, width=0.6)
    words(c, 3.2, 6.75, "steel spring")
    words(c, 10.1, 6.75, "ideal chain")
    for y, d, s in ((5.4, 0.42, "at rest"), (3.4, 0.62, "pulled")):
        spring(c, (0.7, y + 0.35), (0.7 + 6 * d, y + 0.35), turns=8, high=0.2, color=STORE, width=1.5)
        for i in range(7):
            c.circle((0.7 + d * i, y - 0.35), 0.14, color=STORE, width=0.8, fill=tint(STORE, 0.4), layer=MARK)
        words(c, 0.7, y - 0.85, s, pos="right", size=SMALL)
    arrow(c, (4.6, 3.75), (5.5, 3.75), width=1.8)
    A = (60, 130, 20, -60, -10, 80, 160, 100, 30, -40, -100, -30, 40)
    B = (20, -30, 10, 35, -25, -10, 25, -35, 15, 30, -20, 5, -15)
    for y, turns, s in ((5.4, A, "at rest"), (3.4, B, "pulled")):
        x, h, pts = 7.6 + (0.5 if s == "at rest" else 0), y + 0.1, []
        pts.append((x, h))
        for t in turns:
            x, h = x + 0.31 * cos(radians(t)), h + 0.31 * sin(radians(t))
            pts.append((x, h))
        c.path(pts, color=WAY, width=2.0)
        for p in (pts[0], pts[-1]):
            c.circle(p, 0.09, fill=WAY, color=WAY, layer=MARK)
        words(c, 7.4, y - 0.85, s, pos="right", size=SMALL)
        if s == "pulled":
            arrow(c, (pts[-1][0] + 0.2, pts[-1][1]), (pts[-1][0] + 1.0, pts[-1][1]), width=1.8)
    for x, e, w in ((0.7, (0.35, 1.0), None), (7.4, (0.35, 0.35), (1.3, 0.35))):
        words(c, x, 1.75, "energy", pos="right", size=SMALL, color=ENERGY)
        for i, v in enumerate(e):
            rect(c, x + 1.35 + 0.55 * i, 0.6, x + 1.75 + 0.55 * i, 0.6 + 1.2 * v, color=ENERGY, fill=ENERGY, k=0.6, layer=FILL)
        if w:
            words(c, x + 2.9, 1.75, "ways", pos="right", size=SMALL, color=MANY)
            for i, v in enumerate(w):
                rect(c, x + 3.9 + 0.55 * i, 0.6, x + 4.3 + 0.55 * i, 0.6 + 1.2 * v, color=MANY, fill=MANY, k=0.7, layer=FILL)
                hatch(c, x + 3.9 + 0.55 * i, 0.6, x + 4.3 + 0.55 * i, 0.6 + 1.2 * v)
