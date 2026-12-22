"""P2, Chapter 13, fig:sea-shared-water. Simulated: a machine that drifts measures a sea that does not change."""

import random

from _p2_13 import MARK, line

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

DRIFT, NOISE, TRUE = 1.1, 3.0, 2000.0                  # µmol/kg in a year, µmol/kg, µmol/kg
rnd = random.Random(1991)
T = [0.1 * k for k in range(351)]
SEA = [TRUE + DRIFT * t + rnd.gauss(0, NOISE) for t in T]            # what the machine says of the sea
WATER = [TRUE + DRIFT * t + rnd.gauss(0, 1.0) for t in T]            # what it says of the shared water, whose true value is known
RIGHT = [s - (w - TRUE) for s, w in zip(SEA, WATER)]
FALSE, TRUTH = line(T, SEA), line(T, RIGHT)
assert abs(FALSE[0] - DRIFT) < 0.05 and abs(TRUTH[0]) < 0.05


@figure("p2-13-shared-water", size=(FULL, 2.5), kind="graph", aspect="auto",
        alt="Two simulated graphs of total carbon over 35 years. Left, without a shared water, the dots rise from 2000 to 2038, though the "
            "sea did not change. Right, with the shared water measured beside it, the dots stay at 2000.")
def shared_water(c):
    for x0, values, fit, words in ((1.3, SEA, FALSE, "without the shared water"), (8.6, RIGHT, TRUTH, "with the shared water")):
        f = pl.Frame(c, (0, 36), (1985, 2050), box=(x0, 0.7, x0 + 5.0, 4.6))
        f.axes("\\text{years}", "\\text{total carbon, µmol/kg}", xticks=(0, 10, 20, 30), yticks=(1990, 2010, 2030, 2050))
        c.points([f(t, v) for t, v in zip(T, values)], color="muted", r=1.0)
        c.segment(f(0, fit[1]), f(35, fit[1] + 35 * fit[0]), color=MARK, width=1.6)
        c.text(f(18, 2048), words, pos="center", halo=True)
