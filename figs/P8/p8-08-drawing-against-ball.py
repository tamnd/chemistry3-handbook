"""P8, Chapter 8: the star of the books beside a ball that is closer to the real one."""

from _p8_08 import EDGE, FULL, HEAD, RIGHT, TAIL, WRONG, cross, figure, head, hook, math, page, panel, polar, tint, words
from _p8_ball import random, wriggle


@figure("p8-08-drawing-against-ball", size=(FULL, 3.35), kind="particles",
        alt="Left, a star: eighteen straight tails run from one point to eighteen heads that stand evenly. Three crosses: straight tails, "
            "one point in the middle, a closed wall of heads. Right, a ball closer to the real one: the tails are bent, some of them end "
            "near the outside, and there are gaps between the heads where water touches a tail.")
def against(c):
    page(c, FULL, 3.35)
    panel(c, 0.15, 0.3, 6.55, 8.2, "the star of the books", WRONG)
    panel(c, 6.9, 0.3, 13.3, 8.2, "closer to the real ball", RIGHT)
    a, b = (3.35, 5.1), (10.1, 5.1)
    for k in range(18):
        t = 90 + 20 * k
        c.segment(a, polar(a, t, 2.0), color=TAIL, width=1.3)
        head(c, polar(a, t, 2.15), 0.33)
    rnd = random.Random(5)
    for k in range(14):
        t = 90 + 360 * k / 14 + rnd.uniform(-7, 7)
        r = 2.05 + rnd.uniform(-0.15, 0.2)
        p = polar(b, t, r)
        goal = polar(b, t + rnd.uniform(-35, 35), 1.3 * ((5 * k) % 14) / 14)
        pts = wriggle(rnd, polar(p, t + 180, 0.25), goal, 12, 0.165, b, 1.86, 0.4)
        c.path(pts, color=TAIL, width=1.5)
        c.circle(pts[-1], 0.05, fill=TAIL, color=TAIL, width=0.4)
        head(c, p, 0.21)
    for k, (bad, good) in enumerate((("straight tails", "bent tails, as in a liquid"), ("all end in one point", "the ends lie everywhere"),
                                     ("a closed wall of heads", "gaps between the heads"))):
        y = 1.95 - 0.6 * k
        cross(c, 0.6, y, 0.13)
        words(c, 0.8, y, bad, pos="right")
        hook(c, 7.35, y, 0.17)
        words(c, 7.6, y, good, pos="right")
