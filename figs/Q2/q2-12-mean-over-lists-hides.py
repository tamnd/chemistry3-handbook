"""Q2, Chapter 12, fig:err-lists-hide. The errors of all 74 molecules, kind by kind."""
from _q2_12 import COLORS, D, FULL, KINDS, PLURAL, STRUT, figure, frame, lines, mae, mark, me, np, num, of, page


@figure("q2-12-mean-over-lists-hides", size=(FULL, 3.2), kind="graph",
        alt="Six columns of points, the errors in kJ/mol. Alkanes near 1.5, alkenes near 4.2, molecules with a benzene ring near 0.4, alcohols near 6.0, ketones near 0.6, esters from minus 5.5 to 0. Dashed lines at plus and minus 3.0, the mean absolute error of all.")
def chart(c):
    page(c, FULL, 3.2)
    f = frame(c, (0, 6), (-6.5, 8), (1.1, 1.35, 13.3, 7.4))
    t = (-6, -4, -2, 0, 2, 4, 6, 8)
    f.axes("", "", xticks=(), yticks=t, yticklabels=[num(v, 0) for v in t], grid=True, over=0)
    c.segment(f(0, 0), f(6, 0), color="ink", width=0.9)
    for v in (3.0, -3.0):
        c.path([f(0, v), f(6, v)], color="ink", width=1.2, dash="dashed")
    assert abs(mae(D) - 2.98) < 0.01
    near = 0
    for i, k in enumerate(KINDS):
        d = [r["d"] for r in of(k)]
        near += abs(mae(d) - 3.0) < 0.5
        for j, v in enumerate(d):
            mark(c, f(i + 0.18 + 0.64 * (j + 0.5) / len(d), v), k)
        c.segment(f(i + 0.1, me(d)), f(i + 0.9, me(d)), color=COLORS[k], width=1.4)
        w = {"benzene with a chain": ("benzene", "with a chain")}.get(k, (PLURAL[k],))
        lines(c, f(i + 0.5, 0)[0], 0.95, *w)
    assert near == 1
    lines(c, 0.3, 7.85, "error, kJ/mol. A line in a column is the mean of the kind.", pos="right", color="muted", size="footnotesize")
