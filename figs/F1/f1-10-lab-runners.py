"""F1, Chapter 10, fig:wav-lab-runners. The length of the mean arrow for all eight runners of the lab."""

import numpy as np

from _f1_10 import FIRST, SECOND, SUM
from _f1_10c import LAB_STEP, turned

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

K = range(-4, 4)
MEANS = [abs(turned(k).mean()) for k in K]
assert [round(m, 2) for m in MEANS] == [0.04, 2.01, 2.94, 0.06, 0.04, 0.03, 0.03, 0.04]
assert np.isclose(sum(m * m for m in MEANS), np.mean(np.abs(turned(0)) ** 2))


@figure("f1-10-lab-runners", size=(WIDE, 2.4), kind="graph",
        alt="Eight bars at the frequencies from minus 565 to plus 424 Hz. The bar at minus 424 Hz is 2.01 high and the bar at minus 282 Hz is 2.94 high. "
            "The other six are nearly zero.")
def lab_runners(c):
    f = ph.Frame(c, (-640, 500), (0, 3.2), box=(0, 0, 9.0, 4.2))
    marks = tuple(round(k / (8 * LAB_STEP)) for k in K)
    f.axes(r"\nu", "", "Hz", "", xticks=marks, yticks=(0, 1, 2, 3), xticklabels=tuple(str(m).replace("-", "−") for m in marks), over=(0.3, 0.3))
    for k, x, m in zip(K, marks, MEANS, strict=True):
        colour = {-3: SECOND, -2: FIRST}.get(k, SUM)
        c.segment(f(x, 0), f(x, m), color=colour, width=7)
        c.text(f(x, m), f"{m:.2f}", pos="above", gap=3, color=colour)
    c.view(-0.7, 11.0, -0.7, 5.0)
