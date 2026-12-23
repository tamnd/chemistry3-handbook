"""F3, Chapter 6, fig:prp-problem-dilute. A solution made ten times weaker, two times."""

from math import hypot, sqrt
from random import Random

from _f3_06 import LATER, MEAN, READ

from chb.figlib import FULL, figure, tint

PIPETTE, FLASK = 100 * 0.02 / sqrt(3) / 10, 100 * 0.1 / sqrt(3) / 100
assert f"{PIPETTE:.3f} {FLASK:.3f} {hypot(PIPETTE, FLASK):.3f}" == "0.115 0.058 0.129"
assert f"{2 * hypot(PIPETTE, FLASK):.2f} {sqrt(2) * hypot(PIPETTE, FLASK):.2f}" == "0.26 0.18"
STEP = 7.6
DOTS = (100, 10, 1)


def flask(c, x):
    """A flask with a long neck and a ring, filled to the ring."""
    body = [(-0.32, 4.1), (-0.32, 2.75), (-1.75, 0.35), (-1.6, 0), (1.6, 0), (1.75, 0.35), (0.32, 2.75), (0.32, 4.1)]
    water = [(-0.32, 3.4), *body[1:-1], (0.32, 3.4)]
    c.polygon([(x + u, v) for u, v in water], color=None, fill=tint(READ, 0.85))
    c.path([(x + u, v) for u, v in body], width=1.1)
    c.segment((x - 0.45, 3.4), (x + 0.45, 3.4), color=LATER, width=1.4)


def dots(x, n, seed):
    """n places in the body of the flask that keep a distance from each other."""
    g, out = Random(seed), []
    gap = 0.17 if n > 20 else 0.5
    while len(out) < n:
        v = g.uniform(0.2, 2.6)
        half = 1.75 - 1.43 * max(0.0, v - 0.35) / 2.4 - 0.22
        u = g.uniform(-half, half)
        if all(hypot(u - a, v - b) > gap for a, b in out):
            out.append((u, v))
    return [(x + u, v) for u, v in out]


@figure("f3-06-problem-dilute", size=(FULL * 0.9, 2.1), kind="drawing",
        alt="Three equal flasks in a row, each filled to the ring on its neck. The first has 100 dots, the second 10, and the third 1. Between them are arrows "
            "with the words: 10 mL by pipette, fill up to 100 mL.")
def problem_dilute(c):
    for i, n in enumerate(DOTS):
        x = STEP * i
        flask(c, x)
        for p in dots(x, n, 5):
            c.point(p, r=1.5, color=MEAN)
        if i:
            c.arrow((x - STEP + 2.1, 1.6), (x - 2.1, 1.6), width=1.2)
            c.text((x - STEP / 2, 2.15), "10 mL by pipette")
            c.text((x - STEP / 2, 1.05), "fill up to 100 mL")
