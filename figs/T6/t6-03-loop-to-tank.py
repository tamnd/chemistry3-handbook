"""T6, Chapter 3, fig:sel-loop-to-tank. The conversion of a tube with a loop against the recycle ratio, between the values of the tube and of the tank."""

from _t6 import TANK, TUBE, curve, mark, page, plot, says, words
from _t6_03 import loopleft

from chb.figlib import FULL, figure


@figure("t6-03-loop-to-tank", size=(FULL, 2.9), kind="graph",
        alt="A falling curve of the conversion against the litres that go back for each litre that leaves, from 0 to 12. It starts "
            "at 0.865, the tube, and falls to 0.775 at 1, 0.722 at 3 and 0.687 at 10. A dashed blue line at 0.667 is the stirred "
            "tank.")
def views(c):
    page(c, FULL, 2.9)
    at = plot(c, (1.5, 1.4, 10.2, 6.2), (0, 12), (0.6, 0.9), (0, 1, 3, 5, 10), (0.6, 0.7, 0.8, 0.9), "litres that go back for each litre that leaves", "conversion", ytick=lambda v: f"{v:.1f}")
    curve(c, at, lambda r: 1 - loopleft(r, 2), 0, 12, colour=TUBE, width=2.2, n=240)
    c.segment(at(0, 2 / 3), at(12, 2 / 3), color=TANK, width=1.6, dash="dashed")
    for r in (0, 1, 3, 10):
        v = 1 - loopleft(r, 2)
        mark(c, *at(r, v), TUBE)
        words(c, at(r, v)[0] + 0.15, at(r, v)[1] + 0.3, f"{v:.3f}", pos="right", colour=TUBE)
    words(c, 10.45, at(0, 2 / 3)[1], ["the stirred", "tank: 0.667"], pos="right", colour=TANK)
    words(c, *at(1.8, 0.873), "no loop: the tube", pos="right", colour=TUBE)
    says(c, 13.2, 6.9, "computed, first order, two chances")
