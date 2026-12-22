"""F3, Chapter 5, fig:bud-flat-and-triangle. Three shapes between the same limits, and their standard uncertainties."""

from math import sqrt

from _f3_05 import READ, SPREAD, reach

from chb.figlib import FULL, figure, tint

SHAPES = (("flat", 1 / sqrt(3), "0.58"), ("triangle", 1 / sqrt(6), "0.41"), ("two spikes", 1.0, "1"))


@figure("f3-05-flat-and-triangle", size=(FULL * 0.95, 2.1), kind="drawing",
        alt="Three shapes over the range from minus a to plus a. A flat block, whose standard uncertainty is 0.58 a. A triangle with its top "
            "in the middle, 0.41 a. Two thin spikes at the edges with nothing between them, a.")
def flat_and_triangle(c):
    a = 2.6
    for i, (name, q, words) in enumerate(SHAPES):
        x = 8.2 * i
        assert name == "two spikes" or f"{q:.2f}" == words
        fill = tint(READ, 0.7)
        if name == "flat":
            c.polygon([(x - a, 0), (x + a, 0), (x + a, 1.6), (x - a, 1.6)], color=READ, fill=fill)
        elif name == "triangle":
            c.polygon([(x - a, 0), (x + a, 0), (x, 3.2)], color=READ, fill=fill)
        else:
            for s in (-1, 1):
                c.polygon([(x + s * a - 0.1, 0), (x + s * a + 0.1, 0), (x + s * a + 0.1, 3.2), (x + s * a - 0.1, 3.2)], color=READ, fill=READ)
        c.segment((x - a - 0.7, 0), (x + a + 0.7, 0), width=0.7)
        reach(c, x - q * a, x + q * a, 0, cap=0.22, width=2.4)
        for s, t in ((-1, r"$-a$"), (0, "0"), (1, r"$+a$")):
            c.text((x + s * a, -0.85), t)
        c.text((x, 4.0), name)
        c.label((x, -1.95), rf"u = {words}\,a" if q < 1 else "u = a", pos="center", color=SPREAD)
