"""P7, Chapter 12, fig:pou-check-read-the-map. Three points for the check."""

from _p7 import page
from _p7_12 import countries, draw, paper, water

from chb.figlib import MARK, figure

W = 4.77
POINTS = (("K", 8, 0.3), ("L", 6, -0.45), ("M", 10, -0.9))


@figure("p7-12-check-read-the-map", size=(W, 3.0), kind="graph",
        alt="The map of iron without words. The point K is at pH 8 and 0.3 volts, L at pH 6 and -0.45 volts, M at pH 10 and -0.90 volts.")
def check(c):
    page(c, W, 3.0)
    f = paper(c, (1.5, 1.2, 11.5, 6.8))
    countries(c, f)
    draw(c, f)
    water(c, f)
    for name, x, e in POINTS:
        c.circle(f(x, e), 0.11, color="accent", fill="accent", layer=MARK)
        c.text(f(x, e), r"\textbf{" + name + "}", pos="right" if name == "M" else "left", gap=5)
