"""T6, Chapter 10, section 2. The rate against the speed of the stream, for three surfaces."""

# names
import math

from _t6 import curve, page, plot, says, words
from _t6_10 import FILM, REACT

from chb.figlib import FULL, figure
# end

H = 3.3


@figure("t6-10-flow-slide", size=(FULL, H), kind="graph",
        alt="The rate against the speed of the stream for three surfaces. All three curves leave zero on the same road. The curve of the slowest surface runs flat first, that of the fastest climbs longest. Dashed lines show the level that each surface would have without a film.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.5, 11.0, 7.2), (0, 16), (0, 4.4), (0, 4, 8, 12, 16), (0, 1, 2, 3, 4), "speed of the stream, first speed = 1", "rate, pure film at the first speed = 1")
    for k, (ks, colour) in enumerate(((0.5, "#7FB08A"), (1.5, "#4C9160"), (4.0, REACT))):
        c.segment(at(0, ks), at(16, ks), color=colour, width=1.0, dash="dashed")
        curve(c, at, lambda u, ks=ks: 0.0 if u == 0 else 1 / (1 / ks + 1 / math.sqrt(u)), 0, 16, colour=colour, width=1.8 + 0.4 * k, n=300)
        words(c, at(16, 0)[0] + 0.35, at(0, ks)[1], ["surface P", "surface Q", "surface R"][k], pos="right")
    curve(c, at, math.sqrt, 0, 16, colour=FILM, width=1.3, dash="dotted", n=300)
    words(c, *at(6.3, 3.0), "film only", pos="left", colour="mutedtext")
    says(c, 13.35, 0.35, "computed")
