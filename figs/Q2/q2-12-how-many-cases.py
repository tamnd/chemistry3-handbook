"""Q2, Chapter 12, fig:err-how-many. The scatter of the mean absolute error for lists of 5, 15 and 60 molecules."""
from _q2_12 import D, FULL, HYBRID, INK, STRUT, figure, frame, lines, np, page, tint


@figure("q2-12-how-many-cases", size=(FULL, 2.9), kind="graph",
        alt="Three heaps of mean absolute errors of 1000 drawn lists each, on an axis from 0 to 6 kJ/mol. With 5 molecules the bar for 95 of 100 lists goes from 1.2 to 4.8, with 15 from 1.9 to 4.0, with 60 from 2.4 to 3.5. A dashed line stands at 3.0, the value of all 74.")
def chart(c):
    page(c, FULL, 2.9)
    f = frame(c, (0, 6), (0, 3), (3.0, 1.3, 13.0, 6.9))
    f.axes("", "", xticks=range(7), yticks=(), grid=True, over=0)
    rng = np.random.default_rng(23)
    a = np.abs(D)
    for i, (n, low, high) in enumerate(((5, 1.2, 4.8), (15, 1.9, 4.0), (60, 2.4, 3.5))):
        m = np.sort(rng.choice(a, size=(1000, n)).mean(axis=1))
        lo, hi = m[24], m[974]
        assert abs(lo - low) < 0.05 and abs(hi - high) < 0.05, (n, lo, hi)
        y = 2 - i
        h, e = np.histogram(m, bins=np.arange(0, 6.01, 0.1))
        k = 0.66 / h.max()
        p = [f(e[0], y + 0.16)]
        for v, x in zip(h, e, strict=False):
            p += [f(x, y + 0.16 + k * v), f(x + 0.1, y + 0.16 + k * v)]
        c.polygon([*p, f(6, y + 0.16)], color=None, fill=tint(HYBRID, 0.55))
        c.segment(f(low, y + 0.07), f(high, y + 0.07), color=INK, width=2.6)
        c.text((0.15, f(0, y + 0.4)[1]), STRUT + f"{n} molecules", pos="right", gap=0)
        c.text(f(high + 0.08, y + 0.1), STRUT + f"{low} to {high}", pos="right", gap=0, size="footnotesize", halo=False)
    c.path([f(a.mean(), 0), f(a.mean(), 3)], color="ink", width=1.0, dash="dashed")
    lines(c, 8.0, 0.4, "mean absolute error of one list, kJ/mol")
