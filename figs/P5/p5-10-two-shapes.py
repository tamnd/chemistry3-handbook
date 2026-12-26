"""P5, Chapter 10, fig:wid-two-shapes. The shape of motion and the shape of a cut wave, on two kinds of scale."""

import math

from _p5_10 import FLY, FULL, GREY, MEET, W, Graph, figure, gauss, lorentz, page, say, says

H = 2.85


@figure("p5-10-two-shapes", size=(FULL, H), kind="graph",
        alt="Two pictures of the same two lines, which have the same height and the same width. On the left, on an even scale, the line of Gauss is a bell with short feet and the line of Lorentz has long feet. On the right, on a logarithmic scale down to one in a million, Gauss falls like a stone within two widths, and Lorentz still has one percent at five widths.")
def draw(c):
    page(c, FULL, H)
    u = [k / 40 for k in range(-200, 201)]
    a = Graph(c, (0.9, 1.05, 6.5, 6.2), (-3, 3), (0, 1.05))
    b = Graph(c, (7.95, 1.05, W - 0.35, 6.2), (-5, 5), (-6, 0.1))
    near = [v for v in u if abs(v) <= 3]
    a.line([(v, lorentz(v, 0, 1)) for v in near], MEET, 1.7, "dashed")
    a.line([(v, gauss(v, 0, 1)) for v in near], FLY, 1.7)
    b.line([(v, math.log10(lorentz(v, 0, 1))) for v in u], MEET, 1.7, "dashed")
    e = math.sqrt(6 / (4 * math.log10(2)))
    b.line([(v, -4 * math.log10(2) * v * v) for v in [-e] + [w for w in u if abs(w) < e] + [e]], FLY, 1.7)
    a.frame([(0, "0"), (0.5, "0.5"), (1, "1")], [(v, str(v).replace("-", "−")) for v in range(-3, 4)])
    b.frame([(0, "1")] + [(-k, f"$10^{{-{k}}}$") for k in (2, 4, 6)], [(v, str(v).replace("-", "−")) for v in (-4, -2, 0, 2, 4)])
    a.names("distance in full widths")
    b.names("distance in full widths")
    say(c, 3.7, 6.65, "even scale")
    say(c, 10.6, 6.65, "logarithmic scale")
    say(c, a.x(-2.9), a.y(0.72), ["motion", "(Gauss)"], pos="right", color=FLY)
    say(c, a.x(0.95), a.y(0.5), ["a cut wave", "(Lorentz)"], pos="right", color=MEET)
    say(c, b.x(2.1), b.y(-0.75), "Lorentz", pos="right", color=MEET)
    say(c, b.x(2.1), b.y(-4.2), "Gauss", pos="right", color=FLY)
    says(c, 6.5, 5.95, "calculated")
