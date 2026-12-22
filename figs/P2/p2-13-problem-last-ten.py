"""P2, Chapter 13, for exr:sea-last-ten. Yearly means of the carbon dioxide in the water near Hawaii, 2014 to 2023."""

from _p2_13 import GAS, HOT, MARK, YEARS, column, line

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

GIVEN = (372.0, 375.5, 371.3, 376.2, 377.7, 387.9, 385.9, 385.0, 401.8, 406.3)      # the table of the problem
MEANS = []
for year in range(2014, 2024):
    values = [float(r["pco2_uatm"]) for r in HOT if int(float(r["year"])) == year]
    MEANS.append(sum(values) / len(values))
assert tuple(round(m, 1) for m in MEANS) == GIVEN
SLOPE, HEIGHT = line(YEARS, column("pco2_uatm"))[:2]
assert round(SLOPE, 1) == 2.0


@figure("p2-13-problem-last-ten", size=(FULL, 2.4), kind="graph", aspect="auto",
        alt="Ten dots for the years 2014 to 2023. They rise from 372 to 406 microatmospheres, flat at first and steeper at the end. A "
            "dashed line with the slope of all 35 years is flatter than the dots.")
def problem_last_ten(c):
    f = pl.Frame(c, (2013.4, 2023.6), (365, 410), box=(1.2, 0.6, 12.8, 4.5))
    f.axes("\\text{year}", "\\text{carbon dioxide}", yunit="µatm", xticks=range(2014, 2024, 2), yticks=range(370, 411, 10))
    at = lambda t: HEIGHT + SLOPE * (t + 0.5)
    c.segment(f(2013.4, at(2013.4)), f(2023.6, at(2023.6)), color=MARK, width=1.2, dash="dashed")
    c.points([f(y, v) for y, v in zip(range(2014, 2024), GIVEN)], color=GAS, r=3)
    c.text(f(2023.6, at(2023.6) - 5.5), "slope of 35 years", pos="left", gap=0, color=MARK)
