"""M3, Chapter 12, section 2. Both limits against the share of glass threads, with two measured values."""

# names
from _m3 import COMPOSITE, curve, dot, page, plot, says, words
from _m3_12 import FIBRE, dots, limits

from chb.figlib import BACK, FULL, figure, tint
# end

H = 3.3
GLASS = 68.2                                             # GPa, rodricks2022


@figure("m3-12-between-two-lines", size=(FULL, H), aspect="auto", kind="graph",
        alt="The modulus in gigapascals against the share of glass threads. The upper limit is a straight line from 3 to 68. The lower limit hangs below it, stays under 10 up to a share of 0.7, and then climbs steeply to 68. At a share of 0.6 two measured dots lie at 40, close to the upper line, and at 8, close to the lower one.")
def lines(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.5, 12.6, 7.2), (0, 1), (0, 70), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 10, 20, 30, 40, 50, 60, 70), "share of the volume that is glass", "modulus in GPa", grid=True)
    c.path([at(v / 100, limits(v / 100, GLASS)[0]) for v in range(101)] + [at(v / 100, limits(v / 100, GLASS)[1]) for v in range(100, -1, -1)], closed=True, color=None, width=0,
           fill=tint(COMPOSITE, 0.9), layer=BACK)
    curve(c, at, lambda v: limits(v, GLASS)[0], 0, 1, colour=COMPOSITE, width=2.2)
    curve(c, at, lambda v: limits(v, GLASS)[1], 0, 1, colour=COMPOSITE, width=2.2, n=200)
    words(c, *at(0.3, 32), "side by side", colour=COMPOSITE)
    words(c, *at(0.42, 11.5), "in a row", colour=COMPOSITE)
    for v, t in ((40, "along the threads"), (8, "across the threads")):
        x, y = at(0.6, v)
        dot(c, x, y, colour=FIBRE, r=0.11)
        words(c, x + 0.1, y - 0.42 if v == 40 else y - 0.38, t, pos="right", colour=FIBRE)
    says(c, 13.35, 0.22, r"computed with 68.2 and 3.0\,GPa; the dots are typical measured values")
