"""T6, Chapter 4, section 4. A tank sits at one point of its line, at the hot end. A tube walks along the whole line."""

# names
import math

from _t6 import MADE, TANK, TUBE, mark, page, plot, says, words
from _t6_04 import rate, reach, same, warm
from _vessels import tank, tube

from chb.figlib import FULL, figure
# end

H = 3.35


@figure("t6-04-tank-at-the-hot-end", size=(FULL, H), kind="drawing",
        alt="The adiabatic line of the invented liquid from 300 kelvin to 400 kelvin. Small numbers along it give the rate: 1 at the inlet, 6 at conversion 0.2, 26 at 0.4, 84 at 0.6 and 171 at 0.8. A tube passes all these points. A blue arrow jumps from the inlet straight to the point at 380 kelvin and 0.8: all of the tank works there.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.7, 1.4, 8.4, 7.2), (290, 410), (0, 1), (300, 320, 340, 360, 380, 400), (0, 0.2, 0.4, 0.6, 0.8, 1), "temperature, K", "conversion", grid=True)
    c.path([at(300, 0), at(400, 1)], color=MADE, width=1.4)
    c.arrow(at(300, 0), at(377, 0.77), color=TUBE, width=2.8)
    for x, r in ((0, 1), (0.2, 6), (0.4, 26), (0.6, 84), (0.8, 171)):
        same(warm(x), r, 0)
        mark(c, *at(300 + 100 * x, x), "ink", r=0.08)
        words(c, at(300 + 100 * x, x)[0] + 0.25, at(0, x)[1] - 0.22 if x else at(0, x)[1] + 0.25, f"rate {r}", pos="right")
    p, q = at(300, 0), at(380, 0.8)
    c.path([(p[0] + (q[0] - p[0]) * s - 2.6 * math.sin(math.pi * s) * 0.62, p[1] + (q[1] - p[1]) * s + 2.6 * math.sin(math.pi * s) * 0.62) for s in [0.03 + 0.93 * i / 30 for i in range(31)]], color=TANK, width=2.4, arrow="->")
    words(c, *at(306, 0.83), ["the tank jumps"], pos="right", colour=TANK)
    tank(c, 11.2, 4.7, w=1.9, h=1.8, left=0.2, reach=0.6)
    words(c, 11.2, 4.25, "all at 380 K, rate 171", colour=TANK)
    tube(c, 9.7, 2.6, length=3.0, h=0.7, left=lambda s: 1 - 0.8 * s)
    words(c, 11.2, 1.8, ["from 300 to 380 K,", "the rate from 1 to 171"], colour=TUBE)
    says(c, 13.35, 0.4, "computed, invented reaction")
