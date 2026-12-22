"""S13, Chapter 6, fig:tea-fences. The opening with its two fences."""

from _s13 import page
from _s13_06 import PRICES, bars, fence

from chb.figlib import FULL, figure

NA = PRICES["Na"]
assert f"{NA[1] / NA[0]:.1f}" == "9.2" and f"{NA[9] / NA[8]:.1f}" == "4.9"
assert all(1.1 < b / a < 1.52 for a, b in zip(NA[1:9], NA[2:9], strict=False))


@figure("s13-06-fences", size=(FULL, 3.0), kind="graph",
        alt="The eleven bars of the opening with two fences. The first fence stands after the first bar, where the price grows 9.2 "
            "times. The second stands after the ninth bar, where it grows 4.9 times. One bar, eight bars and two bars are left "
            "between them.")
def fences(c):
    page(c, FULL, 3.0)
    x0, x1 = 0.8, 12.9
    box = (x0, 1.4, x1, 6.9)
    bars(c, box, NA, 1700, groups=(1, 8, 2))
    s = (x1 - x0) / 11
    fence(c, x0 + s, 1.4, 3.6, "9.2 times")
    fence(c, x0 + 9 * s, 1.4, 3.6, "4.9 times", pos="above left")
    for a, b, words in ((0, 1, "1"), (1, 9, "8 electrons"), (9, 11, "2")):
        c.brace((x0 + b * s - 0.15, 1.2), (x0 + a * s + 0.15, 1.2), words, math=False)
