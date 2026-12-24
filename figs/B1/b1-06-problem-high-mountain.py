"""B1, Chapter 6, fig:hbn-mountain. The pressure of oxygen in the lung at three heights, by the model of the problem."""

from _b1 import page
from _b1_06 import LUNG, words
from chb.figlib import FULL, figure

H = 2.0
STEPS = ((0, 1.0, "at the sea"), (5000, 1 / 2, "5000 m"), (8848, 1 / 3, "8848 m"))


@figure("b1-06-problem-high-mountain", size=(FULL, H), kind="graph",
        alt="The outline of a mountain with three marked heights. Beside each height a bar for the pressure of oxygen in the lung: 13.3 kilopascals at the sea, 6.65 at 5000 metres and 4.43 at 8848 metres.")
def f(c):
    page(c, FULL, H)
    base, k = 0.7, 3.6 / 8848
    c.polygon([(0.4, base), (1.5, base + 1.2), (2.0, base + 1.1), (3.2, base + 3.0), (3.5, base + 2.9), (4.05, base + 3.6), (4.7, base + 2.3), (5.1, base + 2.35), (6.0, base)],
              fill="#E7E5E4", color="muted", width=0.9)
    for m, part, name in STEPS:
        y = base + k * m
        p = LUNG * part
        c.helper((4.05 if m > 8000 else (5.32 if m else 6.0), y), (8.0, y))
        words(c, (8.0, y), name, "above left", "ink")
        c.polygon([(8.1, y - 0.17), (8.1 + 0.25 * p, y - 0.17), (8.1 + 0.25 * p, y + 0.17), (8.1, y + 0.17)], fill="#1D4ED8", color=None)
        words(c, (8.1 + 0.25 * p, y), f"{p:.3g} kPa", "right", "ink", gap=4)
