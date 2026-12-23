"""A1, Chapter 9, fig:grv-atomic-mass. The molar mass of silver in the tables from 1905 to today."""

from _a1_09 import ANALYTE, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.9
# year, value, uncertainty (None: the source gives none), words; from the book of 1905 and the history of silver at CIAAW
ROWS = ((1905, 107.930, None), (1961, 107.870, 0.003), (1967, 107.868, 0.001), (1981, 107.8682, 0.0003), (1985, 107.8682, 0.0002))


@figure("a1-09-atomic-mass-in-time", size=(FULL, H), aspect="auto", kind="graph",
        alt="The molar mass of silver against the year. In 1905 the value in use was 107.930, a ring without a bar. In 1961 it is 107.870 with a bar of 0.003, in 1967 107.868 with a bar of 0.001. From 1981 on it is 107.8682 with "
            "a bar smaller than the point, and a line runs from there to today.")
def years(c):
    page(c, FULL, H)
    f = ph.Frame(c, (1900, 2030), (107.86, 107.94), box=(1.45, 1.0, 13.0, 6.4))
    f.axes("", "", "", "", xticks=(1900, 1925, 1950, 1975, 2000, 2025), yticks=(107.86, 107.88, 107.90, 107.92, 107.94), yticklabels=("107.86", "107.88", "107.90", "107.92", "107.94"), grid=True)
    c.text((1.5, 6.95), STRUT + "molar mass of silver, g/mol", pos="right", color="mutedtext")
    c.text((7.2, 0.3), STRUT + "year", color="mutedtext")
    way = [f(1961, ROWS[1][1]), f(1967, ROWS[1][1]), f(1967, ROWS[2][1]), f(1981, ROWS[2][1]), f(1981, ROWS[3][1]), f(2026, ROWS[4][1])]
    c.path(way, color=ANALYTE, width=1.2)
    for year, m, u in ROWS:
        p = f(year, m)
        if u:
            a, b = f(year, m - u), f(year, m + u)
            c.segment(a, b, color=ANALYTE, width=1.5)
            if u > 0.0009:
                for q in (a, b):
                    c.segment((q[0] - 0.09, q[1]), (q[0] + 0.09, q[1]), color=ANALYTE, width=1.3)
        c.circle(p, 0.11, n=24, fill=ANALYTE if u else "white", color=ANALYTE, width=1.4)
    c.text((f(1905, 0)[0] + 0.25, f(1905, 107.930)[1]), STRUT + "107.930, in use in 1905", pos="right")
    c.text((f(1961, 0)[0], f(1961, 107.8755)[1] + 0.1), STRUT + "107.870(3)", pos="left")
    c.text((f(1985, 0)[0] + 0.1, f(1985, 107.8682)[1] + 0.42), STRUT + "107.8682(2), since 1985", pos="right")
