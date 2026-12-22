"""P2, Chapter 10, fig:sto-ladder. How many milligrams of twelve salts dissolve in a litre."""

import math

from _p2_10 import LOGK, MARK, MASS, TWO, solubility

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import physics as pl

MG = {n: solubility(n) * MASS[n] * 1000 for n in LOGK}
ORDER = sorted(MG, key=MG.get)
assert ORDER[0] == "AgI" and ORDER[-1] == "Ca(OH)2" and 3.9e5 < MG["Ca(OH)2"] / MG["AgI"] < 4.1e5


def words(x):
    """Two significant figures as people write them."""
    k = 1 - math.floor(math.log10(x))
    return f"{round(x, k):.{max(k, 0)}f}"


assert [words(MG[n]) for n in ORDER[:4]] == ["0.0022", "0.14", "1.9", "2.4"] and words(MG["Ca(OH)2"]) == "860"


@figure("p2-10-solubility-ladder", size=(FULL, 3.4), kind="graph",
        alt="Twelve rows, each with a formula, a line, a dot on a log axis from 0.001 to 1000 milligrams in a litre, and the "
            "number: silver iodide 0.0022, silver bromide 0.14, silver chloride 1.9, barium sulfate 2.4, magnesium "
            "hydroxide 7.0, calcium fluoride 14, lead sulfate 39, strontium sulfate 89, lead fluoride 510, lead iodide 590, "
            "calcium sulfate 700, calcium hydroxide 860.")
def ladder(c):
    f = pl.Frame(c, (-3, 3.2), (0, 12), box=(3.0, 0, 21.6, 11.4))
    f.axes("\\text{dissolved in pure water}", "", xunit="\\text{mg/L}", xticks=list(range(-3, 4)), yticks=[],
           xticklabels=["0.001", "0.01", "0.1", "1", "10", "100", "1000"])
    for k, n in enumerate(ORDER):
        y, x = 11.5 - k, math.log10(MG[n])
        colour = MARK if n in TWO else "ink"
        c.label(f(-3, y), ch.tex(n), pos="left", color=colour)
        c.segment(f(-3, y), f(x, y), color="muted", width=0.6)
        c.circle(f(x, y), 0.15, color="ink", width=0.7, fill=MARK if n in TWO else "white")
        c.text(f(x, y), words(MG[n]), pos="right", color=colour)
