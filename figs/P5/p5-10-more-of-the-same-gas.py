"""P5, Chapter 10, fig:wid-more-same. More of the same gas: first deeper, then only wider. The still picture of the moving figure."""

import numpy as np
from _p5_10 import FULL, INK, MEET, W, Graph, depth, figure, page, say, says

H = 2.85
ROWS = ((1.33, "#9CA3AF", "solid", "1.3"), (5, "#1D4ED8", "dashed", "5"), (13.3, "#0F766E", "solid", "13"), (27, INK, "dashed", "27"), (66, "#B45309", "solid", "66"), (133.3, "#BE123C", "solid", "133"))


@figure("p5-10-more-of-the-same-gas", size=(FULL, H), kind="graph",
        alt="The light that is missing, in percent, against the distance from the middle, for six pressures. From 1.3 to 13 kilopascals the hill grows from 3 to 14 percent. From 27 to 133 kilopascals its top goes only from 16 to 18 percent, and it gets about four times as wide.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (1.1, 1.05, 9.7, 6.4), (-0.3, 0.3), (0, 20))
    g.frame((0, 5, 10, 15, 20), [(v, f"{v:g}".replace("-", "−")) for v in (-0.3, -0.2, -0.1, 0, 0.1, 0.2, 0.3)])
    g.names("distance from the middle, cm⁻¹", r"light that is missing, \%")
    x = np.linspace(-0.3, 0.3, 601)
    for p, colour, dash, _ in ROWS:
        g.line(list(zip(x, 100 * depth(p, x), strict=True)), colour, 1.5, dash)
    say(c, 11.5, 6.35, ["pressure", "kPa"], pos="left", color="mutedtext")
    say(c, W - 0.5, 6.35, ["in the", "middle"], pos="left", color="mutedtext")
    for k, (p, colour, dash, name) in enumerate(ROWS):
        y = 1.5 + 0.72 * k
        c.segment((10.1, y), (10.75, y), color=colour, width=1.6, dash=dash)
        say(c, 11.5, y, name, pos="left", color=colour)
        say(c, W - 0.5, y, rf"{100 * float(depth(p, 0.0)):.0f} \%", pos="left", color=colour)
    says(c, W - 0.3, 0.27, "calculated")
