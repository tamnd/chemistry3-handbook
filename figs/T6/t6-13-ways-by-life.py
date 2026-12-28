"""T6, Chapter 13, section 3. The life of a grain and the answer of the plant."""

import math

from _t6 import REAL, TANK, TUBE, page, rect, says, tint, words
from _t6_13 import LIVE

from chb.figlib import BACK, FULL, figure

H = 3.0


@figure("t6-13-ways-by-life", size=(FULL, H), kind="graph",
        alt="Bars on an axis from a minute to a hundred years, each step a factor of ten. Cracking of oil about one minute; reactors that make petrol burn better 4 days to half a year; oxidation of ammonia 0.1 to 0.5 years; steam reforming 1 to 3; methanol 2 to 5; sulfuric acid 5 to 10; ammonia 10 to 15 years. The answers below run from a circle, over cleaning in turn, to a larger bed and more warmth.")
def draw(c):
    page(c, FULL, H)
    lo, hi, xa, xb = -6.0, 2.0, 4.3, 12.9

    def px(years):
        return xa + (xb - xa) * (math.log10(years) - lo) / (hi - lo)

    rows = (("ammonia", 10, 15), ("sulfuric acid", 5, 10), ("methanol", 2, 5), ("hydrogen from natural gas", 1, 3), ("oxidation of ammonia", 0.1, 0.5), ("better petrol", 0.01, 0.5), ("cracking of oil", 1.6e-6, 2.3e-6))
    for k, (name, a, b) in enumerate(rows):
        y = 7.0 - 0.55 * k
        words(c, xa - 0.2, y, name, pos="left", gap=0)
        rect(c, px(a), y - 0.16, px(b), y + 0.16, colour=LIVE, width=1.0, fill=tint(LIVE, 0.4))
    c.path([(xa, 3.2), (xb + 0.25, 3.2)], arrow="->", width=1.0)
    for years, what in ((1.9e-6, "minute"), (1.14e-4, "hour"), (2.74e-3, "day"), (1 / 12, "month"), (1, "year"), (10, "10 years")):
        c.segment((px(years), 3.12), (px(years), 3.2), width=0.8)
        c.segment((px(years), 3.2), (px(years), 7.25), color="light", width=0.6, layer=BACK)
        words(c, px(years), 2.85, what)
    for a, b, lines, col in ((1.2e-6, 1.5e-3, ["in a circle"], TANK), (2.2e-3, 0.9, ["in turn, or", "wandering slowly"], TUBE), (1.1, 80, ["more, and", "warmer"], REAL)):
        c.rounded_rect(px(a), 1.05, px(b), 2.35, 0.15, color=col, width=1.2, fill=tint(col, 0.88), layer=BACK)
        words(c, (px(a) + px(b)) / 2, 1.7, lines)
    words(c, xa - 0.2, 1.7, "what the plant does", pos="left", gap=0, colour="mutedtext")
    says(c, 13.35, 0.3, "measured in plants, ranges from a review")
