"""T1, Chapter 10, Section 8. The wrong idea: after one filling of water the tank is clean. That is a hose."""

from _t1_10 import FULL, GREY, SALT, WATER, cross, curve, dot, figure, math, page, plot, poly, rect, stirrer, tank, tint, words

H = 3.0


@figure("t1-10-error-mean-time-is-end", size=(FULL, H), kind="graph",
        alt="The salt at the outlet in percent against the water that has run through, in fillings of the tank from 0 to 4. A grey line, crossed out, stays at 100 percent and drops to zero after one filling. The curve of the stirred tank falls from the start on: 37 percent after one filling, 14 after two, 5 after three. Beside it a hose, in which new water pushes the old water, and a stirred tank.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.1, 8.8, 6.3), (0, 4.1), (0, 110), range(5), (0, 37, 100), "Water that has run through, fillings", "Salt at the outlet, percent")
    poly(c, at, [(0, 100), (1, 100), (1, 0), (4, 0)], GREY, width=2.0)
    cross(c, *at(0.72, 58), *at(1.28, 86))
    curve(c, at, lambda t: 100 * math.exp(-t), 0, 4, SALT)
    for t in (1, 2, 3):
        dot(c, at(t, 100 * math.exp(-t)), SALT)
    words(c, at(1.15, 0)[0], at(0, 44)[1], r"37 \%", pos="right", colour=SALT)
    words(c, at(2.1, 0)[0], at(0, 21)[1], r"14 \%", pos="right", colour=SALT)
    words(c, at(3.05, 0)[0], at(0, 12)[1], r"5 \%", pos="right", colour=SALT)
    rect(c, 9.8, 5.3, 11.4, 5.75, colour=None, fill=tint(WATER, 0.72))
    rect(c, 11.4, 5.3, 12.8, 5.75, colour=None, fill=tint(SALT, 0.55))
    rect(c, 9.8, 5.3, 12.8, 5.75, width=1.1)
    words(c, 11.3, 6.2, "a hose: new behind old", colour=GREY)
    tank(c, 10.3, 1.7, 12.3, 3.6, 1.4, fill=tint(SALT, 0.75))
    stirrer(c, 11.3, 2.1, 4.0, 0.5)
    words(c, 11.3, 1.2, "a stirred tank", colour=SALT)
