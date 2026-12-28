"""P8, Chapter 11, fig:dlv-cloud-of-a-grain. The ions before a charged wall in thin and in strong salt"""

import math
import random

from _p8_11 import BACK, EPS, GRAIN, KT, NA, VIOLET, WATER, debye, ion, page, sign, tint, words

from chb.figlib import figure

import random


@figure("p8-11-cloud-of-a-grain", size=(5.3, 2.7), kind="particles",
     alt="Two boxes with a grey wall at the left that carries minus signs. In thin salt water plus ions are spread over a wide layer before the wall. In strong salt water the same surplus of plus ions sits within a thin layer, and farther out there are as many plus as minus ions.")
def cloud_of_a_grain(c):
    page(c, 5.3, 2.7)
    rng = random.Random(11)
    SIGMA, DEPTH, SIDE, OUT = -0.0267, 12e-9, 12e-9, 12e-9
    for k, (x0, i, t) in enumerate(((0.2, 0.005, "thin salt water, 5 mmol/L"), (7.0, 0.05, "strong salt water, 50 mmol/L"))):
        n = i * 1000 * NA
        y0 = 2 * math.asinh(abs(SIGMA) / math.sqrt(8 * EPS * KT * n))
        g = math.tanh(y0 / 4)
        pot = lambda u: 4 * math.atanh(g * math.exp(-u / debye(i)))
        c.polygon([(x0, 0.95), (x0 + 0.6, 0.95), (x0 + 0.6, 6.4), (x0, 6.4)], fill=tint(GRAIN, 0.55), color=GRAIN, width=0.8, layer=BACK)
        c.polygon([(x0 + 0.6, 0.95), (x0 + 6.1, 0.95), (x0 + 6.1, 6.4), (x0 + 0.6, 6.4)], fill=tint(WATER, 0.92), color=None, width=0, layer=BACK)
        for j in range(12):
            sign(c, x0 + 0.43, 1.2 + 0.45 * j, -1, 0.13, width=1.2)
        for s in (1, -1):
            cells = [n * DEPTH * SIDE * OUT / 1200 * math.exp(s * pot(12 * (q + 0.5) / 1200)) for q in range(1200)]
            many = round(sum(cells))
            done, q = 0.0, 0
            for m in range(many):
                goal = (m + 0.15 + 0.7 * rng.random()) * sum(cells) / many
                while done + cells[q] < goal:
                    done += cells[q]
                    q += 1
                u = 12 * (q + 0.5) / 1200
                ion(c, x0 + 0.72 + 5.3 * u / 12, 1.1 + 5.15 * rng.random(), s, 0.09)
        words(c, x0 + 3.05, 0.5, t, size="small")
        L = 5.3 * debye(i) / 12
        c.segment((x0 + 0.6, 6.6), (x0 + 0.6 + L, 6.6), color=VIOLET, width=2.2)
        words(c, x0 + 0.75 + L, 6.6, "one Debye length", pos="right", size="small", colour=VIOLET)
