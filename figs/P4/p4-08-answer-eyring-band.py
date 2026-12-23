"""P4, Chapter 8, fig:pas-answer-eyring-band. The invented table of the problem, its line and a band five times too wide."""

from _p4_08 import FULL, PASS, SMALL, USED, WAY, Eyring, area, frame, np, page, rings, text

from chb.figlib import figure

W, H = 0.9 * FULL, 2.7
FIT = Eyring((280, 290, 300, 310), (0.0359, 0.0950, 0.248, 0.585))
assert (round(FIT.b), round(FIT.a, 3), round(FIT.s, 3), round(FIT.dh, 1), round(FIT.ds, 1)) == (-7807, 18.914, 0.015, 64.9, -40.3)
X = np.linspace(3.18, 3.62, 45)
MID, U = FIT.line(X / 1e3), FIT.u(X / 1e3)


@figure("p4-08-answer-eyring-band", size=(W, H), kind="graph",
        alt="The logarithm of k over T against 1000 over T. Four open rings lie on a falling straight line, from minus 6.3 at 3.23 to minus 9.0 at 3.57. The band around the line is thinnest in "
            "the middle and wider at both ends.")
def band(c):
    page(c, W, H)
    f = frame(c, (3.18, 3.62), (-9.6, -5.8), (1.15, 0.95, 9.8, 5.9))
    f.axes("1000/T", r"\ln(k/T)", r"\mathrm{K}^{-1}", "", xticks=(3.2, 3.3, 3.4, 3.5, 3.6), yticks=(-9, -8, -7, -6), over=0.25)
    area(c, f, [*zip(X, MID + 5 * U, strict=True), *zip(X[::-1], (MID - 5 * U)[::-1], strict=True)], WAY, 0.72)
    f.curve(lambda x: FIT.line(x / 1e3), 3.18, 3.62, color=WAY, width=1.5)
    rings(c, f, FIT.x * 1e3, FIT.y, USED, 2.4)
    text(c, *f(3.36, -6.6), r"slope $-7807$ K", WAY, "right", gap=0)
    text(c, *f(3.2, -9.1), "band: five times too wide", WAY, "right", gap=0, size=SMALL)
