"""P5, Chapter 10, fig:wid-seen-true. The height that a machine shows against the true height, for three windows."""

import numpy as np
from _p5_10 import FULL, GREY, INK, TOOL, W, Graph, figure, page, say, says, seen

H, STEP = 2.95, 0.002
X = np.arange(-3, 3 + STEP / 2, STEP)
SHAPE = 1 / (1 + (2 * X / 0.13) ** 2)
ROWS = ((0.05, "#1D4ED8", "solid"), (0.1, "#0F766E", "dashed"), (0.25, "#B45309", "solid"), (0.5, TOOL, "dash dot"))


def shown(a, window):
    return -np.log10(seen(10 ** (-a * SHAPE), STEP, window).min())


assert abs(shown(1.0, 0.25) - 0.403) < 0.004


@figure("p5-10-seen-against-true", size=(FULL, H), kind="graph",
        alt="Seen height against true height, both from 0 to 3. A dashed straight line is a perfect machine. With a window of 0.05 the curve stays just below it and bends off after 1. With 0.1 it reaches about 1.9 at a true height of 3, with 0.25 about 0.86, and with 0.5 about 0.5.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (0.95, 1.05, 9.0, 6.6), (0, 3), (0, 3))
    g.frame((0, 1, 2, 3), (0, 1, 2, 3))
    g.names("true absorbance in the middle", "what the machine shows")
    g.line([(0, 0), (3, 3)], GREY, 1.2, "dashed")
    say(c, g.x(1.75), g.y(2.25), ["a perfect", "machine"], pos="left", color=GREY)
    v = np.linspace(0, 3, 25)
    for w, colour, dash in ROWS:
        p = [(float(a), float(shown(a, w)) if a else 0.0) for a in v]
        g.line(p, colour, 1.7, dash)
        say(c, 9.15, g.y(p[-1][1]), f"window {w:g} cm⁻¹", pos="right", color=colour)
    g.dot(1, float(shown(1.0, 0.25)), 0.11, "#B45309")
    say(c, g.x(1.06), g.y(0.09), "1 looks like 0.40", pos="right", color="#B45309")
    says(c, W - 0.3, 6.4, "calculated, line 0.13 cm⁻¹ wide")
