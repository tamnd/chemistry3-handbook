"""A1, Chapter 3, fig:std-check-old. The two answers of one litre of base in mol/L, for the check."""

from _a1_03 import BASE, INDICATOR, STRUT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

START, DAY = 100.6, 0.15                 # mmol in one litre, and mmol of carbon dioxide in a day
assert round(1.5 / DAY) == 10


@figure("a1-03-check-old-bottle", size=(FULL, 2.1), aspect="auto", kind="graph",
        alt="Concentration in mol/L against days, from 0 to 30. A flat line at 0.1006 for the indicator near pH 4, and a line that falls by 0.00015 each day for the indicator at pH 8.3.")
def old(c):
    page(c, FULL, 2.1)
    f = ph.Frame(c, (0, 30), (95.5, 101.5), box=(1.7, 1.05, 9.3, 4.8))
    f.axes("", "", "", "", xticks=(0, 5, 10, 15, 20, 25, 30), yticks=(96, 97, 98, 99, 100, 101), yticklabels=("0.096", "0.097", "0.098", "0.099", "0.100", "0.101"), grid=True)
    c.curve(f.pts([0, 30], [START, START]), color=BASE, width=2.2)
    c.curve(f.pts([0, 30], [START, START - 30 * DAY]), color=INDICATOR, width=2.2, dash="dashed")
    c.text(f(30, START) + (0.35, 0), STRUT + "indicator near pH 4", pos="right", color=BASE)
    c.text(f(30, START - 30 * DAY) + (0.35, 0), STRUT + "indicator at pH 8.3", pos="right", color=INDICATOR)
    c.text((1.85, 5.1), STRUT + "found, mol/L", pos="right", color="mutedtext")
    c.text((9.3, 0.28), STRUT + "days without a stopper", pos="left", color="mutedtext")
