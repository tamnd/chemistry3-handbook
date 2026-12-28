"""T6, Chapter 4, section 4. The curve of 1/r for a liquid that keeps its heat, with the two areas, and its valley enlarged."""

# names
from _t6 import REAL, TANK, TUBE, block, curve, mark, page, plot, root, says, under, words
from _t6_04 import VALLEY, warm

from chb.figlib import FULL, figure
# end

H = 3.45


@figure("t6-04-valley-from-heat", size=(FULL, H), kind="graph",
        alt="Two graphs of one over the rate against the conversion. Left: the curve falls from far above the picture to nearly zero. The orange area of the tube up to 0.8 is a high tower on the left side, the blue block of the tank is a flat strip at the bottom. Right: the right end enlarged. The curve has its lowest point at 0.846 and climbs again toward 1.")
def way(c):
    page(c, FULL, H)
    f = lambda x: 1 / warm(x)
    top = 0.1
    a = root(lambda x: f(x) - top, 0.05, 0.5)
    at = plot(c, (1.6, 1.7, 6.6, 7.4), (0, 1), (0, top), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.05, 0.1), "conversion", "$r_0/r$")
    under(c, at, lambda x: min(top, f(x)), 0, 0.8, TUBE, share=0.65, n=300)
    block(c, at, 0, 0.8, f(0.8), TANK, share=0.35, width=1.4)
    curve(c, at, f, a, 0.995, colour=REAL, width=2.2, n=300)
    words(c, *at(0.36, 0.083), ["tube to 0.8: all of this,", "up to 1; area 0.114"], pos="right", colour=TUBE)
    words(c, *at(0.52, 0.043), ["tank to 0.8:", "the strip, 0.0047"], pos="right", colour=TANK)
    b = plot(c, (8.9, 1.7, 12.9, 7.4), (0.6, 1), (0, 0.03), (0.6, 0.7, 0.8, 0.9, 1), (0, 0.01, 0.02, 0.03), "conversion, enlarged", "$r_0/r$")
    g = root(lambda x: f(x) - 0.03, 0.9, 0.999)
    curve(c, b, f, 0.6, g, colour=REAL, width=2.2, n=300)
    mark(c, *b(VALLEY, f(VALLEY)), "ink", r=0.1)
    words(c, *b(0.80, 0.0095), "valley, 0.846")
    says(c, 13.35, 0.3, "computed, invented reaction")
