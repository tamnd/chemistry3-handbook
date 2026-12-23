"""A2, Chapter 1, fig:clu-lab-clay. Three of the nine as models of clay and toothpicks, laid flat, with the number of toothpicks in each ball."""

import math
from collections import Counter

from _a2 import page
from _a2_01 import NAMES, RED, words

from chb.figlib import FULL, figure

H = 2.1
FREE = {"C": 4, "O": 2, "H": 1}
SIZE = {"C": 0.29, "O": 0.29, "H": 0.18}
PAINT = {"C": "#374151", "O": RED, "H": "white"}
# balls with their places in centimetres, and the toothpicks as pairs of balls
MODELS = {
    2: ((("C", -1.05, 0), ("C", 0, 0), ("C", 1.05, 0), ("O", 0, 1.05), ("H", -1.05, 0.8), ("H", -1.85, 0), ("H", -1.05, -0.8), ("H", 1.05, 0.8), ("H", 1.85, 0), ("H", 1.05, -0.8)),
        ((0, 1), (1, 2), (1, 3), (1, 3), (0, 4), (0, 5), (0, 6), (2, 7), (2, 8), (2, 9))),
    6: ((("C", -1.25, 0), ("O", -0.35, 0), ("C", 0.55, 0), ("C", 1.5, 0), ("H", -1.25, 0.8), ("H", -1.95, 0), ("H", -1.25, -0.8), ("H", 0.55, -0.8), ("H", 1.5, 0.8), ("H", 1.5, -0.8)),
        ((0, 1), (1, 2), (2, 3), (2, 3), (0, 4), (0, 5), (0, 6), (2, 7), (3, 8), (3, 9))),
    8: ((("O", -0.5, 0.5), ("C", 0.5, 0.5), ("C", 0.5, -0.5), ("C", -0.5, -0.5), ("H", 0.7, 1.25), ("H", 1.25, 0.7), ("H", 1.25, -0.7), ("H", 0.7, -1.25), ("H", -0.7, -1.25), ("H", -1.25, -0.7)),
        ((0, 1), (1, 2), (2, 3), (3, 0), (1, 4), (1, 5), (2, 6), (2, 7), (3, 8), (3, 9)))}
for _balls, _sticks in MODELS.values():
    assert Counter(b[0] for b in _balls) == {"C": 3, "H": 6, "O": 1} and len(_sticks) == 10
    _used = Counter(i for s in _sticks for i in s)
    assert all(_used[i] == FREE[b[0]] for i, b in enumerate(_balls))


@figure("a2-01-lab-clay-suspects", size=(FULL, H), aspect="auto", kind="particles",
        alt="Three flat models of balls and toothpicks: propanone, methoxyethene and oxetane. Each has three black balls with the number 4, a red ball with 2 and six white balls with 1. "
            "Each has ten toothpicks, and every toothpick ends in a ball at both ends. Two toothpicks side by side make the double bond.")
def clay(c):
    page(c, FULL, H)
    for k, (n, (balls, sticks)) in enumerate(MODELS.items()):
        x0, y0 = 2.25 + 4.48 * k, 2.95
        for (a, b), times in Counter(sticks).items():
            (_, xa, ya), (_, xb, yb) = balls[a], balls[b]
            d = math.hypot(xb - xa, yb - ya)
            for j in range(times):
                s = 0.09 * (2 * j - times + 1)
                u, v = -s * (yb - ya) / d, s * (xb - xa) / d
                c.segment((x0 + xa + u, y0 + ya + v), (x0 + xb + u, y0 + yb + v), color="#A16207", width=2.2)
        for kind, x, y in balls:
            c.circle((x0 + x, y0 + y), SIZE[kind], color="ink", width=0.8, fill=PAINT[kind])
            c.text((x0 + x, y0 + y), str(FREE[kind]), color="ink" if kind == "H" else "white")
        words(c, x0, 1.0, NAMES[n])
        words(c, x0, 0.45, "10 balls, 10 toothpicks", "mutedtext")
