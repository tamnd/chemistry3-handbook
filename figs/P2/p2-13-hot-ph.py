"""P2, Chapter 13, fig:sea-hot-ph. The line through 339 values of the pH, and what is left when the line is taken away."""

from _p2_13 import ACID, MARK, YEARS, column, line, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as pl

PH = column("ph")
SLOPE, AT0, ERR, REST = line(YEARS, PH)
SPREAD = (sum(e * e for e in REST) / 337) ** 0.5
assert round(SLOPE, 5) == -0.00192 and round(ERR, 5) == 0.00008 and round(SPREAD, 3) == 0.014


@figure("p2-13-hot-ph", size=(FULL, 3.6), kind="graph", aspect="auto",
        alt="Two graphs with the years 1988 to 2024 across. Above: 339 values of the pH between 8.00 and 8.15 and a line through them "
            "that falls from 8.12 to 8.05. Below: the distance of each point from the line. The points fill a band around zero from "
            "minus 0.04 to 0.04 for all the years.")
def hot_ph(c):
    f = pl.Frame(c, (1986, 2026), (7.98, 8.16), box=(1.4, 3.4, 13.2, 6.9))
    f.axes("", "\\mathrm{pH}", xticks=(1990, 2000, 2010, 2020), yticks=(8.00, 8.05, 8.10, 8.15))
    c.points(f.pts(YEARS, PH), color=MARK, r=1.4)
    f.curve(lambda x: AT0 + SLOPE * x, 1987.5, 2025, color=ACID, width=1.6)
    c.text(f(2013, 8.132), "the line falls 0.0019 in a year", pos="center", color=ACID)
    g = pl.Frame(c, (1986, 2026), (-0.05, 0.05), box=(1.4, 0, 13.2, 2.2))
    a, b = g(1986, -SPREAD), g(2026, SPREAD)
    c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, color=None, fill=tint(ACID, 0.85), layer=BACK)
    g.axes("\\text{year}", "\\text{distance from the line}", xticks=(1990, 2000, 2010, 2020), yticks=(-0.04, 0, 0.04))
    c.segment(g(1986, 0), g(2026, 0), color=ACID, width=1.2)
    c.points(g.pts(YEARS, REST), color=MARK, r=1.4)
