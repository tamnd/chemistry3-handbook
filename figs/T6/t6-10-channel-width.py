"""T6, Chapter 10, section 6. The conversion along a channel, for three widths."""

# names
import math

from _t6 import GREY, curve, mark, page, plot, says, words
from _t6_10 import FILM, part

from chb.figlib import FULL, figure
# end

H = 3.3


@figure("t6-10-channel-width", size=(FULL, H), kind="graph",
        alt="The part that is gone against the length of the channel from 0 to 0.15 metre, for channels of 0.6, 1.2 and 2.4 millimetres. A dashed level marks 95 percent. The narrow channel reaches it after 9 millimetres, the middle one after 36 and the wide one after 145.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.5, 12.0, 7.0), (0, 0.16), (0, 1.05), (0, 0.04, 0.08, 0.12, 0.16), (0, 0.5, 0.95), "length of the channel, m", "part that is gone")
    c.segment(at(0, 0.95), at(0.16, 0.95), color=GREY, width=1.0, dash="dashed")
    for k, w in enumerate((0.0006, 0.0012, 0.0024)):
        rate = 4 * 2.98 * 1.0e-4 / (10 * w * w)
        curve(c, at, lambda x, rate=rate: 1 - math.exp(-rate * x), 0, 0.16, colour=FILM, width=2.8 - 0.6 * k, n=300)
        end = math.log(20) / rate
        mark(c, *at(end, 0.95), FILM, r=0.09)
        c.segment(at(end, 0), at(end, 0.95), color=GREY, width=0.7, dash="dotted")
        words(c, *at(0.074, (0.46, 0.34, 0.22)[k]), f"{1000 * w:.1f} mm wide: {1000 * end:.0f} mm long", pos="right")
    words(c, *at(0.074, 0.58), "from left to right", pos="right", colour="mutedtext")
    says(c, 13.35, 0.35, "computed for 10 m/s")
