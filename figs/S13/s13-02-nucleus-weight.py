"""S13, Chapter 2, fig:foi-sand. A grain of sand, a ball 0.5 mm wide, of nothing but nuclei would weigh as much as 10,000 cars.
Each small square is one car of 1.5 t."""

import math

from _s13 import page

from chb.figlib import FULL, figure

U, FM = 1.66054e-27, 1e-15
RADIUS = math.sqrt(5 / 3) * 5.4371 * FM                       # gold, a ball of even density
DENSITY = 196.9666 * U / (4 / 3 * math.pi * RADIUS ** 3)      # kg/m3
MASS = DENSITY * 4 / 3 * math.pi * 0.25e-3 ** 3 / 1000        # t
assert round(DENSITY / 1e17, 1) == 2.3 and 14_700 < MASS < 14_850 and round(MASS / 1.5, -3) == 10_000
CAR = "#4C7391"


@figure("s13-02-nucleus-weight", size=(FULL, 2.1), kind="drawing",
        alt="Left, a hand lens over a tiny grain, 0.5 mm wide. Right, a field of 100 rows with 100 small squares each; each square is one "
            "car. Between them stands an equals sign.")
def weight(c):
    page(c, FULL, 2.1)
    x, y = 2.3, 3.2
    c.segment((x + 0.85, y - 0.85), (x + 1.9, y - 1.9), color="#7C5A3A", width=6)
    c.circle((x, y), 1.2, fill="#F3F8FB", color="#374151", width=2.4)
    c.circle((x, y), 0.34, fill="#D9B77A", color="#8A6414", width=0.8)
    c.text((x - 0.2, 0.95), "one grain, 0.5 mm,", pos="center")
    c.text((x - 0.2, 0.5), "all nucleus", pos="center")
    c.text((5.4, 3.0), "=", pos="center", size="large")
    s, x0, y0 = 0.044, 7.0, 0.62
    e = 100 * s
    c.polygon([(x0, y0), (x0 + e, y0), (x0 + e, y0 + e), (x0, y0 + e)], fill=CAR, color=None)
    for i in range(1, 100):
        c.segment((x0 + s * i, y0), (x0 + s * i, y0 + e), color="white", width=0.35)
        c.segment((x0, y0 + s * i), (x0 + e, y0 + s * i), color="white", width=0.35)
    c.text((x0 + 100 * s + 0.1, 3.0), "10,000", pos="right", gap=2)
    c.text((x0 + 100 * s + 0.1, 2.55), "cars", pos="right", gap=2)
