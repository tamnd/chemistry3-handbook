"""T6, Chapter 11, problems. The price when gaps fill."""

# names
from _t6 import curve, mark, page, plot, says, words
from _t6_11 import FIRE, GAS, U0, steep

from chb.figlib import FULL, figure
# end

H = 2.8


@figure("t6-11-problem-old-bed", size=(FULL, H), kind="graph",
        alt="A curve of the loss of pressure against the empty share of a bed of 3 millimetre grains, for the same flow. It is 1 at 0.40, and climbs to the left. The place at 0.36 is marked with a question mark.")
def way(c):
    page(c, FULL, H)
    f = lambda e: steep(3, U0, e) / steep(3)                        # noqa: E731
    at = plot(c, (1.7, 1.85, 9.0, 6.0), (0.30, 0.42), (0, 3), (0.30, 0.32, 0.34, 0.36, 0.38, 0.40, 0.42), (0, 1, 2, 3), "empty share of the bed", "loss, new bed = 1", grid=True, tick=lambda v: f"{v:.2f}")
    curve(c, at, f, 0.302, 0.42, colour=GAS, width=2.4)
    mark(c, *at(0.40, 1), colour=GAS)
    words(c, *at(0.402, 1.36), "new")
    x, y = at(0.36, f(0.36))
    c.segment(at(0.36, 0), (x, y), color=FIRE, width=1.4, dash="dashed")
    words(c, x + 0.25, y + 0.3, "?", colour=FIRE)
    words(c, 11.3, 4.0, ["After a year dust", "has filled a tenth", "of the gaps."])
    says(c, 13.35, 0.4, "computed, for grains of 3 mm")
