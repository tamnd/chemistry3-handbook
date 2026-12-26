"""T1, Chapter 6, Section 5. A glass that gets wet, in three views."""

from _t1 import page
from _t1_06 import GREY, METAL, WATER, crowd, dot, glass, p_star, panel, plot, rect, tint, water_line, words

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 2.9
THERE = 0.60 * p_star(25)
assert p_star(2) < THERE


@figure("t1-06-three-views-dew", size=(FULL, H), kind="three-views",
        alt="Three panels. What you see: a glass with ice water and drops on its outside. What the particles do: beside a cold wall lies a thin layer of liquid water. Four molecules of the vapour come to it, and two leave it. What the symbols say: on the line of the vapour pressure the state of the air is marked at 25 degrees, the dew point at 16.7 degrees, and the wall at 2 degrees to the left of it.")
def way(c):
    page(c, FULL, H)
    for x0, x1, t in ((0.15, 3.75, "What you see"), (4.0, 8.35, "What the particles do"), (8.6, 13.3, "What the symbols say")):
        panel(c, x0, 0.15, x1, 6.5)
        words(c, (x0 + x1) / 2, 6.95, t)
    glass(c, 0.95, 1.2, 2.0, 3.6, 0.78, ice=4, wet=True)
    rect(c, 4.15, 1.05, 4.75, 6.0, width=1.0, fill=tint(METAL, 0.2))
    c.path([(4.75, 1.05), (5.65, 1.05), (5.65, 6.0), (4.75, 6.0)], closed=True, color=None, fill=tint(WATER, 0.8), layer=0)
    crowd(c, 4.82, 1.15, 5.66, 5.95, 3, 13, r=0.12, seed=4)
    for (x, y), way_in in (((6.9, 5.45), True), ((7.3, 4.3), True), ((6.9, 2.9), True), ((7.4, 1.6), True), ((6.75, 3.65), False), ((6.8, 2.2), False)):
        pt.molecule(c, (x, y), "H2O", r=0.16, turn=40 * x + 70 * y)
        if way_in:
            c.path([(x - 0.3, y), (x - 0.95, y)], color=WATER, width=1.5, arrow="->")
        else:
            c.path([(x - 0.95, y), (x - 0.3, y)], color=GREY, width=1.2, arrow="->")
    words(c, 7.35, 5.0, "4 come", colour=WATER)
    words(c, 7.65, 3.3, "2 go", colour="mutedtext")
    pt.not_to_scale(c, (6.2, 0.6))
    at = plot(c, (9.25, 1.6, 12.85, 5.6), (0, 30), (0, 4.0), (), (), "temperature", "")
    words(c, 9.1, 6.05, "vapour, kPa", pos="right", colour="mutedtext")
    water_line(c, at, 0, 30, top=4.0)
    p, q, w = at(25, THERE), at(16.7, THERE), at(2, THERE)
    c.segment(w, p, color=GREY, width=1.0, dash="dashed")
    dot(c, p)
    dot(c, q, WATER, 0.1, "white")
    c.segment((w[0], 1.6), (w[0], w[1] + 0.5), color=METAL, width=3.0)
    words(c, w[0] - 0.1, w[1] + 0.8, "wall, 2 °C", pos="right", gap=0)
    words(c, p[0] - 0.05, p[1] - 0.32, "air")
    words(c, q[0] + 0.05, q[1] - 0.95, ["dew", "point"], colour=WATER)
