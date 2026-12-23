"""P3, Chapter 10, fig:mix-table-of-1900. Eleven mixtures of chloroform and acetone as bars of pressure."""

from _p3 import page
from _p3_10 import ELEVEN, FIRST, P_ACETONE, P_CHLOROFORM, SECOND, pl, tint

from chb.figlib import FULL, figure

H = 2.9
ROWS = [(0.0, 0.0, 344.5, 344.5), *ELEVEN, (1.0, 293.1, 0.0, 293.1)]


@figure("p3-10-table-of-1900", size=(FULL, H), kind="graph",
        alt="Thirteen bars, from pure acetone to pure chloroform. The lower part of each bar is the pressure of chloroform and the "
            "upper part the pressure of acetone. The bars fall from 344.5 to 248 millimetres of mercury and rise again to 293.1. A row of "
            "dots shows Raoult's law. In the middle the dots stand about 70 above the bars.")
def table_of_1900(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 13), (0, 400), box=(1.2, 1.35, 10.5, 6.5))
    f.axes("", "p", "", "mmHg", xticks=(), yticks=(0, 100, 200, 300, 400), over=(0.2, 0.25))
    for k, (x, a, b, _) in enumerate(ROWS):
        for low, high, colour in ((0, a, FIRST), (a, a + b, SECOND)):
            if high - low > 1:
                c.polygon([f(k + 0.18, low), f(k + 0.82, low), f(k + 0.82, high), f(k + 0.18, high)], fill=tint(colour, 0.55), color=colour, width=0.6)
        c.points([f(k + 0.5, x * P_CHLOROFORM + (1 - x) * P_ACETONE)], r=2.0, color="ink")
        c.text(f(k + 0.5, 0) + (0, -0.28), f"{x:.2f}" if 0 < x < 1 else f"{x:.0f}", size="footnotesize")
    c.text((5.85, 0.35), "mole fraction of chloroform in the liquid")
    c.text((10.75, 5.3), "Raoult's law", pos="right")
    c.points([(10.66, 5.3)], r=2.0, color="ink")
    c.text((10.6, 3.9), "acetone", pos="right", color=SECOND)
    c.text((10.6, 2.5), "chloroform", pos="right", color=FIRST)
