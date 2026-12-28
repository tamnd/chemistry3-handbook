"""P8, Chapter 10, fig:stl-summary. Four pictures and four laws."""

import math
import random

from _p8_10 import BACK, BLUE, ORANGE, RED, STRUT, WATER, arrow, fall, grain, grains, page, tint, words

from chb.figlib import figure


@figure("p8-10-summary-small", size=(5.3, 3.6), kind="story",
     alt="Four rows with a picture on the left and a law on the right. Two balls that fall unequally far: the speed goes with d squared. Two tangled paths: the diffusion goes with one over d. Two crowds of unequal height: the length goes with one over d cubed. Two grains with rays, one of them with many: the light goes with d to the sixth power.")
def summary_small(c):
    page(c, 5.3, 3.6)
    rng = random.Random(5)
    for k, (n, f, w) in enumerate((("fall", "$u \\propto d^{\\,2}$", "twice as large: 4 times as fast"), ("dance", "$D \\propto 1/d$", "twice as large: half of it"), ("height", "$l_\\mathrm{g} \\propto 1/d^{\\,3}$", "twice as large: an eighth"), ("light", "$I \\propto d^{\\,6}$", "twice as large: 64 times"))):
        y = 6.95 - 2.25 * k
        if k:
            c.segment((0.4, y + 2.1), (13.0, y + 2.1), color="muted", width=0.6)
        words(c, 1.2, y + 0.95, n)
        c.text((7.9, y + 0.95), f, pos="center", gap=0)
        c.text((9.4, y + 0.95), STRUT + w, pos="right", gap=0, size="small", color="mutedtext")
        c.polygon([(2.3, y + 0.05), (6.6, y + 0.05), (6.6, y + 1.95), (2.3, y + 1.95)], fill=tint(WATER, 0.9), color=None, width=0, layer=BACK)
        for x, r in ((3.4, 0.12), (5.5, 0.24)):
            if k == 0:
                h = 1.2 if r > 0.2 else 0.3
                c.path([(x, y + 1.8), (x, y + 1.8 - h)], color=RED, width=1.6, arrow="->")
                grain(c, x, y + 1.8 - h - r * 0.9, r)
            if k == 1:
                s = 0.16 if r < 0.2 else 0.113
                q = [(x, y + 1.0)]
                for _ in range(60):
                    q.append((min(x + 0.95, max(x - 0.95, q[-1][0] + rng.gauss(0, s))), min(y + 1.85, max(y + 0.15, q[-1][1] + rng.gauss(0, s)))))
                c.path(q, color=BLUE, width=0.8)
                grain(c, q[-1][0], q[-1][1], r * 0.8)
            if k == 2:
                lg = 1.1 if r < 0.2 else 1.1 / 8
                put = []
                while len(put) < (24 if r < 0.2 else 11):
                    z = rng.expovariate(1 / lg)
                    g = (rng.uniform(x - 0.9, x + 0.9), y + 0.05 + r * 0.45 + z)
                    if g[1] < y + 1.85 and all(math.hypot(g[0] - a, g[1] - b) > r * 0.8 for a, b in put):
                        put.append(g)
                grains(c, put, r * 0.45)
            if k == 3:
                grain(c, x, y + 1.0, r)
                many = 2 if r < 0.2 else 14
                for j in range(many):
                    a = 2 * math.pi * (j + 0.3) / many
                    c.path([(x + (r + 0.06) * math.cos(a), y + 1.0 + (r + 0.06) * math.sin(a)), (x + (r + 0.62) * math.cos(a), y + 1.0 + (r + 0.62) * math.sin(a))], color=ORANGE, width=1.1, arrow="->")
