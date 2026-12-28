"""Q2, Chapter 13, fig:aga-two-curves. The two curves of the example, their gap in four strips, and the number."""
from _q2_13 import BAD, FULL, HYBRID, SLOPE, bar, figure, frame, lines, math, num, page

SHIFT = 0.2


def gap(x):
    return 10 * x * x - 10 * (x - SHIFT) ** 2


@figure("q2-13-two-curves-one-number", size=(FULL, 3.4), kind="graph",
        alt="Above, two curves of the energy between 15 and 17 cubic angstrom, one with its lowest place at 16.0 and one at 16.2. Below, the gap between them, a straight line from minus 4.4 to plus 3.6 meV with four strips of the heights minus 3.4, minus 1.4, 0.6 and 2.6. The root of the mean square is 2.3 meV.")
def chart(c):
    page(c, FULL, 3.4)
    f = frame(c, (15, 17), (0, 15), (1.6, 4.6, 9.4, 8.2))
    f.axes("", "", xticks=(15, 16, 17), yticks=(0, 5, 10, 15), over=0)
    for v0, col in ((16.0, HYBRID), (16.0 + SHIFT, SLOPE)):
        c.path([f(v, 10 * (v - v0) ** 2) for v in (15 + 0.01 * k for k in range(201)) if 10 * (v - v0) ** 2 <= 15], color=col, width=1.8)
        c.segment(f(v0, 0), f(v0, 15), color=col, width=0.8, dash="dashed")
    lines(c, 0.7, 6.8, "energy", "meV", size="footnotesize")
    g = frame(c, (15, 17), (-5, 5), (1.6, 0.9, 9.4, 3.9))
    s = 0.0
    for i in range(4):
        x = -0.75 + 0.5 * i
        s += gap(x) ** 2 / 4
        a, b = g(16 + x - 0.25, 0), g(16 + x + 0.25, gap(x))
        bar(c, a[0], min(a[1], b[1]), b[0], max(a[1], b[1]), BAD, k=0.75)
        c.text(g(16 + x, gap(x) + (1.0 if gap(x) > 0 else -1.0)), num(gap(x), 1, sign=True), color=BAD, size="footnotesize")
    assert round(math.sqrt(s), 1) == 2.3
    g.axes("", "", xticks=(15, 16, 17), yticks=(-5, 0, 5), over=0)
    c.segment(g(15, 0), g(17, 0), color="muted", width=0.8)
    c.path([g(15, gap(-1)), g(17, gap(1))], color=BAD, width=1.6)
    lines(c, 0.7, 2.8, "gap", "meV", size="footnotesize")
    lines(c, 5.5, 0.15, "volume, Å$^3$", size="footnotesize")
    lines(c, 11.5, 7.2, "program 1", color=HYBRID)
    lines(c, 11.5, 6.65, "lowest at 16.0")
    lines(c, 11.5, 5.75, "program 2", color=SLOPE)
    lines(c, 11.5, 5.2, "lowest at 16.2")
    lines(c, 11.5, 3.3, "square, mean, root", color="muted")
    lines(c, 11.5, 2.5, r"$\Delta = 2.3$ meV", color=BAD, size="large")
