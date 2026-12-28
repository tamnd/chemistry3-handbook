"""T6, Chapter 11, section 4. How hot the middle of a thin and of a thick tube is."""

# names
from _t6 import MADE, TUBE, curve, mark, page, plot, says, words
from _t6_09 import same

from chb.figlib import FULL, figure
# end

H = 2.8


@figure("t6-11-thin-and-thick", size=(FULL, H), kind="graph",
        alt="The excess of the temperature over the wall, from the middle to the wall of two tubes with the same heat made in each litre. In the thin tube, 12.5 millimetres from the middle to the wall, it is 39 kelvin in the middle. In the thick tube, twice as wide, it is 156 kelvin, four times as much. Both curves are parabolas.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.5, 9.4, 5.9), (-28, 28), (0, 170), (-25, -12.5, 0, 12.5, 25), (0, 50, 100, 150), "distance from the middle in mm", "K above the wall", grid=True, tick=lambda v: f"{abs(v):g}")
    for r, colour, t in ((25, MADE, "156 K"), (12.5, TUBE, "39 K")):
        mid = 1e6 * (r * 1e-3) ** 2 / 4
        same(mid, 156.25 if r == 25 else 39.0625, 4)
        curve(c, at, lambda x, m=mid, r=r: m * (1 - (x / r) ** 2), -r, r, colour=colour, width=2.4)
        for s in (-1, 1):
            c.segment(at(s * r, 0), at(s * r, 22), color=colour, width=2.4)
        mark(c, *at(0, mid), colour=colour)
        x, y = at(0, mid)
        words(c, x, y - 0.32, t, colour=colour)
    words(c, 11.6, 3.9, ["Twice as thick,", "four times as hot", "in the middle."])
    says(c, 13.35, 0.4, "computed, for invented values")
