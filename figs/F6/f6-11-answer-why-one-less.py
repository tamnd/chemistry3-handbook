"""F6, Chapter 11, fig:irb-answer-why-one. One over the root of the wavelength against the place: the line meets the axis at one."""

from _f6_11 import FULL, GREY, Graph, INK, K, SLIP, SOURCE, dot, figure, page, say

LIGHT = range(20, 31)


@figure("f6-11-answer-why-one-less", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A graph with the place from 0 to 32 on the lower axis and one over the root of the wavelength on the side, from 0 to 0.9. Ten blue points from calcium to zinc lie on a straight line. The line goes on to the lower left as a dashed line and meets the axis at 1, not at 0.")
def why(c):
    page(c, FULL, 2.7)
    g = Graph(c, (1.1, 1.25, 13.0, 6.3), (0, 32), (0, 0.92))
    g.frame((0.2, 0.4, 0.6, 0.8), (5, 10, 15, 20, 25, 30))
    s = (K[30] ** -0.5 - K[20] ** -0.5) / 10
    z = 20 - K[20] ** -0.5 / s
    f = lambda n: s * (n - z)
    g.line([(20, f(20)), (31.5, f(31.5))], color=INK, width=1.6)
    g.line([(z, 0), (20, f(20))], color=INK, width=1.3, dash="dashed")
    for n in LIGHT:
        if n in K:
            dot(c, *g.at(n, K[n] ** -0.5))
    c.circle(g.at(z, 0), 0.12, n=30, color=SLIP, fill="white", width=1.5)
    say(c, g.x(8.6), g.y(0.0) + 0.45, "the line meets the axis at 1", pos="right", color=SLIP)
    say(c, g.x(20) + 0.1, g.y(f(20)) - 0.42, "calcium", pos="right", color=SOURCE)
    say(c, g.x(30) + 0.1, g.y(f(30)) - 0.42, "zinc", pos="right", color=SOURCE)
    say(c, 0.4, 6.6, r"$1/\sqrt{\lambda}$", pos="right", color=GREY)
    say(c, 7.05, 0.4, "place N", color=GREY)
