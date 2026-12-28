"""Q2, Chapter 5, fig:sad-straight. A straight line from valley to valley, its highest point, and the walk from there to the pass."""
from _q2_05 import FULL, HIGH, PASS, STRUT, VALLEYS, climb, figure, frame, height, land, lines, np, num, page


@figure("q2-05-straight-line-guess", size=(FULL, 2.9), kind="graph",
        alt="Left, a map with a dashed line from the left valley to the middle one. From its highest point a violet walk of nine steps leads down and to the left to the high pass. Right, the heights along the dashed line: from −146.7 up to +3.4 and down to −80.8, with a violet line at −40.7 for the pass.")
def chart(c):
    page(c, FULL, 2.9)
    a, b = np.array(VALLEYS["left"]), np.array(VALLEYS["middle"])
    t = np.linspace(0, 1, 2001)
    h = np.array([height(*(a + s * (b - a))) for s in t])
    k = int(h.argmax())
    top = a + t[k] * (b - a)
    path, ok = climb(top)
    assert ok and len(path) == 10 and num(h[k], 1, sign=True) == "+3.4" and [round(v, 3) for v in top] == [-0.312, 0.969]
    assert round(float(np.hypot(*(top - HIGH))), 2) == 0.62
    f = land(c, (-1.2, 0.3), (0.3, 1.65), (1.1, 1.0, 6.43, 5.8), xticks=(-1, -0.5, 0), yticks=(0.5, 1, 1.5), aside=0.7)
    c.path([f(*a), f(*b)], color="ink", width=1.8, dash="dashed")
    p = [f(*q) for q in path]
    c.path(p, color=PASS, width=1.8)
    for q in p[1:-1]:
        c.point(q, color=PASS, r=1.8)
    for q, r in ((a, 2.6), (b, 2.6), (top, 3.0), (HIGH, 3.2)):
        c.point(f(*q), color=PASS if r > 3.1 else "ink", r=r)
    c.text(f(*top) + (0.18, 0.18), STRUT + "guess", pos="right", gap=0, halo=True)
    c.text(f(*HIGH) + (-0.1, -0.4), STRUT + "pass", gap=0, color=PASS, halo=True)
    g = frame(c, (0, 1), (-160, 20), (8.3, 1.0, 13.2, 5.8))
    g.axes("", "", xticks=(0, 0.5, 1), yticks=(-150, -100, -50, 0), grid=True, over=0)
    c.path(g.pts(t[::10], h[::10]), color="ink", width=2.2)
    c.segment(g(0, height(*HIGH)), g(1, height(*HIGH)), color=PASS, width=1.6)
    c.point(g(t[k], h[k]), color="ink", r=3.0)
    c.text(g(t[k], h[k]) + (0.2, 0.18), STRUT + "+3.4", pos="right", gap=0, halo=True)
    c.text(g(0.03, height(*HIGH)) + (0, 0.27), STRUT + "−40.7", pos="right", gap=0, color=PASS)
    c.point(g(0, h[0]), color="ink", r=2.6)
    c.point(g(1, h[-1]), color="ink", r=2.6)
    lines(c, 10.75, 0.35, "part of the straight line")
    lines(c, 10.75, 6.45, "height along the line")
    lines(c, 3.75, 6.45, "the line on the map")
