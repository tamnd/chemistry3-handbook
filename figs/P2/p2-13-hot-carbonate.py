"""P2, Chapter 13, fig:sea-hot-carbonate. Total carbon goes up and carbonate goes down in the same water."""

from _p2_13 import CARB, MARK, YEARS, column, line

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

TOTAL, ION = column("total_carbon"), column("carbonate")
T, T0, _, _ = line(YEARS, TOTAL)
C, C0, _, _ = line(YEARS, ION)
assert round(T, 2) == 1.11 and round(C, 2) == -0.59
assert round(T0 + T * 2023.99) == 2004 and round(C0 + C * 2023.99) == 219


@figure("p2-13-hot-carbonate", size=(FULL, 2.8), kind="graph", aspect="auto",
        alt="Two graphs with the years 1988 to 2024 across. Left: the total carbon rises from about 1965 to 2004 micromoles for a "
            "kilogram. Right: the carbonate falls from about 240 to 219.")
def hot_carbonate(c):
    for box, y, ticks, data, at, slope, name, col, words in (
            ((1.3, 0.4, 6.6, 4.7), (1910, 2050), (1920, 1960, 2000, 2040), TOTAL, T0, T, "C_\\mathrm{T}", MARK, "all the carbon"),
            ((8.8, 0.4, 14.1, 4.7), (192, 260), (200, 220, 240, 260), ION, C0, C, "[\\mathrm{CO_3^{2-}}]", CARB, "the carbonate")):
        f = pl.Frame(c, (1986, 2026), y, box=box)
        f.axes("", name, yunit="µmol/kg", xticks=(1990, 2000, 2010, 2020), yticks=ticks)
        c.points(f.pts(YEARS, data), color=col, r=1.2)
        f.curve(lambda x, a=at, b=slope: a + b * x, 1988, 2024.5, color="ink", width=1.5)
        c.text((box[0] + 0.2, box[1] + 0.2), words, pos="right", gap=0, color=col)
