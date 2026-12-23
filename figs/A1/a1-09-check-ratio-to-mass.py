"""A1, Chapter 9, fig:grv-check-ratio. The molar mass of chlorine against the mass of silver chloride from 100 g of silver."""

from _a1_09 import ANALYTE, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.85
SILVER = 107.8682


def chlorine(ratio):
    return (ratio / 100 - 1) * SILVER


assert (round(chlorine(132.850), 3), round(chlorine(132.8667), 3)) == (35.435, 35.453)


@figure("a1-09-check-ratio-to-mass", size=(0.85 * FULL, H), aspect="auto", kind="graph",
        alt="A straight line on a fine grid. The ratio runs from 132.70 to 132.90 grams of silver chloride from 100 grams of silver, and the molar mass of chlorine goes from about 35.27 to about 35.49 grams per mole.")
def line(c):
    page(c, 0.85 * FULL, H)
    f = ph.Frame(c, (132.70, 132.90), (35.26, 35.50), box=(1.4, 1.1, 10.9, 6.4))
    for k in range(21):
        x = 132.70 + 0.01 * k
        c.segment(f(x, 35.26), f(x, 35.50), color="light", width=0.8 if k % 5 == 0 else 0.35)
    for k in range(25):
        y = 35.26 + 0.01 * k
        c.segment(f(132.70, y), f(132.90, y), color="light", width=0.8 if k % 4 == 0 else 0.35)
    f.axes("", "", "", "", xticks=(132.70, 132.75, 132.80, 132.85, 132.90), yticks=(35.26, 35.30, 35.34, 35.38, 35.42, 35.46, 35.50), xticklabels=("132.70", "132.75", "132.80", "132.85", "132.90"),
           yticklabels=("35.26", "35.30", "35.34", "35.38", "35.42", "35.46", "35.50"), grid=False)
    c.text((1.5, 6.9), STRUT + "molar mass of chlorine, g/mol", pos="right", color="mutedtext")
    c.text((6.15, 0.3), STRUT + "g of silver chloride from 100 g of silver", color="mutedtext")
    f.curve(chlorine, 132.70, 132.90, color=ANALYTE, width=1.9)
