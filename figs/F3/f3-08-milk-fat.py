"""F3, Chapter 8, fig:two-milk-fat. The fat in 45 samples of milk by two methods: the difference against the mean of both."""

from _f3_08 import AIR, GAP, MADE, OTHER, mean, of_mean, rows

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

MILK = sorted(((a + b) / 2, a - b) for a, b in
              ((float(r["glycerol_g_per_100mL"]), float(r["gerber_g_per_100mL"])) for r in rows("tn1900-milk", "extract", "milk.csv")))
D = [d for _, d in MILK]
assert len(D) == 45 and abs(mean(D)) < 0.0003 and f"{of_mean(D):.3f}" == "0.013" and abs(mean(D) / of_mean(D)) < 0.025
THIRDS = [MILK[k:k + 15] for k in (0, 15, 30)]
assert [f"{mean([d for _, d in t]):.3f}" for t in THIRDS] == ["0.029", "0.011", "-0.041"]


@figure("f3-08-milk-fat", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="45 dots with the fat from 0 to 7 grams on the lower axis and the difference from minus 0.3 to plus 0.3 on the upright "
            "axis. On the left most dots are above zero and on the right most are below. Three short lines step down.")
def milk_fat(c):
    f = ph.Frame(c, (-0.6, 6.9), (-0.31, 0.31))
    for v in (-0.2, -0.1, 0, 0.1, 0.2):
        c.path([f(-0.06, v), f(0, v)], width=0.7)
        c.text(f(-0.06, v), f"{v:g}".replace("-", "\u2212"), pos="left", gap=2)
    c.path([f(0, -0.26), f(0, 0.28)], width=0.8)
    c.path([f(0, 0), f(6.7, 0)], width=0.6, color="muted", dash="dashed")
    c.path([f(0, -0.26), f(6.7, -0.26)], width=0.8)
    for v in range(0, 7):
        c.tick(f(v, -0.26))
        c.text(f(v, -0.26), str(v), pos="below", gap=3)
    for x, d in MILK:
        c.point(f(x, d), color=GAP, r=1.9)
    for t, colour in zip(THIRDS, (AIR, OTHER, MADE)):
        m = mean([d for _, d in t])
        c.segment(f(t[0][0], m), f(t[-1][0], m), color=colour, width=2.0)
    c.text(f(0.1, 0.285), "enzyme minus Gerber, g per 100 mL", pos="right", gap=0)
    c.text(f(3.4, -0.375), "fat, g per 100 mL", pos="center")
