"""P2, Chapter 10, fig:sto-exr-hyperbola. For a problem: a map of two ions with a curve and three glasses."""

from _p2_10 import MARK, STONE, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as pl

K = 12
GLASSES = {"P": (2, 6), "Q": (5, 4), "R": (2, 3)}
assert GLASSES["P"][0] * GLASSES["P"][1] == K and (5 - 1) * (4 - 1) == K and 2 * 3 < K


@figure("p2-10-problem-hyperbola", size=(FULL, 3.0), kind="graph",
        alt="A map with the ion M from 0 to 8 and the ion X from 0 to 8, in millimoles in a litre. A falling curve goes through "
            "(2, 6), (3, 4), (4, 3) and (6, 2). The point P is at (2, 6), Q at (5, 4) and R at (2, 3).")
def hyperbola(c):
    f = pl.Frame(c, (0, 8), (0, 8), box=(0, 0, 13.5, 8.0))
    pts = [f(1.5 + 6.5 * t / 60, K / (1.5 + 6.5 * t / 60)) for t in range(61)]
    c.path([*pts, f(8, 8)], closed=True, color=None, fill=tint(STONE, 0.45), layer=BACK)
    f.axes("[\\text{M}^{2+}]", "[\\text{X}^{2-}]", xunit="\\text{mmol/L}", yunit="\\text{mmol/L}", xticks=list(range(9)),
           yticks=list(range(9)))
    c.path(pts, color="ink", width=1.8)
    for name, p in GLASSES.items():
        c.circle(f(*p), 0.2, color=None, fill=MARK)
        c.text(f(p[0] + 0.25, p[1] + 0.35), name, pos="right", gap=0)
