"""A2, Chapter 13, fig:wrg-timeline. The papers on hexacyclinol from 2002 to 2012, above and below one line."""

from _a2_13 import A, B, FULL, OUT, STRUT, box, figure, page


@figure("a2-13-affair-timeline", size=(FULL, 3.3), aspect="auto", kind="story",
        alt="A line with the years 2002 to 2012. Above it stand three boxes: 2002, the old structure is printed; February 2006, a "
            "synthesis of it is reported; November 2012, this paper is withdrawn. Below it stand four boxes: June 2006, the "
            "computed lines do not fit and a new structure is proposed; August 2006, the new structure is made; 2009, computed "
            "again; 2010, a crystal shows the new structure.")
def affair_timeline(c):
    page(c, FULL, 3.3)
    x = lambda year: 0.9 + 1.07 * (year - 2002)
    c.arrow((0.2, 4.1), (13.35, 4.1), color="ink", width=1.4)
    for y in range(2002, 2014):
        c.segment((x(y), 4.0), (x(y), 4.2), color="ink", width=0.9)
    for y in (2002, 2004, 2006, 2008, 2010, 2012):
        c.text((x(y), 4.5 if y == 2010 else 3.72), STRUT + str(y), size="footnotesize")
    c.text((0.05, 8.05), STRUT + "for the old structure", pos="right", gap=0, color=B)
    c.text((0.05, 0.3), STRUT + "for the new structure", pos="right", gap=0, color=A)
    up = ((2002.7, 1.65, 6.4, 2.9, ["2002", "the old structure", "is printed"]), (2006.12, 5.4, 6.4, 3.5, ["February 2006", "a synthesis of it", "is reported"]),
          (2012.87, 11.65, 6.4, 3.4, ["November 2012", "this paper", "is withdrawn"]))
    down = ((2006.47, 2.0, 1.65, 3.7, ["June 2006", "its computed lines", "miss, a new one fits"]), (2006.63, 5.6, 1.65, 3.0, ["August 2006", "the new structure", "is made"]),
            (2009.3, 8.75, 1.65, 2.8, ["2009", "both computed", "once more"]), (2010.05, 11.9, 1.65, 2.9, ["2010", "a crystal shows", "the new one"]))
    for ink, side, rows in ((B, 1, up), (A, -1, down)):
        for year, at, y, w, words in rows:
            edge = y - side * 0.8
            c.path([(x(year), 4.1), (x(year), 4.1 + side * 0.75), (at, edge)], color=ink, width=0.9)
            c.circle((x(year), 4.1), 0.09, color=ink, fill=ink)
            out = year > 2012
            box(c, at, y, w, 1.6, words, OUT if out else ink)
