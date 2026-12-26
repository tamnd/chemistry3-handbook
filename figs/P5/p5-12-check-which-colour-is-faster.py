"""P5, Chapter 12, fig:ftr-check-faster. Two signals of one colour each."""

import math

from _p5_10 import FULL, GREY, INK, Graph, W, figure, page, say, says

H, MARKS = 2.7, (3.0, 3.0 + 6e4 / 2143)
LINES = (("upper", 2886), ("lower", 2143))


@figure("p5-12-check-which-colour-is-faster", size=(FULL, H), kind="graph",
        alt="Two regular waves, one above the other, against the difference of the ways from 0 to 36 micrometres. The upper one has more waves on the same way. Two dashed upright marks stand at 3 and at 31 micrometres.")
def draw(c):
    page(c, FULL, H)
    for (name, nu), y0 in zip(LINES, (4.0, 1.15), strict=True):
        g = Graph(c, (1.5, y0, W - 0.3, y0 + 2.2), (0, 36), (0, 1))
        g.line([(t / 20, (1 + math.cos(2 * math.pi * nu * t / 20 * 1e-4)) / 2) for t in range(721)], INK, 1.4)
        say(c, 0.25, y0 + 1.1, name, pos="right")
        if name == "lower":
            g.frame((), (0, 10, 20, 30), grid=False)
            g.names("difference of the two ways, µm")
            for m in MARKS:
                c.segment((g.x(m), 1.15), (g.x(m), 6.4), color=GREY, width=1.1, dash="dashed")
    says(c, 5.0, 0.35, "calculated", pos="left")
