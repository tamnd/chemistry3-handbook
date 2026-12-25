"""M1, Chapter 13, fig:hrd-glass-is-not-a-crystal. A melt, a glass and a crystal of the same chains."""

import math

from _m1_13 import COLD, CRYSTAL, HOT, LOOSE, page, panel, tangle, words

from chb.figlib import FULL, figure


@figure("m1-13-glass-is-not-a-crystal", size=(FULL, 2.3), kind="particles",
        alt="Three panels. Left: a melt, bent chains in disorder with long arrows at some places. Middle: a glass, the same bent chains at the same places with tiny double arrows. Right: a crystal, "
            "straight chains side by side.")
def glass(c):
    page(c, FULL, 2.3)
    for k, (t, s) in enumerate((("melt", "pieces change places"), ("glass", "they only tremble"), ("crystal", "they lie in order"))):
        x = 0.1 + 4.55 * k
        panel(c, x, 1.0, x + 4.25, 5.0, k=0.97)
        words(c, x + 2.12, 5.4, t)
        words(c, x + 2.12, 0.55, s, "mutedtext")
        if k == 2:
            for j in range(13):
                c.path([(x + 0.4 + 0.29 * j + 0.05 * (-1) ** i, 1.2 + 0.18 * i) for i in range(21)], color=CRYSTAL, width=1.3)
            continue
        tangle(c, (x + 0.2, 1.2, x + 4.05, 4.8), 7, 62, seed=8, colour=LOOSE)
        for a, b, w in ((1.0, 2.0, 25), (2.9, 1.7, 110), (1.2, 3.8, -40), (3.2, 3.6, 200), (2.1, 2.9, 70)):
            u, v = math.cos(math.radians(w)), math.sin(math.radians(w))
            r = 0.45 if k == 0 else 0.17
            c.arrow((x + a, b), (x + a + r * u, b + r * v), color=HOT if k == 0 else COLD, width=1.6 if k == 0 else 1.0)
            if k == 1:
                c.arrow((x + a, b), (x + a - r * u, b - r * v), color=COLD, width=1.0)
