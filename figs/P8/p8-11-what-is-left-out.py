"""P8, Chapter 11, fig:dlv-what-is-left-out. Rough skin, bound water, ions that stick and coats"""

import random

from _p8_11 import BACK, GRAIN, TEAL, WATER, ion, page, pull, push, sign, tint, words

from chb.figlib import figure


@figure("p8-11-what-is-left-out", size=(5.3, 3.3), kind="drawing",
     alt="Four small pictures in two rows, each with two pieces of surface that face each other. Rough skin: bumps keep the surfaces apart. Water at the wall: a layer of molecules sits on each surface. Ions that stick: ions sit on the skin itself. Coats: long threads stand out from each surface.")
def what_is_left_out(c):
    page(c, 5.3, 3.3)
    rng = random.Random(2)
    for k, (t, q) in enumerate((("rough skin", "less pull near the touch"), ("water at the wall", "a push within 0.3 nm"), ("ions that stick", "less charge, or the other sign"), ("coats of threads", "a push as far as the threads reach"))):
        x, y = 0.3 + 6.7 * (k % 2), 4.9 - 4.15 * (k // 2)
        c.polygon([(x, y), (x + 6.0, y), (x + 6.0, y + 2.9), (x, y + 2.9)], fill=tint(WATER, 0.92), color=None, width=0, layer=BACK)
        low, high = y + 0.7, y + 2.2
        for edge, base, s in ((low, y, 1), (high, y + 2.9, -1)):
            if k == 0:
                top = [(x + 6.0 * j / 24, edge + s * rng.choice((-0.15, 0.0, 0.12, 0.45))) for j in range(25)]
            else:
                top = [(x, edge), (x + 6.0, edge)]
            c.polygon([(x, base), *top, (x + 6.0, base)], fill=tint(GRAIN, 0.55), color=GRAIN, width=0.9)
            for j in range(20):
                u = x + 0.25 + 0.29 * j
                if k == 1:
                    c.circle((u, edge + s * 0.14), 0.12, fill=tint(WATER, 0.5), color=WATER, width=0.6)
                if k == 2 and j % 2 == 0:
                    sign(c, u, edge - s * 0.18, -1, 0.13)
                    if j % 4 == 0:
                        ion(c, u, edge + s * 0.14, 1, 0.13)
                if k == 3 and j % 2 == 0:
                    v = [u + 0.16 * rng.uniform(-1, 1) for _ in range(5)]
                    c.path([(u, edge)] + [(v[m], edge + s * 0.13 * (m + 1)) for m in range(5)], color=TEAL, width=1.1)
        words(c, x + 3.0, y - 0.28, t)
        words(c, x + 3.0, y - 0.7, q, size="small", colour="mutedtext")
