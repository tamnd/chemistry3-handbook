"""T2, Chapter 7, fig:hxr-history-pinch. Four dates of the pinch on a line of time."""

from _t2_07 import FULL, GREY, HEAT, MARK, STILL, arrow, figure, page, words


@figure("t2-07-history-pinch", size=(FULL, 2.7), kind="story",
        alt="A line of time from 1970 to 1985 with four marks. 1971: a thesis by Edward Hohmann. 1977: Bodo Linnhoff and John Flower in Leeds. After that a chemical company tries it. "
            "1983: a paper with the name of the method.")
def views(c):
    page(c, FULL, 2.7)
    at = lambda year: 1.2 + 0.78 * (year - 1970)                    # noqa: E731
    c.arrow((0.7, 3.3), (13.4, 3.3), color="ink", width=1.4)
    for year in (1970, 1975, 1980, 1985):
        c.segment((at(year), 3.18), (at(year), 3.42), color="ink", width=0.9)
        words(c, at(year), 2.85 if year != 1985 else 2.85, str(year), colour="mutedtext")
    for year, up, lines_ in ((1971, True, ["1971, Edward Hohmann:", "the least heat is known", "before the network"]),
                             (1977, False, ["1977, Bodo Linnhoff and", "John Flower in Leeds:", "one temperature cuts", "a plant in two"]),
                             (1983, True, ["1983, a paper has", "the name of the method", "in its title"])):
        c.circle((at(year), 3.3), 0.13, fill=HEAT, color=HEAT, width=0.5, layer=MARK)
        c.segment((at(year), 3.3), (at(year), 4.5 if up else 2.1), color=GREY, width=0.7)
        words(c, max(at(year), 2.6), 5.15 if up else 1.25, lines_)
    c.path([(at(1978), 3.62), (at(1982), 3.62)], color=STILL, width=3.0)
    words(c, at(1979.4), 4.05, "a chemical company tries it", colour=STILL)
