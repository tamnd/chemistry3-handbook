"""P2, Chapter 10, fig:sto-common-ion-slide. Silver chloride after a pinch of salt, on the map."""

import math

from _p2_10 import LOGK, MARK

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import physics as pl

K = 10 ** LOGK["AgCl"] * 1e12                        # in (micromole per litre) squared
R, X = math.sqrt(K), 30.0
S = (-X + math.sqrt(X * X + 4 * K)) / 2
assert round(R, 1) == 13.3 and round(S, 1) == 5.1 and abs(S * (X + S) - K) < 1e-9


@figure("p2-10-common-ion-slide", size=(FULL, 2.5), kind="graph",
        alt="A map with chloride on the flat axis from 0 to 60 and silver on the upright axis from 0 to 20, in millionths of "
            "a mole in a litre. The glass starts on the curve at 13 and 13. An arrow goes right by 30, away from the curve. "
            "A second arrow goes down and left at 45 degrees to the curve, at 35 and 5.")
def slide(c):
    f = pl.Frame(c, (0, 60), (0, 20), box=(0, 0, 18, 6))
    f.axes(ch.tex("Cl-"), ch.tex("Ag+"), xunit="\\text{µmol/L}", yunit="\\text{µmol/L}", xticks=[0, 10, 20, 30, 40, 50, 60],
           yticks=[0, 5, 10, 15, 20])
    c.path([f(K / 20 * (60 * 20 / K) ** (t / 60), 20 / (60 * 20 / K) ** (t / 60)) for t in range(61)], color="ink", width=1.8)
    c.arrow(f(R, R), f(R + X, R), color=MARK, width=1.6)
    c.arrow(f(R + X, R), f(X + S, S), color=MARK, width=1.6)
    for p, fill in (((R, R), MARK), ((R + X, R), "white"), ((X + S, S), MARK)):
        c.circle(f(*p), 0.17, color=MARK, width=0.9, fill=fill)
    c.text(f(R + 0.4 * X, 14.6), "salt goes in")
    c.text(f(41.5, 8.2), "silver chloride falls", pos="right", gap=0)
    c.text(f(11.5, 11.2), "start", pos="left", gap=0)
    c.text(f(33.6, 3.2), "end", pos="left", gap=0)
