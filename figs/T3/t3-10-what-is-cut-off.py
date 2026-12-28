"""T3, Chapter 10, fig:lca-cut-off. Forty inputs in order of size and a cut at one percent."""

from _t3 import GONE, GREY, LINE, MASS, WRONG, page, says, words
from _t3_10 import SIZES, Paper, bar

from chb.figlib import figure


@figure("t3-10-what-is-cut-off", size=(5.3, 3.1), kind="graph", aspect="auto",
        alt="Forty bars from the largest to the smallest, in percent of the mass that goes in, on a log scale. The first is 20 percent. A dashed line at 1 percent cuts off 26 small ones, together 4.4 percent of the mass. One of them, a gas with 0.02 percent, is marked: it carries 12 percent of the climate sum.")
def fig(c):
    page(c, 5.3, 3.1)
    f = Paper(c, (1.6, 13.1), (1.5, 6.9), (0, 41), (0.002, 50), ylog=True)
    f.left([0.01, 0.1, 1, 10], "percent of the mass", names=["0.01", "0.1", "1", "10"])
    c.segment((1.6, 1.5), (13.1, 1.5), width=0.8)
    leak = min(range(40), key=lambda k: abs(SIZES[k] - 0.02))
    for k, s in enumerate(SIZES):
        x, y = f.at(k + 0.6, s)
        bar(c, x, 1.5, 0.22, y - 1.5, WRONG if k == leak else MASS if s >= 1 else GREY, hatch=k == leak)
    y = f.at(0, 1)[1]
    c.segment((1.6, y), (13.1, y), color="ink", width=1.1, dash="dashed")
    words(c, 13.0, y + 0.3, "the cut: 1\\% of the mass", pos="left")
    words(c, 8.6, 6.4, "26 small ones, together 4.4\\%", pos="center")
    x, y = f.at(leak + 0.7, SIZES[leak])
    c.arrow((x + 0.5, y + 1.35), (x + 0.05, y + 0.08), color=WRONG, width=1.0)
    words(c, 13.0, y + 1.65, "a gas: 12\\% of the climate sum", pos="left", colour=WRONG)
    words(c, 7.3, 1.05, "40 inputs, from the largest to the smallest")
    says(c, 13.2, 0.4, "invented numbers")
