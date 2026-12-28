"""Q2, Chapter 12, fig:err-difference-bar. Two alcohols with their bars and the bar of the difference."""
from _q2_12 import FORCE, FULL, HYBRID, INK, STRUT, by_others, computed, figure, frame, lines, math, np, num, of, page, tint


@figure("q2-12-error-bar-of-a-difference", size=(FULL, 2.6), kind="graph",
        alt="Above, two bars on an axis of energies from minus 23 to minus 17 kJ/mol: A at minus 20.5 and B at minus 19.5, each plus or minus 1.1. Below, the difference of 1.0 plus or minus 1.6 on an axis from minus 2 to 4. Its bar reaches over zero.")
def chart(c):
    page(c, FULL, 2.6)
    s = np.std([r["d"] for r in of("alcohol")], ddof=1)
    half = 2.145 * s * math.sqrt(2)
    one = 2.145 * s * math.sqrt(1 + 1 / 15)
    assert abs(half - 1.6) < 0.05 and abs(one - 1.1) < 0.05
    f = frame(c, (-23, -17), (0, 2), (3.4, 4.3, 13.0, 6.3))
    f.axes("", "", xticks=range(-23, -16), xticklabels=[num(v, 0) for v in range(-23, -16)], yticks=(), over=0)
    for y, x, w in ((1.45, -20.5, "alcohol A"), (0.6, -19.5, "alcohol B")):
        c.segment(f(x - one, y), f(x + one, y), color=FORCE, width=2.4)
        computed(c, f(x, y), FORCE, r=2.8)
        c.text((0.2, f(0, y)[1]), STRUT + w, pos="right", gap=0)
        c.text(f(x + one + 0.12, y), STRUT + f"±{one:.1f}", pos="right", gap=0, size="footnotesize")
    g = frame(c, (-2, 4), (0, 1), (3.4, 1.3, 13.0, 2.7))
    g.axes("", "", xticks=range(-2, 5), xticklabels=[num(v, 0) for v in range(-2, 5)], yticks=(), over=0)
    c.path([g(0, 0), g(0, 1.1)], color="ink", width=1.2, dash="dashed")
    c.segment(g(1 - half, 0.5), g(1 + half, 0.5), color=INK, width=2.4)
    c.point(g(1, 0.5), color=INK, r=2.8)
    c.text(g(1 + half + 0.12, 0.5), STRUT + f"±{half:.1f}", pos="right", gap=0, size="footnotesize")
    c.text((0.2, g(0, 0.5)[1]), STRUT + "B minus A", pos="right", gap=0)
    lines(c, 8.2, 0.4, "energy, kJ/mol. The energies of A and B are invented.", color="muted", size="footnotesize")
