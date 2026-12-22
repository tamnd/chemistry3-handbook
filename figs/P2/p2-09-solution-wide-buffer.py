"""P2, Chapter 9, fig:buf-solution-wide-buffer. Three acids together hold a pH nearly evenly from 3 to 9."""

import math

from _p2_09 import CITRIC, KW, ph_of

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

PHOSPHORIC = tuple(10 ** -k for k in (2.15, 7.21, 12.34))      # iupac2026
NH4 = (10 ** -9.25,)
ACIDS = ((0.010, CITRIC), (0.010, PHOSPHORIC), (0.010, NH4))


def base_for(ph, acids):
    """The strong base (mol/L) that brings the acids to this pH."""
    h = 10 ** -ph
    total = KW / h - h
    for conc, ks in acids:
        t = [1.0]
        for k in ks:
            t.append(t[-1] * k / h)
        total += conc * sum(i * a for i, a in enumerate(t)) / sum(t)
    return total


def slope(ph, acids, d=1e-4):
    """The capacity in mmol/L for one step of pH."""
    return 1000 * (base_for(ph + d, acids) - base_for(ph - d, acids)) / (2 * d)


GRID = [3 + k / 50 for k in range(301)]
LOW = min((slope(p, ACIDS), p) for p in GRID)
assert round(LOW[0], 1) == 3.7 and round(LOW[1], 1) == 8.2, LOW
assert round(1000 * base_for(3, ACIDS), 1) == 13.3 and round(1000 * base_for(9, ACIDS), 1) == 53.4
assert round(max(slope(p, ACIDS) for p in GRID), 1) == 11.5
assert abs(ph_of(base_for(6, ACIDS), list(ACIDS)) - 6) < 1e-6 and math.isclose(slope(8.24, ACIDS[:1]), 0.05, abs_tol=0.05)


@figure("p2-09-solution-wide-buffer", size=(FULL, 2.8), kind="graph", aspect="auto",
        alt="The capacity against the pH from 3 to 9 for 0.010 mol/L of citric acid, with phosphoric acid added, and with the "
            "ammonium ion added. Citric acid gives 7 to 9 mmol/L up to pH 5.5 and nothing above 7. Phosphoric acid fills the "
            "part around 7.2 and ammonium the part around 9.2. The sum of all three is never below 3.7 mmol/L, at pH 8.2.")
def solution_wide_buffer(c):
    pl.plot_frame(c, 3, 9, 0, 12, x="\\mathrm{pH}", y="\\beta", yunit="mmol/L", xticks=range(3, 10), yticks=(0, 3, 6, 9, 12))
    for n, (col, w, dash) in enumerate((("muted", 1.2, "dotted"), ("ink", 1.3, "dashed"), ("accent", 2.0, None)), 1):
        c.curve([(p, slope(p, ACIDS[:n])) for p in GRID], color=col, width=w, **({"dash": dash} if dash else {}))
    c.text((6.45, 2.4), "citric acid", pos="below left", gap=3, tick=True)
    c.text((7.86, 3.4), "with phosphate", pos="below left", gap=6, tick=True)
    c.text((7.6, 6.6), "with ammonium", pos="above right", gap=4, tick=True)
    c.point((LOW[1], LOW[0]), color="ink", r=2.6)
