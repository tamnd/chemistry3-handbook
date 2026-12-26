"""T1, Chapter 6, Section 3. The vapour pressure of water from 0 to 120 °C, by IAPWS-IF97."""

from _t1 import page
from _t1_06 import GREY, WATER, dot, p_star, plot, water_line, words

from chb.figlib import FULL, figure

H = 3.4


@figure("t1-06-vapour-pressure-of-water", size=(FULL, H), kind="graph",
        alt="A graph of the vapour pressure of water in kilopascals against the temperature from 0 to 120 degrees Celsius. The line is flat at the left, with 2.3 at 20 degrees, 7.4 at 40 and 20 at 60, and then steep: 47 at 80, 101 at 100 and 199 at 120 degrees. A dashed line marks the pressure of the air at the sea, 101 kilopascals.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 12.5, 7.6), (0, 120), (0, 200), range(0, 121, 20), range(0, 201, 50), "temperature, °C", "vapour pressure, kPa", True)
    c.segment(at(0, 101.325), at(120, 101.325), color=GREY, width=1.2, dash="dashed")
    words(c, *at(2, 108), "the air at the sea", pos="right", colour="mutedtext")
    water_line(c, at, 0, 120, width=2.0)
    for t, pos, gap in ((20, "above", 3), (40, "above", 3), (60, "above left", 2), (80, "left", 4), (100, "below right", 4), (120, "right", 5)):
        dot(c, at(t, p_star(t)), WATER, 0.08)
        words(c, *at(t, p_star(t)), f"{p_star(t):.{1 if t < 60 else 0}f}", pos=pos, gap=gap)
