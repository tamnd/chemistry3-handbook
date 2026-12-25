"""F6, Chapter 12, fig:brd-roads-by-year. Six days of the works on the Rhine. The moving figure is interactive/brd-two-roads."""

from _f6_12 import ARMY, FIELD, FULL, GREY, SOURCE, card, figure, page, say, when

# year with its month as a part, first line, other lines, colour, middle of the card, above or below the line
DAYS = ((1913.69, "Sept 1913", ("the works starts,", "all for the field"), FIELD, 1.55, 1), (1914.71, "Sept 1914", ("a promise to", "the High Command"), SOURCE, 2.95, -1), (1915.37, "May 1915", ("saltpetre from", "the works"), ARMY, 5.35, 1),
        (1916.5, "1916", ("a second works", "begins to run"), SOURCE, 6.85, -1), (1918.86, "Nov 1918", ("the war", "ends"), GREY, 9.55, 1), (1919.86, "Nov 1919", ("the works", "may go on"), FIELD, 11.9, -1))


@figure("f6-12-two-roads-by-year", size=(FULL, 2.35), aspect="auto", kind="story",
        alt="A line of time from 1913 to 1920 with six cards. September 1913: the works starts, all for the field. September 1914: a promise to the High Command. May 1915: saltpetre from the works. 1916: a second works begins to run. November 1918: the war ends. November 1919: the works may go on.")
def by_year(c):
    page(c, FULL, 2.35)
    at = when(c, 0.6, 12.8, 2.98, 1913, 1920, (), over=0.3)
    for y in range(1913, 1921):
        c.segment((at(y), 2.89), (at(y), 3.07), color=GREY, width=1.0)
        if y < 1920:
            say(c, at(y + 0.27), 2.72, str(y), color=GREY)
    for t, first, rest, colour, x, side in DAYS:
        y = 4.95 if side > 0 else 0.95
        low, high = card(c, x, y, 2.9, [first, *rest], colour)
        c.path([(at(t), 2.98), (x, low if side > 0 else high)], color=colour, width=1.1)
        c.circle((at(t), 2.98), 0.1, n=30, color=colour, fill=colour, width=0.6)
