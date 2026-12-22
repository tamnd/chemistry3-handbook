"""F1, Chapter 13, fig:num-halving. The first six halvings for ethanoic acid with 0.10 mol/L, under the curve."""

from _f1_13 import C_ACETIC, KA, MINUS, PH_ACETIC, PLUS, ROOT, halve, over

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

ROWS = halve(lambda p: over(10 ** -p) > 0, 1, 7, 14)
assert [round(r[2], 4) for r in ROWS[:6]] == [4, 2.5, 3.25, 2.875, 3.0625, 2.9688]
assert [r[3] for r in ROWS[:6]] == [False, True, False, True, False, False]
assert C_ACETIC == 0.10 and KA > 0


@figure("f1-13-halving", size=(FULL, 3.6), kind="graph",
        alt="Above, the plus charge less the minus charge against the pH from 1 to 7: it falls steeply and crosses zero once near pH 2.9. "
            "Below, seven bars, one under the other. The first goes from 1 to 7, and each next one is half as long as the one before. All of "
            "them hold the answer 2.88.")
def halving(c):
    f = ph.Frame(c, (1, 7), (-0.02, 0.03), box=(3.2, 5.2, 18.2, 9.6))
    f.axes(r"\mathrm{pH}", r"\mathrm{plus\ less\ minus}", "", "mol/L", xticks=range(1, 8), xticklabels=[""] * 7,
           yticks=(-0.02, 0, 0.02), over=0.3)
    c.path([f(1, 0), f(7, 0)], width=0.7, color="ink")
    c.curve(f.fn(lambda p: over(10 ** -p), 1.53, 4.17, n=500), color="ink", width=1.8)
    c.path([f(PH_ACETIC, 0.03), (f(PH_ACETIC, 0)[0], -0.1)], color=ROOT, width=1.0, dash="dashed")
    c.points([f(PH_ACETIC, 0)], color=ROOT, r=3)
    X = lambda p: 3.2 + 2.5 * (p - 1)                       # noqa: E731
    for i, (lo, hi, m, up) in enumerate(ROWS[:6]):
        y = 3.9 - 0.66 * i
        c.polygon([(X(lo), y - 0.15), (X(hi), y - 0.15), (X(hi), y + 0.15), (X(lo), y + 0.15)], fill="light", color="ink", width=0.6)
        c.path([(X(m), y - 0.27), (X(m), y + 0.27)], width=2.0, color=PLUS if up else MINUS)
        c.text((2.7, y), f"guess {i + 1}", pos="left", gap=0)
        c.text((X(hi) + 0.25, y), ("%.4f" % m).rstrip("0").rstrip(".") + (": too low" if up else ": too high"), pos="right", gap=0,
               color=PLUS if up else MINUS)
    for p in range(1, 8):
        c.path([(X(p), 4.45), (X(p), 4.6)], width=0.6)
        c.text((X(p), 4.85), str(p), pos="center", size="footnotesize")
    c.view(0.6, 21.4, -0.2, 10.4)
