"""T6, Chapter 8, Section 3. The row of tanks and the closed tube with dispersion, for the same spread."""

import math

from _t6 import TANK, TUBE, curve, mark, page, plot, says, words
from _t6_08 import FULL, disp_x, figure, pe_of, row_x, same

H = 2.9


def row(s):
    return row_x(2, 1 / s) if s > 1e-3 else 1 - math.exp(-2)


def smear(s):
    return 1 - math.exp(-2) if s < 2e-3 else 2 / 3 if s > 0.999 else disp_x(2, pe_of(s))


GAP = max(smear(0.01 * i) - row(0.01 * i) for i in range(1, 100))
same(GAP, 0.014, 3)


@figure("t6-08-two-models-compare", size=(FULL, H), kind="graph",
        alt="Conversion against the spread, sigma squared by mean squared, for two chances. Both curves start at 0.865, the tube, for a spread of zero, and both end at 0.667, the tank, for a spread of one. The curve of the tube that smears runs a little above that of the row of tanks. The largest distance is 0.014 at a spread of 0.6.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.85, 11.6, 5.7), (0, 1), (0.6, 0.9), (0, 0.25, 0.5, 0.75, 1), (0.6, 0.7, 0.8, 0.9), r"spread $\sigma^2/\bar t^{\,2}$", "$X$ for two chances", drop=0.85)
    curve(c, at, row, 0, 1, TANK, width=2.0)
    curve(c, at, smear, 0, 1, TUBE, width=2.0)
    mark(c, *at(0, 1 - math.exp(-2)), colour=TUBE)
    mark(c, *at(1, 2 / 3), colour=TANK)
    words(c, 2.15, 5.55, "ideal tube, 0.865", pos="right", colour=TUBE)
    words(c, 11.55, 2.35, "ideal tank, 0.667", pos="left", colour=TANK)
    x, y = at(0.5, smear(0.5))
    c.segment((x + 0.05, y + 0.08), (x + 0.6, y + 0.75), color=TUBE, width=0.9)
    words(c, x + 0.7, y + 0.85, "the tube that smears", pos="right", colour=TUBE)
    x, y = at(0.4, row(0.4))
    c.segment((x - 0.05, y - 0.08), (x - 0.5, y - 0.75), color=TANK, width=0.9)
    words(c, x - 0.6, y - 0.85, "the row of tanks", pos="left", colour=TANK)
    says(c, 13.3, 0.35, "computed for first order")
