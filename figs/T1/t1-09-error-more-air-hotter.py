"""T1, Chapter 9, Section 7. The wrong idea as a crossed line, and the account for methane."""

from _t1_09 import ENERGY, FULL, GREY, cross, curve, dot, figure, flame_at, page, plot, poly, words

H = 2.7


@figure("t1-09-error-more-air-hotter", size=(FULL, H), kind="graph",
        alt="A graph of the temperature of the flame against the excess air from 0 to 100 percent. A grey line that climbs without an end is crossed out: more air, hotter flame. The red curve of the account falls from 2053 degrees Celsius with exactly enough air to 1207 with twice the air.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.1, 12.4, 5.7), (0, 100), (1000, 3000), (0, 20, 40, 60, 80, 100), (1000, 1500, 2000, 2500, 3000), "excess air, percent", "temperature of the flame, °C", grid=True)
    curve(c, at, lambda x: flame_at(x / 100), 0, 100, ENERGY, 2.0, n=40)
    poly(c, at, ((0, flame_at(0)), (100, 2900)), GREY, 1.6, "dashed")
    p = at(55, 2520)
    cross(c, p[0] - 0.4, p[1] - 0.4, p[0] + 0.4, p[1] + 0.4)
    words(c, p[0] - 0.6, p[1] + 0.25, "more air, hotter flame", pos="left", colour=GREY)
    words(c, at(52, 0)[0], at(0, 1640)[1], "the same heat in more gas", pos="right", colour=ENERGY)
    dot(c, at(0, flame_at(0)), ENERGY)
    dot(c, at(100, flame_at(1)), ENERGY)
    words(c, at(98, 0)[0], at(0, 1090)[1], "1207", pos="left", colour=ENERGY)
    words(c, at(1, 0)[0], at(0, 1780)[1], "2053", pos="right", colour=ENERGY)
