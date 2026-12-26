"""T1, Chapter 10, problem 8. The first dose of a dye in a stirred basin. The second one is for the reader."""

from _t1_10 import FULL, GREY, SALT, curve, dot, figure, math, page, plot, words

H = 3.0
assert round(5 * math.exp(-1), 2) == 1.84


@figure("t1-10-problem-two-doses", size=(FULL, H), kind="graph",
        alt="The concentration of a dye in milligrams in a litre against the time from 0 to 80 minutes. It starts at 5.0 and falls to 1.84 at 20 minutes. There the curve ends at a dashed line with the words: second dose. The rest of the graph is empty.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.1, 11.4, 6.2), (0, 82), (0, 8.2), range(0, 81, 10), range(0, 9, 2), "Time, min", "Dye, mg/L", grid=True)
    curve(c, at, lambda t: 5 * math.exp(-t / 20), 0, 20, SALT)
    dot(c, at(0, 5), SALT)
    dot(c, at(20, 5 * math.exp(-1)), SALT)
    c.segment(at(20, 0), at(20, 8), color=GREY, width=1.0, dash="dashed")
    words(c, at(21, 0)[0], at(0, 7.4)[1], "second dose", pos="right", colour=GREY)
    words(c, at(50, 0)[0], at(0, 3.4)[1], "yours to draw", colour=GREY)
