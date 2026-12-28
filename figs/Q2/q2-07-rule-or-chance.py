"""Q2, Chapter 7, fig:cnf-rule-chance. A map of two angles with five invented valleys, and 36 starts on a grid and 36 by a lottery with a fixed start number."""
import random

from _q2_07 import EXACT, FIELD, FILL, FULL, GREY, HYBRID, INK, XTB, figure, page, rect, tint, words

VALLEYS = ((55, 70, FIELD), (190, 110, XTB), (310, 60, HYBRID), (120, 250, EXACT), (285, 265, GREY))


def basin(a, b):
    """The nearest valley. An angle of 360 degrees is the same as 0."""
    def way(v):
        return sum(min(abs(p - q), 360 - abs(p - q)) ** 2 for p, q in zip((a, b), v))
    return min(range(5), key=lambda i: way(VALLEYS[i]))


@figure("q2-07-rule-or-chance", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Two square maps with the same five coloured regions, each with a cross at its lowest point. The left map has 36 dots in six rows of six. The right map has 36 dots by chance: some lie close together, and there are holes without a dot.")
def maps(c):
    page(c, FULL, 2.95)
    side, n = 5.4, 60
    luck = random.Random(11)
    grid = [(30 + 60 * i, 30 + 60 * j) for i in range(6) for j in range(6)]
    chance = [(luck.uniform(4, 356), luck.uniform(4, 356)) for _ in range(36)]
    for x, name, dots in ((1.05, "by rule", grid), (7.75, "by chance", chance)):
        y = 0.85
        for j in range(n):
            row = [basin((i + 0.5) * 360 / n, (j + 0.5) * 360 / n) for i in range(n)]
            start = 0
            for i in range(1, n + 1):
                if i == n or row[i] != row[start]:
                    x0, x1, y0, y1 = (x + start * side / n, x + i * side / n, y + j * side / n, y + min(n, j + 1.3) * side / n)
                    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=None, fill=tint(VALLEYS[row[start]][2], 0.8), layer=FILL)
                    start = i
        rect(c, x, y, x + side, y + side, color=GREY)
        for a, b, col in VALLEYS:
            p, d = (x + a * side / 360, y + b * side / 360), 0.13
            c.segment((p[0] - d, p[1] - d), (p[0] + d, p[1] + d), color=col, width=2.0)
            c.segment((p[0] - d, p[1] + d), (p[0] + d, p[1] - d), color=col, width=2.0)
        for a, b in dots:
            c.circle((x + a * side / 360, y + b * side / 360), 0.065, color=INK, fill=INK, width=0.4)
        words(c, x + side / 2, 6.95, name + ", 36 starts")
        words(c, x + side / 2, 0.4, "angle of the first bond", color=GREY)
        c.arrow((x - 0.35, y + 0.2), (x - 0.35, y + side), color=GREY, width=0.8)
        words(c, x - 0.5, 6.55, "angle of the second bond", color=GREY, pos="right", gap=0)
