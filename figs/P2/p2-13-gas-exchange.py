"""P2, Chapter 13, fig:sea-gas-exchange. Carbon dioxide crosses the surface in both directions."""

import math
import random

from _p2_13 import GAS, WATER, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import elements as el


def co2(c, x, y, turn=0.0, r=0.17):
    dx, dy = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    for s in (-1, 1):
        el.atom(c, (x + 1.45 * r * s * dx, y + 1.45 * r * s * dy), "O", r=0.9 * r, show="mark")
    el.atom(c, (x, y), "C", r=r, show="mark")


@figure("p2-13-gas-exchange", size=(FULL, 2.3), kind="particles",
        alt="Two boxes, each with air above and water below. Left, the air has just got more carbon dioxide: four arrows "
            "go down through the surface and one goes up. Right, later: three arrows go down and three go up, and there is "
            "more carbon dioxide in the water.")
def gas_exchange(c):
    rnd = random.Random(4)
    for x0, words, air, water, down, up in ((0, "at first: more go in than out", 8, 2, 4, 1),
                                            (7.7, "later: as many go in as out", 7, 6, 3, 3)):
        c.path([(x0, 0), (x0 + 6.6, 0), (x0 + 6.6, 2.1), (x0, 2.1)], closed=True, color=None, fill=tint(WATER, 0.8), layer=BACK)
        c.segment((x0, 2.1), (x0 + 6.6, 2.1), color=WATER, width=1.0)
        c.rounded_rect(x0, 0, x0 + 6.6, 4.3, 0.08, width=0.7, color="muted")
        for n, low, high in ((air, 3.05, 4.05), (water, 0.4, 1.1)):
            for k in range(n):
                co2(c, x0 + 6.6 * (k + 0.5) / n + 0.25 * (rnd.random() - 0.5), low + (high - low) * rnd.random(), 180 * rnd.random())
        arrows = [True] * down + [False] * up
        rnd.shuffle(arrows)
        for k, goes in enumerate(arrows):
            x = x0 + 6.6 * (k + 0.5) / len(arrows)
            c.segment((x, 2.6 if goes else 1.6), (x, 1.6 if goes else 2.6), color=GAS if goes else "ink", width=1.2, arrow="->")
        c.text((x0 + 3.3, -0.35), words, pos="center")
