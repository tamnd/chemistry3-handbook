"""T3, Chapter 1, fig:www-lead-goes-up-and-down. Lead in petrol: four counted points, two round numbers and a climb without a table."""

from _t3 import GONE, GREY, MARK, MASS, page, says, words
from _t3_01 import LEAD, SHORT_TON, graph, rect
from chb.figlib import FULL, figure


@figure("t3-01-lead-goes-up-and-down", size=(FULL, 3.0), kind="graph",
        alt="A graph from 1920 to 2000. A dotted grey line climbs from zero in 1923 to an open square at 181 thousand tonnes in "
            "1973. Filled points stand at 189 in 1975, 128 in 1980, 46 in 1985 and 16 in 1990. An open square stands near zero in "
            "1995. The words we found no table stand beside the dotted line.")
def views(c):
    page(c, FULL, 3.0)
    f = graph(c, (1.3, 1.25, 12.8, 6.35), (1920, 2000), (0, 200), range(1920, 2001, 20), range(0, 201, 50), "", "thousand tonnes of lead in one year")
    f.curve(((1923, 1973), (0, 200 * SHORT_TON)), color=GREY, dash="dotted", width=1.3)
    f.curve(([x for x, _ in LEAD], [y for _, y in LEAD]), color=GONE, width=1.2)
    for x, y in LEAD:
        f.point(x, y, color=GONE, r=2.6)
    for x, y in ((1973, 200 * SHORT_TON), (1995, 2 * SHORT_TON)):
        p = f(x, y)
        rect(c, p[0] - 0.1, p[1] - 0.1, p[0] + 0.1, p[1] + 0.1, MASS, "#FFFFFF", 0.0, 1.2, layer=MARK)
    words(c, *f(1937, 118), ["we found no table", "for these years"], colour=GREY)
    words(c, *f(1978.2, 186), "counted", pos="right", colour=GONE)
    words(c, *f(1970.5, 187), "round number", pos="left", colour=MASS)
    c.arrow(f(1986, 95), f(1985.3, 58), color=GREY, width=0.8)
    words(c, *f(1985.5, 118), ["1985: the limit", "falls to 0.5 g", "in a gallon"], pos="right")
    says(c, 13.2, 0.25, "counted by others")
