"""F2, Chapter 2, fig:lbl-air-over-a-liquid. One hundred molecules of the air over ethanol at 5 °C and at 30 °C. The counts are computed."""

import math
import random

from _f2_label import LIQUID, tint

from chb.figlib import FULL, figure


def share(t, a=(-7.0, 1.0), b=(29.2, 10.0)):
    """Percent of ethanol in the air over the liquid; ln p is a line in 1/T through the two points of the handbook."""
    x, x0, x1 = (1 / (s + 273.15) for s in (t, a[0], b[0]))
    return a[1] * math.exp((x - x0) / (x1 - x0) * math.log(b[1] / a[1])) / 1.01325


COLD, WARM = round(share(5)), round(share(30))
assert (COLD, WARM) == (2, 10)


def panel(c, n, seed):
    c.view(-0.1, 6.5, -0.1, 5.5)
    rnd = random.Random(seed)
    cells = [(i, j) for i in range(12) for j in range(9)]
    rnd.shuffle(cells)
    cells = cells[:100]
    c.path([(0, 0), (6.4, 0), (6.4, 0.75), (0, 0.75)], closed=True, fill=tint(LIQUID, 0.45), color=None)
    c.path([(0, 5.4), (0, 0), (6.4, 0), (6.4, 5.4)], width=1.2)
    for k, (i, j) in enumerate(cells):
        p = (0.33 + 0.522 * i + rnd.uniform(-0.09, 0.09), 1.05 + 0.5 * j + rnd.uniform(-0.09, 0.09))
        c.circle(p, 0.15 if k < n else 0.11, fill="#1D4ED8" if k < n else "#B9C0C8", color=None)


@figure("f2-02-air-over-a-liquid", size=(FULL, 2.35), panels=2, kind="particles",
        alt=f"Two vessels with the same liquid and one hundred molecules of the air over it. At 5 °C {COLD} of the hundred are ethanol, at 30 °C {WARM}.")
def air(a, b):
    panel(a, COLD, 4)
    panel(b, WARM, 9)
    a.caption, b.caption = f"5 °C: {COLD} of 100", f"30 °C: {WARM} of 100"
