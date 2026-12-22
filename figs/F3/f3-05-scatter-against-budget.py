"""F3, Chapter 5, fig:bud-scatter-against-budget. Three runs of ten fillings against one budget. Moving: scatter-against-budget."""

from random import Random
from statistics import mean, stdev

from _f3_05 import CHANGING, JUG_TEN, LATER, MEAN, READ, SPREAD, across, held

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

_g = Random(199)
TEN = [round(_g.gauss(0, 1), 2) for _ in range(10)]    # one hand for all three runs, in units of the scatter of one filling
assert [-0.56, 0.83, -0.26, 1.56, 1.54, 0.11, -0.43, 0.6, -1.53, -0.76] == TEN
RUNS = ((0.9, 0.8, "all fits"), (2.2, 0.8, "too much scatter"), (0.9, 5.0, "too far away"))
S = [stdev(t * z + push for z in TEN) for t, push, _ in RUNS]
OFF = [mean(t * z + push for z in TEN) for t, push, _ in RUNS]
assert [f"{s:.1f}" for s in S] == ["0.9", "2.2", "0.9"] and f"{OFF[2]:.0f}" == "5"
assert OFF[0] < JUG_TEN and OFF[1] < JUG_TEN and S[1] > 2 * CHANGING


@figure("f3-05-scatter-against-budget", size=(FULL, 2.2), panels=3, cols=3, aspect="auto", kind="graph",
        alt="Three panels, each with ten points on an axis from minus 5 to 7 percent and a dashed line at zero. Under the points are a short bar "
            "of 0.9 percent and a long bar of 1.7 percent on each side of the mean. In the first panel the points lie as wide as the short bar "
            "and the long bar crosses zero. In the second they lie more than twice as wide. In the third they lie close together at 5 percent.")
def scatter_against_budget(cs):
    for c, (t, push, words), off in zip(cs, RUNS, OFF, strict=True):
        f = ph.Frame(c, (-5.4, 7.6), (-1.6, 13.4))
        across(c, f, -5.2, 7.4, (-4, -2, 0, 2, 4, 6), "{:g}", "percent from the known value", y=1.4, dy=0.25, down=1.05, below=2.4)
        c.segment(f(0, 1.4), f(0, 13.2), color=LATER, width=1.1, dash="dashed")
        for i, z in enumerate(TEN):
            c.point(f(t * z + push, 12.8 - 0.75 * i), color=READ, r=2.3)
        held(c, f, off, CHANGING, 4.4, MEAN, cap=0.3, r=1.8, width=1.6)
        held(c, f, off, JUG_TEN, 2.9, SPREAD, cap=0.3, r=1.8, width=1.6)
        c.caption = words
