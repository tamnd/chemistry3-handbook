"""T3, Chapter 10, fig:lca-levers. What each change takes away from the older road."""

from _t3 import GONE, GREY, MASS, page, says, words
from _t3_10 import LEVERS, OLD, bar

from chb.figlib import figure


@figure("t3-10-levers-of-the-milestone", size=(5.3, 3.0), kind="graph", aspect="auto",
        alt="Five bars, the longest first. 95 percent of the solvent back takes 19.8 kilograms away from 42.1, half the solvent 13.2, the atom economy of the newer road 4.5, half the heat 3.2, and 95 percent yield in each step 2.6.")
def fig(c):
    page(c, 5.3, 3.0)
    for i, (t, v) in enumerate(LEVERS.items()):
        y, d = 5.7 - 1.0 * i, OLD["climate"] - v["climate"] + 1e-6
        words(c, 6.0, y + 0.35, t.replace(" %", "\\%"), pos="left")
        bar(c, 6.2, y, d * 0.28, 0.7, MASS if i in (0, 1) else GREY, hatch=i > 1)
        words(c, 6.32 + d * 0.28, y + 0.35, f"$-{d:.1f}$", pos="right")
    c.segment((6.2, 1.5), (6.2, 6.6), width=0.8)
    words(c, 6.2, 7.05, f"taken away from {OLD['climate']:.1f} kg CO$_2$e", pos="right")
    says(c, 13.2, 0.45, "computed with our round numbers, one change at a time")
