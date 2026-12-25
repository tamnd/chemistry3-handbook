"""T1, Chapter 7, data lab. The lens of 1900: Table 30 of Zawidzki with the straight line and the curve that follows from it."""

from _t1 import page, words
from _t1_07 import LIQ, VAP, measured, plot

from chb.figlib import FULL, figure

H = 3.4
ROWS = measured("table-30.csv")
PA, PB = ROWS[-1][2], ROWS[0][2]


@figure("t1-07-data-lens-of-1900", size=(FULL, H), kind="graph",
        alt="Pressure in mmHg against the share of dibromopropane at 85.05 degrees Celsius. A straight line and a curve just below it go from 172.6 on the left to 127.2 on the right. The full circles of the liquid lie on the straight line and the open circles of the vapour on or near the curve. The lens between them is thin.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.35, 11.9, 7.5), (0, 1), (120, 180), (0, 0.2, 0.4, 0.6, 0.8, 1), (120, 130, 140, 150, 160, 170, 180), "Share of dibromopropane", "Pressure, mmHg", grid=True, tick=lambda v: f"{v:g}")
    c.path([at(0, PB), at(1, PA)], color=LIQ, width=1.4)
    c.path([at(z / 50, 1 / (z / 50 / PA + (1 - z / 50) / PB)) for z in range(51)], color=VAP, width=1.4)
    for x, y, p in ROWS:
        c.circle(at(x, p), 0.08, color=LIQ, fill=LIQ, width=0.8)
        if y is not None:
            c.circle(at(y, p), 0.08, color=VAP, fill="white", width=1.1)
    words(c, *at(0.62, 160), "liquid (full circles)", colour=LIQ)
    words(c, *at(0.27, 141), "vapour (open circles)", colour=VAP)
