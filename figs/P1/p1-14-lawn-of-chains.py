"""P1, Chapter 14, fig:sti-lawn-of-chains. The surface of methanol and of water with soap: the ends that look at the air."""

import math
import random

from _p1_14b import GREY, at, fill, water

from chb.figlib import FULL, elements, figure
from chb.figlib import chem as ch

COLOURS = "real"
LONG, HIGH, TOP, R = 11.4, 9.0, 4.6, 0.36
HEADS = [0.95 + 1.36 * k for k in range(8)]
CHAIN = 7


def methanol(c, p, turn):
    """A molecule of methanol with its middle at p. Its group CH3 points in the direction `turn`."""
    p = at(p, turn + 180, 0.72 * R)
    c.circle(at(p, turn, 1.45 * R), 1.15 * R, fill=GREY, width=0.8)
    elements.atom(c, at(p, turn - 115, 0.95 * R), "H", r=0.6 * R, show="none")
    elements.atom(c, p, "O", r=R, show="none")


@figure("p1-14-lawn-of-chains", size=(FULL, 2.6), panels=2, kind="particles",
        alt="Two boxes with a liquid below and air above. Left: methanol. In the top row each molecule turns its grey CH3 ball "
            "to the air and its oxygen to the liquid; below, the molecules point in all directions. Right: water with soap. "
            "At the surface stand eight soap molecules, each with a head with a minus sign in the water and a chain of grey "
            "balls up in the air, and no water molecule touches the air.")
def lawn(left, right):
    rnd = random.Random(5)
    row = [0.75 + 1.1 * k for k in range(10)]
    for p in fill((0.8, 0.8, LONG - 0.8, 5.15), 1.24, 11, extra=1.2):
        methanol(left, p, 360 * rnd.random())
    for x in row:
        methanol(left, (x, 6.5 + 0.12 * math.sin(3 * x)), 90 + rnd.uniform(-14, 14))
    ions = [(0.7, 2.2), (2.2, 0.9), (3.4, 2.9), (4.8, 1.3), (6.3, 2.6), (7.5, 0.8), (8.9, 2.7), (10.4, 1.2)]
    fixed = [(*p, 0.8) for p in ions]
    for p in fill((0.65, 0.65, LONG - 0.65, TOP - 0.95), 1.0, 6, fixed, 1.45):
        water(right, p, 360 * rnd.random(), R)
    for p in ions:
        elements.atom(right, p, "Na", r=0.3, show="none")
        right.text(p, "+", size="footnotesize", pos="center", halo=False)
    for x in HEADS:
        spots = [(x + (0.13 if n % 2 else -0.13), TOP + 0.62 + 0.52 * n) for n in range(CHAIN)]
        for p in reversed(spots):
            right.circle(p, 0.4, fill=GREY, width=0.8)
        elements.atom(right, (x, TOP), "O", r=0.42, show="none")
        right.text((x, TOP), "−", size="footnotesize", pos="center", halo=False)
    for c, words in ((left, "methanol"), (right, "water with soap")):
        ch.box(c, 0, 0, LONG, HIGH)
        c.caption = words
