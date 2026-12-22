"""F3, Chapter 12, fig:awt-wide-or-many. The interval of hydrogen as one wide bell, which is wrong, and as many narrow ones."""

import math

from _f3_12 import HEAVY, INTERVAL, LIGHT, MEAN, tint, weight
from _f3_12_rivers import MEANS, TANANA

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

A, B = INTERVAL
SPIKES = ((weight(-836), 0.5), (weight(-813), 0.7), (weight(-531), 0.9), (weight(-400), 0.6), (weight(-250), 0.75),
          (weight(MEANS[TANANA]), 1.0), (weight(-60), 0.85), (weight(0), 1.25), (weight(16.2), 0.9), (weight(180), 0.7), (weight(375), 0.35))


@figure("f3-12-wide-or-many", size=(FULL, 1.9), panels=2, kind="graph", aspect="auto",
        alt="Two pictures of the interval from 1.00784 to 1.00811. In the first a single wide bell fills it. In the second eleven narrow "
            "spikes stand at different places in it, one for each material.")
def wide_or_many(panels):
    for k, c in enumerate(panels):
        f = ph.Frame(c, (A - 1.2e-5, B + 1.2e-5), (0, 1.5))
        c.polygon([f(A, 0), f(B, 0), f(B, 1.42), f(A, 1.42)], fill=tint(MEAN, 0.88), color=None)
        c.path([f(A - 1.2e-5, 0), f(B + 1.2e-5, 0)], width=0.8)
        for v in (A, B):
            c.tick(f(v, 0), (0, 1))
            c.text(f(v, 0), f"{v:.5f}", pos="below", gap=3, size="footnotesize")
        if k == 0:
            m, s = (A + B) / 2, (B - A) / 6
            c.path([f(x, 1.25 * math.exp(-((x - m) / s) ** 2 / 2)) for x in (A + (B - A) * j / 80 for j in range(81))], color=HEAVY, width=1.3)
            c.text(f(m, 1.68), "not so: one value, badly known", color=HEAVY)
            continue
        for x, h in SPIKES:
            c.polygon([f(x - 1.1e-6, 0), f(x, h), f(x + 1.1e-6, 0)], fill=LIGHT, color=LIGHT, width=0.5)
        c.text(f((A + B) / 2, 1.68), "but so: many values, each well known", color=LIGHT)
