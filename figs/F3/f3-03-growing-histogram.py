"""F3, Chapter 3, fig:sca-growing-histogram. The first 10, 30 and all 100 results as histograms."""

from collections import Counter

from _f3_03 import MEAN, RESULTS, bars, percent

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TOP = {10: 4, 30: 8, 100: 16}


@figure("f3-03-growing-histogram", size=(FULL, 2.3), panels=3, cols=3, aspect="auto", kind="graph",
        alt="Three histograms of the magnesium. After 10 results there are six low bars with gaps. After 30 results there "
            "is a rough heap with holes. After 100 results there is one hill with its top from 0.067 to 0.069 percent. "
            "The last result is marked in each.")
def growing_histogram(cs):
    for c, (n, top) in zip(cs, TOP.items(), strict=True):
        f = ph.Frame(c, (61, 83), (0, 1.1 * top))
        ticks = [62, 68, 74, 80]
        f.axes("", "", xticks=ticks, xticklabels=[percent(t) for t in ticks], yticks=[0, top // 2, top], grid=False,
               over=(0.5, 0.03 * top))
        part = Counter(RESULTS[:n])
        bars(f, part)
        last, h = RESULTS[n - 1], part[RESULTS[n - 1]]
        c.polygon([(last - 0.5, h - 1), (last + 0.5, h - 1), (last + 0.5, h), (last - 0.5, h)], fill=MEAN, color=MEAN,
                  width=0.5)
        c.text(f(62, 1.1 * top), "how many", pos="right", gap=0)
        c.text(f(72, -0.27 * top), "magnesium, percent", gap=0)
        c.caption = f"after {n} results"
