"""F1, Chapter 6, fig:var-decoration. The same line, the same letters, and two slopes with opposite signs."""

from _f1_06 import HOLD_T, HOLD_V
from _f1_06d import BEST_B, BEST_C, LEAST, MEAN, N, SX, SXX, SXY, flat_b, total

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

A, B = 0.0, 1.4
C = A + B * MEAN
Q = total(A, B)
ONE = 2 * (A * SX + B * SXX - SXY)                       # with A held, mg s
TWO = 2 * (SXX - SX ** 2 / N) * (B - BEST_B)             # with C held
H = 1e-6
assert abs((total(A, B + H) - total(A, B - H)) / 2 / H - ONE) < 1e-3
assert abs((total(C - (B + H) * MEAN, B + H) - total(C - (B - H) * MEAN, B - H)) / 2 / H - TWO) < 1e-3
assert (round(C, 1), round(Q), round(ONE), round(TWO)) == (128.5, 297, 2189, -859)
assert round(flat_b(A), 3) == 1.379 and round(LEAST + N * (C - BEST_C) ** 2) == 278


@figure("f1-06-decoration", size=(WIDE, 2.7), kind="graph",
        alt="The sum of squares against the slope B of the line, from 1.3 to 1.5 seconds per milligram. Two curves cross at the point 1.4. "
            "The first, with the constant A held, has its lowest point before 1.4 and climbs through the point. The second, with the "
            "height C held, still falls there and has its lowest point at 1.44.")
def decoration(c):
    f = ph.Frame(c, (1.3, 1.5), (200, 700), box=(0, 0, 11.4, 5.2))
    f.axes("", "", "", "", xticks=(1.3, 1.35, 1.4, 1.45, 1.5), yticks=(200, 300, 400, 500, 600, 700))
    bs = [1.3 + 0.002 * i for i in range(101)]
    for fn, slope, color in ((lambda b: total(A, b), ONE, HOLD_V), (lambda b: total(C - b * MEAN, b), TWO, HOLD_T)):
        pts = [(b, fn(b)) for b in bs if fn(b) <= 700]
        c.path(f.pts(*zip(*pts, strict=True)), color=color, width=1.6)
        c.segment(f(B - 0.022, Q - 0.022 * slope), f(B + 0.022, Q + 0.022 * slope), color=color, width=1.0, dash="dashed")
    f.point(B, Q, r=3.0)
    c.text(f(1.452, total(A, 1.452)), "$A$ held", pos="left", color=HOLD_V, halo=True, gap=6)
    c.text(f(1.325, total(C - 1.325 * MEAN, 1.325)), "$C$ held", pos="above right", color=HOLD_T, halo=True)
    c.text((0.1, 5.8), "sum of squares (s²)", pos="right", gap=0)
    c.text((11.4, -1.15), "slope $B$ (s/mg)", pos="left", gap=0)
