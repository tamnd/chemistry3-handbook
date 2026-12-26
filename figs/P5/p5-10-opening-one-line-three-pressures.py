"""P5, Chapter 10, fig:wid-opening. One line of carbon monoxide at three pressures, on the same way through the gas."""

import numpy as np
from _p5_10 import FLY, FULL, GREY, INK, MEET, W, Graph, depth, figure, page, say, says

H = 2.75
ROWS = ((2.7, FLY, "solid", (0.07, 96.6), "2.7 kPa"), (27.0, INK, "dashed", (0.036, 91.6), "27 kPa"), (133.3, MEET, "solid", (0.12, 88.6), "133 kPa"))


@figure("p5-10-opening-one-line-three-pressures", size=(FULL, H), kind="graph",
        alt="The light that gets through, from 80 to 100 percent, against the distance from the middle of the line. At 2.7 kilopascals a thin cut to 95 percent, at 27 kilopascals a cut to 84 percent, and at 133 kilopascals a cut to 82 percent that is about five times as wide.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (1.15, 1.05, W - 0.3, 6.3), (-0.3, 0.3), (80, 101))
    g.frame((80, 85, 90, 95, 100), [(v, f"{v:g}".replace("-", "−")) for v in (-0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3)])
    g.names("distance from 6377.4 cm⁻¹, in cm⁻¹", r"light that gets through, \%")
    x = np.linspace(-0.3, 0.3, 401)
    c.segment((g.x(0.0072), g.y(96.6)), (g.x(0.067), g.y(96.6)), color=FLY, width=0.8)
    for p, colour, dash, at, words in ROWS:
        g.line(list(zip(x, 100 * (1 - depth(p, x)), strict=True)), colour, 1.7, dash)
        say(c, g.x(at[0]), g.y(at[1]), words, pos="right", color=colour)
    says(c, W - 0.3, 1.45, "calculated")
