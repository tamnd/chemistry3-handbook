"""F1, Chapter 2, fig:lgs-mix-3-and-5. One litre of pH 3 and one of pH 5, and the same ions in two litres."""

import math
import random

from _f1_02 import GREEN, MIX, RED, lg

from chb.figlib import FULL, figure, tint

WET = "#7DB7DE"


def glass(c, x, w, high, level, n, seed):
    """A square glass with n dots in its liquid."""
    c.polygon([(x, 0), (x + w, 0), (x + w, level), (x, level)], fill=tint(WET, 0.78), color="none", width=0)
    c.path([(x, high), (x, 0), (x + w, 0), (x + w, high)], width=1.2)
    rng, dots = random.Random(seed), []
    while len(dots) < n:
        p = (x + rng.uniform(0.2, w - 0.2), rng.uniform(0.2, level - 0.2))
        if all(math.dist(p, q) > 0.27 for q in dots):
            dots.append(p)
    for p in dots:
        c.circle(p, 0.115, fill=RED, color="none", width=0)
    return len(dots)


@figure("f1-02-mix-3-and-5", size=(FULL, 2.5), kind="drawing",
        alt="Before: a glass with one litre of pH 3 and 100 dots, and a glass with one litre of pH 5 and a single dot. After: a glass of "
            "two litres with 101 dots. Below is a line from pH 3 to pH 5. The mixture stands at 3.30, close to the left end, and "
            "not in the middle at 4.")
def mix(c):
    one = glass(c, 0, 4, 4.6, 3.6, 100, 5) + glass(c, 5.4, 4, 4.6, 3.6, 1, 8)
    both = glass(c, 13, 8, 4.6, 3.6, 101, 11)
    assert one == both == 101 and round(-lg(MIX), 2) == 3.30
    c.arrow((10.1, 1.8), (12.3, 1.8), width=1.2)
    for x, words in ((2, "pH 3, one litre"), (7.4, "pH 5, one litre"), (17, "pH 3.30, two litres")):
        c.text((x, 5.3), words, pos="center")
    y, x0, unit = -2.2, 5.5, 5.0
    c.segment((x0, y), (x0 + 2 * unit, y), color=GREEN, width=1.1)
    for i in range(11):
        c.tick((x0 + unit * i / 5, y), (0, 1), length=6 if i % 5 == 0 else 3.5, color=GREEN, width=0.9)
    for ph in (3, 4, 5):
        c.label((x0 + unit * (ph - 3), y), str(ph), pos="below", gap=5, tick=True)
    c.points([(x0 + unit * (-lg(MIX) - 3), y)], color=RED, r=3.4)
    c.text((x0 + unit * 0.30, y), "the mixture", pos="above", gap=6, color=RED)
    c.text((x0 - 0.6, y), "pH", pos="left", gap=0)
