"""P2, Chapter 9, fig:buf-problem-lakes. Acid from rain in two lakes that are open to the air."""

import math

from _p2_09 import KW

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

K1, CO2 = 10 ** -6.37, 1.45e-5                         # iupac2026, and ex:pro-rain
LIMESTONE, GRANITE = 2.0e-3, 4.0e-5                    # mol/L of hydrogencarbonate, chosen for the problem


def lake(store, acid):
    """The pH of an open lake with `store` mol/L of hydrogencarbonate after `acid` mol/L of strong acid."""
    lo, hi = 0.0, 14.0
    for _ in range(80):
        mid = (lo + hi) / 2
        h = 10 ** -mid
        lo, hi = (mid, hi) if h - KW / h - K1 * CO2 / h > acid - store else (lo, mid)
    return lo


assert [round(lake(s, 0), 1) for s in (LIMESTONE, GRANITE)] == [8.5, 6.8]
assert abs(lake(GRANITE, 0) - 6.37 - math.log10(GRANITE / CO2)) < 0.01
assert [round(lake(GRANITE, x * 1e-5), 1) for x in (2, 4, 6, 10)] == [6.5, 5.6, 4.7, 4.2]
assert round(lake(LIMESTONE, 1e-4), 1) == 8.5


@figure("p2-09-problem-lakes", size=(FULL, 2.7), kind="graph", aspect="auto",
        alt="The pH of two lakes against the strong acid that rain brings, from 0 to 0.10 mmol in a litre. The lake on "
            "limestone stays at 8.5. The lake on granite starts at 6.8, falls faster and faster to 5.6 at 0.040 mmol/L "
            "and to 4.2 at 0.10.")
def problem_lakes(c):
    pl.plot_frame(c, 0, 0.1, 3, 10, x="\\mathrm{strong\\ acid\\ added}", y="\\mathrm{pH}", xunit="mmol/L",
                  xticks=(0, 0.02, 0.04, 0.06, 0.08, 0.1), xticklabels=("0", "0.02", "0.04", "0.06", "0.08", "0.10"),
                  yticks=range(3, 11))
    grid = [k / 2000 for k in range(201)]
    c.curve([(x, lake(LIMESTONE, x / 1000)) for x in grid], color="ink", width=1.6, dash="dashed")
    c.curve([(x, lake(GRANITE, x / 1000)) for x in grid], color="accent", width=1.8)
    c.text((0.055, 8.5), "lake on limestone", pos="above", gap=4, tick=True)
    c.text((0.048, 5.1), "lake on granite", pos="above right", gap=6, tick=True)
