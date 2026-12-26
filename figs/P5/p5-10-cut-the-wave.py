"""P5, Chapter 10, fig:wid-cut. A wave that dies, and the tones in it. The still picture of the moving figure."""

import math

from _p5_10 import FLY, FULL, GREY, INK, MEET, W, Graph, figure, page, say, says

H, LIFE_, TONE = 2.75, 0.5, 10


@figure("p5-10-cut-the-wave", size=(FULL, H), kind="graph",
        alt="Left, a wave with ten swings in one unit of time that falls to one over e after half a unit. Right, the tones in it: a hill around the tone 10 that is 0.64 wide at half of its height.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (0.7, 1.1, 6.5, 6.0), (0, 2), (-1.05, 1.05))
    g.line([(k / 500, math.exp(-k / 500 / LIFE_) * math.cos(2 * math.pi * TONE * k / 500)) for k in range(1001)], FLY, 1.1)
    g.line([(k / 50, math.exp(-k / 50 / LIFE_)) for k in range(101)], MEET, 1.2, "dashed")
    g.frame(xticks=[(0, "0"), (0.5, "0.5"), (1, "1"), (1.5, "1.5"), (2, "2")], grid=False)
    g.names("time")
    g.dot(LIFE_, math.exp(-1), 0.1, MEET)
    say(c, g.x(0.62), g.y(0.62), [r"down to 1/e", "after 0.5"], pos="right", color=MEET)
    say(c, 3.6, 6.55, "the wave")
    w = 1 / math.pi / LIFE_
    s = Graph(c, (7.6, 1.1, W - 0.35, 6.0), (5, 15), (0, 1.05))
    p = [(5 + k / 50, 1 / (1 + (2 * (5 + k / 50 - TONE) / w) ** 2)) for k in range(501)]
    s.area(p, FLY, 0.82)
    s.line(p, FLY, 1.5)
    s.frame(xticks=(5, 10, 15), grid=False)
    s.names("tone, swings in one unit")
    c.segment((s.x(TONE - w / 2), s.y(0.5)), (s.x(TONE + w / 2), s.y(0.5)), color=INK, width=1.6)
    say(c, s.x(10.7), s.y(0.5), "0.64 wide", pos="right", color=INK)
    say(c, 10.3, 6.55, "the tones in it")
    says(c, W - 0.35, 5.6, "computed")
