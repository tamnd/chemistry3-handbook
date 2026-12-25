"""T1, Chapter 7, Section 2. Table 30 of Zawidzki 1900: the pressure above seventeen mixtures, and the line between the pure liquids."""

from _t1 import page, words
from _t1_07 import GREY, LIQ, measured, plot, ring

from chb.figlib import FULL, figure

H = 2.9
ROWS = measured("table-30.csv")
PA, PB = ROWS[-1][2], ROWS[0][2]
assert (PA, PB, len(ROWS)) == (127.2, 172.6, 19)
assert max(abs(p - x * PA - (1 - x) * PB) for x, _, p in ROWS) < 1.15


@figure("t1-07-straight-line-of-pressure", size=(FULL, H), kind="graph",
        alt="Pressure in mmHg against the share of 1,2-dibromopropane in the liquid, at 85.05 degrees Celsius. A straight line falls from 172.6 mmHg for pure 1,2-dibromoethane on the left to 127.2 for pure 1,2-dibromopropane on the right. Seventeen measured points lie on the line or so near to it that they touch it.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.35, 11.9, 6.3), (0, 1), (120, 180), (0, 0.2, 0.4, 0.6, 0.8, 1), (120, 130, 140, 150, 160, 170, 180), "Share of dibromopropane in the liquid", "Pressure, mmHg", grid=True,
              tick=lambda v: f"{v:g}")
    c.path([at(0, PB), at(1, PA)], color=LIQ, width=1.6)
    for x, _, p in ROWS:
        ring(c, at(x, p), "ink", 0.09, "ink" if x in (0, 1) else "white")
    words(c, at(0.06, 0)[0], at(0, 175.2)[1], "pure dibromoethane, 172.6", pos="right")
    words(c, at(0.93, 0)[0], at(0, 124.2)[1], "pure dibromopropane, 127.2", pos="left")
    words(c, at(0.7, 0)[0], at(0, 164.9)[1], ["circles: measured in 1900", "line: from one pure liquid to the other"], colour=GREY)
