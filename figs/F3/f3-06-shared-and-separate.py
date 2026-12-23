"""F3, Chapter 6, fig:prp-shared-and-separate. The sum and the difference of two inputs with u = 1 g."""

from math import sqrt

from _f3_06 import MEAN, READ, SPREAD, block

from chb.figlib import FULL, figure

BARS = {"separate causes": (sqrt(2), sqrt(2)), "one cause": (2, 0)}


@figure("f3-06-shared-and-separate", size=(FULL * 0.95, 1.9), panels=2, cols=2, kind="graph",
        alt="Horizontal bars. With separate causes the first and the second input have bars of 1 gram, and their sum and their difference both 1.41. With "
            "one cause the sum has 2 and the difference has 0.")
def shared_and_separate(cs):
    for c, (words, (plus, minus)) in zip(cs, BARS.items(), strict=True):
        for i, (name, v, colour) in enumerate((("$x$", 1, READ), ("$y$", 1, READ), ("$x + y$", plus, SPREAD), ("$x - y$", minus, MEAN))):
            y = -0.8 * i - (0.25 if i > 1 else 0)
            c.text((-0.2, y), name, pos="left", gap=0)
            if v:
                block(c, 0, y - 0.26, 2.2 * v, 0.52, colour)
            c.text((2.2 * v + 0.15, y), f"{v:.2f} g" if v not in (0, 1, 2) else f"{v} g", pos="right", gap=0, color=colour)
        c.segment((0, 0.45), (0, -3.1), width=0.9)
        c.segment((-1.3, -3.1), (5.7, -3.1), color="white", width=0.1)
        c.caption = words
