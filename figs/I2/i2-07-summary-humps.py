"""I2, Chapter 7, fig:hmp-summary. The number of d electrons, the stabilization, and what follows from it."""

from _i2_07 import RIGHT, WRONG, page, table
from chb.figlib import FULL, figure


@figure("i2-07-summary-humps", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A table of the d electrons with high spin. 0, 5 and 10: stabilization 0, on the line, no gain in either hole. 1 and 6: 0.4. 2 and 7: 0.8. 3 and 8: 1.2, top of a hump, the hole with six. 4 and 9: 0.6, two neighbours go away.")
def summary_humps(c):
    page(c, FULL, 3.0)
    rows = (("0, 5, 10", "Ca, Mn, Zn", "0", "on the line", "no gain in either hole"), ("1, 6", "Fe", "0.4", "a small hump", "a little for the hole with six"), ("2, 7", "Co", "0.8", "on the way up", "a little for the hole with six"),
            ("3, 8", "V, Ni", ("1.2", RIGHT), ("top of a hump", RIGHT), ("strongly for the hole with six", RIGHT)), ("4, 9", "Cr, Cu", ("0.6", WRONG), "on the way down", ("two neighbours go away", WRONG)))
    table(c, (0.2, 2.1, 4.9, 6.2, 8.9), 7.1, ("d electrons", "2+ ions", "gaps", "in the row", "in a crystal"), rows, step=1.22, left=(0, 1, 3, 4), bold=(0, 2))
