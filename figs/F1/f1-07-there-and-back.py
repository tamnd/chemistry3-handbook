"""F1, Chapter 7, fig:req-there-and-back. Fifty molecules in two states, with two flows, at the start and at rest."""

import random

from _f1_07 import A, B

from chb.figlib import FULL, figure, tint

KF, KR, ALL = 0.020, 0.030, 50                          # 1/min, 1/min, molecules
REST = round(KF / (KF + KR) * ALL)
assert REST == 20 and abs(KF * (ALL - REST) - KR * REST) < 1e-12 and round(KF * (ALL - REST), 1) == 0.6


def broad(c, x0, x1, y, w, colour):
    """An arrow from x0 to x1 with the width w."""
    s = 1 if x1 > x0 else -1
    h = x1 - 0.55 * s
    c.polygon([(x0, y - w / 2), (h, y - w / 2), (h, y - w / 2 - 0.22), (x1, y), (h, y + w / 2 + 0.22), (h, y + w / 2), (x0, y + w / 2)],
              fill=tint(colour, 0.35), color=colour, width=0.8)


@figure("f1-07-there-and-back", size=(FULL, 2.7), kind="particles",
        alt="Two pictures of two boxes A and B. At the start all 50 molecules are in A, and one broad arrow leads to B, 1.0 per minute. At rest 30 "
            "are in A and 20 in B, and two arrows of the same width, 0.6 per minute each, lead forth and back.")
def there_and_back(c):
    for x0, a, words, seed in ((0, ALL, "at the start", 3), (11.0, ALL - REST, "at rest", 5)):
        c.text((x0 + 4.7, 6.9), words)
        dice = random.Random(seed)
        for name, bx, n, colour in (("A", x0, a, A), ("B", x0 + 6.2, ALL - a, B)):
            c.path([(bx, 0.9), (bx + 3.2, 0.9), (bx + 3.2, 6.2), (bx, 6.2)], closed=True, width=1.0)
            spots = [(bx + 0.4 + 0.6 * i, 1.35 + 0.49 * j) for i in range(5) for j in range(10)]
            for x, y in dice.sample(spots, n):
                c.circle((x + dice.uniform(-0.07, 0.07), y + dice.uniform(-0.05, 0.05)), 0.17, width=0.5, color=colour, fill=tint(colour, 0.2))
            c.text((bx + 1.6, 0.35), f"{name}: {n}", color=colour)
        there, back = KF * a, KR * (ALL - a)
        broad(c, x0 + 3.5, x0 + 5.9, 4.4, there * 0.9, A)
        c.text((x0 + 4.7, 5.3), f"{there:.1f}", color=A)
        if back:
            broad(c, x0 + 5.9, x0 + 3.5, 2.7, back * 0.9, B)
            c.text((x0 + 4.7, 1.85), f"{back:.1f}", color=B)
    c.view(-0.1, 20.6, -0.2, 7.4)
