"""F2, Chapter 14, fig:emg-by-year. The incidents of data/F2/csb-lab-incidents by year, and in how many nobody was hurt."""

import csv
import pathlib

from _f2_14 import BAD, GOOD, STEEL, tint, words

from chb.figlib import FULL, figure

HERE = pathlib.Path(__file__).resolve().parents[2]
ROWS = [(int(r["year"]), int(r["dead"]) + int(r["injured"])) for r in csv.DictReader((HERE / "data/F2/csb-lab-incidents/extract/incidents.csv").open(encoding="utf-8"))]
ALL = {y: sum(a == y for a, _ in ROWS) for y in range(2001, 2019)}
FREE = {y: sum(a == y and n == 0 for a, n in ROWS) for y in range(2001, 2019)}
assert [ALL[y] for y in range(2006, 2012)] == [39, 44, 38, 5, 5, 37]
assert (sum(FREE[y] for y in (2006, 2007, 2008)), sum(ALL[y] for y in (2006, 2007, 2008))) == (59, 121)
assert (sum(FREE[y] for y in range(2011, 2019)), sum(ALL[y] for y in range(2011, 2019))) == (13, 121)


@figure("f2-14-how-a-list-is-made", size=(FULL, 2.35), kind="graph",
        alt="Bars for the years 2001 to 2018. Until 2005 there are 0 to 4 incidents in a year. 2006 to 2008 have 39, 44 and 38, and about half of each bar is dark: nobody hurt. 2009 and 2010 have 5 each. 2011 has 37, and then the bars fall to 2 in 2017 and 10 in 2018; their dark parts are small.")
def years(c):
    c.view(0, 13.4, 0, 5.94)
    x0, base, w, u = 0.95, 0.75, 0.68, 0.095
    c.path([(x0, base + 4.6), (x0, base), (x0 + 18 * w + 0.15, base)], width=1.0)
    for k in (0, 10, 20, 30, 40):
        c.segment((x0 - 0.1, base + k * u), (x0, base + k * u), width=0.8)
        words(c, x0 - 0.2, base + k * u, str(k), pos="left")
    for i, y in enumerate(range(2001, 2019)):
        a, b = x0 + 0.12 + i * w, x0 + (i + 1) * w - 0.08
        if ALL[y]:
            c.polygon([(a, base), (b, base), (b, base + ALL[y] * u), (a, base + ALL[y] * u)], fill=tint(BAD, 0.6), color=None)
        if FREE[y]:
            c.polygon([(a, base), (b, base), (b, base + FREE[y] * u), (a, base + FREE[y] * u)], fill=GOOD, color=None)
        words(c, (a + b) / 2, base + ALL[y] * u + 0.2, str(ALL[y]), size="scriptsize")
        words(c, (a + b) / 2, base - 0.27, str(y), size="scriptsize", color=STEEL)
    words(c, x0 + 0.2, base + 4.75, "incidents of the list in the year", pos="right")
    for y, colour, text in ((4.55, tint(BAD, 0.6), "somebody hurt or dead"), (4.05, GOOD, "nobody hurt")):
        c.polygon([(8.9, y - 0.14), (9.2, y - 0.14), (9.2, y + 0.14), (8.9, y + 0.14)], fill=colour, color=None)
        words(c, 9.35, y, text, pos="right")
