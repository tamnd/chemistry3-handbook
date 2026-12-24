"""T1, Chapter 6, Section 4. The same water in three rooms, and the frame that grows with the temperature."""

from _t1 import page
from _t1_06 import WATER, p_star, rect, tint, words

from chb.figlib import FULL, figure

H = 3.3
THERE = 0.60 * p_star(25)
ROOMS = (17, 25, 35)
assert f"{THERE:.2f}" == "1.90" and [round(100 * THERE / p_star(t)) for t in ROOMS] == [98, 60, 34]


@figure("t1-06-two-bars-of-humidity", size=(FULL, H), kind="graph",
        alt="Three upright frames, each filled with the same amount, 1.90 kilopascals of water vapour. The frame for 17 degrees Celsius reaches to 1.94 kilopascals and is 98 percent full. The frame for 25 degrees reaches to 3.17 kilopascals and is 60 percent full. The frame for 35 degrees reaches to 5.63 kilopascals and is 34 percent full.")
def way(c):
    page(c, FULL, H)
    s, y0 = 0.98, 1.5
    for k, t in enumerate(ROOMS):
        x = 1.6 + 3.7 * k
        full = p_star(t)
        rect(c, x, y0, x + 1.5, y0 + s * THERE, colour=None, fill=tint(WATER, 0.5))
        rect(c, x, y0, x + 1.5, y0 + s * full, width=1.2)
        words(c, x + 0.75, y0 + s * THERE / 2, "1.90")
        words(c, x + 0.75, y0 + s * full + 0.27, f"{full:.2f} kPa")
        words(c, x + 0.75, 1.1, f"{t} °C")
        words(c, x + 0.75, 0.55, f"{100 * THERE / full:.0f} \\%", size="large")
    c.segment((1.2, y0), (11.0, y0), width=1.1)
    c.segment((1.2, y0 + s * THERE), (11.0, y0 + s * THERE), color=WATER, width=0.7)
    words(c, 11.1, y0 + s * THERE / 2, ["what", "is there"], pos="right", colour=WATER)
    words(c, 11.1, y0 + s * 4.4, ["what", "could be", "there"], pos="right", colour="mutedtext")
