"""T3, Chapter 7, fig:cgr-yields-of-crops. Harvests of cane, beet and maize from 1961 to 2024."""

from _t3 import GREY, ROUND, page, says, words
from _t3_03 import Paper
from _t3_07 import STALK, cane, harvests

from chb.figlib import FULL, figure


@figure("t3-07-yields-of-crops", size=(FULL, 3.3), kind="graph",
        alt="Tonnes on a hectare against years, on a log scale from 1 to 100. The world: cane from 50 to 73, beet from 23 to 63, "
            "maize from 1.9 to 5.8. A dashed line for beet in Germany climbs from 30 to 84. A dashed line for cane in Thailand goes "
            "from 32 to 55 with a deep fall in 2020.")
def views(c):
    page(c, FULL, 3.3)
    f = Paper(c, (1.5, 10.6), (1.5, 7.4), (1960, 2025), (1, 100), ylog=True)
    f.bottom([1960, 1970, 1980, 1990, 2000, 2010, 2020], "year")
    f.left([1, 2, 5, 10, 20, 50, 100], "harvest in tonnes on a hectare", grid=True)
    for crop, place, ink, dash, w in (("cane", "World", STALK, "solid", 2.0), ("beet", "World", ROUND, "solid", 2.0), ("maize", "World", GREY, "solid", 2.0), ("cane", "Thailand", STALK, "dashed", 1.1), ("beet", "Germany", ROUND, "dashed", 1.1)):
        c.path([f.at(*p) for p in harvests(crop, place)], color=ink, width=w, dash=dash)
    top = f.at(2024, 1)[0] + 0.15
    words(c, top, f.at(2024, 84)[1] + 0.25, "beet, Germany", pos="right", colour=ROUND)
    words(c, top, f.at(2024, 72.5)[1] + 0.05, "cane, world", pos="right", colour=STALK)
    words(c, top, f.at(2024, 63)[1] - 0.18, "beet, world", pos="right", colour=ROUND)
    words(c, top, f.at(2024, 55)[1] - 0.42, "cane, Thailand", pos="right", colour=STALK)
    words(c, top, f.at(2024, 5.8)[1], "maize, world", pos="right", colour=GREY)
    says(c, 13.2, 0.45, "measured by the countries, data of the FAO")
