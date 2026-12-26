"""F6, Chapter 12, fig:brd-check-law. Five texts with their years, and the day of the attack."""

from _f6_12 import ARMY, FULL, GREY, SOURCE, figure, page, say

TEXTS = ((1899, "The Hague, declaration on gases"), (1907, "The Hague, treaty on war on land"), (1919, "Versailles"), (1925, "Geneva, protocol"), (1993, "Paris, convention"))


@figure("f6-12-check-law", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="A line of time from 1895 to 2000. Five bars start at 1899, 1907, 1919, 1925 and 1993, each with the name of a text, and go on to the right. A dark red line marks 22 April 1915.")
def law(c):
    page(c, FULL, 2.1)
    at = lambda y: 0.3 + (y - 1895) * 12.7 / 105
    c.path([(0.2, 0.85), (13.3, 0.85)], color=GREY, width=1.1, arrow="->")
    for y in (1900, 1920, 1940, 1960, 1980, 2000):
        c.segment((at(y), 0.76), (at(y), 0.94), color=GREY, width=1.0)
        say(c, at(y), 0.5, str(y), color=GREY)
    c.segment((at(1915.31), 0.85), (at(1915.31), 5.0), color=ARMY, width=1.5, dash="dashed")
    say(c, at(1915.31) - 0.15, 4.95, "22 April 1915", pos="left", color=ARMY)
    for k, (y, name) in enumerate(TEXTS):
        v = 4.42 - 0.72 * k
        c.path([(at(y), v), (13.2, v)], color=SOURCE, width=2.0, arrow="->")
        c.circle((at(y), v), 0.1, n=30, color=SOURCE, fill=SOURCE, width=0.6)
        if y < 1990:
            say(c, at(max(y, 1916.5)) + 0.25, v + 0.27, f"{y}  {name}", pos="right")
        else:
            say(c, at(y) - 0.2, v, f"{y}  {name}", pos="left")
