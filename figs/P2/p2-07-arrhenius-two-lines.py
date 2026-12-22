"""P2, Chapter 7, fig:cat-arrhenius-two-lines. Peroxide in water: on a steel wall and by itself, and where the lines cross."""

import math

from _p2_07 import MARK, PEROXIDE, R, STEEL_EA, WATER_EA, ZERO_C

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

A_STEEL, A_ALONE = 2e5, 4e13                           # 1/s: measured from 100 to 280 °C (lin1991); a guess, that of N2O5
CROSS = (WATER_EA - STEEL_EA) / (R * math.log(A_ALONE / A_STEEL))    # K
assert round(CROSS - ZERO_C, -1) == 660


def k(a, ea, x):
    """The power of ten of the rate constant at 1000/T = x."""
    return math.log10(a) - ea * x / (1000 * R * math.log(10))


@figure("p2-07-arrhenius-two-lines", size=(WIDE, 3.1), aspect="auto", kind="graph",
        alt="A graph of the rate constant on a log axis against 1000 divided by the temperature in kelvin. A flat line belongs "
            "to steel and has a thick part from 280 to 100 degrees Celsius, where it was measured. A steep dashed line "
            "belongs to the molecules that break by themselves. The two lines cross at the left, near 660 degrees Celsius.")
def arrhenius_two_lines(c):
    ks = (0, -5, -10, -15, -20, -25)
    pl.plot_frame(c, 0.9, 3.5, -25.5, 4, x="1000/T", y="k", xunit="K^{-1}", yunit="s^{-1}", xticks=(1.0, 1.5, 2.0, 2.5, 3.0, 3.5),
                  yticks=ks, yticklabels=["1" if q == 0 else f"10^{{{q}}}" for q in ks])
    c.segment(*((x, k(A_STEEL, STEEL_EA, x)) for x in (0.92, 3.48)), color=MARK, width=0.9)
    warm = [1000 / (t + ZERO_C) for t in (280, 100)]
    c.segment(*((x, k(A_STEEL, STEEL_EA, x)) for x in warm), color=MARK, width=2.6)
    c.segment(*((x, k(A_ALONE, WATER_EA, x)) for x in (0.92, 3.48)), color=PEROXIDE, width=1.3, dash="dashed")
    x = 1000 / CROSS
    c.point((x, k(A_STEEL, STEEL_EA, x)), color="ink", r=2.6)
    c.text((x, k(A_STEEL, STEEL_EA, x)), "660 °C", pos="above right", gap=5)
    c.text((2.45, k(A_STEEL, STEEL_EA, 2.45)), "on a steel wall", pos="above right", color=MARK, gap=4)
    c.text((2.0, k(A_ALONE, WATER_EA, 2.0)), "by itself", pos="below left", color=PEROXIDE, gap=4)
