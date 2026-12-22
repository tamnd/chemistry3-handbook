"""F1, Chapter 12, fig:apx-range-strips. How far from zero five tangents are right to 1 percent."""

import math

from _f1_12 import EXACT, root

from chb.figlib import FULL, figure, tint

FIVE = ((r"\sqrt{1 + x}", lambda x: math.sqrt(1 + x), lambda x: 1 + x / 2), (r"\sin x", math.sin, lambda x: x),
        (r"\mathrm{e}^x", math.exp, lambda x: 1 + x), ("1/(1 + x)", lambda x: 1 / (1 + x), lambda x: 1 - x), (r"\ln(1 + x)", math.log1p, lambda x: x))


def ends(f, g):
    """Where the error of the tangent g reaches 1 percent of f, on each side of zero."""
    def error(x):
        return abs(g(x) / f(x) - 1) - 0.01
    return root(error, -0.9, -1e-4), root(error, 1e-4, 0.9)


ENDS = [ends(f, g) for _, f, g in FIVE]
WORDS = [(f"{a:.2f}".replace("-", "−"), f"{b:.2f}") for a, b in ENDS]
assert WORDS == [("−0.25", "0.33"), ("−0.24", "0.24"), ("−0.14", "0.15"), ("−0.10", "0.10"), ("−0.02", "0.02")]


@figure("f1-12-range-strips", size=(FULL, 2.4), kind="drawing",
        alt="Five strips above one scale of x from minus 0.3 to 0.4. They show where the tangent is right to 1 percent. The root from minus 0.25 to 0.33, "
            "the sine from minus 0.24 to 0.24, the exponential from minus 0.14 to 0.15, one over 1 plus x from minus 0.10 to 0.10, and the logarithm "
            "only from minus 0.02 to 0.02.")
def range_strips(c):
    c.fixed = 1.0

    def at(x):
        return 6.2 + 13.0 * x
    for i, ((name, _, _), (a, b), (left, right)) in enumerate(zip(FIVE, ENDS, WORDS, strict=True)):
        y = 4.6 - 0.86 * i
        c.polygon([(at(a), y - 0.22), (at(b), y - 0.22), (at(b), y + 0.22), (at(a), y + 0.22)], fill=tint(EXACT, 0.45), color=EXACT, width=0.8)
        c.text((at(a), y), left, pos="left", gap=4)
        c.text((at(b), y), right, pos="right", gap=4)
        c.label((-0.4, y), name, pos="right", gap=0)
    c.segment((at(0), 0.55), (at(0), 5.0), color="ink", width=0.8)
    c.segment((at(-0.3), 0.45), (at(0.4), 0.45), color="ink", width=0.9)
    for i in range(-3, 5):
        c.segment((at(i / 10), 0.45), (at(i / 10), 0.3), color="ink", width=0.8)
        c.label((at(i / 10), 0.3), f"{i / 10:g}", pos="below", gap=2)
    c.label((at(0.43), 0.45), "x", pos="right", gap=2)
