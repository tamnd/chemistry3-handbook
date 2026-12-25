"""F6, Chapter 12, fig:brd-law-line. Ninety-eight years of texts, with the two wars under the line."""

from _f6_12 import ARMY, FULL, GREY, SOURCE, card, figure, page, rect, say, tint

DATES = ((1899.6, 1.25, 1, ["29 July 1899", "The Hague"]), (1907.8, 2.75, -1, ["1907", "The Hague"]), (1919.5, 4.05, 1, ["28 June 1919", "Versailles"]), (1925.5, 5.55, -1, ["17 June 1925", "Geneva"]),
         (1993.0, 9.6, 1, ["13 January 1993", "Paris"]), (1997.3, 12.05, -1, ["29 April 1997", "in force"]))


@figure("f6-12-law-line", size=(FULL, 2.1), aspect="auto", kind="story",
        alt="A line of time from 1895 to 2000. Cards: 29 July 1899, The Hague; 1907, The Hague; 28 June 1919, Versailles; 17 June 1925, Geneva; 13 January 1993, Paris; 29 April 1997, in force. Two dark red bars on the line mark the wars of 1914 to 1918 and 1939 to 1945.")
def line(c):
    page(c, FULL, 2.1)
    at = lambda y: 0.3 + (y - 1895) * 12.7 / 105
    y0 = 2.75
    c.path([(0.2, y0), (13.35, y0)], color=GREY, width=1.2, arrow="->")
    for a, b in ((1914.6, 1918.9), (1939.7, 1945.7)):
        rect(c, at(a), y0 - 0.42, at(b), y0 - 0.06, ARMY, tint(ARMY, 0.55), 0.9)
    say(c, at(1948), y0 - 0.3, "the two wars", pos="right", color=ARMY)
    for y in (1960, 1980):
        c.segment((at(y), y0 - 0.08), (at(y), y0 + 0.08), color=GREY, width=1.0)
        say(c, at(y), y0 + 0.32, str(y), color=GREY)
    for t, x, side, words in DATES:
        y = 4.4 if side > 0 else 0.7
        low, high = card(c, x, y, 2.5 if t < 1990 else 2.7, words, SOURCE)
        c.path([(x, low), (at(t), y0)] if side > 0 else [(x, high), (at(t), y0 - 0.55), (at(t), y0)], color=SOURCE, width=1.1)
        c.circle((at(t), y0), 0.1, n=30, color=SOURCE, fill=SOURCE, width=0.6)
