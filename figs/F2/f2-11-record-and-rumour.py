"""F2, Chapter 11, fig:air-record. Dates of one case in the signed record and on a page of a free encyclopedia, read on 23 December 2026."""

from _f2_11 import GOOD, HOT, table

from chb.figlib import FULL, figure

ROWS = [("the fire", "29 December 2008", "29 December 2008"), ("the penalty", r"31\,875 dollars, 2009", r"31\,875 dollars, 2009"), ("the charges", "27 December 2011", "2012"),
        ("the flask that burst", ("22 December 2008, and in its", "own list 23 December"), "no word")]


@figure("f2-11-record-and-rumour", size=(FULL, 1.95), kind="graph",
        alt="A table with four rows and two sources, the official papers and a page of an encyclopedia. The fire: 29 December 2008 in both. The penalty: 31 875 dollars in 2009 in both. The charges: 27 December 2011 in the "
            "official papers, 2012 on the page. The flask that burst: 22 December 2008 in the report, and 23 December in its own list; no word on the page.")
def record(c):
    c.view(0, 13.4, 0, 4.93)
    table(c, (0.55, 4.3, 9.7), ("what", "the official papers", "the page on the web"), ROWS, 13.4, 4.88, step=1.0, marks=(0.25, (GOOD, GOOD, HOT, HOT)))
