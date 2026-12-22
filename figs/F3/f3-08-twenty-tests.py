"""F3, Chapter 8, fig:two-twenty-tests. Twenty tests of nothing, simulated: two groups of five from one bell each time."""

import random

from _f3_08 import GAP, MADE, freedom, gap_of, p_of_t

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def game(seed):
    rng = random.Random(seed)
    out = []
    for _ in range(20):
        a, b = ([rng.gauss(0, 1) for _ in range(5)] for _ in range(2))
        out.append(p_of_t(gap_of(a, b)[2], freedom(a, b)))
    return out


# A game with one alarm, and that one near 0.03. The caption says that it was chosen.
SEED = next(s for s in range(1000) if sum(p < 0.05 for p in game(s)) == 1 and f"{min(game(s)):.2f}" == "0.03")
P = game(SEED)
assert f"{0.95 ** 20:.2f}" == "0.36"


@figure("f3-08-twenty-tests", size=(WIDE, 2.0), aspect="auto", kind="graph",
        alt="Twenty dots for the P of twenty tests, spread between 0 and 1 without order. A dashed line lies at 0.05. One dot is "
            "below it, at 0.03.")
def twenty_tests(c):
    f = ph.Frame(c, (-1.2, 23.5), (0, 1.12))
    c.path([f(0, 1.08), f(0, 0), f(20.8, 0)], width=0.8)
    for v in (0, 0.2, 0.4, 0.6, 0.8, 1.0):
        c.path([f(-0.2, v), f(0, v)], width=0.7)
        c.text(f(-0.2, v), f"{v:g}", pos="left", gap=2)
    for n in (1, 5, 10, 15, 20):
        c.tick(f(n, 0))
        c.text(f(n, 0), str(n), pos="below", gap=3)
    c.path([f(0, 0.05), f(20.8, 0.05)], color=MADE, width=0.8, dash="dashed")
    c.text(f(21.0, 0.05), "0.05", pos="right", color=MADE)
    for n, p in enumerate(P, 1):
        c.point(f(n, p), color=MADE if p < 0.05 else GAP, r=2.4)
    c.text(f(0.3, 1.09), "$P$", pos="right", gap=0)
    c.text(f(10.4, -0.25), "number of the test", pos="center")
