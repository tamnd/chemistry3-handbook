"""F1, Chapter 11, fig:cha-prob-titres. One hundred titres of a class: 99 are simulated, and one stands apart."""

import random

from _f1_11 import HEAVY, LIGHT
from _f1_11b import spread

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

SEED, FIRST, LAST = 4, 480, 498                      # places of 0.05 mL: 24.00 mL is place 480 and 24.90 mL is place 498
_RNG = random.Random(SEED)
CLASS = [0] * (LAST - FIRST + 1)
for _ in range(99):
    CLASS[round(_RNG.gauss(24.30, 0.10) / 0.05) - FIRST] += 1
_MEAN, _S = spread(CLASS)
assert sum(CLASS) == 99 and f"{24 + 0.05 * _MEAN:.2f} {0.05 * _S:.2f}" == "24.30 0.10" and CLASS[6] == 24 and sum(CLASS[11:]) == 0
CLASS[-1] += 1
assert f"{0.05 * spread(CLASS)[1]:.2f}" == "0.11"


@figure("f1-11-prob-titres", size=(0.8 * FULL, 1.9), aspect="auto", kind="graph",
        alt="Bars for the titres of 100 students, in steps of 0.05 mL. " + ", ".join(
            f"{x} at {24 + 0.05 * k:.2f}" for k, x in enumerate(CLASS) if x) + " mL. The last bar is red and stands far to the right.")
def prob_titres(c):
    pl.plot_frame(c, 23.95, 24.97, 0, 27, x=r"\text{titre}", xunit=r"\mathrm{mL}", y=r"\text{students}",
                  xticks=[24.0, 24.2, 24.4, 24.6, 24.8], yticks=(0, 5, 10, 15, 20, 25), grid=False)
    for k, x in enumerate(CLASS):
        if x:
            m = 24 + 0.05 * k
            c.polygon([(m - 0.019, 0), (m + 0.019, 0), (m + 0.019, x), (m - 0.019, x)], fill=HEAVY if k == 18 else tint(LIGHT, 0.15), color="none", width=0)
