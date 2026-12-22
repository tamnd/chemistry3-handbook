"""F1, Chapter 6, fig:var-balance. The two conditions for the best line as two rows of bars that add up to zero."""

from _f1_06 import HOLD_T, HOLD_V
from _f1_06d import BEST_A, BEST_B, X, Y

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GAP = Y - BEST_A - BEST_B * X                      # s, the distances from the line
TURN = X * GAP                                     # mg s
assert abs(GAP.sum()) < 1e-9 and abs(TURN.sum()) < 1e-7
assert [round(float(g), 1) for g in GAP] == [-7.3, -1.5, 7.5, 8.1, -6.8]
assert [round(float(g)) for g in TURN] == [-307, -85, 623, 897, -1128]


@figure("f1-06-balance", size=(FULL, 2.2), kind="graph",
        alt="Two graphs with five bars each, over the mass of vitamin C. Left, the distances of the points from the best line in seconds: "
            "minus 7.3, minus 1.5, 7.5, 8.1 and minus 6.8. Right, the same distances times the mass: minus 307, minus 85, 623, 897 and "
            "minus 1128. In each graph the bars above and below zero have the same total length.")
def balance(c):
    for x0, vals, yr, ticks, head, fmt in ((0.0, GAP, (-10, 10), (-10, -5, 0, 5, 10), "distance (s)", "{:.1f}"),
                                           (8.4, TURN, (-1500, 1500), (-1000, 0, 1000), "distance times $x$ (mg s)", "{:.0f}")):
        f = ph.Frame(c, (20, 190), yr, box=(x0, 0, x0 + 6.6, 3.9))
        f.axes("", "", "", "", xticks=(50, 100, 150), yticks=ticks)
        c.segment(f(20, 0), f(190, 0), color="ink", width=0.9)
        for x, v in zip(X, vals, strict=True):
            c.segment(f(float(x), 0), f(float(x), float(v)), color=HOLD_T if v > 0 else HOLD_V, width=5.0)
            c.text(f(float(x), float(v)), fmt.format(float(v)).replace("-", "−"), pos="above" if v > 0 else "below right" if -200 < v < -80 else "below", size="footnotesize",
                   color=HOLD_T if v > 0 else HOLD_V, halo=True, gap=2)
        c.text((x0 + 0.1, 4.4), head, pos="right", gap=0)
        c.text((x0 + 6.6, -1.05), "$x$ (mg)", pos="left", gap=0)
