"""T3, Chapter 12, fig:gwr-one-out-one-in. The mean trends of three bisphenols in samples from one clinic, 2000 to 2017, with their bands of 95 percent. Each line starts at 1."""

from _t3 import FILL, MASS, ROUND, page, says, tint, words
from _t3_03 import Paper
from _t3_12 import SULFUR

from chb.figlib import FULL, figure


@figure("t3-12-one-out-one-in", size=(FULL, 3.4), kind="graph",
        alt="Three lines from 2000 to 2017 that start at 1. Bisphenol A falls to 0.33. Bisphenol S rises to 1.9 with a band from "
            "1.6 to 3.5. Bisphenol F rises to 2.7 with a band from 1.4 to 5.3.")
def views(c):
    page(c, FULL, 3.4)
    f = Paper(c, (1.3, 9.2), (1.65, 7.3), (2000, 2017), (0.25, 6), ylog=True)
    f.bottom([2000, 2005, 2010, 2015], "year")
    f.left([0.25, 0.5, 1, 2, 4], "against the year 2000, log scale", names=["0.25", "0.5", "1", "2", "4"], grid=True)
    for name, rate, low, high, ink, dash, dy in (("F", 6.0, 1.8, 10.3, ROUND, "dashed", 0.25), ("S", 3.9, 2.7, 7.6, SULFUR, "solid", -0.1), ("A", -6.3, -7.2, -5.4, MASS, "solid", 0)):
        def line(r):
            return [f.at(2000 + t, (1 + r / 100) ** t) for t in range(18)]
        c.polygon(line(low) + line(high)[::-1], fill=tint(ink, 0.82), color=ink, width=0.4, layer=FILL)
        c.path(line(rate), color=ink, width=2.2, dash=dash)
        end = (1 + rate / 100) ** 17
        assert round(end, 2) == {"F": 2.69, "S": 1.92, "A": 0.33}[name]
        words(c, 9.35, f.at(2017, end)[1] + dy, f"bisphenol {name}: {'+' if rate > 0 else '$-$'}{abs(rate):g} \\% a year", pos="right", colour=ink)
    says(c, 13.2, 0.35, "computed from the trends of the study")
