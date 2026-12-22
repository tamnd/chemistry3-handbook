"""P2, Chapter 10, fig:sto-cave-balance. The charge of the plus and of the minus ions against the pH, for two pressures."""

from _p2_10 import K1, K2, KH, KSP, KW, MARK, cave

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


def plus(ph, p):
    h = 10 ** -ph
    return 2000 * KSP * h * h / (K1 * K2 * KH * p) + 1000 * h


def minus(ph, p):
    h = 10 ** -ph
    b = K1 * KH * p / h
    return 1000 * (b + 2 * K2 * b / h + KW / h)


for q, a, b in ((7.0, 9.35, 1.52), (8.0, 0.0936, 15.3), (7.5, 0.936, 4.80), (7.2, 3.72, 2.40), (7.3, 2.35, 3.03), (7.27, 2.70, 2.82)):
    assert abs(plus(q, 0.010) / a - 1) < 0.003 and abs(minus(q, 0.010) / b - 1) < 0.004, q


@figure("p2-10-cave-balance", size=(FULL, 2.8), kind="graph",
        alt="Two graphs of the charge in millimoles in a litre against the pH, with a falling curve for plus and a rising "
            "one for minus. With 0.010 bar of carbon dioxide they cross at pH 7.26, with 0.00042 bar at pH 8.18 and lower.")
def balance(c):
    for x0, p, lo, hi, name, words in ((0, 0.010, 6.8, 7.8, "7.26", "under the soil"), (14.0, 4.2e-4, 7.7, 8.7, "8.18", "in outside air")):
        f = pl.Frame(c, (lo, hi), (0, 6), box=(x0, 0, x0 + 9.6, 6.6))
        f.axes("\\text{pH}", "\\text{charge}", yunit="\\text{mmol/L}", xticks=[round(lo + 0.2 * k, 1) for k in range(6)], yticks=[0, 2, 4, 6])
        qs = [lo + (hi - lo) * k / 100 for k in range(101)]
        for g, colour in ((plus, MARK), (minus, "ink")):
            c.path([f(q, g(q, p)) for q in qs if g(q, p) <= 6], color=colour, width=1.8)
        w = cave(p)
        at = f(w["ph"], plus(w["ph"], p))
        c.segment(at, f(w["ph"], 0), color="muted", width=0.9, dash="dashed")
        c.circle(at, 0.17, color=None, fill="ink")
        c.text(f(w["ph"], 0.35), name, pos="right", gap=0.15)
        c.text((x0 + 5.4, 8.1), words)
        low = p < 0.001
        c.text(f(7.86 if low else 7.1, 5.0), "plus", pos="right" if low else "left", gap=0, color=MARK)
        c.text(f(8.5 if low else 7.57, 2.7 if low else 4.6), "minus", pos="left" if low else "right", gap=0)
