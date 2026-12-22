"""F1, Chapter 7, fig:req-four-ratios. The chain A -> B -> C with one first step and four second steps; time in units of 1/k1."""

import math

from _f1_07 import A, B, C, middle, top

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def b(t, r):
    return t * math.exp(-t) if r == 1 else middle(t, 1, r)


HIGH = {r: b(1 if r == 1 else top(1, r), r) for r in (0.1, 1, 10, 100)}
assert [float(f"{h:.3g}") for h in HIGH.values()] == [0.774, 0.368, 0.0774, 0.00955]


@figure("f1-07-four-ratios", size=(FULL, 2.3), kind="graph",
        alt="Four small graphs of A, B and C against the time for the ratios 0.1, 1, 10 and 100. A falls in the same way each time. "
            "The highest value of B is 77, 37, 8 and 1 percent of the start, and C rises faster from graph to graph.")
def four_ratios(c):
    for i, r in enumerate(HIGH):
        x = i * 5.25
        f = ph.Frame(c, (0, 5), (0, 1.05), box=(x, 0, x + 4.3, 4.6))
        f.axes("k_1t" if i == 3 else "", "", "", "", xticks=(0, 1, 2, 3, 4), yticks=(0, 0.5, 1), yticklabels=("0", "50", "100") if i == 0 else ("", "", ""), over=0.2)
        c.curve(f.fn(lambda t: math.exp(-t)), color=A, width=1.5)
        c.curve(f.fn(lambda t, r=r: 1 - math.exp(-t) - b(t, r)), color=C, width=1.5)
        c.curve(f.fn(lambda t, r=r: b(t, r), n=400), color=B, width=1.9)
        c.text((x + 2.2, 5.6), f"ratio {r:g}", pos="center")
        at = {0.1: ((1.75, 0.32, "A"), (3.0, 0.9, "B"), (4.2, 0.41, "C")), 1: ((0.8, 0.62, "A"), (2.6, 0.33, "B"), (3.0, 0.64, "C")),
              10: ((1.8, 0.3, "A"), (0.95, 0.15, "B"), (2.3, 0.72, "C")), 100: ((1.8, 0.3, "A"), (0.9, 0.1, "B"), (2.3, 0.72, "C"))}[r]
        for t, y, name in at:
            c.text(f(t, y), name, pos="center", color={"A": A, "B": B, "C": C}[name])
    c.text((-0.8, 5.6), r"\%", pos="right", gap=0)
    c.view(-1.0, 20.9, -0.9, 6.0)
