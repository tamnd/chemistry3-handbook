"""T6, Chapter 4, section 4, check question. Three places to cut between a tank and a tube."""

# names
from _t6 import REAL, TANK, curve, page, plot, root, says, words
from _t6_04 import VALLEY, warm

from chb.figlib import FULL, figure
# end

H = 3.0


@figure("t6-04-check-first-tank", size=(FULL, H), kind="graph",
        alt="The curve of one over the rate from conversion 0.4 to 1, with its valley near 0.85. Three dashed upright lines: P at 0.60, Q at 0.846 and R at 0.95. A tank goes from zero to the chosen line, and a tube goes on from there to 0.95.")
def way(c):
    page(c, FULL, H)
    f = lambda x: 1 / warm(x)
    at = plot(c, (1.8, 1.4, 11.4, 6.3), (0.4, 1), (0, 0.03), (0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1), (0, 0.01, 0.02, 0.03), "conversion", "$r_0/r$")
    curve(c, at, f, root(lambda x: f(x) - 0.03, 0.3, 0.6), root(lambda x: f(x) - 0.03, 0.9, 0.999), colour=REAL, width=2.4, n=300)
    for name, x in (("P", 0.60), ("Q", VALLEY), ("R", 0.95)):
        c.path([at(x, 0), at(x, 0.026)], color=TANK, width=1.6, dash="dashed")
        words(c, *at(x, 0.0278), name, colour=TANK)
    says(c, 13.35, 0.4, "computed, invented reaction")
