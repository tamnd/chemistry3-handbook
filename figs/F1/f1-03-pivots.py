"""F1, Chapter 3, fig:bal-pivots. The table of the violet flask before and after the steps: five fixed columns and two free ones."""

from _f1_03 import BLUE, BOTTLE, GREEN, KMSHO, grid, reduced, table

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

A = table(BOTTLE, KMSHO)
LAST, PIVOTS = reduced(A)
assert PIVOTS == [0, 1, 2, 3, 4]


@figure("f1-03-pivots", size=(FULL, 2.5), kind="drawing",
        alt="Two tables of five rows and seven columns. Left, the atoms of K, Mn, S, H and O in the seven substances. Right, the same table after the "
            "steps: the first five columns have a single 1 on the diagonal, and the last two, oxygen and water, are full.")
def pivots(c):
    def heads(x0):
        for j, s in enumerate(BOTTLE):
            c.label((x0 + 1.18 * j, 5.8 + 0.7 * (j % 2)), ch.tex(s), pos="center", size="footnotesize")

    kw = {"dx": 1.18, "dy": 0.92, "size": "footnotesize"}
    grid(c, (1.1, 5.0), A, names=[rf"\mathrm{{{e}}}" for e in KMSHO], **kw)
    heads(1.1)
    heads(12.0)
    c.arrow((9.4, 3.2), (10.7, 3.2), width=1.1)
    c.text((10.05, 3.7), "steps", pos="center")
    shade = {(i, j): GREEN for i in range(5) for j in (5, 6)} | {(i, i): BLUE for i in range(5)}
    grid(c, (12.0, 5.0), LAST, shade=shade, **kw)
    c.view(-0.2, 20.2, 0.6, 6.9)
