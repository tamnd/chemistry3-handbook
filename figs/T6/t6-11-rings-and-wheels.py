"""T6, Chapter 11, section 1. Forms with much surface and wide gaps."""

# names
import math

from _t6 import page, rect, says, soft, tint, words
from _t6_09 import CLAY, same
from _t6_11 import GAS, grain

from chb.figlib import FULL, figure
# end

H = 2.75


@figure("t6-11-rings-and-wheels", size=(FULL, H), kind="drawing",
        alt="Four forms of a catalyst grain of the same outer width: a ball, a ring, a wheel with spokes and a star. Under them bars show how much of a heap is empty: 0.40 for balls and about 0.55 for rings in our example, and that the loss of pressure of the rings is 3.5 times smaller from the gaps.")
def way(c):
    page(c, FULL, H)
    y, r = 4.9, 0.95
    xs = (1.75, 4.95, 8.15, 11.35)
    grain(c, xs[0], y, r)
    for x in xs[1:3]:
        c.circle((x, y), r, fill=tint(CLAY, 0.45), color=CLAY, width=1.4)
    c.circle((xs[1], y), 0.5 * r, fill="#ffffff", color=CLAY, width=1.4)
    for k in range(5):
        a, half, i, o = 2 * math.pi * k / 5 + math.pi / 2, 0.46, 0.27 * r, 0.80 * r
        pts = [(i, -half * 0.6), (o, -half), (o, half), (i, half * 0.6)]
        fine = [(o, -half + 2 * half * j / 8) for j in range(9)]
        c.path([(xs[2] + q * math.cos(a + b), y + q * math.sin(a + b)) for q, b in (pts[0], *fine, pts[3])], closed=True, fill="#ffffff", color=CLAY, width=1.2)
    star = [(xs[3] + (r if k % 2 == 0 else 0.52 * r) * math.cos(math.pi * k / 6), y + (r if k % 2 == 0 else 0.52 * r) * math.sin(math.pi * k / 6)) for k in range(12)]
    c.path(soft(star, closed=True, times=2), closed=True, fill=tint(CLAY, 0.45), color=CLAY, width=1.4)
    for x, t in zip(xs, ("ball", "ring", "wheel", "star")):
        words(c, x, 3.55, t)
    free = lambda e: (1 - e) / e ** 3                               # noqa: E731
    same(free(0.40), 9.375, 3)
    same(free(0.40) / free(0.55), 3.5, 1)
    for x, e, t in ((2.0, 0.40, "balls: 0.40 of the heap is empty"), (8.4, 0.55, "rings: 0.55, our example")):
        rect(c, x - 1.4, 2.2, x + 3.4, 2.7, colour=CLAY, width=1.0, fill=tint(CLAY, 0.45))
        rect(c, x - 1.4, 2.2, x - 1.4 + 4.8 * e, 2.7, colour=GAS, width=1.0, fill=tint(GAS, 0.75))
        words(c, x + 1.0, 1.75, t)
    words(c, 6.7, 0.95, "Wider gaps: the second term of the pressure is 3.5 times smaller.")
    says(c, 13.35, 0.35, "computed")
