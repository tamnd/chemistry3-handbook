"""P2, Chapter 10, fig:sto-exr-chord. For a problem: the cube root and the line between two full waters."""

from _p2_10 import K1, K2, KH, KSP, MARK, STONE, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as pl

K = KSP * K1 * KH / K2


def full(p):
    return (K * p / 4) ** (1 / 3) * 1000


A, B = 0.001, 0.027
MEAN = (full(A) + full(B)) / 2
assert abs(MEAN / full(0.014) - 0.830) < 0.001


@figure("p2-10-problem-chord", size=(FULL, 2.8), kind="graph",
        alt="Calcium in millimoles in a litre against the pressure of carbon dioxide from 0 to 0.03 bar. The curve is a cube root. A "
            "straight line joins the points A at 0.001 bar and B at 0.027 bar. M is the middle of the line, under the curve.")
def chord(c):
    f = pl.Frame(c, (0, 0.03), (0, 2.2), box=(0, 0, 18, 6.8))
    f.axes("p", "\\text{calcium}", xunit="\\text{bar}", yunit="\\text{mmol/L}", xticks=[0, 0.01, 0.02, 0.03], yticks=[0, 0.5, 1, 1.5, 2])
    pts = [f(0.03 * (k / 80) ** 3, full(0.03 * (k / 80) ** 3)) for k in range(81)]
    c.path([*pts, f(0.03, 0)], closed=True, color=None, fill=tint(STONE, 0.6), layer=BACK)
    c.path(pts, color=MARK, width=2.0)
    c.segment(f(A, full(A)), f(B, full(B)), color="ink", width=1.2, dash="dashed")
    for name, x, y, dx, dy in (("A", A, full(A), 0.0006, -0.17), ("B", B, full(B), -0.0003, 0.2), ("M", 0.014, MEAN, 0.0, -0.2)):
        c.circle(f(x, y), 0.18, color=None, fill="ink")
        c.text(f(x + dx, y + dy), name, pos="right", gap=0)
