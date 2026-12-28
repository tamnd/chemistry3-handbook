"""Q2, Chapter 8, fig:sur-problem-two-charges. Two opposite ions of 200 pm against their distance, in three media."""
from _q2_08 import FULL, HYBRID, INK, MINUS, PAIR, PLUS, SLOPE, figure, frame, ion, lines, np, num, page


def pair(d, eps, r=200):
    return -(1 - 1 / eps) * PAIR / r - PAIR / (eps * d)


@figure("q2-08-problem-two-charges", size=(FULL, 3.3), kind="graph",
        alt="Energy of two opposite ions against their distance from 400 to 2000 pm. In empty space the curve climbs from minus 347 towards zero. At a relative permittivity of 2 it climbs from minus 521 towards minus 347. In water it is almost flat near minus 688. A dashed line stands at 500 pm.")
def chart(c):
    page(c, FULL, 3.3)
    f = frame(c, (300, 2000), (-800, 0), (1.7, 1.25, 12.9, 7.6))
    t = (-800, -600, -400, -200, 0)
    f.axes("", "", xticks=(500, 1000, 1500, 2000), yticks=t, yticklabels=[num(v, 0) for v in t], over=0)
    xs = np.linspace(400, 2000, 200)
    for e, col, w, at in ((1, INK, "empty space", -190), (2, SLOPE, r"$\varepsilon_\mathrm{r} = 2$", -470), (78.4, HYBRID, "water", -650)):
        c.path(f.pts(xs, [pair(x, e) for x in xs]), color=col, width=2.0)
        c.point(f(500, pair(500, e)), color=col, r=2.5)
        c.text(f(1500, at), r"\strut " + w, pos="center", gap=0, color=col)
    assert [round(pair(500, e), 1) for e in (1, 2, 78.4)] == [-277.9, -486.3, -689.4]
    c.segment(f(500, -800), f(500, 0), color="muted", width=0.8, dash="dashed")
    lines(c, 7.3, 0.4, "distance between the two middles, pm")
    lines(c, 0.3, 8.0, "energy, kJ/mol", pos="right", size="footnotesize", color="muted")
