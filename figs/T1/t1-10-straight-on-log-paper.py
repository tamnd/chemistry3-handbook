"""T1, Chapter 10, Section 2. The washed tank on a logarithmic scale: a straight line, a tenth in each 46 minutes."""

from _t1_10 import FULL, GREY, SALT, dot, figure, math, page, plot, poly, words

H = 3.2
TENTH = 20 * math.log(10)
assert round(TENTH) == 46


@figure("t1-10-straight-on-log-paper", size=(FULL, H), kind="graph",
        alt="The salt in percent of the start on a logarithmic scale from 100 to 0.1 against the time from 0 to 150 minutes. The points lie on a straight line: 100 percent at 0, 10 percent at 46 minutes, 1 percent at 92 and 0.1 percent at 138 minutes. Steps are drawn, each one a tenth down and 46 minutes to the right.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.1, 10.9, 6.9), (0, 150), (0.07, 130), (0, 46, 92, 138), (0.1, 1, 10, 100), "Time, min", "Salt, percent of the start", grid=True, log=True)
    poly(c, at, [(0, 100), (145, 100 * math.exp(-145 / 20))], SALT)
    for k in range(4):
        dot(c, at(k * TENTH, 100 / 10 ** k), SALT)
        if k < 3:
            c.path([at(k * TENTH, 100 / 10 ** k), at((k + 1) * TENTH, 100 / 10 ** k), at((k + 1) * TENTH, 10 / 10 ** k)], color=GREY, width=1.0, dash="dashed")
            words(c, at((k + 0.55) * TENTH, 1)[0], at(0, 100 / 10 ** k)[1] + 0.25, "46 min", colour=GREY)
            words(c, at((k + 1) * TENTH, 1)[0] + 0.12, at(0, 40 / 10 ** k)[1], "a tenth", pos="right", colour=GREY)
