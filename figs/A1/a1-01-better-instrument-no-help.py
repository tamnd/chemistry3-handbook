"""A1, Chapter 1, fig:qst-better-instrument. Today and three ways to spend the money, with the scatter that is left."""

import math

from _a1 import MATRIX, RIGHT, STRUT, TITRANT, page, tint

from chb.figlib import FULL, figure

WAYS = (("today", 5, 1, MATRIX), ("a new instrument", 5, 0.1, TITRANT), ("four analyses of one sample", 5, 1 / 2, TITRANT), ("four samples, ground together", 5 / 2, 1, RIGHT))
LEFT = [math.hypot(a, b) for _, a, b, _ in WAYS]
assert [round(v, 2) for v in LEFT] == [5.10, 5.00, 5.02, 2.69]


@figure("a1-01-better-instrument-no-help", size=(FULL, 1.6), aspect="auto", kind="graph",
        alt="Four bars. Today: 5.10 percent. A new instrument: 5.00. Four analyses of one sample: 5.02. Four samples, ground together: 2.69 percent, about half.")
def bars(c):
    page(c, FULL, 1.6)
    x0, k = 5.6, 1.25
    for i, ((name, _, _, colour), v) in enumerate(zip(WAYS, LEFT, strict=True)):
        y = 3.55 - 0.95 * i
        c.text((x0 - 0.2, y), STRUT + name, pos="left")
        c.polygon([(x0, y - 0.3), (x0 + k * v, y - 0.3), (x0 + k * v, y + 0.3), (x0, y + 0.3)], fill=tint(colour, 0.6), color=colour, width=0.9)
        c.text((x0 + k * v + 0.12, y), STRUT + f"{v:.2f} \\%", pos="right", color=colour)
    c.segment((x0, 0.2), (x0, 4.0), color="ink", width=0.9)
