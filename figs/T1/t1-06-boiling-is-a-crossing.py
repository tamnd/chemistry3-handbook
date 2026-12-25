"""T1, Chapter 6, Section 3. Where the pressure on the water crosses the line of the vapour pressure, the water boils."""

from _t1 import page
from _t1_06 import GREY, WATER, dot, p_star, plot, water_line, words

from chb.figlib import FULL, figure

H = 3.4
CASES = ((70, 90, "a high mountain", 70), (101.325, 100, "at the sea", 101), (198.7, 120, "a pressure cooker", 199))


@figure("t1-06-boiling-is-a-crossing", size=(FULL, H), kind="graph",
        alt="The line of the vapour pressure of water from 60 to 125 degrees Celsius, and three level lines for the pressure on the water. The line of a high mountain, 70 kilopascals, crosses at 90 degrees. The line at the sea, 101 kilopascals, crosses at 100 degrees. The line of a pressure cooker, 199 kilopascals, crosses at 120 degrees.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 12.5, 7.6), (60, 125), (0, 220), range(60, 121, 10), range(0, 201, 50), "temperature, °C", "pressure, kPa")
    water_line(c, at, 60, 122.5, width=2.0)
    for p, t, name, shown in CASES:
        assert abs(p_star(t) / p - 1) < 0.004
        q = at(t, p)
        c.segment(at(60, p), q, color=GREY, width=1.6)
        c.segment(q, at(t, 0), color=WATER, width=1.0, dash="dashed")
        dot(c, q, WATER, 0.1)
        words(c, at(60, p)[0] + 0.15, q[1] + 0.27, f"{name}: {shown} kPa", pos="right", gap=0)
    words(c, *at(110, 62), ["here the water", "is vapour"], colour="mutedtext")
    words(c, *at(77, 140), "here the water is liquid", pos="right", colour="mutedtext")
    words(c, *at(105.5, 158), ["vapour", "pressure"], pos="left", colour=WATER)
