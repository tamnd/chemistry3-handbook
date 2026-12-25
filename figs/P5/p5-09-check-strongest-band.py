"""P5, Chapter 9, fig:cfl-check-strongest. Three model bands with their heights and widths, for a question."""

import math

from _p5_09 import FULL, Frame, W, figure, hill, np, num, page, say, says
from _shapes_09 import table

H = 2.75
BANDS = (("A", 100000, 1000), ("B", 25000, 4000), ("C", 60000, 3000))


@figure("p5-09-check-strongest-band", size=(FULL, H), kind="drawing",
        alt="A table with three bands. Band A has the height 100,000 and the width 1000 per centimetre. Band B has the height 25,000 and the width 4000. Band C has the height 60,000 and the width 3000. A small picture shows the shape of each band on one scale.")
def draw(c):
    page(c, FULL, H)
    rows = [["band", "its shape, all on one scale", ["height,", "L/(mol cm)"], ["width at half", "height, cm⁻¹"]]]
    rows += [[n, None, num(h), num(w)] for n, h, w in BANDS]
    mid = table(c, 0.5, 6.7, [1.2, 5.6, 2.7, 2.9], [0.95, 1.55, 1.35, 1.35], rows)
    x = np.linspace(-5000, 5000, 300)
    for k, (_, h, w) in enumerate(BANDS):
        a, b = mid[k + 1][1]
        f = Frame(c, (-5000, 5000), (0, 100000), (a - 2.6, b - 0.6, a + 2.6, b + 0.7))
        hill(c, f, x, h * np.exp(-4 * math.log(2) * (x / w) ** 2), "ink", 0.8, 1.2)
        c.segment(f(-5000, 0), f(5000, 0), width=0.7)
    says(c, W - 0.4, 0.55, "invented")
