"""F3, Chapter 3, fig:sca-three-bins. The same 100 results with bins of three widths."""

from collections import Counter

from _f3_03 import RESULTS, bars, percent

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def share(width, start):
    """How many results lie in each bin. start is the lowest result that belongs to the first bin."""
    n = Counter((v - start) // width for v in RESULTS)
    return {start - 0.5 + k * width: n[k] for k in range(max(n) + 1)}


BINS = [(1, 62, 16, (0, 5, 10, 15)), (3, 62, 40, (0, 10, 20, 30, 40)), (10, 60, 84, (0, 20, 40, 60, 80))]
assert list(share(3, 62).values()) == [12, 37, 37, 11, 2, 0, 1] and list(share(10, 60).values()) == [79, 20, 1]
assert list(share(3, 61).values()) == [6, 28, 45, 15, 4, 1, 0, 1]          # the text: the bins begin 0.001 lower


@figure("f3-03-three-bins", size=(FULL, 2.3), panels=3, cols=3, aspect="auto", kind="graph",
        alt="Three histograms of the same 100 results. With bins of 0.001 percent there are fifteen bars, a hill, two "
            "gaps, and one lone bar far to the right. With bins of 0.003 the hill has two equal tallest bars of 37. "
            "With bins of 0.010 there are only three bars, of 79, 20 and 1, and the hill is gone.")
def three_bins(cs):
    for c, (width, start, top, yt) in zip(cs, BINS, strict=True):
        f = ph.Frame(c, (59, 91), (0, 1.06 * top))
        ticks = [60, 70, 80, 90]
        f.axes("", "", xticks=ticks, xticklabels=[percent(t) for t in ticks], yticks=yt, grid=False,
               over=(0.5, 0.03 * top))
        bars(f, share(width, start), width=width, first=start)
        c.text(f(60.5, 1.08 * top), "how many", pos="right", gap=0)
        c.text(f(75, -0.27 * top), "magnesium, percent", gap=0)
        c.caption = f"bins of {percent(width)} percent"
