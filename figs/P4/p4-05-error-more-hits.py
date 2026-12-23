"""P4, Chapter 5, fig:war-error-more-hits. 200 and 203 meetings in the same short time, 4 and 8 of them strong enough."""

import random

from _p4_05 import COLD, FULL, INK, READY, WARM, card, math, page, text, tint

from chb.figlib import figure

H = 2.8
assert round(200 * math.sqrt(308.15 / 298.15)) == 203
SIDES = (("25\\,°C", COLD, 200, 4), ("35\\,°C", WARM, 203, 8))


@figure("p4-05-error-more-hits", size=(FULL, H), kind="particles",
        alt="Two boxes full of small open rings, one for each meeting. The left box has 200 rings with 4 filled, the right box has 203 rings with 8 filled. By eye the two boxes are equally full.")
def hits(c):
    page(c, FULL, H)
    for k, (name, col, n, strong) in enumerate(SIDES):
        x0 = 0.15 + 6.75 * k
        card(c, x0, 0.8, x0 + 6.4, 6.45, color=col, fill=tint(col, 0.95))
        text(c, x0 + 3.2, 6.75, name, col)
        rng = random.Random(3 + k)
        cells = [(i, j) for j in range(12) for i in range(17)]
        rng.shuffle(cells)
        spots = sorted(cells[:n])
        lit = set(rng.sample(range(n), strong))
        for m, (i, j) in enumerate(spots):
            x = x0 + 0.33 + 0.359 * i + rng.uniform(-0.05, 0.05)
            y = 1.1 + 0.457 * j + rng.uniform(-0.09, 0.09)
            on = m in lit
            c.circle((x, y), 0.14 if on else 0.1, n=24, width=0.8 if on else 0.5, color=READY if on else INK, fill=READY if on else "white")
        text(c, x0 + 3.2, 0.38, f"{n} meetings, {strong} strong", READY)
