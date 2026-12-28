"""T6, Chapter 10, section 3. Who has the largest part of the resistance, for size and temperature."""

# names
import math

from _t6 import LINE, mark, page, plot, says, tint, words
from _t6_10 import FILM, PORE, REACT, grain

from chb.figlib import BACK, FULL, figure
# end

H = 3.5


@figure("t6-10-map-of-charge", size=(FULL, H), kind="phase-map",
        alt="A map with the size of the grain from 0.01 to 10 millimetres to the right and the temperature from 300 to 900 kelvin upwards. Green for the reaction fills the lower left. A brown band for the pore lies above and to the right of it. Grey for the film fills the upper right. A square marks 4 millimetres and 500 kelvin.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.5, 12.0, 7.6), (-2, 1), (300, 900), (-2, -1, 0, 1), (300, 500, 700, 900), "size of the grain, mm", "temperature, K", tick=lambda v: ("0.01", "0.1", "1", "10")[round(v) + 2])


    def edge(t, pair):
        """The size at which the larger of two blocks changes, as a power of ten in mm, kept on the map."""
        def gap(x):
            s = grain(t, 10 ** x / 1000)
            return s[pair[0]] - s[pair[1]]
        lo, hi = -6.0, 5.0
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if gap(mid) < 0 else (lo, mid)
        return lo


    ts = [300 + 5 * k for k in range(121)]
    first = [min(max(min(edge(t, (1, 2)), edge(t, (0, 2))), -2), 1) for t in ts]
    second = [min(max(max(edge(t, (0, 1)), edge(t, (0, 2))), -2), 1) for t in ts]
    for left, right, colour in (([-2] * 121, first, REACT), (first, second, PORE), (second, [1] * 121, FILM)):
        c.path([at(x, t) for x, t in zip(left, ts)] + [at(x, t) for x, t in reversed(list(zip(right, ts)))], closed=True, color=None, width=0, fill=tint(colour, 0.62), layer=BACK)
    for edges in (first, second):
        c.path([at(x, t) for x, t in zip(edges, ts) if -2 < x < 1], color=LINE, width=1.4)
    words(c, *at(-1.35, 420), "reaction")
    words(c, *at(-0.75, 690), "pore")
    words(c, *at(0.35, 760), "film")
    mark(c, *at(math.log10(4), 500), LINE, r=0.1)
    words(c, *at(math.log10(4) + 0.05, 478), ["4 mm,", "500 K"], pos="right")
    says(c, 13.35, 0.35, "computed for a model grain")
