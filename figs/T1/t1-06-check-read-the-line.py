"""T1, Chapter 6, Section 3, for the check. A part of the vapour pressure line on squared paper."""

from _t1 import page
from _t1_06 import p_star, plot, water_line

from chb.figlib import BACK, FULL, figure

H = 3.6
assert (f"{p_star(28):.1f}", round(p_star(24), 1)) == ("3.8", 3.0)


@figure("t1-06-check-read-the-line", size=(FULL, H), kind="graph",
        alt="The line of the vapour pressure of water from 15 to 35 degrees Celsius on squared paper, with a thin line for each degree and for each 0.2 kilopascals.")
def way(c):
    page(c, FULL, H)
    box = (1.6, 1.4, 12.5, 8.1)
    at = plot(c, box, (15, 35), (1, 6), range(15, 36, 5), range(1, 7), "temperature, °C", "vapour pressure, kPa")
    for t in range(16, 36):
        c.segment(at(t, 1), at(t, 6), color="light" if t % 5 else "#9CA3AF", width=0.5, layer=BACK)
    for k in range(1, 26):
        c.segment(at(15, 1 + k / 5), at(35, 1 + k / 5), color="light" if k % 5 else "#9CA3AF", width=0.5, layer=BACK)
    water_line(c, at, 15, 35, width=1.8)
