"""P2, Chapter 3, fig:hea-drawn-back-line. The line through the cooling, drawn back to the time of mixing."""

import os

from _p2_03 import HEAT_OUT, SYSTEM
from _p2_03_cup import COFFEE, CUP

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DATA = ph.read_table(os.path.join(CUP, "curve.csv"))
READ = COFFEE["readings"]
A, B = 20 + READ["line_rise_K"], READ["slope_K_per_min"] / 60
TOP = 20 + READ["highest_rise_K"]
assert round(A, 1) == 39.5


@figure("p2-03-drawn-back-line", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The upper part of the same readings, from 34 to 41 degrees. A straight line goes through the readings from "
            "180 to 360 seconds. Drawn back to the time zero it meets the axis at 39.5 degrees. The highest reading is "
            "38.4 degrees, 1.1 kelvin below.")
def drawn_back_line(c):
    ph.plot_frame(c, 0, 360, 34, 41, x="t", y=r"\mathrm{temperature}", xunit="s", yunit=r"^\circ C", xticks=range(0, 361, 60),
                  yticks=range(34, 42))
    c.segment((0, A), (180, A + 180 * B), color=HEAT_OUT, width=1.3, dash="dashed")
    c.segment((180, A + 180 * B), (360, A + 360 * B), color=HEAT_OUT, width=1.3)
    c.segment((0, TOP), (160, TOP), color="muted", width=0.6, dash="dashed")
    for t, y in zip(DATA["t_s"], DATA["simulated_reading_C"], strict=True):
        if y > 34:
            c.point((t, y), color=SYSTEM, r=1.8)
    c.point((0, A), color=HEAT_OUT, r=2.6)
    c.text((6, A + 0.27), "39.5 °C: the line at the time of mixing", pos="right", color=HEAT_OUT)
    c.text((4, TOP - 0.2), "38.4 °C: highest", pos="right", gap=0)
    c.text((268, 38.35), "the line through the last readings", pos="above", color=HEAT_OUT)
