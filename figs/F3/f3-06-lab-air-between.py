"""F3, Chapter 6, fig:prp-lab-air-between. Eight layers from the side: without air, and as they lie."""

from math import pi, sin

from _f3_06 import MEAN, READ

from chb.figlib import FULL, figure, tint


@figure("f3-06-lab-air-between", size=(FULL * 0.9, 1.9), panels=2, cols=2, kind="drawing",
        alt="Left, eight straight layers of foil on each other without a gap. Right, eight wavy layers with air between them and round folds at the ends. The "
            "second pile is much higher.")
def lab_air_between(cs):
    a, b = cs
    for i in range(8):
        a.polygon([(0, 0.2 * i), (5, 0.2 * i), (5, 0.2 * i + 0.2), (0, 0.2 * i + 0.2)], color=READ, width=0.6, fill=tint(READ, 0.6))
    a.arrow((5.4, 0), (5.4, 1.6), width=0.9)
    a.arrow((5.4, 1.6), (5.4, 0), width=0.9)
    a.text((5.6, 0.8), "$8t$", pos="right", gap=0)
    a.caption = "in the formula"
    n = 60

    def y(i, x):
        return 0.1 + 0.4 * i + 0.055 * sin(2 * pi * x / 5 * (2 + i % 3) + 1.7 * i)
    for i in range(8):
        b.path([(5 * j / n, y(i, 5 * j / n)) for j in range(n + 1)], color=READ, width=2.2)
    for i in range(7):
        x = 5.0 if i % 2 == 0 else 0.0
        lo, hi, s = y(i, x), y(i + 1, x), 1 if x else -1
        b.path([(x + s * 0.22 * sin(pi * j / 20), lo + (hi - lo) * j / 20) for j in range(21)], color=READ, width=2.2)
    b.arrow((5.7, 0), (5.7, 3.1), color=MEAN, width=0.9)
    b.arrow((5.7, 3.1), (5.7, 0), color=MEAN, width=0.9)
    b.text((5.9, 1.55), "what the ruler sees", pos="right", gap=0, color=MEAN)
    a.segment((-0.3, 3.1), (8.4, 3.1), color="white", width=0.1)
    b.caption = "on the table"
