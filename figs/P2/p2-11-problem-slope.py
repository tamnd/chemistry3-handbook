"""P2, Chapter 11, fig:ele-problem-slope. The standard voltage of one cell from 0 to 95 degrees Celsius."""

import os

import numpy as np

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TABLE = pl.read_table(os.path.join(ROOT, "data", "P2", "bates-bower-1954", "extract", "table-1.csv"))
T, E = TABLE["t_C"], TABLE["E0_V"]
NEAR = (T >= 15) & (T <= 35)
SLOPE, AT0 = np.polyfit(T[NEAR], E[NEAR], 1)
assert len(T) == 17 and round(1e3 * SLOPE, 3) == -0.647 and T[NEAR].tolist() == [15, 20, 25, 30, 35]
assert round(1e3 * (AT0 + 95 * SLOPE - E[-1])) == 12                       # mV that the last point lies below the line


@figure("p2-11-problem-slope", size=(WIDE, 2.7), kind="graph",
        alt="The standard voltage of the cell with hydrogen and silver chloride at seventeen temperatures. The points fall "
            "from 0.237 volts at 0 degrees to 0.165 volts at 95 degrees Celsius. A straight line through the five points "
            "from 15 to 35 degrees is drawn; the hot points lie more and more below it.")
def problem_slope(c):
    f = pl.Frame(c, (0, 100), (0.16, 0.24), box=(0, 0, 9.6, 4.2))
    f.axes(r"\theta", r"E^\circ", "°C", "V", xticks=range(0, 101, 20), yticks=(0.16, 0.18, 0.20, 0.22, 0.24),
           yticklabels=("0.16", "0.18", "0.20", "0.22", "0.24"))
    f.curve(lambda t: AT0 + SLOPE * t, 0, 98, color="muted", width=0.9)
    c.points(f.pts(T[~NEAR], E[~NEAR]), r=2.0, color="muted")
    c.points(f.pts(T[NEAR], E[NEAR]), r=2.6)
    c.text(f(27, 0.2255), "the five points of the table", pos="right", gap=0)
