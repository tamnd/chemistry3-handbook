"""T2, Chapter 10, fig:abx-spray-or-bubble. Drops in a gas and bubbles in a liquid."""

from _t2 import BACK, FILL, GREY, STILL, WATER, page, tint, words
from _t2_10 import math, random, rect

from chb.figlib import FULL, figure


@figure("t2-10-spray-or-bubble", size=(FULL, 3.1), kind="drawing",
        alt="Two drawings. On the left drops of water fall through a gas that flows upward round them. On the right bubbles of gas "
            "rise through water. An enlarged drop has a thin film of gas outside and still water inside, and an enlarged bubble has "
            "a thin film of water outside and still gas inside.")
def views(c):
    page(c, FULL, 3.1)
    rng = random.Random(21)
    for x, t, back, fore, good in ((0.4, "spray", GREY, WATER, "good when the gas holds back"), (7.0, "bubbles", WATER, GREY, "good when the water holds back")):
        rect(c, x, 1.4, x + 6.05, 6.7, colour="ink", fill=back, k=0.94 if back == GREY else 0.72, width=1.4, layer=BACK)
        n = 0
        seen = []
        while n < 17:
            p = (x + rng.uniform(0.25, 1.95), rng.uniform(1.65, 6.45))
            if all(math.dist(p, q) > 0.45 for q in seen):
                seen.append(p)
                n += 1
                c.circle(p, 0.12, color=WATER if fore == WATER else GREY, width=0.8, fill=tint(WATER, 0.5) if fore == WATER else "#FFFFFF", layer=FILL)
        m = (x + 4.1, 4.05)
        c.circle(m, 1.2, color=WATER if fore == WATER else GREY, width=1.4, fill=tint(WATER, 0.55) if fore == WATER else "#FFFFFF", layer=FILL)
        c.circle(m, 1.34, color=STILL, width=0.9, dash="dashed", layer=FILL)
        for s in (-1, 1):
            c.path([(m[0] + s * (1.0 + 0.62 * math.sin(math.pi * i / 20) ** 0.6 if 0 < i < 20 else 1.0), m[1] + (1.6 - 3.2 * i / 20) * (-1 if fore == WATER else 1)) for i in range(21)], color=GREY if fore == WATER else WATER, width=1.5, arrow="->")
        words(c, m[0], m[1], ["nearly", "still"], colour="ink")
        words(c, x + 3.0, 7.2, t)
        words(c, x + 3.0, 0.85, good)
