"""A1, Chapter 7, fig:edt-error-constant. The curve from the constant of the table and the real curve at pH 5."""

from _a1_07 import ANALYTE, LOGK, STRUT, WRONG, cross, curve, draw, free, graph, hook, logk, page, pm

from chb.figlib import FULL, figure

K5 = logk("Ca", 5)
assert f"{10 ** K5 / 1e4:.1f}" == "1.8" and f"{100 * free(0.002, 0.002, K5) / 0.002:.0f}" == "15"


@figure("a1-07-error-big-constant-always", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Two curves of pCa against the volume of EDTA. The dashed curve that the friend expects jumps at 12.5 mL and comes to 10.7. The real curve at pH 5 rises slowly from 2.6 to 4.3 and has no jump.")
def error(c):
    page(c, FULL, 2.6)
    f = graph(c, (0, 25), (2, 11), (1.0, 1.1, 9.5, 5.5), range(0, 26, 5), range(2, 12), x="volume of EDTA in mL", y="pCa")
    draw(c, f, curve(LOGK["Ca"]), WRONG, 2.2, "dashed")
    draw(c, f, curve(K5), ANALYTE, 2.4)
    for k, words, more, colour, mark in ((LOGK["Ca"], "expected", "from $10^{10.69}$", WRONG, cross), (K5, "real, at pH 5", "from $10^{4.26}$", ANALYTE, hook)):
        y = f(0, pm(25, k))[1]
        mark(c, 9.95, y)
        c.text((10.3, y + 0.25), STRUT + words, pos="right", gap=0, color=colour)
        c.text((10.3, y - 0.28), STRUT + more, pos="right", gap=0, color=colour)
