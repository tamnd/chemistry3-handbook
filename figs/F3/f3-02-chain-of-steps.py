"""F3, Chapter 2, fig:usi-chain-of-steps. How far a chain of thumbs is off, by chance and by a wrong unit."""

from math import sqrt
from random import Random

from _f3_02 import POINT, tint
from _f3_02_lab import S_THUMB

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

N, WRONG = 60, 0.4                                       # thumbs, and mm by which the unit is too wide
_r = Random(1960)
CHAINS = []
for _ in range(20):
    _x = [0.0]
    for _k in range(N):
        _x.append(_x[-1] + _r.gauss(0, S_THUMB))
    CHAINS.append(_x)
ENDS = [x[59] for x in CHAINS]
assert f"{sqrt(59) * S_THUMB:.1f} {59 * WRONG:.1f}" == "5.4 23.6"
assert max(abs(v) for v in ENDS) < 15 and 3 < sqrt(sum(v * v for v in ENDS) / 20) < 8


@figure("f3-02-chain-of-steps", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A graph of the error of the end in millimetres against the number of thumbs, from 0 to 60. Twenty grey zigzag lines stay between about minus 15 "
            "and plus 15. A dashed pair of curves marks their typical size, 5 millimetres at 60 thumbs. A straight red-brown line climbs to 24.")
def chain_of_steps(c):
    f = ph.Frame(c, (0, N), (-17, 27))
    f.axes("", "", xticks=range(0, N + 1, 10), yticks=(-10, 0, 10, 20), over=(0, 0))
    n = list(range(N + 1))
    for x in CHAINS:
        c.path(f.pts(n, x), color="muted", width=0.5)
    for s in (1, -1):
        c.path(f.pts(n, [s * S_THUMB * sqrt(k) for k in n]), width=1.1, dash="dashed")
    c.path(f.pts(n, [WRONG * k for k in n]), color=POINT, width=1.8)
    c.text(f(33, 21), "the unit is 0.4 mm too wide", pos="left", gap=0, color=POINT)
    c.text(f(2, -13.5), r"dashed: $\pm\,0.7\ \mathrm{mm}\times\sqrt{n}$", pos="right", gap=0)
    c.text(f(0, 29.5), "Error of the end (mm)", pos="right", gap=0)
    c.text(f(30, -24), "Number of thumbs, $n$", pos="center")
