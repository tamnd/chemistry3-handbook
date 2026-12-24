"""T1, Chapter 8, the wrong ideas. Ice water in a warm room: the crossed line and what happens."""

from _t1 import ENERGY, WATER, arrow, page, tint, words
from _t1_08 import GREY, cross, plot, thermometer

from chb.figlib import FULL, figure

H = 2.6


@figure("t1-08-error-heat-is-temperature", size=(FULL, H), kind="graph",
        alt="Left a glass with water, ice and a thermometer, and wavy arrows of heat that go in. Right a graph of the temperature against the time. A line that climbs from the start is crossed out. The other line stays at 0 degrees Celsius as long as ice is there, and climbs only after that.")
def way(c):
    page(c, FULL, H)
    x0, x1 = 1.6, 3.7
    c.path([(x0 + 0.05, 1.0), (x1 - 0.05, 1.0), (x1 + 0.08, 4.0), (x0 - 0.08, 4.0)], closed=True, color=None, fill=tint(WATER, 0.8))
    c.path([(x0 - 0.12, 4.8), (x0 + 0.05, 1.0), (x1 - 0.05, 1.0), (x1 + 0.12, 4.8)], width=1.4)
    c.segment((x0 - 0.08, 4.0), (x1 + 0.08, 4.0), color=WATER, width=1.0)
    for x, y, a in ((1.75, 3.45, 0.1), (3.05, 3.5, -0.08), (2.0, 2.75, -0.12)):
        c.path([(x, y), (x + 0.55, y + a), (x + 0.55 - a, y + a + 0.55), (x - a, y + 0.55)], closed=True, width=0.9, color=WATER, fill="white")
    thermometer(c, 2.85, 1.45, 3.9, 0.35)
    words(c, 2.65, 5.75, "ice water")
    arrow(c, [(0.3, 2.4), (x0, 2.4)], "energy")
    arrow(c, [(5.0, 2.4), (x1, 2.4)], "energy")
    words(c, 0.75, 1.85, "heat", colour=ENERGY)
    words(c, 4.55, 1.85, "heat", colour=ENERGY)
    at = plot(c, (6.7, 1.25, 12.8, 5.2), (0, 10), (-3, 22), (), (0, 10, 20), "Time", "Temperature, °C", drop=0.5)
    c.segment(at(0, 0), at(9, 19), color=GREY, width=1.6)
    m = at(5.4, 11.4)
    cross(c, m[0] - 0.3, m[1] - 0.3, m[0] + 0.3, m[1] + 0.3)
    words(c, at(0.25, 0)[0], at(0, 14.5)[1], ["wrong: heat goes in,", "so it gets warmer"], colour=GREY, pos="right")
    c.path([at(0, 0), at(7, 0), *[at(7 + 3 * k / 20, 13 * (1 - 2.718 ** (-k / 14))) for k in range(1, 21)]], color=ENERGY, width=2.2)
    words(c, at(2.5, 0)[0], at(0, -1.7)[1], "ice is there", colour=ENERGY, pos="right")
