"""T6, Chapter 10, the problems. The table of the problem as points."""

# names
from _t6 import TUBE, page, plot, ring, says, words
from _t6_10 import REACT

from chb.figlib import FULL, figure
# end

H = 3.0


@figure("t6-10-problem-two-beds", size=(FULL, H), kind="graph",
        alt="Conversion against space time for two beds. The rings of bed 1 stand at 0.26, 0.45 and 0.70 for 1, 2 and 4 seconds. The thicker rings of bed 2 stand higher, at 0.33, 0.55 and 0.80.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.5, 11.0, 6.5), (0, 4.5), (0, 1), (0, 1, 2, 3, 4), (0, 0.2, 0.4, 0.6, 0.8, 1.0), "space time, s", "conversion", grid=True, ytick=lambda v: f"{v:.1f}")
    for name, xs, colour, r in (("bed 1", (0.26, 0.45, 0.70), TUBE, 0.11), ("bed 2, double speed", (0.33, 0.55, 0.80), REACT, 0.15)):
        for t, x in zip((1, 2, 4), xs):
            ring(c, *at(t, x), colour, r=r)
        words(c, *at(4.2, xs[2]), name, pos="right", colour=colour)
    says(c, 13.35, 0.35, "invented")
