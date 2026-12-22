"""P2, Chapter 3, fig:hea-cup-curve. Simulated readings of the peroxide cup, each 10 s, from sims/P2/coffee-cup."""

import os

from _p2_03 import SYSTEM
from _p2_03_cup import COFFEE, CUP

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

DATA = ph.read_table(os.path.join(CUP, "curve.csv"))
IDEAL = 20 + COFFEE["rise_with_no_loss_K"]
assert max(DATA["simulated_reading_C"]) == 38.4


@figure("p2-03-cup-curve", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="Temperature against time for the peroxide cup, 37 simulated readings. They climb from 20 to 38.4 degrees in "
            "about two and a half minutes and then fall slowly to 37.2 degrees at six minutes. A dashed line at 39.3 "
            "degrees shows a cup that loses nothing; the readings stay below it.")
def cup_curve(c):
    ph.plot_frame(c, 0, 360, 15, 45, x="t", y=r"\mathrm{temperature}", xunit="s", yunit=r"^\circ C", xticks=range(0, 361, 60),
                  yticks=range(15, 46, 5))
    c.segment((0, IDEAL), (360, IDEAL), color="muted", width=0.9, dash="dashed")
    c.text((180, 41.2), "if no heat leaked out")
    for t, y in zip(DATA["t_s"], DATA["simulated_reading_C"], strict=True):
        c.point((t, y), color=SYSTEM, r=1.6)
    c.text((60, 27), "the reaction runs", pos="right")
    c.text((290, 32.5), "the cup cools", pos="center")
