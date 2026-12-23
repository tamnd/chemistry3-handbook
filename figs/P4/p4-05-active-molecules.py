"""P4, Chapter 5, fig:war-active-molecules. The guess of 1889: a few "active" molecules in balance with the many, cold and warm."""

import random

from _p4_05 import COLD, FULL, INK, READY, WARM, card, page, text, tint

from chb.figlib import figure

H = 2.5


@figure("p4-05-active-molecules", size=(FULL, H), kind="particles",
        alt="Two boxes with 96 molecules each. In the cold one 2 are filled purple, in the warm one 9. All others look the same. Between the boxes "
            "stands a small scheme: sugar in balance with active sugar, then the product.")
def active(c):
    page(c, FULL, H)
    order = random.Random(5).sample(range(96), 9)
    for x0, name, col, n in ((0.1, "cold", COLD, 2), (8.1, "warm", WARM, 9)):
        card(c, x0, 0.75, x0 + 5.2, 5.75, color=col, fill=tint(col, 0.94))
        text(c, x0 + 2.6, 6.05, name, col)
        rng = random.Random(11)
        for i in range(96):
            x = x0 + 0.38 + (i % 12) * 0.404 + rng.uniform(-0.07, 0.07)
            y = 1.1 + (i // 12) * 0.615 + rng.uniform(-0.1, 0.1)
            on = i in order[:n]
            c.circle((x, y), 0.13, n=30, width=0.6, color=READY if on else INK, fill=tint(READY, 0.15) if on else "white")
        text(c, x0 + 2.6, 0.35, f"ready: {n} of 96", READY)
    x = 6.7
    for y, words, col in ((4.95, "sugar", INK), (3.45, "active sugar", READY), (1.95, "product", INK)):
        text(c, x, y, words, col)
    c.arrow((x - 0.09, 4.65), (x - 0.09, 3.8), color="muted")
    c.arrow((x + 0.09, 3.8), (x + 0.09, 4.65), color="muted")
    text(c, x + 0.2, 4.22, "heat in", "muted", "right", gap=1, size="footnotesize")
    c.arrow((x, 3.1), (x, 2.3), color="muted")
    text(c, x + 0.1, 2.7, "acid", "muted", "right", gap=2, size="footnotesize")
