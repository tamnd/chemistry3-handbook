"""S15, Chapter 10, fig:lit-lab-eggshell-table. The table of the lab with an invented run."""

from _s15 import MARK, page, table
from _s15_10 import MASS, VM, words

from chb.figlib import FULL, figure

assert round(1.23 - 0.42, 2) == 0.81 and f"{0.81 / MASS['CO2']:.3g}" == "0.0184" and f"{0.0184 * 100.1:.3g}" == "1.84" and f"{0.0184 * VM:.2g}" == "0.46"


@figure("s15-10-lab-eggshell-table", size=(FULL, 2.75), kind="drawing",
        alt="A table with rows for the shell, the loss of the shell cup and the pour cup together, the loss of the blank cup, the gas, the moles of gas, the calcium carbonate, the percent of the shell, and the litres. The invented run has 2.00 g, 1.23 g, 0.42 g, 0.81 g, 0.0184 mol, 1.84 g, 92 percent and 0.46 L. The last column is empty.")
def draw(c):
    page(c, FULL, 2.75)
    L = lambda t: (lambda c, x, y: words(c, x - 3.4, y, t, pos="right", gap=0))
    rows = [(L("shell"), "2.00 g"), (L("loss of shell cup and pour cup"), "1.23 g"), (L("loss of blank cup"), "0.42 g"), (L("gas: the difference"), "0.81 g"),
            (L("moles of gas"), "0.0184 mol"), (L("calcium carbonate"), "1.84 g"), (L("part of the shell"), "92 percent"), (L("gas at 25 °C and 1 bar"), "0.46 L")]
    table(c, 0.25, 6.7, [7.2, 3.0, 2.75], [[a, b, None] for a, b in rows], heads=["", "invented run", "your run"], high=0.73, colours=[None, None, None, MARK, None, None, MARK, None])
    for x in (7.45, 10.45):
        c.segment((x, 6.7), (x, 0.31), color="muted", width=0.5)
