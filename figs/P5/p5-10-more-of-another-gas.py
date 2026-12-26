"""P5, Chapter 10, fig:wid-more-other. The same carbon monoxide three times, and more and more nitrogen."""

import numpy as np
from _p5_10 import AREA7, FLY, FULL, INK, MEET, MOTION7, PER_KPA, WAY, W, Graph, crowd, figure, page, say, says, voigt

H = 2.85
ROWS = ((0, FLY, "solid", ["5 kPa CO", "and no more"]), (25, INK, "dashed", ["5 kPa CO and", "25 kPa nitrogen"]), (95, MEET, "solid", ["5 kPa CO and", "95 kPa nitrogen"]))
AREA = AREA7 * crowd(5) * WAY


@figure("p5-10-more-of-another-gas", size=(FULL, H), kind="graph",
        alt="Three lines with the same area. With pure gas a narrow hill with an absorbance of 0.039. With 25 kilopascals of nitrogen it is a third as high and wider, and with 95 kilopascals it is low and broad, with 0.004.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (1.35, 1.05, W - 0.35, 6.4), (-0.3, 0.3), (0, 0.042))
    g.frame([(v, f"{v:g}") for v in (0, 0.01, 0.02, 0.03, 0.04)], [(v, f"{v:g}".replace("-", "−")) for v in (-0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3)])
    g.names("distance from the middle, cm⁻¹", "absorbance")
    x = np.linspace(-0.3, 0.3, 601)
    for (more, colour, dash, words), at in zip(ROWS, ((0.03, 0.034), (0.05, 0.0165), (0.12, 0.0078)), strict=True):
        y = AREA * voigt(x, MOTION7, PER_KPA["R7"] * (5 + more)) / np.log(10)
        g.line(list(zip(x, y, strict=True)), colour, 1.7, dash)
        say(c, g.x(at[0]), g.y(at[1]) + 0.2, words, pos="right", color=colour)
    say(c, g.x(-0.29), g.y(0.035), ["three equal areas:", "the same molecules", "in the light"], pos="right")
    says(c, W - 0.35, 5.9, "calculated")
