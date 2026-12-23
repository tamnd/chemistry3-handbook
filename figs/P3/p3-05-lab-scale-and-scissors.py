"""P3, Chapter 5, fig:low-lab-scale. Two ways to the area under a curve: count squares, or weigh paper."""

import math

from _p3_05 import ENTROPY, GREY, STEEL, STOCK, dot, page, ratio, rect, tint, words

from chb.figlib import FULL, figure


def under_curve(x, y, s):
    """The piece under the curve with its lower left corner at (x, y); s is the size of one square."""
    return [(x, y), *((x + s * T / 25, y + s * 10 * ratio(T)) for T in range(0, 301, 2)), (x + 12 * s, y)]


def scissors(c, x, y):
    """Scissors that point to the left."""
    for d in (-1, 1):
        c.path([(x, y), (x - 1.0, y + 0.13 * d), (x - 0.95, y + 0.3 * d), (x + 0.12, y + 0.06 * d)], closed=True, fill=STEEL, color="ink", width=0.8)
        c.path([(x, y - 0.06 * d), (x + 0.45, y - 0.24 * d)], color="ink", width=2.4)
        c.circle((x + 0.66, y - 0.32 * d), 0.24, n=30, fill="white", color=GREY, width=2.4)
    dot(c, (x, y), "ink", 0.05)


def pocket_scale(c, x, y, mass):
    """A small scale with its plate at the height y + 1."""
    rect(c, x - 1.05, y, x + 1.05, y + 0.8, tint(GREY, 0.55), "ink", 1.0)
    rect(c, x - 0.6, y + 0.15, x + 0.6, y + 0.62, "white", "ink", 0.7)
    words(c, x, y + 0.38, mass)
    rect(c, x - 1.2, y + 0.85, x + 1.2, y + 0.98, STEEL, "ink", 0.8)


@figure("p3-05-lab-scale-and-scissors", size=(FULL, 2.7), aspect="auto", kind="apparatus",
        alt="On the left a curve on squares: whole squares under it are dark, squares that the curve cuts are light. On the right two pocket scales: the full rectangle of paper weighs 0.77 g, the piece under the curve 0.54 g. "
            "Scissors lie beside the paper.")
def lab(c):
    page(c, FULL, 2.7)
    s, x0, y0 = 0.44, 0.3, 1.45
    for i in range(12):
        fine = [10 * ratio(max(0.0, 25 * (i + k / 20))) for k in range(21)]
        for j in range(8):
            fill = tint(ENTROPY, 0.55) if min(fine) >= j + 1 else tint(ENTROPY, 0.85) if max(fine) > j else "white"
            rect(c, x0 + s * i, y0 + s * j, x0 + s * (i + 1), y0 + s * (j + 1), fill, "muted", 0.5)
    c.path(under_curve(x0, y0, s)[1:-1], color=ENTROPY, width=1.8)
    words(c, x0 + 6 * s, 6.1, "count the squares")
    words(c, x0 + 6 * s, 0.75, r"67.4 squares $\times$ 2.5 J/(mol K)")
    words(c, 9.85, 6.1, "or weigh the paper")
    t = 0.19
    for x, mass, whole in ((8.3, "0.77 g", True), (11.7, "0.54 g", False)):
        pocket_scale(c, x, 1.45, mass)
        a, b = x - 6 * t, 2.55
        if whole:
            rect(c, a, b, a + 12 * t, b + 8 * t, "white", "ink", 0.8)
            c.path(under_curve(a, b, t)[1:-1], color=ENTROPY, width=1.0)
        else:
            c.path(under_curve(a, b, t), closed=True, fill=tint(ENTROPY, 0.7), color="ink", width=0.8)
    scissors(c, 10.15, 4.85)
    words(c, 9.9, 0.75, r"$240 \times 0.54/0.77 = 168$ J/(mol K)")
    assert round(240 * 0.54 / 0.77) == 168 and STOCK and math
