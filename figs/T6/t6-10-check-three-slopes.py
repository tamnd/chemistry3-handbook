"""T6, Chapter 10, section 3. Check question: three pieces of a line of Arrhenius."""

# names
import math

from _t6 import LINE, page, plot, ring, says, words
from _t6_10 import GAS

from chb.figlib import FULL, figure
# end

H = 3.1


@figure("t6-10-check-three-slopes", size=(FULL, H), kind="graph",
        alt="A line of Arrhenius with three straight pieces. Piece a at the left is nearly flat, piece b in the middle is steeper, and piece c at the right is about twice as steep as b.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.5, 12.2, 6.6), (1.2, 2.8), (-2, 4), (1.2, 1.6, 2.0, 2.4, 2.8), (-2, 0, 2, 4), "1000 K over the temperature", "rate constant in 1/s, power of ten", grid=True, tick=lambda v: f"{v:.1f}")
    points, y = [(1.25, 3.0)], 3.0
    for x0, x1, slope in ((1.25, 1.6, 11.0), (1.6, 2.1, 47.0), (2.1, 2.65, 90.0)):
        y -= slope * 1000 * (x1 - x0) / 1000 / (GAS * math.log(10)) * 1000 / 1000
        points.append((x1, y))
    c.path([at(*p) for p in points], color=LINE, width=2.6)
    for k, name in enumerate("abc"):
        (x0, y0), (x1, y1) = points[k], points[k + 1]
        words(c, *at((x0 + x1) / 2 + 0.03, (y0 + y1) / 2 + 0.45), name)
    for p in points[1:3]:
        ring(c, *at(*p), LINE, r=0.1)
    says(c, 13.35, 0.35, "invented")
