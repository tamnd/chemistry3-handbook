"""F1, Chapter 13, fig:num-n2o5-steps. A run of 1921, nitrogen pentoxide at 55 C, with steps and with the formula."""

import csv
import math
from pathlib import Path

from _f1_13 import MINUS, PLUS, RATE, decay, euler

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = list(csv.DictReader(Path("data/P2/daniels-johnston-1921/extract/run-26.csv").open()))
START = float(ROWS[-1]["p_mmHg"])                      # the row "inf": all of it has reacted
LEFT = [(float(r["t_min"]), START - float(r["p_mmHg"])) for r in ROWS[:-1]]
T0, Y0 = LEFT[1]                                       # the walk begins at 4 min
assert (T0, round(Y0, 1), START) == (4.0, 236.3, 331.3)
STEPS = euler(decay, Y0, T0, 2.0, 17)
AT_14 = dict(LEFT)[14.0]
assert f"{STEPS[5]:.1f} {Y0 * math.exp(-RATE * 10):.1f} {AT_14:.1f}" == "87.6 96.1 94.9"


@figure("f1-13-n2o5-steps", size=(FULL, 3.1), kind="graph",
        alt="The pressure of nitrogen pentoxide that is left, in millimetres of mercury, against the time from 0 to 40 minutes. Sixteen points, which the authors took from the curve through their readings, fall from 258 at 3 minutes to "
            "11 at 38 minutes and lie on the curve of the formula. A chain of steps of 2 minutes lies a little below them, by 7 of 95 at 14 minutes.")
def n2o5_steps(c):
    f = ph.Frame(c, (0, 40), (0, 270), box=(0, 0, 14, 7.6))
    f.axes("t", r"\mathrm{pentoxide\ left}", "min", "mmHg", xticks=(0, 10, 20, 30, 40), yticks=(0, 50, 100, 150, 200, 250), over=0.2)
    c.curve(f.fn(lambda t: Y0 * math.exp(-RATE * (t - T0)), T0, 40), color="ink", width=1.6)
    c.path([f(T0 + 2 * i, y) for i, y in enumerate(STEPS)], color=PLUS, width=1.3)
    c.points([f(T0 + 2 * i, y) for i, y in enumerate(STEPS)], color=PLUS, r=2.0)
    c.points([f(*p) for p in LEFT], color=MINUS, r=3)
    c.text(f(10.2, 150), "experiment of 1921", pos="right", gap=8, color=MINUS)
    c.text(f(9.0, 100), "steps of 2 min", pos="left", gap=4, color=PLUS)
    c.text(f(15.5, 90), "formula", pos="right", gap=6)
    c.view(-1.0, 16.6, -0.8, 8.4)
