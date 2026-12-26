"""P5, Chapter 10, fig:wid-black. A line that has no more light to take in its middle."""

import numpy as np
from _p5_10 import FLY, FULL, GREY, INK, LIFE, MEET, W, Graph, figure, lorentz, page, say, says

H = 2.75
ROWS = ((0.3, FLY, "solid"), (1, LIFE, "dashed"), (3, INK, "solid"), (10, MEET, "dashed"), (30, "#BE123C", "solid"))


@figure("p5-10-black-in-the-middle", size=(FULL, H), kind="graph",
        alt="The light that gets through for the amounts 1, 3, 10, 33 and 100. With 1 a shallow cut to 74 percent, with 3 a cut to 37 percent, with 10 a cut to 5 percent. With 33 and 100 the middle is black, and only the walls move apart.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (1.15, 1.05, 10.0, 6.2), (-6, 6), (0, 102))
    g.frame((0, 50, 100), [(v, str(v).replace("-", "−")) for v in (-6, -4, -2, 0, 2, 4, 6)])
    g.names("distance from the middle, in widths of a weak line", r"light that gets through, \%")
    x = np.linspace(-6, 6, 601)
    say(c, 11.6, 6.1, ["amount of", "the gas"], color="mutedtext")
    for k, ((a, colour, dash), name) in enumerate(zip(ROWS, ("1", "3", "10", "33", "100"), strict=True)):
        g.line([(float(v), 100 * float(np.exp(-a * lorentz(float(v), 0, 1)))) for v in x], colour, 1.7, dash)
        y = 4.95 - 0.75 * k
        c.segment((10.7, y), (11.5, y), color=colour, width=1.7, dash=dash)
        say(c, 12.5, y, name, pos="left", color=colour)
    says(c, W - 0.3, 1.3, "calculated")
