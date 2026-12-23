"""A1, Chapter 2, fig:sep-wash-hurts. The dirt left on a solid, the solid that is washed away, and their sum, against the number of washes."""

from _a1_02 import ANALYTE, MATRIX, STRUT, TITRANT, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.7
DIRT = [6 * (6 / 26) ** n for n in range(9)]
LOSS = [0.15 * n for n in range(9)]
SUM = [a + b for a, b in zip(DIRT, LOSS, strict=True)]
assert SUM.index(min(SUM)) == 3


@figure("a1-02-when-more-washing-hurts", size=(FULL, H), aspect="auto", kind="graph",
        alt=f"Errors in percent against the number of washes from 1 to 8. The dirt falls fast to nothing. The loss of the solid rises in a straight line, 0.15 percent for each wash. The sum "
            f"is smallest at three washes, {SUM[3]:.2f} percent, and rises after that.")
def hurts(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0.5, 8.5), (0, 1.8), box=(1.5, 1.05, 12.6, 6.1))
    f.axes("", "", "", "", xticks=range(1, 9), yticks=(0, 0.5, 1.0, 1.5), yticklabels=("0", "0.5", "1.0", "1.5"), grid=True)
    c.text((1.65, 6.5), STRUT + "error, \\%", pos="right", color="mutedtext")
    c.text((7.0, 0.25), STRUT + "number of washes", color="mutedtext")
    for data, colour, dash, w in ((DIRT, ANALYTE, "dashed", 1.2), (LOSS, TITRANT, "dashed", 1.2), (SUM, MATRIX, "solid", 2.0)):
        c.path([f(n, data[n]) for n in range(1, 9)], color=colour, width=w, dash=dash)
        for n in range(1, 9):
            c.circle(f(n, data[n]), 0.11 if data is SUM else 0.08, n=24, fill=colour, color="white", width=0.7)
    p = f(3, SUM[3])
    c.circle(p, 0.24, n=36, color="#0F6868", width=1.6)
    c.text((p[0], p[1] + 0.25), STRUT + "best: three washes", pos="above", color="#0F6868")
    c.text(f(1.15, 1.45), STRUT + "the sum", pos="right", color=MATRIX)
    c.text(f(4.6, 0.09), STRUT + "dirt that is left", color=ANALYTE)
    c.text(f(6.3, 0.80), STRUT + "solid that is washed away", pos="right", color=TITRANT)
