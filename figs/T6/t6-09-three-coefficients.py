"""T6, Chapter 9, section 2. The coefficient of diffusion of a gas and of a liquid, free, in a narrow pore and in the bead."""

# names
import math

from _t6 import BACK, TUBE, mark, page, says, words
from _t6_09 import CLAY, narrow

from chb.figlib import FULL, figure
# end

H = 2.35


@figure("t6-09-three-coefficients", size=(FULL, H), kind="graph",
        alt="An axis with powers of ten from 10 to the minus 10 to 10 to the minus 4 square metres for each second. In the row gas: free 1 times 10 to the minus 5, in a pore of 10 nanometres 1.4 times 10 to the minus 6, in the bead 3.4 times 10 to the minus 7. In the row liquid: free 4 times 10 to the minus 9, in the bead 1 times 10 to the minus 9.")
def way(c):
    page(c, FULL, H)
    x0, x1 = 2.0, 13.0

    def at(v):
        return x0 + (x1 - x0) * (math.log10(v) + 10) / 6

    for k in range(-10, -3):
        x = at(10.0 ** k)
        c.segment((x, 1.75), (x, 5.4), color="light", width=0.6, layer=BACK)
        c.segment((x, 1.67), (x, 1.75), width=0.8)
        words(c, x, 1.4, f"$10^{{{k}}}$")
    c.segment((x0, 1.75), (x1, 1.75), width=1.0)
    words(c, (x0 + x1) / 2, 0.92, "coefficient in m²/s", colour="mutedtext")
    rows = ((4.4, "gas", ((1e-5, "free"), (narrow(10), "in a 10 nm pore"), (narrow(10) / 4, "in the bead"))), (2.65, "liquid", ((4e-9, "free"), (1e-9, "in the bead"))))
    for y, name, points in rows:
        words(c, 0.4, y, name, pos="right", gap=0)
        for (a, _), (b, _) in zip(points, points[1:]):
            c.arrow((at(a) - 0.16, y), (at(b) + 0.16, y), color=CLAY, width=2.0)
        for i, (v, t) in enumerate(points):
            mark(c, at(v), y, colour=TUBE if t == "in the bead" else "ink", r=0.1)
            words(c, at(v), y + (0.45 if i % 2 == 0 else -0.45), t)
    says(c, 13.35, 0.35, "computed")
