"""S13, Chapter 4, fig:iso-problem-read-spectrum. A problem: read the masses and the shares of gallium from the bars."""

from _s13 import page
from _s13_04 import ISO, bars

from chb.figlib import FULL, figure

assert [round(s) for *_, s in ISO["Ga"]] == [60, 40]


@figure("s13-04-problem-read-spectrum", size=(FULL, 2.2), kind="graph",
        alt="A mass spectrum from 68 to 72 u with lines at 25, 50, 75 and 100 percent. One bar stands a little below 69 and is 60 percent high, the "
            "other a little below 71 and is 40 percent high. No number stands over the bars.")
def read(c):
    page(c, FULL, 2.2)
    bars(c, "Ga", (2.4, 1.2, 12.0, 4.6), 68, 72, range(68, 73), labels=False, w=0.5)
    c.text((2.4, 5.1), "share of the atoms, percent", pos="right", gap=0)
