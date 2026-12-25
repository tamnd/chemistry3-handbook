"""P7, Chapter 10, fig:duk-summary-map. The whole duck on one page."""

from _p7 import GREY, OXIDIZED, REDUCED, page
from _p7_09 import GOOD
from _p7_ideas import box, link

from chb.figlib import FULL, figure


@figure("p7-10-summary-map", size=(FULL, 3.6), kind="drawing",
        alt="A map. At the top the scan, the potential that is a clock. Two arrows go down from it: to what the metal asks, the lack beside it, which has an end; and to what the way gives, the length of the hollow, which has no end. "
            "Both lead to the box with a peak there and a second one back. From it two arrows go to two thick frames: the height goes with the root of the speed; the distance is 57 millivolts for one electron.")
def summary(c):
    page(c, FULL, 3.6)
    s = box(c, 6.73, 8.3, 5.2, 0.9, "the scan: volts are a clock", GREY)
    a = box(c, 3.1, 6.0, 5.2, 1.3, ["the metal asks: a lack", "it has an end"], REDUCED)
    b = box(c, 10.36, 6.0, 5.2, 1.3, ["the way gives: a hollow", "its length has no end"], OXIDIZED)
    link(c, s, a, "volts", side=-1)
    link(c, s, b, "time", side=1)
    d = box(c, 6.73, 3.6, 6.0, 0.95, "current = lack over length: a duck", GREY)
    link(c, a, d)
    link(c, b, d)
    p = box(c, 3.1, 1.15, 5.2, 1.5, ["how high?", r"$j_\mathrm{p} \propto c^*\sqrt{v}$"], GOOD, strong=True, line=0.6)
    q = box(c, 10.36, 1.15, 5.2, 1.5, ["where?", r"$57\ \mathrm{mV}/z$ apart"], GOOD, strong=True, line=0.6)
    link(c, d, p)
    link(c, d, q)
