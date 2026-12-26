"""T1, Chapter 9, Section 3. The vapour pressure of water with the way of the smoke on it."""

from _t1_09 import FULL, GREY, SMOKE, WATER, curve, dew_point, dot, drop, figure, p_star, page, plot, poly, words

H = 2.8


@figure("t1-09-dew-point-of-smoke", size=(FULL, H), kind="graph",
        alt="A graph of pressure in kilopascals against temperature from 0 to 80 degrees Celsius. A blue curve, the vapour pressure of water, bends upwards. The smoke comes from the right on a level line at 16.3 kilopascals, meets the curve at 55.7 degrees, and follows it down to 40 degrees, where the vapour has 7.4 kilopascals. The step between the two levels is marked: it became drops.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.2, 1.1, 12.6, 5.9), (0, 80), (0, 30), (0, 20, 40, 60, 80), (0, 5, 10, 15, 20, 25, 30), "temperature, °C", "pressure of the water vapour, kPa", grid=True)
    td = dew_point(0.2)
    p = p_star(td)
    assert round(p, 1) == 16.3 and round(p_star(40), 2) == 7.38
    curve(c, at, p_star, 0, 69.1, WATER, 1.3)
    poly(c, at, ((79, p), (td, p)), SMOKE, 2.4)
    curve(c, at, p_star, 40, td, SMOKE, 2.4)
    c.arrow(at(70, p), at(66, p), color=SMOKE, width=2.4)
    c.arrow(at(47.2, p_star(47.2)), at(46.6, p_star(46.6)), color=SMOKE, width=2.4)
    dot(c, at(td, p), SMOKE)
    dot(c, at(40, p_star(40)), SMOKE)
    c.segment(at(td, 0), at(td, p), color=GREY, width=0.8, dash="dashed")
    words(c, at(td, 0)[0] + 0.12, at(0, 2.2)[1], "dew point, 55.7 °C", pos="right")
    words(c, at(68.5, 0)[0], at(0, p)[1] + 0.35, "the smoke cools", colour=SMOKE)
    words(c, at(56, 0)[0], at(0, 27)[1], "no more vapour than this", pos="left", colour=WATER)
    c.segment(at(24, p), at(td, p), color=GREY, width=0.8, dash="dashed")
    c.segment(at(24, p_star(40)), at(40, p_star(40)), color=GREY, width=0.8, dash="dashed")
    c.arrow(at(27, p), at(27, p_star(40)), color=WATER, width=1.4)
    words(c, at(26, 0)[0], at(0, 12)[1], ["this part", "became drops"], pos="left", colour=WATER)
    for k, (dx, dy) in enumerate(((0.35, 0.1), (0.65, -0.25), (0.95, 0.15), (0.6, 0.45))):
        drop(c, at(27, 0)[0] + dx, at(0, 11.5)[1] + dy)
