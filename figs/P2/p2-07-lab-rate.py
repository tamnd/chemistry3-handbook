"""P2, Chapter 7, fig:cat-lab-rate. The clock of the yeast lab: one over the time to 1 cm of foam, against the yeast. Simulated."""

from _p2_07 import MARK, YEAST

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

GRAMS, TIME = (0.25, 0.50, 1.00), (42, 19, 9)          # g of yeast and s, the numbers of the lab table (p2-07-lab-foam)
RATE = [1 / t for t in TIME]
BAR = [1 / t ** 2 for t in TIME]                       # one second of uncertainty in t
assert [f"{r:.2g}" for r in RATE] == ["0.024", "0.053", "0.11"]
SLOPE = sum(g * r / b ** 2 for g, r, b in zip(GRAMS, RATE, BAR, strict=True)) / sum(g * g / b ** 2 for g, b in zip(GRAMS, BAR, strict=True))
assert 0.09 < SLOPE < 0.11


@figure("p2-07-lab-rate", size=(WIDE, 2.4), kind="graph",
        alt="A graph of one over the time to 1 centimetre of foam against the mass of yeast, simulated. The points for 0.25, 0.5 and 1 gram are at 0.024, 0.053 "
            "and 0.11 per second, near a straight line through zero.")
def lab_rate(c):
    f = pl.Frame(c, (0, 1.15), (0, 0.135), box=(0, 0, 4.4, 2.3))
    f.axes(r"\mathrm{yeast}", "1/t", "g", "1/s", xticks=(0, 0.25, 0.5, 1), yticks=(0, 0.04, 0.08, 0.12),
           xticklabels=("0", "0.25", "0.5", "1"))
    f.curve(lambda g: SLOPE * g, color=MARK, dash="dashed")
    f.errorbars(GRAMS, RATE, yerr=BAR, color=YEAST)
    for name, g, r in zip("ABC", GRAMS, RATE, strict=True):
        c.text(f(g, r), name, pos="above left", gap=5, color=YEAST)
    c.text(f(0.62, 0.045), "twice the yeast, half the time", pos="right", color=MARK, gap=0)
