"""T3, Chapter 4, fig:svt-history. From one sheet on one wall to one list for many."""

from _t3 import GREY, ROUND, page, words

from chb.figlib import figure


@figure("t3-04-history-guides", size=(5.3, 2.8), kind="story",
     alt="A line of time. 1999: one sheet with 35 liquids. 2008 and 2013: more sheets, each from another firm. 2014: the sheets lie side by side and lead to one list with six fields.")
def history(c):
    page(c, 5.3, 2.8)
    c.arrow((0.4, 1.7), (13.1, 1.7), color=GREY, width=1.2)

    def paper(x, y, w=1.1, h=1.5, rows=5, ink=GREY):
        c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], fill="white", color=ink, width=1.0)
        for k in range(rows):
            v = y + h * (k + 1) / (rows + 1)
            c.segment((x - 0.35 * w, v), (x + 0.35 * w, v), color=ink, width=0.7)

    for x, year in ((1.6, "1999"), (5.2, "2008"), (7.7, "2013"), (11.4, "2014")):
        c.segment((x, 1.6), (x, 1.8), color=GREY, width=1.2)
        words(c, x, 1.25, year)
    paper(1.6, 2.5)
    words(c, 1.6, 4.6, ["one firm,", "35 liquids"])
    paper(5.2, 2.5)
    paper(7.45, 2.5)
    paper(7.95, 2.7)
    words(c, 6.45, 4.85, "each firm its own")
    paper(11.4, 2.5, 2.0, 2.5, 6, ROUND)
    c.arrow((8.8, 3.3), (10.1, 3.3), color=ROUND, width=1.4)
    words(c, 11.4, 5.75, ["one list, six fields"], colour=ROUND)
    words(c, 11.4, 0.7, "for many", colour="mutedtext")
    words(c, 1.6, 0.7, "for one wall", colour="mutedtext")
