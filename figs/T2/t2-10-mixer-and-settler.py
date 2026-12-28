"""T2, Chapter 10, fig:abx-mixer-and-settler. Three stages of an extraction, each with a mixer and a settler."""

from _t2 import BACK, GREY, MAIN, STILL, WATER, page, words
from _t2_10 import left, random, rect

from chb.figlib import FULL, figure


@figure("t2-10-mixer-and-settler", size=(FULL, 2.8), kind="apparatus",
        alt="Three pairs of boxes in a row. In each pair a small box with a stirrer stands before a larger box with two layers. The "
            "water goes from pair to pair to the right, and the solvent goes to the left.")
def views(c):
    page(c, FULL, 2.8)
    rng = random.Random(6)
    for i in range(3):
        x = 1.55 + 3.65 * i
        c.rounded_rect(x, 1.5, x + 2.95, 5.2, 0.12, color=GREY, width=0.8, dash="dashed", layer=MAIN)
        rect(c, x + 0.15, 2.3, x + 0.95, 4.3, colour="ink", fill=WATER, k=0.72)
        for _ in range(26):
            c.circle((x + rng.uniform(0.23, 0.87), rng.uniform(2.4, 4.2)), 0.05, fill=STILL, color=STILL, width=0.2, layer=MAIN)
        c.segment((x + 0.55, 2.8), (x + 0.55, 4.75), color="ink", width=1.4)
        c.segment((x + 0.33, 2.8), (x + 0.77, 2.8), color="ink", width=2.4)
        rect(c, x + 1.35, 2.3, x + 2.8, 3.3, colour=None, fill=WATER, k=0.72, width=0, layer=BACK)
        rect(c, x + 1.35, 3.3, x + 2.8, 4.3, colour=None, fill=STILL, k=0.8, width=0, layer=BACK)
        rect(c, x + 1.35, 2.3, x + 2.8, 4.3, colour="ink", layer=MAIN)
        c.segment((x + 1.35, 3.3), (x + 2.8, 3.3), color=GREY, width=0.9)
        c.arrow((x + 0.95, 3.3), (x + 1.35, 3.3), color="ink", width=1.0)
        words(c, x + 1.47, 5.65, str(i + 1))
    for i in range(4):
        a, b = 1.55 + 3.65 * i - (0.7 if i < 3 else 0.7), 1.55 + 3.65 * i
        a, b = (a, b) if i else (0.75, 1.55)
        if i == 3:
            a, b = 1.55 + 3.65 * 2 + 2.95, 12.6
        c.arrow((a, 1.85), (b, 1.85), color=WATER, width=1.8)
        c.arrow((b, 4.85), (a, 4.85), color=STILL, width=1.8)
    words(c, 2.1, 0.95, "mixer")
    words(c, 3.65, 0.95, "settler")
    words(c, 6.7, 0.95, "water to the right", colour=WATER)
    words(c, 10.6, 0.95, "solvent to the left", colour=STILL)
