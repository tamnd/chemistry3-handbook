"""T1, Chapter 6, the opening. The whole chapter in one picture: warm moist air, a cold wall, and what the air gives away there."""

from _t1 import MASS, arrow, page
from _t1_06 import METAL, WATER, drop, p_star, plot, rect, tint, water_line, words

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

H = 3.3


@figure("t1-06-look-here-first", size=(FULL, H), kind="drawing",
        alt="Left: warm air with nine molecules of water among the molecules of air flows to the right along a cold wall. Drops hang on the wall and fall. Behind the wall the air has four molecules of water. Right: the line of the vapour pressure of water against the temperature. An arrow goes from the state of the warm air to the left until it meets the line.")
def way(c):
    page(c, FULL, H)
    # ten molecules of air come in and ten go out; nine of water come in, five stay on the wall, four go out
    rect(c, 0.3, 2.35, 8.3, 6.3, width=1.0, fill="white")
    rect(c, 3.1, 1.95, 5.5, 2.35, width=1.1, fill=tint(METAL, 0.2))
    a = pt.Vessel(box=(0.4, 2.6, 3.0, 6.2))
    pt.fill(c, a, {"N2": 8, "O2": 2, "H2O": 9}, r=0.14, seed=5, gap=0.08)
    b = pt.Vessel(box=(5.7, 2.6, 8.2, 6.2))
    pt.fill(c, b, {"N2": 8, "O2": 2, "H2O": 4}, r=0.14, seed=8, gap=0.08)
    arrow(c, [(3.4, 4.6), (5.3, 4.6)], width=1.6)
    for k in range(6):
        drop(c, 3.35 + 0.38 * k, 2.52, 0.11)
    for x, y in ((3.9, 1.45), (4.7, 1.2), (4.3, 0.75)):
        drop(c, x, y, 0.12)
    words(c, 1.7, 6.8, "warm air with water")
    words(c, 6.95, 6.8, "less water")
    words(c, 4.3, 3.35, "cold wall")
    words(c, 5.0, 0.95, "what it gives away", pos="right", colour=MASS)
    pt.not_to_scale(c, (1.7, 1.95))
    at = plot(c, (9.35, 2.35, 12.8, 6.1), (0, 32), (0, 4.6), (), (), "temperature", "vapour")
    water_line(c, at, 0, 32, top=4.6)
    p, q = at(28.5, 1.9), at(16.68, 1.9)
    arrow(c, [p, q], colour="ink", width=1.4)
    c.circle(p, 0.09, fill="ink", width=1.0)
    c.circle(q, 0.09, color=WATER, fill="white", width=1.4)
    assert abs(p_star(16.68) - 1.9) < 0.005
    words(c, *at(29.2, 1.45), "the air")
    words(c, *at(14.6, 1.98), ["the wall", "gets wet"], pos="left", colour=WATER)
