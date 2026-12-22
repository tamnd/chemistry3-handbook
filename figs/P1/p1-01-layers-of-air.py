"""P1, Chapter 1, fig:ato-layers-of-air. Three layers of air: the push from below, from above, and the weight between them."""

import random

from _p1_01 import GRAIN, MARK

from chb.figlib import FULL, figure, tint

N = (32, 16, 8)                                           # molecules in the three layers, from the bottom
PUSH = (2.0, 1.0, 0.5, 0.25)                              # the pushes at the four borders, from the bottom, as lengths (cm)
for n, low, high in zip(N, PUSH, PUSH[1:]):
    assert low - high == n * (1 / 32)                     # the push from below carries the push from above and the weight


@figure("p1-01-layers-of-air", size=(FULL, 3.1), kind="particles",
        alt="Left, three layers of air on top of each other with 32, 16 and 8 molecules. Right, for each layer an arrow up "
            "for the push from below, and beside it two arrows down for the push from above and for the weight of the "
            "layer. The two together are as long as the first. In each higher layer all arrows are half as long.")
def layers_of_air(c):
    h, w = 2.2, 4.4
    for k, n in enumerate(N):
        y0, rnd, at = k * h, random.Random(11 + k), []
        c.path([(0, y0), (w, y0), (w, y0 + h), (0, y0 + h)], closed=True, fill=tint(MARK, 0.86 + 0.045 * k), width=0.7)
        while len(at) < n:
            p = (0.25 + (w - 0.5) * rnd.random(), y0 + 0.2 + (h - 0.4) * rnd.random())
            if all((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 > 0.1 for q in at):
                at.append(p)
                c.circle(p, 0.09, fill="ink", color=None)
        c.text((-0.2, y0 + h / 2), f"{n} molecules", pos="left")
        up, down = PUSH[k], PUSH[k + 1]
        thick = (1.8, 1.5, 1.0)[k]
        c.arrow((6.2, y0 + 0.1), (6.2, y0 + 0.1 + up), color=GRAIN, width=thick)
        c.arrow((8.4, y0 + 0.1 + up), (8.4, y0 + 0.1 + up - down), color=MARK, width=thick)
        c.arrow((8.4, y0 + 0.1 + up - down), (8.4, y0 + 0.1), color="ink", width=thick)
    c.text((6.2, -0.4), "push from", color=GRAIN)
    c.text((6.2, -0.85), "the layer below", color=GRAIN)
    c.text((8.6, 1.6), "push from the layer above", pos="right", color=MARK)
    c.text((8.6, 0.6), "weight of the layer", pos="right")
