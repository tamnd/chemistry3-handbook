"""A1, Chapter 9, fig:grv-richards. The ten ratios of 1905, by the filter and in the dish."""

from _a1_09 import ANALYTE, STRUT, TITRANT, page

from chb.figlib import FULL, figure

H = 2.5
FILTER = (132.865, 132.870, 132.867, 132.866, 132.862, 132.868, 132.868)
DISH = (132.870, 132.866, 132.866)
MEAN = sum(FILTER + DISH) / 10
LOW, HIGH = 132.860, 132.872


@figure("a1-09-richards-ratios", size=(FULL, H), aspect="auto", kind="graph",
        alt="Two rows of points on an axis from 132.860 to 132.872 grams of silver chloride from 100 grams of silver. Seven points with the filter lie from 132.862 to 132.870. Three points from the dish lie at 132.866, "
            "132.866 and 132.870. A dashed line marks the mean of all ten, 132.8667.")
def ratios(c):
    page(c, FULL, H)
    assert abs(MEAN - 132.8667) < 0.00015

    def at(v):
        return 2.6 + (v - LOW) / (HIGH - LOW) * 10.2
    c.segment((at(LOW), 1.35), (at(HIGH), 1.35), color="muted", width=1.1)
    for k in range(7):
        v = LOW + 0.002 * k
        c.segment((at(v), 1.35), (at(v), 1.22), color="muted", width=0.9)
        c.text((at(v), 0.95), STRUT + f"{v:.3f}", color="mutedtext")
    c.text(((at(LOW) + at(HIGH)) / 2, 0.35), STRUT + "g of silver chloride from 100 g of silver", color="mutedtext")
    c.segment((at(MEAN), 1.35), (at(MEAN), 5.2), color="muted", width=1.1, dash="dashed")
    c.text((at(MEAN), 5.6), STRUT + "mean of the ten: 132.8667")
    for y, words, values, colour, full in ((3.7, ("caught", "in a filter"), FILTER, ANALYTE, True), (2.1, ("never left", "the dish"), DISH, TITRANT, False)):
        for i, t in enumerate(words):
            c.text((0.1, y + 0.42 - 0.43 * i), STRUT + t, pos="right", color=colour)
        seen = {}
        for v in values:
            k = seen[v] = seen.get(v, 0) + 1
            c.circle((at(v), y + 0.38 * (k - 1)), 0.14, n=28, fill=colour if full else "white", color=colour, width=1.6)
