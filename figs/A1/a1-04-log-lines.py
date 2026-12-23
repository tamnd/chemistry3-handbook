"""A1, Chapter 4, fig:spc-log-lines. The logarithms of the four forms of citric acid against the pH."""

from _a1_04 import CIT, CITRIC, LINE, STRUT, page
from _a1_04_lines import OH, OX, WATER, height, species, water

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CT, LOW = 0.050, -12
for k in range(1, 4):                                            # near pH 0 the form k rises with the slope k
    assert abs(height(CITRIC, CT, k, 0.5) - height(CITRIC, CT, k, -0.5) - k) < 0.01


@figure("a1-04-log-lines", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="The logarithm of the concentration, from -12 to 0, against the pH from 0 to 14. The whole citric acid is level at -1.3 on the left and falls more and more "
            "steeply to the right. The form with three charges rises with slope 3 on the left and is level on the right. The two middle forms rise, bend and fall. "
            "Two straight grey lines of the water cross at pH 7.")
def lines(c):
    page(c, FULL, 3.3)
    f = ph.Frame(c, (0, 14), (LOW, 0), box=(1.35, 1.05, 13.1, 7.55))
    c.text((0.1, 8.0), STRUT + "logarithm of the concentration in mol/L", pos="right", color="mutedtext")
    f.axes("", "", "", "", xticks=range(0, 15, 2), yticks=range(LOW, 1, 2), yticklabels=[f"${y}$" for y in range(LOW, 1, 2)], grid=True)
    water(f, c, 0, 14, LOW, 1.8)
    for k in range(4):
        species(f, CITRIC, CT, k, 0, 14, LOW, 2.5)
    for x, y, words, ink in ((0.75, -2.0, CIT[0], "#4F74C4"), (0.85, -4.45, CIT[1], LINE[1]), (0.95, -8.35, CIT[2], LINE[2]), (2.75, -8.9, CIT[3], LINE[3]),
                             (12.9, -0.72, CIT[3], LINE[3]), (12.75, -6.65, CIT[2], LINE[2]), (11.45, -11.2, CIT[1], LINE[1]), (8.35, -11.2, CIT[0], "#4F74C4"),
                             (5.6, -6.5, OX, WATER), (8.4, -6.5, OH, WATER)):
        c.text(f(x, y), STRUT + words, color=ink)
    c.text((7.2, 0.25), "pH", color="mutedtext")
