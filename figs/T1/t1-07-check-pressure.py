"""T1, Chapter 7, check question. The pressure above propane and butane at 0 degrees Celsius."""

from _t1 import page
from _t1_07 import A, B, LIQ, plot

from chb.figlib import FULL, figure

H = 2.7
assert (A[0], B[0]) == (4.74, 1.03)


@figure("t1-07-check-pressure", size=(FULL, H), kind="graph",
        alt="Pressure in bar against the share of propane in the liquid at 0 degrees Celsius, with a grid. A straight line goes from 1.03 bar at the share 0 to 4.74 bar at the share 1.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (2.6, 1.35, 11.0, 5.75), (0, 1), (0, 5), (0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1), (0, 1, 2, 3, 4, 5), "Share of propane in the liquid", "Pressure, bar", grid=True,
              tick=lambda v: f"{v:g}")
    for k in range(11):
        c.segment(at(k / 10, 0), at(k / 10, 5), color="light", width=0.6)
    c.path([at(0, B[0]), at(1, A[0])], color=LIQ, width=2.2)
