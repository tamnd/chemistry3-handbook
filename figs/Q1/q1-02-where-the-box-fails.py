"""Q1, Chapter 2, fig:box-where-the-box-fails. The computed wavelength minus the measured one, for the box of Kuhn and for one that is 95 pm longer."""

from _q1_02 import DYES, INK, KINETIC, MOST, POTENTIAL, frame, kuhn, page, text

from chb.figlib import figure

H = 2.6
BARE = [kuhn(n) - m for n, m in DYES]
LONGER = [kuhn(n, 0.095) - m for n, m in DYES]
assert [round(v) for v in BARE] == [-95, -104, -71, -52]


@figure("q1-02-where-the-box-fails", size=(MOST, H), kind="graph",
        alt="Errors in nanometres for the dyes with 6, 8, 10 and 12 electrons. The filled marks of the box of Kuhn lie at minus 95, minus 104, minus 71 and minus 52. The open marks of a longer box lie at minus 16, minus 23, "
            "plus 11 and plus 30, and they still go up.")
def fails(c):
    page(c, MOST, H)
    f = frame(c, (5, 13), (-125, 50), (1.6, 0.55, 8.3, 5.7))
    f.axes("N", r"\mathrm{computed} - \mathrm{measured}", "", r"\mathrm{nm}", xticks=(6, 8, 10, 12), yticks=(-100, -50, 0, 50), over=0.3, xat=0)
    for v, col, dash, hollow in ((BARE, KINETIC, "solid", False), (LONGER, POTENTIAL, "dashed", True)):
        c.path([f(n, y) for (n, _), y in zip(DYES, v)], color=col, width=0.8, dash=dash)
        for (n, _), y in zip(DYES, v):
            c.point(f(n, y), color=col, r=2.8, hollow=hollow)
    text(c, *f(12.2, LONGER[-1]), "95 pm longer", POTENTIAL, "right", gap=3)
    text(c, *f(12.2, BARE[-1]), "the box of Kuhn", KINETIC, "right", gap=3)
    assert INK
