"""F3, Chapter 3, fig:sca-problem-range-of-ten. The first ten results of the rod as dots."""

from _f3_03 import READ, SPOTS, deviation, percent

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

TEN = [a for b, p, a, z in SPOTS if b == 1]
assert TEN == [76, 71, 70, 67, 71, 65, 67, 71, 66, 68] and abs(deviation(TEN) - 3.26) < 0.005


@figure("f3-03-problem-range-of-ten", size=(WIDE, 1.3), aspect="auto", kind="graph",
        alt="Ten dots over a line from 0.062 to 0.078 percent, at 0.065, 0.066, two at 0.067, 0.068, 0.070, three at 0.071 "
            "and one at 0.076.")
def range_of_ten(c):
    f = ph.Frame(c, (61.5, 78.5), (0, 4))
    ticks = [62, 64, 66, 68, 70, 72, 74, 76, 78]
    f.axes("", "", xticks=ticks, xticklabels=[percent(t) for t in ticks], yticks=[], grid=False, over=(0.2, 0.0),
           yat=None)
    for v in sorted(set(TEN)):
        for n in range(TEN.count(v)):
            c.point(f(v, n + 0.7), color=READ, r=2.6)
    c.text(f(78.5, -2.4), "magnesium found, in percent", pos="left", gap=0)
