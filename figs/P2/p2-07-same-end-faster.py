"""P2, Chapter 7, fig:cat-same-end-faster. Oxygen from 20 mL of peroxide against time, with one and with two parts of yeast."""

import math

from _p2_07 import MARK, PEROXIDE, YEAST

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

PEROXIDE_MOL = 20.0 * 0.030 / 34.01                    # mol of H2O2 in 20 g of a 3.0 percent solution
MOLAR = 0.082057 * 293.15                              # L/mol, a gas at 20 °C and 1 atm
END = 1000 * MOLAR * PEROXIDE_MOL / 2                  # mL of O2
HALF = 20.0                                            # s, chosen for one part of yeast
assert round(PEROXIDE_MOL * 1000, 1) == 17.6 and round(END, -1) == 210


def oxygen(t, half):
    return END * (1 - math.exp(-math.log(2) * t / half))


@figure("p2-07-same-end-faster", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="A graph of the volume of oxygen against time. With one part of yeast the curve rises to half of 210 millilitres "
            "in 20 seconds, with two parts in 10 seconds. Both level off at 210 millilitres. Without yeast the line stays "
            "at zero.")
def same_end_faster(c):
    pl.plot_frame(c, 0, 120, 0, 240, x="t", y="V", xunit="s", yunit="mL", xticks=(0, 20, 40, 60, 80, 100, 120),
                  yticks=(0, 50, 100, 150, 200))
    c.segment((0, END), (120, END), color=MARK, width=0.8, dash="dashed")
    c.text((2, END), "all the oxygen that is in it", pos="above right", color=MARK, gap=3)
    for half, dash, words, at, pos in ((HALF / 2, "dashed", "twice the yeast", 14, "left"),
                                       (HALF, "solid", "one part of yeast", 34, "below right")):
        c.curve([(t, oxygen(t, half)) for t in (0.5 * i for i in range(241))], color=YEAST, width=1.5, dash=dash)
        c.point((half, END / 2), color=YEAST, r=2.6)
        if pos != "left":
            c.text((at, oxygen(at, half)), words, pos=pos, color=YEAST, gap=4)
        else:
            c.text((1.5, 187), "twice", pos="right", color=YEAST, gap=0)
            c.text((1.5, 167), "the yeast", pos="right", color=YEAST, gap=0)
    c.segment((0, 0), (120, 0), color=PEROXIDE, width=2.4)
    c.text((95, 0), "no yeast", pos="above", color=PEROXIDE, gap=4)
