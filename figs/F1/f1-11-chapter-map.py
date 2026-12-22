"""F1, Chapter 11, fig:cha-chapter-map. The four tools of the chapter, each with a small picture and what to ask."""

import math

from _f1_11 import HEAVY, LIGHT, MARK, THIRD, binomial

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

WORDS = (("count the ways", ("one of 126", "Are all ways", "equally likely?")),
         ("mean and spread", ("give or take", "What did you", "count?")),
         ("the share", ("one over root", "Number", "or share?")),
         ("the shape", ("bell, or not", "How many steps?", "Independent?")))
COLORS = (LIGHT, MARK, HEAVY, THIRD)


@figure("f1-11-chapter-map", size=(FULL, 2.5), kind="drawing",
        alt="Four small pictures. Count the ways: packets on five places, and the question whether all ways are equally likely. Mean and spread: a hill of bars with its middle and its "
            "spread, and the question what was counted. The share: a band that narrows with the number, and the question number or share. The shape: a bell over the bars, and the questions "
            "how many steps, and are they independent.")
def chapter_map(c):
    coins = binomial(12, 0.5)
    for i, (head, (way, first, second)) in enumerate(WORDS):
        x0 = 5.4 * i
        f = ph.Frame(c, (0, 13), (0, 1.1), box=(x0, 2.9, x0 + 4.5, 6.7))
        c.text((x0, 7.6), head, pos="right", gap=0)
        if i == 0:
            for k, n in enumerate((2, 0, 1, 0, 2)):
                a, b = f(2.6 * k + 0.2, 0), f(2.6 * k + 2.4, 0)
                c.path([(a[0], a[1] + 1.1), a, b, (b[0], b[1] + 1.1)], color="ink", width=1.1)
                for j in range(n):
                    c.circle(((a[0] + b[0]) / 2, a[1] + 0.35 + 0.6 * j), 0.24, fill=LIGHT, color="none", width=0)
        elif i in (1, 3):
            f.axes("", "", "", "", xticks=(), yticks=(), over=0.2)
            top, s = max(coins), math.sqrt(3)
            for k, p in enumerate(coins):
                x, y = k + 0.5, p / top
                c.polygon([f(x - 0.38, 0), f(x + 0.38, 0), f(x + 0.38, y), f(x - 0.38, y)], fill=tint(COLORS[i], 0.6 if i == 1 else 0.75), color="none", width=0)
            if i == 1:
                c.segment(f(6.5, 0), f(6.5, 1.08), color="ink", width=1.0)
                c.segment(f(6.5 - s, 0.6), f(6.5 + s, 0.6), color=MARK, width=2.0)
            else:
                c.curve([f(0.1 * k, math.exp(-(0.1 * k - 6.5) ** 2 / 6)) for k in range(131)], color=THIRD, width=1.6)
        else:
            f.axes("", "", "", "", xticks=(), yticks=(), over=0.2)
            xs = [0.5 + 0.1 * k for k in range(126)]
            band = [0.33 / math.sqrt(x) for x in xs]
            c.polygon([f(x, 0.5 + s) for x, s in zip(xs, band, strict=True)] + [f(x, 0.5 - s) for x, s in zip(reversed(xs), reversed(band), strict=True)],
                      fill=tint(HEAVY, 0.7), color="none", width=0)
            c.segment(f(0, 0.5), f(13, 0.5), color=HEAVY, width=1.2)
        c.text((x0, 2.1), way, pos="right", gap=0, color=COLORS[i])
        c.text((x0, 1.1), first, pos="right", gap=0)
        c.text((x0, 0.2), second, pos="right", gap=0)
