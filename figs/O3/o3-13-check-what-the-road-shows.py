"""O3, Chapter 13: check what the road shows."""

from _o3_13 import BALLS, STEPS, Land, model, number, page, road, rolled, words
from chb.figlib import FULL, figure


@figure("o3-13-check-what-the-road-shows", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A map with the ways of two balls. Both start in the lower right valley. P, a full line, crosses the pass and goes up "
            "the left valley in wide waves. Q, a dashed line, turns round before the pass and goes back to the right.")
def check_what_the_road_shows(c):
    page(c, FULL, 2.6)
    m = Land(c, road, (0.8, 3.3), (0.8, 3.3), (3.9, 0.85, 5.3, 5.3), STEPS)
    p, end = rolled(60, 0)
    q, back = rolled(30, 8)
    assert (end, back) == ("through", "back")
    m.way(p, "1")
    m.way(q, "2")
    m.cross(1.389, 1.389)
    u = m(*p[-1])
    number(c, 5.65, 5.75, "P", BALLS["1"][0], 0.24)
    number(c, 9.6, m(3.3, 1.2)[1], "Q", BALLS["2"][0], 0.24)
    words(c, 6.55, 0.45, "distance A to B")
    words(c, 3.7, 6.3, "distance B to C", pos="left")
    model(c, 13.2, 6.2)
    assert u
