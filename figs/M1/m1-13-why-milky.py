"""M1, Chapter 13, fig:hrd-why-milky. Light in a glass, in a plastic with large round groups of plates, and in one with small crystals."""

import math
import random

from _m1_13 import BACK, CRYSTAL, HOT, LOOSE, page, tangle, tint, words

from chb.figlib import FULL, figure


@figure("m1-13-why-milky", size=(FULL, 2.4), kind="particles",
        alt="Three slabs with light rays from the left. In the first one, with bent chains only, the rays go straight through. In the second one round groups with plates like spokes throw the rays to "
            "all sides. In the third one many tiny plates lie in the tangle, and the rays go straight through.")
def milky(c):
    page(c, FULL, 2.4)
    for k, (t, s) in enumerate((("no crystals", "clear"), ("large round groups", "milky"), ("tiny crystals", "clear"))):
        x = 1.05 + 4.5 * k
        c.polygon([(x, 0.9), (x + 2.4, 0.9), (x + 2.4, 4.9), (x, 4.9)], fill="#F7F1E1", color=LOOSE, width=1.0, layer=BACK)
        words(c, x + 1.2, 5.4, t)
        words(c, x + 1.2, 0.45, s, "mutedtext")
        tangle(c, (x + 0.1, 1.0, x + 2.3, 4.8), 6, 44, seed=30, colour=tint(LOOSE, 0.45))
        if k == 1:
            for p, q, r in ((0.75, 1.75, 0.62), (1.6, 2.95, 0.68), (0.72, 4.05, 0.6)):
                c.circle((x + p, q), r, fill=tint(CRYSTAL, 0.88), color=CRYSTAL, width=0.8)
                for j in range(14):
                    w = 2 * math.pi * j / 14
                    c.segment((x + p + 0.12 * math.cos(w), q + 0.12 * math.sin(w)), (x + p + 0.93 * r * math.cos(w), q + 0.93 * r * math.sin(w)), color=CRYSTAL, width=1.2)
        if k == 2:
            dice = random.Random(8)
            for i in range(5):
                for j in range(8):
                    p, q, w = x + 0.32 + 0.44 * i, 1.25 + 0.47 * j, math.radians(dice.uniform(-25, 25))
                    c.segment((p - 0.09 * math.cos(w), q - 0.09 * math.sin(w)), (p + 0.09 * math.cos(w), q + 0.09 * math.sin(w)), color=CRYSTAL, width=1.8)
        for y in (1.75, 2.9, 4.05):
            if k == 1:
                c.segment((x - 0.8, y), (x + 0.45, y), color=HOT, width=1.4)
                for w in (150, 60, 10, -40) if y > 2 else (160, 40, -15, -60):
                    u, v = math.cos(math.radians(w)), math.sin(math.radians(w))
                    r = 1.0 if abs(w) > 90 else 1.55
                    c.arrow((x + 0.45, y), (x + 0.45 + r * u, y + 0.62 * r * v), color=HOT, width=1.0)
            else:
                c.arrow((x - 0.8, y), (x + 3.1, y), color=HOT, width=1.4)
