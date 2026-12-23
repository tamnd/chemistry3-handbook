"""E1, Chapter 14, fig:day-two-counts. 29 and 33 drops as bars, and the milligrams on the other side."""

from _e1 import page
from _e1_14 import bars, say

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("e1-14-ratio-of-two-counts", size=(WIDE, 2.6), kind="graph",
        alt="Two bars. The standard has 29 drops, and this height is 2.0 milligrams on the right scale. The juice has 33 drops, and this height is 2.28 milligrams.")
def ratio(c):
    page(c, WIDE, 2.6)
    f = ph.Frame(c, (0, 2), (0, 40), box=(1.5, 0.95, 8.4, 5.9))
    f.axes("", r"\text{drops}", xticks=[], yticks=[0, 10, 20, 30, 40])
    bars(c, f, (29, 33), 0.5)
    assert round(2 * 33 / 29, 2) == 2.28
    for k, (n, m, words) in enumerate(((29, "2.0 mg", "the standard"), (33, "2.28 mg", "5.0 mL of juice"))):
        say(c, f(k + 0.5, 0)[0], f(0, 15)[1], f"{n} drops")
        c.segment(f(k + 0.75, n), (8.4, f(0, n)[1]), color="muted", width=0.8, dash="dashed")
        say(c, 8.6, f(0, n)[1], m, "#B45309", pos="right")
        say(c, f(k + 0.5, 0)[0], 0.5, words)
