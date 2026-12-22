"""P2, Chapter 10, fig:sto-ksp-not-s. Twelve salts by solubility product and by solubility."""

import math

from _p2_10 import LOGK, MARK, TWO, solubility

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import physics as pl

PLACE = {"CaF2": "above", "PbF2": "above", "BaSO4": "above left"}
S = {n: math.log10(solubility(n)) for n in LOGK}
assert LOGK["CaF2"] < LOGK["AgCl"] and S["CaF2"] > S["AgCl"]                       # the two change their order
assert all(abs(S[n] - (LOGK[n] / 2 if n not in TWO else (LOGK[n] - math.log10(4)) / 3)) < 1e-9 for n in LOGK)


@figure("p2-10-ksp-is-not-solubility", size=(FULL, 3.3), kind="graph",
        alt="Points on log axes, solubility product from 10 to the minus 17 to 10 to the minus 4, solubility from 10 to the "
            "minus 9 to 10 to the minus 1. Seven salts of type one to one lie on a steep line, five of type one to two on a "
            "flatter line above it. A dashed line from calcium fluoride falls to silver chloride, which is further right.")
def ksp_not_s(c):
    f = pl.Frame(c, (-17, -4), (-9, -1), box=(0, 0, 19.5, 9.5))
    f.axes("K_\\mathrm{sp}", "s", yunit="\\text{mol/L}", xticks=list(range(-16, -3, 2)), yticks=list(range(-9, 0, 2)),
           xticklabels=[f"10^{{{k}}}" for k in range(-16, -3, 2)], yticklabels=[f"10^{{{k}}}" for k in range(-9, 0, 2)])
    c.segment(f(-17, -8.5), f(-4, -2), color="ink", width=1.0)
    c.segment(f(-13, (-13 - math.log10(4)) / 3), f(-4, (-4 - math.log10(4)) / 3), color=MARK, width=1.0)
    c.segment(f(LOGK["CaF2"], S["CaF2"]), f(LOGK["AgCl"], S["AgCl"]), color="ink", width=1.0, dash="dashed")
    for n in LOGK:
        two = n in TWO
        c.circle(f(LOGK[n], S[n]), 0.15, color="ink", width=0.7, fill=MARK if two else "white")
        c.label(f(LOGK[n], S[n]), ch.tex(n), pos=PLACE.get(n, "above left" if two else "below right"), color=MARK if two else "ink")
    c.text(f(-16.6, -4.0), "one to two", pos="right", gap=0, color=MARK)
    c.arrow(f(-13.9, -4.0), f(-12.7, -4.35), color=MARK, width=0.8)
    c.text(f(-16.6, -6.2), "one to one", pos="right", gap=0)
    c.arrow(f(-15.2, -6.5), f(-14.6, -7.15), width=0.8)
