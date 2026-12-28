"""T6, Chapter 10, section 5. The rate of each gram against the size of the bead."""

# names
import math

from _t6 import LINE, curve, mark, page, plot, says, words
from _t6_10 import REACT, bead, grain, part

from chb.figlib import FULL, figure
# end

H = 3.2


@figure("t6-10-size-test", size=(FULL, H), kind="graph",
        alt="The rate of each gram against the size of the bead, both on graded axes. Squares at 0.2, 0.5, 1, 2 and 4 millimetres have the rates 0.57, 0.25, 0.12, 0.054 and 0.023. Towards small sizes the curve bends to a dashed level at 1.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.5, 12.0, 7.0), (-2, 1), (-2, 0.15), (-2, -1, 0, 1), (-2, -1, 0), "size of the bead, mm", "rate of each gram, 1 without film and pores", tick=lambda v: ("0.01", "0.1", "1", "10")[round(v) + 2], ytick=lambda v: ("0.01", "0.1", "1")[round(v) + 2])
    c.segment(at(-2, 0), at(1, 0), color=REACT, width=1.3, dash="dashed")
    curve(c, at, lambda x: -math.log10(sum(bead(10 ** x / 1000))), -2, 0.85, colour=LINE, width=2.2)
    for d in (0.2, 0.5, 1, 2, 4):
        v = 1 / sum(bead(d / 1000))
        x, y = at(math.log10(d), math.log10(v))
        mark(c, x, y, LINE, r=0.1)
        words(c, x - 0.18, y - 0.22, f"{v:.2f}" if v > 0.1 else f"{v:.3f}", pos="left")
    words(c, *at(-1.95, -0.3), ["the whole", "grain works"], pos="right", colour="mutedtext")
    words(c, *at(0.42, -0.75), ["film and pores", "take their part"], pos="right", colour="mutedtext")
    says(c, 13.35, 0.35, "computed")
