"""T1, Chapter 6, Section 5, for the check. A room on the line of water, and three walls."""

from _t1 import page
from _t1_06 import dot, p_star, plot, water_line, words

from chb.figlib import BACK, FULL, figure

H = 3.3
THERE = 0.60 * p_star(22)
assert abs(p_star(14) - THERE) < 0.02


@figure("t1-06-check-dew", size=(FULL, H), kind="graph",
        alt="The line of the vapour pressure of water from 5 to 25 degrees Celsius on squared paper. A dot shows a room with 22 degrees and 1.59 kilopascals. On the temperature axis three marks show the walls A at 10, B at 16 and C at 19 degrees.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.75, 12.5, 7.4), (5, 25), (0.5, 3.0), (5, 10, 15, 20, 25), (0.5, 1, 1.5, 2, 2.5, 3), "", "pressure of the water vapour, kPa")
    for t in range(6, 26):
        c.segment(at(t, 0.5), at(t, 3.0), color="light", width=0.5, layer=BACK)
    for k in range(1, 26):
        c.segment(at(5, 0.5 + k / 10), at(25, 0.5 + k / 10), color="light", width=0.5, layer=BACK)
    water_line(c, at, 5, 25, width=1.8, top=3.0)
    p = at(22, THERE)
    dot(c, p)
    words(c, p[0] + 0.1, p[1] - 0.3, "the room", pos="right", gap=1)
    for name, t in (("A", 10), ("B", 16), ("C", 19)):
        q = at(t, 0.5)
        c.path([(q[0], q[1] + 0.7), (q[0], q[1] + 0.06)], width=1.2, arrow="->")
        words(c, q[0], q[1] + 0.95, name)
    words(c, 7.0, 0.85, "temperature, °C", colour="mutedtext")
    words(c, 7.0, 0.35, "A, B and C are the temperatures of three walls.", colour="mutedtext")
