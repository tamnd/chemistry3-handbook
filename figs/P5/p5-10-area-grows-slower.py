"""P5, Chapter 10, fig:wid-growth. The light that a line takes, added up, against the amount: in step at first, then slower."""

import math

import numpy as np
from _p5_10 import FLY, FULL, GREY, MEET, W, Graph, figure, page, say, says

H = 2.95
U = np.linspace(-400, 400, 800001)
STEP = U[1] - U[0]
SHAPES = {"Lorentz": 1 / (1 + 4 * U ** 2), "Gauss": 2.0 ** -np.minimum(4 * U ** 2, 900)}


def lost(shape, a):
    return float((1 - np.exp(-a * SHAPES[shape])).sum() * STEP)


assert abs(lost("Lorentz", 400) / lost("Lorentz", 100) - 2) < 0.02


@figure("p5-10-area-grows-slower", size=(FULL, H), kind="graph",
        alt="Two curves on logarithmic scales. Both start on a straight line where twice the amount takes twice the light. From about 1 on they bend. The curve for Lorentz goes on with half of the slope, so four times the amount gives twice the light. The curve for Gauss becomes nearly level.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (1.35, 1.1, W - 0.35, 6.6), (-1.5, 3), (-1.5, 2))
    g.frame([(-1, "0.1"), (0, "1"), (1, "10"), (2, "100")], [(-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1000")])
    g.names("absorption in the middle, to the base e", "light taken, in widths of the line")
    v = [k / 10 for k in range(-15, 31)]
    base = math.log10(math.pi / 2)
    g.line([(-1.5, -1.5 + base), (2 - base, 2)], GREY, 1.0, "dotted")
    g.line([(a, math.log10(lost("Gauss", 10 ** a))) for a in v], FLY, 1.8)
    g.line([(a, math.log10(lost("Lorentz", 10 ** a))) for a in v], MEET, 1.8, "dashed")
    say(c, g.x(0.95), g.y(1.55), ["in step:", "twice as much, twice the light"], pos="left", color=GREY)
    say(c, g.x(2.05), g.y(0.98), ["Lorentz: four times", "as much, twice the light"], pos="right", color=MEET)
    say(c, g.x(2.95), g.y(0.62) - 0.75, "Gauss: hardly any more", pos="left", color=FLY)
    say(c, g.x(0) + 0.15, g.y(-1.25), "from here on the middle gets black", pos="right", color=GREY)
    g.rule(0, "#9CA3AF", y=0.05, dash="dotted", width=1.0)
    says(c, 4.4, 6.25, "calculated")
