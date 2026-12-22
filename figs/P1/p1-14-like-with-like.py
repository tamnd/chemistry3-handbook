"""P1, Chapter 14, fig:sti-like-with-like. Oil on water, and ethanol in water."""

import math
import random

from _p1_14b import GREY, at, bond, ethanol, fill, water

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

COLOURS = "real"
LONG, HIGH, R = 11.4, 8.6, 0.36
GUESTS = (((3.3, 2.2), 20), ((8.0, 5.0), 200), ((2.9, 6.6), 330), ((8.6, 1.7), 160))
REACH = 1.42                                             # from oxygen to oxygen along a hydrogen bond


def oil(c, x, y, n, phase):
    """A molecule of oil: a chain of n groups."""
    spots = [(x + 0.56 * k, y + 0.14 * math.sin(phase + 0.9 * k) + (0.13 if k % 2 else -0.13)) for k in range(n)]
    for a, b in zip(spots, spots[1:], strict=False):
        c.segment(a, b, color="muted", width=2.0)
    for p in spots:
        c.circle(p, 0.4, fill=GREY, width=0.8)


@figure("p1-14-like-with-like", size=(FULL, 2.75), panels=2, kind="particles",
        alt="Two boxes. Left: long chains of grey balls fill the upper half and water molecules the lower half, and no "
            "molecule is on the other side. Right: water molecules fill the box, and four short molecules with an oxygen "
            "and two grey balls stand among them. Dashed lines join the oxygen and the hydrogen of each to water.")
def like_with_like(apart, mixed):
    rnd = random.Random(3)
    for k in range(5):
        y, n = 4.72 + 0.8 * k, (9, 6, 11, 8, 10)[k]
        oil(apart, 0.5, y, n, 1.1 * k)
        oil(apart, 0.5 + 0.56 * n + 0.32, y, 18 - n, 1.1 * k + 2.0)
    for p in fill((0.45, 0.45, LONG - 0.45, 3.75), 1.02, 5, extra=1.12):
        water(apart, p, 360 * rnd.random(), R)
    fixed, hosts = [], []
    for p, turn in GUESTS:
        one = at(p, turn + 125, 1.45 * R)
        two = at(one, turn + 180, 1.7 * R)
        gives, takes = at(p, turn, REACH), at(p, turn - 115, REACH)
        hosts += [(gives, turn), (takes, turn - 115 + 180 + 52)]
        fixed += [(*p, 0.85), (*one, 0.95), (*two, 0.95), (*gives, 1.02), (*takes, 1.02)]
    assert all(R < x < LONG - R and R < y < HIGH - R for x, y, _ in fixed)
    for p in fill((0.45, 0.45, LONG - 0.45, HIGH - 0.4), 1.02, 7, fixed, 1.8):
        water(mixed, p, 360 * rnd.random(), R)
    for p, turn in hosts:
        water(mixed, p, turn, R)
    for p, turn in GUESTS:
        ethanol(mixed, p, turn, R)
        bond(mixed, p, at(p, turn, REACH), 1.5 * R, R)
        bond(mixed, at(p, turn - 115, REACH), p, 1.5 * R, R)
    for c, words in ((apart, "oil on water"), (mixed, "ethanol in water")):
        ch.box(c, 0, 0, LONG, HIGH)
        c.caption = words
