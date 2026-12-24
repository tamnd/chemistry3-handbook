"""B1, Chapter 11, fig:lip-slide. The number p against the area of the head, for one tail and for two."""

import numpy as np
from _b1 import page
from _b1_11 import EDGE, GREY, TAIL, Frame, heading, say, tint
from chb.figlib import FULL, figure

H = 3.0


def number(tails, n, a):
    return tails * (0.0274 + 0.0269 * n) / (a * (0.15 + 0.1265 * n))


@figure("b1-11-slide-the-tail", size=(FULL, H), kind="graph",
        alt="The number p from 0 to 1.2 against the area of the head from 0.35 to 0.85 square nanometres. Four bands: ball up to 1/3, rod up to 1/2, sheet up to 1, turned over above 1. The curve for two tails falls from 1.2 to 0.5 and runs through the band of the sheet. The curve for one tail falls from 0.6 to 0.25 through sheet, rod and ball. Two points: a phospholipid with 0.65 square nanometres at 0.65, and a molecule with one tail and 0.60 square nanometres at 0.35.")
def f(c):
    page(c, FULL, H)
    box = (1.35, 1.35, 10.6, 6.75)
    g = Frame(c, box, (0.35, 0.85), (0, 1.2), (0.4, 0.5, 0.6, 0.7, 0.8), (0, 1 / 3, 0.5, 1), "area of the head, nm²", "$p$",
              ywords={1 / 3: "1/3", 0.5: "1/2"}, grid=False)
    from chb.figlib.tikz import FILL
    for lo, hi, name, k in ((0, 1 / 3, "ball", 0.62), (1 / 3, 0.5, "rod", 0.78), (0.5, 1, "sheet", 0.9), (1, 1.2, "turned over", 0.78)):
        a, b = g(0.35, lo), g(0.85, hi)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], color=None, fill=tint("#4D7C0F" if name != "turned over" else EDGE, k), layer=FILL)
        heading(c, 10.8, (a[1] + b[1]) / 2, name, "ink", "right")
    for tails, n in ((1, 12), (2, 16)):
        xs = [a for a in np.linspace(0.35, 0.85, 101) if number(tails, n, a) <= 1.2]
        g.curve(c, xs, lambda a, t=tails, m=n: number(t, m, a), TAIL, 2.0)
    say(c, *(g(0.47, number(2, 16, 0.47)) + (0.25, 0.2)), "two tails", TAIL, "right")
    say(c, *(g(0.44, number(1, 12, 0.44)) + (0.2, 0.25)), "one tail", TAIL, "right")
    for tails, n, a, words in ((2, 16, 0.65, "a phospholipid"), (1, 12, 0.60, "12 carbon atoms, one tail")):
        p = g(a, number(tails, n, a))
        c.circle(p, 0.11, color="ink", width=1.0, fill="white")
        say(c, p[0] + (0.1 if tails == 2 else 0.1), p[1] + 0.33, words, GREY, "right")
