"""F1, Chapter 11, fig:cha-cell-counts. The chances for the number of free ions in the cell."""

from _f1_11 import IONS, LIGHT, MARK
from _f1_11b import CELL, SIGMA, bars

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl


@figure("f1-11-cell-counts", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Bars for 8 to 52 free ions. The highest is 7.5 percent at 28, and 29 is nearly as high. The bars from 20 to 40 are dark and have 94 "
            "percent together. An arrow above them shows the spread of 5.3 to each side of the mean, 28.6.")
def cell_counts(c):
    pl.plot_frame(c, 7, 53, 0, 10, x=r"\text{free ions}", y=r"\text{chance}", yunit=r"\%", xticks=range(10, 51, 10), yticks=(0, 2, 4, 6, 8), grid=False)
    bars(c, [100 * x for x in CELL[8:53]], lambda k: LIGHT if 20 <= k <= 40 else tint(LIGHT, 0.6), first=8)
    assert f"{100 * CELL[28]:.1f}" == "7.5"
    assert round(1 / CELL[29]) == 14 and CELL[0] < 1e-12
    c.segment((IONS, 0), (IONS, 8.4), color=MARK, width=1.0, dash="dashed")
    c.arrow((IONS, 8.4), (IONS + SIGMA, 8.4), color=MARK, width=1.4)
    c.arrow((IONS, 8.4), (IONS - SIGMA, 8.4), color=MARK, width=1.4)
    c.label((IONS + SIGMA, 8.4), r"28.6 \pm 5.3", pos="right", gap=5, color=MARK)
