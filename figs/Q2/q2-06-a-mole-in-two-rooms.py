"""Q2, Chapter 6, fig:ens-two-rooms. One mole of gas in 24.79 litres and in one litre."""

from _q2_06 import FULL, GREY, SMALL, FLY, figure, log, page, rect, words
from _q2_06 import R, ROOM

import random

H = 2.8
V = R * ROOM / 100                                         # litres at 1 bar
COST = R * ROOM * log(V) / 1000
assert f"{V:.2f}" == "24.79" and f"{COST:.2f}" == "7.96"


@figure("q2-06-a-mole-in-two-rooms", size=(FULL, H), kind="particles",
        alt="Two cubes drawn to scale, each with thirty dots. The left one has an edge of 29.2 centimetres and holds 24.79 litres at 1 bar. The right one has an edge of 10 centimetres and holds one litre, and its dots are "
            "crowded. The way from left to right costs 7.96 kilojoules per mole, the way back gives them.")
def f(c):
    page(c, H)
    big, small = 4.4, 4.4 / V ** (1 / 3)
    for x, y, a, seed, r in ((0.8, 1.6, big, 3, 0.06), (10.4, 3.0, small, 8, 0.06)):
        d = 0.3 * a
        rect(c, x, y, x + a, y + a, width=1.2)
        c.path([(x, y + a), (x + d, y + a + 0.5 * d), (x + a + d, y + a + 0.5 * d), (x + a, y + a)], width=1.0)
        c.path([(x + a + d, y + a + 0.5 * d), (x + a + d, y + 0.5 * d), (x + a, y)], width=1.0)
        rnd, done = random.Random(seed), []
        while len(done) < 30:
            p = (rnd.uniform(x + 0.12, x + a - 0.12), rnd.uniform(y + 0.12, y + a - 0.12))
            if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > (0.05 * a) ** 2 + 0.01 for q in done):
                done.append(p)
                c.circle(p, r, n=16, color=FLY, fill=FLY)
    words(c, 3.0, 1.1, "1 bar: 24.79 L for one mole")
    words(c, 11.3, 2.5, "1 mol/L: one litre")
    c.arrow((7.1, 4.35), (9.9, 4.35), width=1.6)
    c.arrow((9.9, 3.35), (7.1, 3.35), width=1.6)
    words(c, 8.5, 4.75, "+7.96 kJ/mol")
    words(c, 8.5, 2.95, r"$-$7.96 kJ/mol")
    words(c, 6.73, 0.35, "at 298.15 K; the number of dots is the same on both sides", size=SMALL, color=GREY)
