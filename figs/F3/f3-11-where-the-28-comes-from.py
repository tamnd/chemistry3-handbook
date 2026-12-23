"""F3, Chapter 11, fig:man-where-the-28-comes-from. The bell of one result, and the wider bell of the difference of two results."""

import math

from _f3_11 import BOTH, IN, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WIDE_S = math.sqrt(2)
LIMIT = 1.96 * WIDE_S
assert f"{LIMIT:.1f}" == "2.8" and f"{math.erf(1.96 / WIDE_S):.2f}" == "0.95"


def bell(x, s):
    return math.exp(-x * x / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


@figure("f3-11-where-the-28-comes-from", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two bells one above the other, on one axis in units of s. The upper one, for one result, has the width 1. The lower one, for the difference of two results, "
            "is wider and lower, and its width is 1.41. Between minus 2.8 and 2.8 it is shaded, and there lie 95 of 100 differences.")
def where_the_28_comes_from(c):
    f = ph.Frame(c, (-5.2, 9.2), (-0.13, 0.86))
    base = 0.42
    c.path([f(-5, base), f(5, base)], width=0.7)
    c.path([f(-5, 0), f(5, 0)], width=0.8)
    top = [(k / 20, bell(k / 20, 1)) for k in range(-80, 81)]
    low = [(k / 20, bell(k / 20, WIDE_S)) for k in range(-100, 101)]
    c.polygon([f(-LIMIT, 0), *[f(x, y) for x, y in low if abs(x) < LIMIT], f(LIMIT, 0)], fill=tint(BOTH, 0.7), color="none", width=0)
    c.path([f(x, base + y) for x, y in top], color=IN, width=1.4)
    c.path([f(x, y) for x, y in low], color=BOTH, width=1.4)
    for v in (-LIMIT, LIMIT):
        c.path([f(v, 0), f(v, 0.2)], color=BOTH, width=1.0, dash="dashed")
    for at, y, s in ((0, base + 0.1, 1), (0, 0.075, WIDE_S)):
        c.arrow(f(at, y), f(s, y), color="ink", width=0.8)
        c.label(f(s / 2, y + 0.025), "s" if s == 1 else r"1.41\,s", pos="above", gap=0, size="footnotesize")
    for v, words in ((-LIMIT, r"-2.8\,s"), (0, "0"), (LIMIT, r"2.8\,s")):
        c.tick(f(v, 0))
        c.label(f(v, 0), words, pos="below", gap=4)
    c.text(f(3.3, base + 0.2), "one result", pos="right", gap=0, color=IN)
    c.text(f(3.3, base + 0.12), "round the true value", pos="right", gap=0, color=IN)
    c.text(f(3.9, 0.2), "difference of two results:", pos="right", gap=0, color=BOTH)
    c.text(f(3.9, 0.12), "95 of 100 lie in the shaded part", pos="right", gap=0, color=BOTH)
