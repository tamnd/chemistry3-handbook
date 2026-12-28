"""T4, Chapter 1, problem. A cube, a ball, a cylinder and a long tube."""

from math import cos, pi, sin

from _t4_01 import FULL, GREY, MASS, drum, figure, page, tint, words

H = 1.95


@figure("t4-01-problem-three-shapes", size=(FULL, H), kind="drawing",
        alt="A cube, a ball and a cylinder of one width d, each with an arrow that marks d. Beside them a long thin tube lies in bends.")
def way(c):
    page(c, FULL, H)
    d, y = 2.0, 1.25
    x, s = 0.5, 0.5
    f = tint(MASS, 0.7)
    c.path([(x, y), (x + d, y), (x + d, y + d), (x, y + d)], closed=True, width=1.1, fill=f)
    c.path([(x, y + d), (x + s, y + d + s), (x + d + s, y + d + s), (x + d, y + d)], closed=True, width=1.1, fill=tint(MASS, 0.85))
    c.path([(x + d, y), (x + d + s, y + s), (x + d + s, y + d + s), (x + d, y + d)], closed=True, width=1.1, fill=tint(MASS, 0.55))
    c.circle((5.0, y + d / 2), d / 2, width=1.1, fill=f)
    c.path([(5.0 - cos(pi * k / 40), y + d / 2 - 0.26 * sin(pi * k / 40)) for k in range(41)], color=GREY, width=0.8)
    drum(c, 8.0, y, d, d, MASS, 0.7)
    for m, name in ((x + d / 2, "cube"), (5.0, "ball"), (8.0, "cylinder")):
        c.path([(m - d / 2, 0.95), (m + d / 2, 0.95)], arrow="<->", width=1.0)
        words(c, m, 0.6, "$d$")
        words(c, m, 0.2, name)
    pts, x0, x1 = [], 10.1, 12.9
    for k in range(5):
        u = y + 0.15 + 0.45 * k
        pts += [(x0, u), (x1, u)] if k % 2 == 0 else [(x1, u), (x0, u)]
    c.path(pts, color="ink", width=6.0)
    c.path(pts, color=tint(MASS, 0.6), width=4.0)
    words(c, 11.5, 0.6, ["a long tube,", "10 cm wide"])
