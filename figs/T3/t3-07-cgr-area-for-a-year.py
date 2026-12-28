"""T3, Chapter 7, fig:cgr-cgr-area-for-a-year. The area for the ethene of a year, for cane, beet and maize."""

from _t3 import GREY, ROUND, page, says, words
from _t3_03 import Paper
from _t3_07 import STALK, hectares

from chb.figlib import FULL, figure


@figure("t3-07-cgr-area-for-a-year", size=(FULL, 3.3), kind="graph",
        alt="Million hectares against million tonnes of ethene in a year, three straight lines from zero. For 10 million tonnes: "
            "cane 3.4, beet 3.2 and maize 9.8 million hectares.")
def views(c):
    page(c, FULL, 3.3)
    f = Paper(c, (1.6, 10.4), (1.7, 7.3), (0, 10), (0, 10))
    f.bottom([0, 2, 4, 6, 8, 10], "million tonnes of ethene in a year")
    f.left([0, 2, 4, 6, 8, 10], "area in million hectares", grid=True)
    end = {k: 10 * hectares(k) for k in ("cane", "beet", "maize")}
    assert [round(v, 1) for v in end.values()] == [3.4, 3.2, 9.8]
    for k, ink, dash in (("maize", GREY, "solid"), ("cane", STALK, "solid"), ("beet", ROUND, "dashed")):
        c.path([f.at(0, 0), f.at(10, end[k])], color=ink, width=2.0, dash=dash)
    x = f.at(10, 0)[0] + 0.15
    words(c, x, f.at(0, end["maize"])[1], "maize", pos="right", colour=GREY)
    words(c, x, f.at(0, end["cane"])[1] + 0.2, "cane", pos="right", colour=STALK)
    words(c, x, f.at(0, end["beet"])[1] - 0.25, "beet", pos="right", colour=ROUND)
    says(c, 13.2, 0.35, "computed with our round numbers")
