"""P3, Chapter 4, fig:one-two-halves-of-a-box. The same number from a heat and from a count."""

import math
import random

from _p3_04 import ENTROPY, GREY, HEAT, HIGH, LOW, R, SLOW, STOCK, bath, cylinder, flow, lines, page, say, thermometer, tint

from chb.figlib import FULL, figure

H = 3.2
assert f"{SLOW / 298.15:.2f}" == f"{R * math.log(2):.2f}" == "5.76"


@figure("p3-04-two-halves-of-a-box", size=(FULL, H), kind="drawing",
        alt="Left, the road of the thermometer: a gas under a piston on a bath takes in 1718 joules at 298.15 kelvin. Right, the road of the count: molecules in one half of a box, then in both halves; each has "
            "2 halves to be in. Both roads end at 5.76 joules per kelvin.")
def roads(c):
    page(c, FULL, H)
    say(c, 3.1, 7.65, "with a thermometer", HEAT)
    say(c, 10.3, 7.65, "with a count", STOCK)
    c.segment((6.73, 2.5), (6.73, 7.8), color=GREY, width=0.6, dash="dashed")
    bath(c, 0.4, 5.8, 3.4, "bath, 298.15 K", True, 0.55)
    for x, v in ((1.6, LOW), (4.6, HIGH)):
        cylinder(c, x, 4.15, 1.5, 2.6, 1.9 * v / HIGH)
    flow(c, (3.1, 3.7), (3.1, 5.0), 1, 1, HEAT, 0.13)
    say(c, 3.1, 5.35, "1718 J", HEAT)
    thermometer(c, 6.15, 3.3, 1.9, 0.55)
    rnd = random.Random(11)
    dots = []
    while len(dots) < 10:
        p = (rnd.uniform(0.15, 1.05), rnd.uniform(0.15, 1.95))
        if all(math.dist(p, q) > 0.32 for q in dots):
            dots.append(p)
    for x, both in ((7.3, False), (10.7, True)):
        c.polygon([(x, 4.1), (x + 2.4, 4.1), (x + 2.4, 6.2), (x, 6.2)], color=STOCK, width=1.4, fill="white")
        c.segment((x + 1.2, 4.1), (x + 1.2, 6.2), color=STOCK, width=1.4 if not both else 0.5, dash="solid" if not both else "dashed")
        for i, (a, b) in enumerate(dots):
            c.circle((x + a + (1.2 if both and i % 2 else 0), 4.1 + b), 0.1, color=HEAT, fill=tint(HEAT, 0.35), width=0.7)
    c.arrow((9.85, 5.15), (10.55, 5.15), width=1.1)
    lines(c, 10.3, 3.5, ("each molecule: 2 halves in place of 1", ), pitch=0.45)
    say(c, 3.1, 2.3, r"$\frac{1718\ \mathrm{J}}{298.15\ \mathrm{K}}$")
    say(c, 10.3, 2.3, r"$R\,\ln 2$")
    c.path([(3.1, 1.75), (3.1, 0.7), (5.0, 0.7)], color=ENTROPY, width=1.4, arrow="->")
    c.path([(10.3, 1.85), (10.3, 0.7), (8.4, 0.7)], color=ENTROPY, width=1.4, arrow="->")
    say(c, 6.7, 0.7, "5.76 J/K", ENTROPY, size="Large")
