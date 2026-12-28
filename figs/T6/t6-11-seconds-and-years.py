"""T6, Chapter 11, section 3. How long catalysts live, on an axis with powers of ten."""

# names
import math

from _t6 import page, rect, says, tint, words
from _t6_09 import CLAY
from _t6_11 import FIRE

from chb.figlib import FULL, figure
# end

H = 2.5


@figure("t6-11-seconds-and-years", size=(FULL, H), kind="graph",
        alt="A line of time with powers of ten from one second to thirty years. Cracking of oil: seconds. Then a wide empty space. Steam reforming 1 to 3 years, methanol 2 to 5 years, methanation 5 to 10 years, ammonia 10 to 15 years. Marks show a minute, an hour, a day, a year.")
def way(c):
    page(c, FULL, H)
    year = 365.25 * 86400
    x0, x1 = 0.9, 12.9

    def at(s):
        return x0 + (x1 - x0) * math.log10(s) / 9.2

    y = 1.7
    c.arrow((x0 - 0.2, y), (x1 + 0.4, y), width=1.4)
    for s, t in ((1, "1 s"), (60, "1 min"), (3600, "1 h"), (86400, "1 day"), (30 * 86400, "1 month"), (year, "1 year"), (10 * year, "10")):
        c.segment((at(s), y - 0.12), (at(s), y + 0.12), width=1.2)
        words(c, at(s), y - 0.45, t)
    rect(c, at(1), y + 0.45, at(10), y + 0.85, colour=FIRE, fill=tint(FIRE, 0.55))
    words(c, at(1), y + 1.2, "cracking of oil: seconds", pos="right", gap=0, colour=FIRE)
    for k, (a, b, t) in enumerate(((1, 3, "steam reforming, 1 to 3 years"), (2, 5, "methanol, 2 to 5"), (5, 10, "methanation, 5 to 10"), (10, 15, "ammonia, 10 to 15"))):
        yy = y + 0.45 + 0.72 * k
        rect(c, at(a * year), yy, at(b * year), yy + 0.4, colour=CLAY, fill=tint(CLAY, 0.45))
        words(c, at(a * year) - 0.15, yy + 0.2, t, pos="left", gap=0)
    words(c, 13.3, 5.85, "typical lives in a review of 2015", pos="left", gap=0, colour="mutedtext")
    says(c, 13.35, 0.4, "drawn from the table of the review")
