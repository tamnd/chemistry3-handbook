"""P5, Chapter 12, fig:ftr-sum-trial. The sum for each trial wave."""

import math

from _p5_10 import FULL, INK, Graph, W, figure, page, say, says

H = 2.7
SIGNAL = [6, 1, -3, -2, -3, 1] * 2
DOTS = ((1e4 / 6, "#1D4ED8", "1667"), (2500, "#57606B", "2500"), (1e4 / 3, "#C2410C", "3333"))


def total(nu):
    """The twelve readings and the same twelve on the other side of the middle, so that the curve is that of a whole signal."""
    return sum(s * math.cos(2 * math.pi * nu * k * 1e-4) for k, s in enumerate(SIGNAL))


@figure("p5-12-sum-against-trial", size=(FULL, H), kind="graph",
        alt="The sum against the wavenumber of the trial wave from 0 to 5000. It has a hill with the height 24 near 1667 and one with the height 12 near 3333. At 2500 it is zero. Beside the hills there are lower waves. The three places of the table are marked with dots.")
def draw(c):
    page(c, FULL, H)
    g = Graph(c, (1.3, 1.1, W - 0.35, 6.1), (0, 5000), (-6, 30))
    g.frame((0, 12, 24), (0, 1000, 2000, 3000, 4000, 5000))
    g.line([(nu, total(nu)) for nu in range(0, 5001, 12)], INK, 1.7)
    for nu, ink, name in DOTS:
        g.dot(nu, total(nu), 0.12, ink)
        say(c, g.x(nu) + (0.25 if nu < 2000 else 0), g.y(total(nu)) + 0.42, name, color=ink, pos="right" if nu < 2000 else "center")
    g.names("wavenumber of the trial wave, cm⁻¹", "sum")
    says(c, W - 0.35, 6.4, "calculated")
