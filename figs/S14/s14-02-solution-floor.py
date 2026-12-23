"""S14, Chapter 2, fig:giv-solution-floor. The floor after the repair."""

from _s14_02 import MARK, floor, page

from chb.figlib import figure


@figure("s14-02-solution-floor", size=(3.2, 2.45), kind="crystal",
        alt="The same floor of 30 ions, now with plus and minus in turn everywhere. Two rings mark the third and the fourth ion of the second row.")
def solution_floor(c):
    page(c, 3.2, 2.45)
    at = floor(c, 1.0, 5.4, 5, 6, 1.2, r=(0.3, 0.42))
    for p in ((1, 2), (1, 3)):
        c.circle(at[p], 0.57, color=MARK, width=2.4)
