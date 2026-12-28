"""T6, Chapter 9, problems. The line that a firm praises, and the same catalyst as a fine powder."""

# names
import math

from _t6 import REAL, TUBE, page, plot, ring, says, words
from _t6_09 import ten

from chb.figlib import FULL, figure
# end

H = 2.9


@figure("t6-09-problem-low-energy", size=(FULL, H), kind="graph",
        alt="The observed rate of one gram, with powers of ten, against 1000 over the temperature from 2.8 to 3.3. The pellets of the firm lie on a line with 39 kilojoules per mole. The same catalyst as fine powder lies on a steeper line with 78 kilojoules per mole, and it is higher everywhere.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.65, 9.2, 6.0), (2.8, 3.3), (-3, 1), (2.8, 2.9, 3.0, 3.1, 3.2, 3.3), range(-3, 2), "1000 K / T", "observed rate of one gram", ytick=ten, grid=True)
    k = lambda u: 0.7 - 78 / 8.314 / math.log(10) * (u - 2.85)
    p = lambda u: k(2.85) - math.log10(22.0) - 39 / 8.314 / math.log(10) * (u - 2.85)
    for f, colour, t in ((k, REAL, ["fine powder:", "78 kJ/mol"]), (p, TUBE, ["our pellets:", "39 kJ/mol"])):
        c.path([at(2.82, f(2.82)), at(3.28, f(3.28))], color=colour, width=1.8)
        for u in (2.85, 2.95, 3.05, 3.15, 3.25):
            ring(c, *at(u, f(u)), colour=colour)
    print([round(10 ** (k(u) - p(u)), 2) for u in (2.85, 3.05, 3.25)])
    words(c, *at(2.98, 0.65), ["fine powder:", "78 kJ/mol"], pos="right", colour=REAL)
    words(c, *at(2.86, -1.75), ["our pellets:", "39 kJ/mol"], colour=TUBE)
    says(c, 13.35, 0.4, "invented")
