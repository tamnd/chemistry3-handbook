"""F3, Chapter 11, fig:man-best-votes. The uncertainty of the common value of two balances, for every share of the votes."""

import math

from _f3_11 import BOTH, IN, OUT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

U1, U2 = 0.1, 0.2


def u(q):
    return math.sqrt((q * U1) ** 2 + ((1 - q) * U2) ** 2)


BEST = U2 ** 2 / (U1 ** 2 + U2 ** 2)
assert abs(BEST - 0.8) < 1e-12 and f"{u(BEST):.2f}" == "0.09" and min(u(k / 1000) for k in range(1001)) == u(0.8) and (u(0), u(1)) == (U2, U1)


@figure("f3-11-best-votes", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="The uncertainty of the common value against the share of the votes that the better balance gets. The curve starts at 0.2 gram for no share, falls to a flat "
            "floor of 0.09 at four fifths, and rises to 0.1 for all votes.")
def best_votes(c):
    f = ph.Frame(c, (-0.28, 1.42), (-0.055, 0.238))
    c.path([f(0, 0), f(1.03, 0)], width=0.8)
    c.path([f(0, 0), f(0, 0.215)], width=0.8)
    for v in (0, 0.2, 0.4, 0.6, 0.8, 1):
        c.tick(f(v, 0))
        c.text(f(v, 0), f"{v:g}", pos="below", gap=3)
    for v in (0, 0.1, 0.2):
        c.path([f(0, v), f(-0.013, v)], width=0.7)
        c.text(f(0, v), f"{v:g}", pos="left", gap=5)
    c.path([f(BEST, 0), f(BEST, u(BEST))], color=BOTH, width=0.8, dash="dashed")
    c.path([f(k / 100, u(k / 100)) for k in range(101)], color="ink", width=1.5)
    c.point(f(0, U2), color=OUT, r=2.8)
    c.point(f(1, U1), color=IN, r=2.8)
    c.point(f(BEST, u(BEST)), color=BOTH, r=2.8)
    c.text(f(0.05, 0.207), "only the second balance", pos="right", gap=0, color=OUT)
    c.text(f(1.03, 0.112), "only the first", pos="right", gap=0, color=IN)
    c.text(f(0.78, 0.066), "the best votes, 4 to 1", pos="left", gap=0, color=BOTH)
    c.text(f(0.5, -0.05), "share of the votes for the first balance", pos="center")
    c.text(f(-0.02, 0.232), "uncertainty of the common value, g", pos="right", gap=0)
