"""T4, Chapter 4, Section 6. Heat made and heat that the fresh gas can carry away, against the temperature. An idea with three crossings."""

import math

from _t4_04 import ENERGY, FAR, FULL, curve, figure, page, plot, says, words

H = 2.75


@figure("t4-04-heat-that-feeds-itself", size=(FULL, H), kind="graph",
        alt="A graph of heat against the temperature in the converter, without numbers. The heat that the reaction makes rises like an S. The heat that leaves with the gas is a straight line. They cross three times: at a low temperature, where the converter is out; in the middle, at the edge; and at a high temperature, where it runs.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.2, 1.1, 9.4, 5.9), (0, 10), (0, 10), (), (), "temperature in the converter", "heat", drop=0.45)

    def made(x):
        return 0.6 + 7.6 / (1 + math.exp(-1.7 * (x - 5)))

    def leaves(x):
        return 0.2 + 0.84 * x

    curve(c, at, made, 0, 10, ENERGY, width=2.2)
    curve(c, at, leaves, 0, 10, FAR, width=1.8)
    cuts, last = [], None
    for i in range(1001):
        x = i / 100
        s = made(x) > leaves(x)
        if last is not None and s != last:
            cuts.append(x)
        last = s
    assert len(cuts) == 3
    for x, name, dx, dy in zip(cuts, ("out", "edge", "lit"), (0.1, 0.25, 0.0), (0.55, -0.4, -0.55), strict=True):
        p = at(x, made(x))
        c.circle(p, 0.13, color="ink", width=1.2, fill="#ffffff")
        words(c, p[0] + dx, p[1] + dy, name)
    words(c, 9.7, at(0, leaves(10))[1] + 0.25, ["heat that leaves", "with the gas"], pos="right", colour=FAR)
    words(c, 9.7, at(0, made(10))[1] - 0.7, ["heat that the", "reaction makes"], pos="right", colour=ENERGY)
    says(c, 13.3, 0.3, "drawn as an idea, no numbers")
