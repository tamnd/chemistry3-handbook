"""E1, Chapter 10, fig:glu-lab-milk-frames. The lab with the glue from milk in five frames."""

import random

from _e1_08 import cup
from _e1_10 import CHAIN, GLUE, GLUE_EDGE, PAPER, WATER, area, box, page, tint, words

from chb.figlib import FULL, MAIN, figure

MILK, WHEY = "#FDFBF3", "#F3EFC6"
W = 2.56


def flakes(c, x, y, wide, n, seed, high=0.3):
    rng = random.Random(seed)
    for _ in range(n):
        c.circle((x + rng.uniform(-wide, wide), y + rng.uniform(0, high)), rng.uniform(0.06, 0.1), color="#A8A29E", width=0.5, fill="white")


@figure("e1-10-lab-milk-frames", size=(FULL, 2.55), kind="apparatus",
        alt="Five frames. 1: a cup of milk stands in a bowl of warm water, with the words at most 50 degrees. 2: a spoon with vinegar over the cup, and white flakes in it. 3: a filter with flakes in it "
            "over a second cup, into which yellowish liquid drips. 4: an open cup with paste and bubbles, a spoon with powder over it, and the words not for eating. 5: a strip of paper with yellow glue at its end and a card that scrapes it.")
def frames(c):
    page(c, FULL, 2.55)
    names = (["warm the milk,", "at most 50 °C"], ["add vinegar:", "flakes form"], ["pour it through", "the filter"], ["baking soda;", "the cup is open"], ["thin: scrape", "it off"])
    for k in range(5):
        x0 = 0.1 + k * (W + 0.14)
        m = x0 + W / 2
        box(c, x0, 1.55, x0 + W, 5.75, fill="white")
        words(c, m, 0.85, names[k])
        words(c, x0 + 0.27, 5.42, str(k + 1))
        y = 2.0
        if k == 0:
            area(c, [(m - 1.05, 3.05), (m + 1.05, 3.05), (m + 0.72, y), (m - 0.72, y)], tint(WATER, 0.65))
            c.path([(m - 1.12, 3.3), (m - 0.72, y), (m + 0.72, y), (m + 1.12, 3.3)], color="ink", width=1.3)
            cup(c, m - 0.45, y + 0.12, 0.9, 1.6, 0.6, MILK)
        elif k == 1:
            cup(c, m - 0.65, y, 1.3, 1.9, 0.62, WHEY)
            flakes(c, m, y + 0.15, 0.5, 26, 4, 0.85)
            spoon(c, m - 0.05, 4.55, tint("#D9A441", 0.35))
        elif k == 2:
            cup(c, m - 0.65, y, 1.3, 1.45, 0.35, WHEY)
            area(c, [(m - 0.95, 4.75), (m + 0.95, 4.75), (m + 0.14, 3.45), (m - 0.14, 3.45)], "#FAFAF9", "ink", 1.0, MAIN)
            flakes(c, m, 3.75, 0.2, 9, 5, 0.3)
            flakes(c, m, 4.05, 0.42, 18, 6, 0.4)
            for d in (3.2, 2.9):
                c.circle((m, d), 0.06, color=GLUE_EDGE, width=0.5, fill=WHEY)
        elif k == 3:
            cup(c, m - 0.7, y, 1.4, 2.0, 0.5, MILK)
            for a, b, r in ((-0.45, 1.0, 0.12), (-0.2, 1.08, 0.15), (0.1, 1.02, 0.13), (0.38, 1.07, 0.15), (-0.05, 1.27, 0.1), (0.25, 1.3, 0.09)):
                c.circle((m + a, y + b), r, color="#78716C", width=0.6, fill="white")
            words(c, m, y + 0.45, ["not for", "eating"], size="footnotesize")
            spoon(c, m - 0.05, 4.65, "white")
        else:
            area(c, [(m - 0.42, 2.0), (m + 0.42, 2.0), (m + 0.42, 5.0), (m - 0.42, 5.0)], PAPER, "ink", 0.9, MAIN)
            c.segment((m - 0.42, 3.75), (m + 0.42, 3.75), color="muted", width=0.9)
            area(c, [(m - 0.38, 2.04), (m + 0.38, 2.04), (m + 0.38, 3.7), (m - 0.38, 3.7)], GLUE, None, layer=MAIN)
            area(c, [(m - 0.75, 2.6), (m + 0.6, 2.95), (m + 0.95, 1.95 + 0.12), (m - 0.4, 1.72)], tint(CHAIN, 0.6), "ink", 0.9, MAIN)
            words(c, m + 0.15, 5.32, "a strip", size="footnotesize")


def spoon(c, x, y, fill):
    """A spoon from the side with something in it, with its handle to the upper right."""
    c.path([(x + 0.3, y + 0.02), (x + 1.15, y + 0.55)], color="#6B7280", width=2.2)
    pts = [(x - 0.35, y), (x + 0.35, y), (x + 0.24, y - 0.16), (x, y - 0.22), (x - 0.24, y - 0.16)]
    area(c, pts, "#D4D4D8", "#6B7280", 1.0, MAIN)
    area(c, [(x - 0.3, y), (x - 0.12, y + 0.11), (x + 0.12, y + 0.11), (x + 0.3, y)], fill, "#6B7280", 0.7, MAIN)
