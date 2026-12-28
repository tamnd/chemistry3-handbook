"""Q2, Chapter 12, fig:err-short-bar. A wrong bar and a right bar for the error of a new molecule."""
from _q2_12 import BAD, D, FULL, GOOD, STRUT, figure, frame, lines, math, me, np, num, page, tint


@figure("q2-12-error-mean-is-the-next", size=(FULL, 2.9), kind="graph",
        alt="All 74 errors in the order of their size. A narrow band from 0.5 to 2.1 kJ/mol, called wrong, holds 17 of them. A wide band from minus 5.6 to 8.2, called right, holds all of them.")
def chart(c):
    page(c, FULL, 2.9)
    s, n = D.std(ddof=1), len(D)
    thin, wide = 1.993 * s / math.sqrt(n), 1.993 * s * math.sqrt(1 + 1 / n)
    m = me(D)
    assert (np.abs(D - m) <= thin).sum() == 17 and (np.abs(D - m) <= wide).sum() == n and abs(thin - 0.8) < 0.05 and abs(wide - 6.9) < 0.05
    f = frame(c, (-1, 74), (-7, 9.5), (1.1, 0.5, 9.0, 6.8))
    t = (-6, -4, -2, 0, 2, 4, 6, 8)
    for h, col, k in ((wide, GOOD, 0.85), (thin, BAD, 0.6)):
        c.polygon([f(-1, m - h), f(74, m - h), f(74, m + h), f(-1, m + h)], color=None, fill=tint(col, k))
    f.axes("", "", xticks=(), yticks=t, yticklabels=[num(v, 0) for v in t], over=0)
    for i, v in enumerate(sorted(D)):
        c.point(f(i, v), color="ink", r=1.6)
    lines(c, 0.3, 7.15, "error, kJ/mol", pos="right", color="muted", size="footnotesize")
    y = f(0, m)[1]
    lines(c, 9.3, y + 0.22, "wrong for a new molecule", f"±{thin:.1f}, holds 17 of 74", pos="right", color=BAD, size="footnotesize")
    y = f(0, m + wide)[1]
    lines(c, 9.3, y - 0.2, "right for a new molecule", f"±{wide:.1f}, holds all 74", pos="right", color=GOOD, size="footnotesize")
