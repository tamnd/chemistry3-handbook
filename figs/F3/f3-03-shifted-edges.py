"""F3, Chapter 3, fig:sca-shifted-edges. The same 100 results and the same width of bins, with the edges moved once."""

from collections import Counter

from _f3_03 import MEAN, RESULTS, bars, percent

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def share(start):
    """How many results lie in each bin of three steps. start is the lowest result that belongs to the first bin."""
    n = Counter((v - start) // 3 for v in RESULTS)
    return {start - 0.5 + 3 * k: n[k] for k in range(max(n) + 1)}


OLD, NEW = share(62), share(61)
assert list(OLD.values()) == [12, 37, 37, 11, 2, 0, 1] and list(NEW.values()) == [6, 28, 45, 15, 4, 1, 0, 1]


@figure("f3-03-shifted-edges", size=(FULL, 2.4), panels=2, cols=2, aspect="auto", kind="graph",
        alt="Two histograms of the same 100 results with bins of 0.003 percent. With the first edges the counts are 12, "
            "37, 37, 11, 2, 0 and 1, and the two tallest bars make a flat top. With all edges 0.001 percent lower the "
            "counts are 6, 28, 45, 15, 4, 1, 0 and 1, and one bar of 45 stands above all others.")
def shifted_edges(cs):
    for c, counts, words in zip(cs, (OLD, NEW), ("first edge at 0.0615", "first edge at 0.0605"), strict=True):
        f = ph.Frame(c, (59, 85), (0, 53))
        ticks = [60, 65, 70, 75, 80, 85]
        f.axes("", "", xticks=ticks, xticklabels=[percent(t) for t in ticks], yticks=[0, 20, 40], grid=False,
               over=(0.3, 0.5))
        top = max(counts.values())
        bars(f, {x: n for x, n in counts.items() if n < top}, width=3, first=0)
        bars(f, {x: n for x, n in counts.items() if n == top}, width=3, first=0, colour=MEAN)
        for x, n in counts.items():
            c.text(f(x + 1.5, n + 2.6), str(n), gap=0)
        c.text(f(60, 55.5), "how many", pos="right", gap=0)
        c.text(f(72, -12), "magnesium, percent", gap=0)
        c.caption = words + " percent"
