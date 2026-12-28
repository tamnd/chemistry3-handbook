"""T6, Chapter 11, section 1. Check: two losses of pressure against the speed."""

# names
from _t6 import curve, mark, page, plot, says, words
from _t6_09 import CLAY
from _t6_11 import GAS, steep

from chb.figlib import FULL, figure
# end

H = 2.6


@figure("t6-11-check-third-size", size=(FULL, H), kind="graph",
        alt="The loss of pressure of one metre of bed against the speed from 0 to 1 metre per second, for two sizes of grain, called a and b. At 0.5 metres per second a loses 4.4 and b 1.0 kilopascals. Both curves bend upwards. The curve of b bends more in relation to its height.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.4, 9.6, 5.3), (0, 1), (0, 12), (0, 0.25, 0.5, 0.75, 1), (0, 4, 8, 12), "speed in m/s", "kPa for each metre", grid=True)
    for d, n, colour in ((2, "a", CLAY), (6, "b", GAS)):
        curve(c, at, lambda u, d=d: steep(d, u) / 1000 if u else 0.0, 0, 1, colour=colour, width=2.4)
        x, y = at(1, steep(d, 1.0) / 1000)
        words(c, x + 0.25, y, n, pos="right", colour=colour)
        mark(c, *at(0.5, steep(d) / 1000), colour=colour)
    x, y = at(0.5, steep(2) / 1000)
    words(c, x - 0.1, y + 0.3, "4.4", pos="left")
    x, y = at(0.5, steep(6) / 1000)
    words(c, x + 0.05, y + 0.32, "1.0")
    words(c, 12.0, 3.9, ["The same gas,", "the same gaps,", "two sizes of", "grain."])
    says(c, 13.35, 0.35, "computed")
