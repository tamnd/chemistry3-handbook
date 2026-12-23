"""P3, Chapter 10, fig:mix-diver. The most nitrogen in 1 kg of water at 37 °C against the depth of a dive."""

from _p3 import page
from _p3_10 import WATER, henry, pl

from chb.figlib import WIDE, figure

H = 2.3
SHARE = 0.78                             # of nitrogen in air


def nitrogen(depth):
    """In mmol: 1 bar at the surface and 1 bar more for each 10 m."""
    return 1000 * henry("N2", 37) * SHARE * (1 + depth / 10)


assert [round(nitrogen(d), 2) for d in (0, 30)] == [0.43, 1.71]


@figure("p3-10-diver", size=(WIDE, H), kind="graph",
        alt="Millimoles of nitrogen in 1 kilogram of water at 37 degrees Celsius against the depth in metres. A straight line goes "
            "from 0.43 at the surface to 1.71 at 30 metres.")
def diver(c):
    page(c, WIDE, H)
    f = pl.Frame(c, (0, 40), (0, 2.5), box=(1.1, 0.9, 8.7, 4.8))
    f.axes("", "", "", "", xticks=(0, 10, 20, 30, 40), yticks=(0, 0.5, 1, 1.5, 2, 2.5))
    c.text((1.3, 5.25), "nitrogen, mmol in 1 kg of water", pos="right")
    c.text((4.9, 0.12), "depth, m")
    f.curve(nitrogen, color=WATER)
    for d in (0, 30):
        c.points([f(d, nitrogen(d))], r=2.4, color=WATER)
    c.segment(f(30, 0), f(30, nitrogen(30)), color=WATER, width=0.7, dash="dashed")
    c.text(f(0, nitrogen(0)) + (0.15, -0.05), "at the surface", pos="below right")
    c.text(f(30, nitrogen(30)) + (-0.1, 0.1), "at 30 m", pos="above left")
