"""F1, Chapter 2, fig:lgs-prob-scale. Three axes that claim to be logarithmic. Axis B has equal steps between the powers, and is wrong."""

from _f1_02 import BLUE, lg, ruler

from chb.figlib import FULL, figure


@figure("f1-02-prob-scale", size=(FULL, 1.9), kind="graph",
        alt="Three axes with 1, 10 and 100 at equal distances. On axis A the short marks between the powers crowd together towards 10 and "
            "towards 100. On axis B the short marks are at equal distances. Axis C has only the marks 1, 3, 10, 30 and 100.")
def prob_scale(c):
    x0, unit = 1.6, 8.6
    names = ("1", "10", "100")
    for y, letter in ((6.6, "A"), (3.8, "B"), (1.0, "C")):
        c.label((0, y), rf"\text{{{letter}}}", pos="right", gap=0)
        ruler(c, x0, y, unit, 0, 2, color=BLUE, minor=letter == "A", names=names)
    for k in range(2):
        for m in range(2, 10):
            c.tick((x0 + unit * (k + (m - 1) / 9), 3.8), (0, 1), length=2.75, color=BLUE, width=0.5)
        x = x0 + unit * (k + lg(3))
        c.tick((x, 1.0), (0, 1), length=5, color=BLUE, width=0.9)
        c.label((x, 1.0), str(3 * 10 ** k), pos="below", size="footnotesize", gap=5, tick=True)
    assert round(lg(3), 2) == 0.48 and round(5.5 / 10 ** 0.5, 1) == 1.7
