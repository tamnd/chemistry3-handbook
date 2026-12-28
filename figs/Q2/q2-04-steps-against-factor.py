"""Q2, Chapter 4, fig:min-steps-against-factor. Number of steps of the walk with a fixed factor, and the wall."""
from _q2_04 import BAD, FULL, HYBRID, figure, frame, lines, np, page, rows


@figure("q2-04-steps-against-factor", size=(FULL, 2.8), kind="graph",
        alt="A graph of the number of steps against the factor. Five points fall from 319 steps at 0.0001 to 67 steps at 0.00045. A dashed upright line stands at 0.00049. To the right of it there are three crosses at the top: no walk settles there.")
def chart(c):
    page(c, FULL, 2.8)
    r = rows("Q2", "muller-brown", "extract", "factors.csv")
    good = [(1e4 * float(q["factor"]), int(q["steps"])) for q in r if "valley" in q["end"]]
    bad = [1e4 * float(q["factor"]) for q in r if "valley" not in q["end"]]
    assert dict(good)[2.0] == 157 and dict(good)[4.5] == 67 and len(bad) == 3
    f = frame(c, (0, 9), (0, 360), (1.6, 1.25, 12.9, 6.5))
    f.axes("", "", xticks=range(0, 10), yticks=(0, 100, 200, 300), grid=True, over=0)
    lines(c, 7.25, 0.42, "factor $t$, in units of 0.0001")
    c.text((1.6, 6.78), r"\strut steps", pos="right", gap=0)
    wall = 1e4 * 2 / 4068.2
    c.segment(f(wall, 0), f(wall, 350), color=BAD, width=1.4, dash="dashed")
    c.text(f(wall, 0) + (0.12, 0.35), r"\strut $2/4068 = 0.00049$", pos="right", gap=0, color=BAD, halo=True)
    xs = np.linspace(0.92, 4.9, 60)
    f.curve((xs, 316 / xs), color="muted", width=0.9, dash="dashed")
    for t, n in good:
        c.point(f(t, n), color=HYBRID, r=2.8)
        c.text(f(t, n) + ((0.18, 0.24) if t < 4.5 else (0, -0.32)), rf"\strut {n}", pos="right" if t < 4.5 else "center", gap=0)
    for t in bad:
        p = f(t, 320)
        for s in (1, -1):
            c.segment(p - (0.13, 0.13 * s), p + (0.13, 0.13 * s), color=BAD, width=2.0)
    lines(c, f(6.95, 0)[0], f(0, 275)[1], "not settled after 1000 steps", color=BAD, halo=True)
    c.text(f(1.75, 235), r"\strut dashed curve: twice the factor, half the steps", pos="right", gap=0, color="muted", size="footnotesize", halo=True)
