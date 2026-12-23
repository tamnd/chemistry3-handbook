"""A1, Chapter 13, fig:ubg-more-tablets. The total against the number of tablets, with its floor."""

import math

from _a1_13 import REPEATS, STRUT, W, dot, graph, page, total
from chb.figlib import FULL, figure

H = 2.6
REST = total(0.30, 0.60, 0.10)
ALL = [math.hypot(REST, 0.90 / math.sqrt(n)) for n in range(1, 31)]
assert [f"{t:.2f}" for t in (ALL[0], ALL[4], ALL[19], REST)] == ["1.13", "0.79", "0.71", "0.68"]


@figure("a1-13-more-tablets", size=(FULL, H), aspect="auto", kind="graph",
        alt="Points for 1 to 30 tablets. The total falls from 1.13 percent for one tablet to 0.79 for five and 0.71 for twenty. A dashed floor stands at 0.68 percent.")
def tablets(c):
    page(c, FULL, H)
    f = graph(c, (0, 31), (0, 1.25), (1.3, 1.2, W - 0.2, 5.65), "number of tablets", "total, in percent", (1, 5, 10, 15, 20, 25, 30), [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2])
    c.segment(f(0, REST), f(31, REST), color="muted", width=1.3, dash="dashed")
    c.text(f(30.5, 0.58), STRUT + "iodine, eye and glass, 0.68", pos="left", color="mutedtext")
    for n, t in enumerate(ALL, 1):
        named = n in (1, 5, 20)
        dot(c, f(n, t), REPEATS, 0.13 if named else 0.07)
        if named:
            c.text(f(n, t), STRUT + f"{t:.2f}", pos="right" if n == 1 else "above", gap=6)
