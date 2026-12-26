"""T3, Chapter 3, fig:cta-ladder-of-e. Table 1 of Sheldon 2018 as bars on a log scale."""

from _t3 import GONE, page, says, words
from _t3_03 import LADDER, Paper, bar

from chb.figlib import figure

TONNES = {"oil refining": "1 to 100 million t", "bulk chemicals": "10 000 to 1 million t", "fine chemicals": "100 to 10 000 t", "medicines": "10 to 1000 t"}
WORDS = {"oil refining": "below 0.1", "bulk chemicals": "below 1 to 5", "fine chemicals": "5 to above 50", "medicines": "25 to above 100"}


@figure("t3-03-ladder-of-e", size=(5.3, 3.2), kind="graph",
        alt="Four bars on a log scale of E from 0.01 to 1000. Oil refining: below 0.1, for 1 to 100 million tonnes a year. Bulk chemicals: below 1 to 5, for 10 000 to 1 million tonnes. Fine chemicals: 5 to above 50, for 100 to 10 000 tonnes. Medicines: 25 to above 100, for 10 to 1000 tonnes. Open ends have an arrow.")
def ladder(c):
    page(c, 5.3, 3.2)
    f = Paper(c, (4.3, 13.0), (1.5, 7.6), (0.01, 1000), (0, 4), xlog=True)
    f.bottom([0.01, 0.1, 1, 10, 100, 1000], "E: kilograms of waste for one kilogram of product", ["0.01", "0.1", "1", "10", "100", "1000"], grid=True)
    for i, (name, (_, (lo, hi))) in enumerate(LADDER.items()):
        y = 6.35 - 1.5 * i
        words(c, 0.2, y + 0.5, name, pos="right")
        words(c, 0.2, y + 0.08, TONNES[name], pos="right", colour="mutedtext")
        x0, x1 = f.at(lo or 0.03, 0)[0], f.at(hi, 0)[0]
        bar(c, x0, y, x1 - x0, 0.6, GONE, hatch=True)
        if name in ("oil refining", "bulk chemicals"):
            c.arrow((x0, y + 0.3), (x0 - 0.7, y + 0.3), color=GONE, width=1.4)
        else:
            c.arrow((x1, y + 0.3), (x1 + 0.7, y + 0.3), color=GONE, width=1.4)
        words(c, x1 + 0.2 if i < 2 else x0 - 0.2, y + 0.3, WORDS[name], pos="right" if i < 2 else "left")
    says(c, 13.2, 0.3, "counted in firms of the late 1980s")
