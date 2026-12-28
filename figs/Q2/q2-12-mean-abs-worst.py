"""Q2, Chapter 12, fig:err-mean-abs-worst. Ten errors as points, with the mean error, the mean absolute error and the worst case as lines."""
from _q2_12 import BAD, FORCE, FULL, GOOD, HYBRID, STRUT, figure, frame, lines, mae, me, np, num, one, page, worst


@figure("q2-12-mean-abs-worst", size=(FULL, 3.0), kind="graph",
        alt="Ten points at their errors: ethane 2.6, hexane 1.5, ethylene 4.4, benzene 0.4, toluene 0.5, methanol 6.7, ethanol 6.7, acetone 1.2, methyl acetate minus 2.9, ethyl acetate minus 3.4 kJ/mol. Lines at the mean error 1.8, the mean absolute error 3.0 and the worst case 6.7.")
def chart(c):
    page(c, FULL, 3.0)
    names = ("ethane", "hexane", "ethylene", "benzene", "toluene", "methanol", "ethanol", "acetone", "methyl acetate", "ethyl acetate")
    d = np.array([one(n)["d"] for n in names])
    assert abs(me(d) - 1.8) < 0.05 and abs(mae(d) - 3.0) < 0.05 and abs(worst(d) - 6.7) < 0.05
    f = frame(c, (0.3, 10.7), (-5, 8), (1.1, 1.55, 10.2, 7.35))
    f.axes("", "", xticks=(), yticks=(-4, -2, 0, 2, 4, 6, 8), yticklabels=[num(v, 0) for v in (-4, -2, 0, 2, 4, 6, 8)], grid=True, over=0)
    lines(c, 11.9, 7.35, "error, kJ/mol", color="muted", size="footnotesize")
    c.segment(f(0.3, 0), f(10.7, 0), color="ink", width=0.9)
    for v, col, words in ((me(d), GOOD, "ME"), (mae(d), HYBRID, "MAE"), (worst(d), BAD, "worst")):
        c.segment(f(0.3, v), f(10.7, v), color=col, width=1.5, dash="dashed")
        c.text((10.35, f(0, v)[1]), STRUT + f"{words} {num(v, 1)}", pos="right", gap=0, color=col)
    for i, (n, v) in enumerate(zip(names, d, strict=True)):
        c.segment(f(i + 1, 0), f(i + 1, v), color=FORCE, width=1.0)
        c.point(f(i + 1, v), color=FORCE, r=2.6)
        w = n.split()
        lines(c, f(i + 1, 0)[0], 1.15 if i % 2 == 0 else 0.7, *(w if len(w) == 1 else [" ".join(w)]), size="scriptsize")
